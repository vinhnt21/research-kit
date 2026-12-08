#!/usr/bin/env python3
"""Inject PowerPoint Morph transitions (p159:morph with fade fallback) on flipbook sequences.

Consecutive slides sharing the same `sequence.id` in `slide-plan.json` receive an
OpenXML `mc:AlternateContent` Morph transition (`option="byObject"`) so PowerPoint
and Keynote animate persistent `!!`-prefixed shapes smoothly while PDF exports
remain clean static flipbooks.
"""

from __future__ import annotations

import argparse
import json
import posixpath
import sys
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG_NS = "http://schemas.openxmlformats.org/package/2006/relationships"
MC_NS = "http://schemas.openxmlformats.org/markup-compatibility/2006"
P14_NS = "http://schemas.microsoft.com/office/powerpoint/2010/main"
P159_NS = "http://schemas.microsoft.com/office/powerpoint/2015/09/main"

P = f"{{{P_NS}}}"
R = f"{{{R_NS}}}"
PKG = f"{{{PKG_NS}}}"
MC = f"{{{MC_NS}}}"

ET.register_namespace("p", P_NS)
ET.register_namespace("r", R_NS)
ET.register_namespace("mc", MC_NS)
ET.register_namespace("p14", P14_NS)
ET.register_namespace("p159", P159_NS)


def build_morph_element(duration_ms: int = 750) -> ET.Element:
    """Create a compatible mc:AlternateContent Morph transition element."""
    xml = (
        f'<mc:AlternateContent xmlns:mc="{MC_NS}" xmlns:p="{P_NS}" '
        f'xmlns:p14="{P14_NS}" xmlns:p159="{P159_NS}">'
        f'<mc:Choice Requires="p159">'
        f'<p:transition spd="med" p14:dur="{duration_ms}">'
        f'<p159:morph option="byObject"/>'
        f'</p:transition>'
        f'</mc:Choice>'
        f'<mc:Fallback>'
        f'<p:transition spd="med"><p:fade/></p:transition>'
        f'</mc:Fallback>'
        f'</mc:AlternateContent>'
    )
    return ET.fromstring(xml)


def sequence_target_indices(plan: dict) -> set[int]:
    """Return 1-based slide indices that continue a flipbook sequence."""
    targets: set[int] = set()
    prev_seq: str | None = None
    for idx, slide in enumerate(plan.get("slides", []), 1):
        seq = slide.get("sequence") if isinstance(slide, dict) else None
        seq_id = seq.get("id") if isinstance(seq, dict) and isinstance(seq.get("id"), str) else None
        if seq_id and prev_seq == seq_id:
            targets.add(idx)
        prev_seq = seq_id
    return targets


def _slide_paths(archive: zipfile.ZipFile) -> list[str]:
    pres = ET.fromstring(archive.read("ppt/presentation.xml"))
    rels = ET.fromstring(archive.read("ppt/_rels/presentation.xml.rels"))
    rel_map = {rel.get("Id"): rel.get("Target", "") for rel in rels.iter(PKG + "Relationship")}
    paths: list[str] = []
    sld_lst = pres.find(P + "sldIdLst")
    if sld_lst is None:
        return paths
    for item in sld_lst.findall(P + "sldId"):
        target = rel_map.get(item.get(R + "id"), "")
        if target:
            path = posixpath.normpath(
                target.lstrip("/") if target.startswith("/") else posixpath.join("ppt", target)
            )
            paths.append(path)
    return paths


def _strip_existing_transitions(root: ET.Element) -> None:
    for child in list(root):
        tag = child.tag.rsplit("}", 1)[-1]
        if tag == "transition":
            root.remove(child)
        elif tag == "AlternateContent" and any(
            elem.tag.rsplit("}", 1)[-1] == "transition" for elem in child.iter()
        ):
            root.remove(child)


def _insert_transition(root: ET.Element, elem: ET.Element) -> None:
    """Insert transition right after cSld/clrMapOvr and before timing/extLst."""
    insert_at = len(root)
    for idx, child in enumerate(root):
        tag = child.tag.rsplit("}", 1)[-1]
        if tag in {"timing", "extLst"}:
            insert_at = idx
            break
    root.insert(insert_at, elem)


def inject_morph(
    input_pptx: Path,
    output_pptx: Path,
    target_slides: set[int],
    duration_ms: int = 750,
) -> int:
    """Inject Morph transitions onto the 1-based target slide indices. Returns count injected."""
    injected = 0
    with zipfile.ZipFile(input_pptx, "r") as zin:
        slide_order = _slide_paths(zin)
        target_members = {
            slide_order[idx - 1]
            for idx in target_slides
            if 1 <= idx <= len(slide_order)
        }
        contents: dict[str, bytes] = {}
        for info in zin.infolist():
            raw = zin.read(info.filename)
            if info.filename in target_members:
                root = ET.fromstring(raw)
                _strip_existing_transitions(root)
                _insert_transition(root, build_morph_element(duration_ms))
                raw = ET.tostring(root, encoding="utf-8", xml_declaration=True)
                injected += 1
            contents[info.filename] = raw

    with zipfile.ZipFile(output_pptx, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for name, data in contents.items():
            zout.writestr(name, data)
    return injected


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_pptx", type=Path, help="Input PPTX path")
    parser.add_argument("plan", nargs="?", type=Path, help="slide-plan.json with sequence metadata")
    parser.add_argument("-o", "--output", type=Path, help="Output PPTX path (defaults to in-place)")
    parser.add_argument("--all-slides", action="store_true", help="Apply Morph to slides 2..N")
    parser.add_argument("--duration", type=int, default=750, help="Transition duration in ms (default: 750)")
    args = parser.parse_args(argv)

    out_path = args.output or args.input_pptx
    if args.all_slides:
        with zipfile.ZipFile(args.input_pptx, "r") as zin:
            count = len(_slide_paths(zin))
        targets = set(range(2, count + 1))
    elif args.plan is not None:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
        targets = sequence_target_indices(plan)
    else:
        print("ERROR: provide either slide-plan.json or --all-slides.", file=sys.stderr)
        return 1

    injected = inject_morph(args.input_pptx, out_path, targets, duration_ms=args.duration)
    print(f"OK: injected Morph transition on {injected} slide(s) -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
