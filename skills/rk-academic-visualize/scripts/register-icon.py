#!/usr/bin/env python3
"""Register an already-downloaded icon SVG offline: sanitize, harmonize, render, and record it.

This script never downloads. The agent fetches a release-pinned URL from icon-url.py with
its own tools, then runs:

  register  RAW.svg --library L --name N [--style S] --out-dir DIR [--ledger FILE] [--slides 3,4]
  sheet     OUT.svg ICON.svg [ICON.svg ...]   (contact sheet for side-by-side QA)

Harmonizing makes icons from different libraries read as one set: currentColor becomes
one palette color, stroke icons get the same visual stroke width on a 24-unit grid, the
Tabler bounding-box path is removed, and an optional tinted badge gives line icons the
weight of duotone icons. Every output passes back through sanitize-svg.py.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


HERE = Path(__file__).resolve().parent
SVG_NS = "http://www.w3.org/2000/svg"
SVG = f"{{{SVG_NS}}}"
HEX_COLOR = re.compile(r"#[0-9A-Fa-f]{6}\Z")
ASSET_ID = re.compile(r"[a-z0-9][a-z0-9_-]*\Z")
BOUNDING_PATH = re.compile(r"M0 0h(\d+)v\1H0z\Z")
PRESENTATION = ("fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin")
CHROME_PATHS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
)


def _load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


sanitize_svg = _load("sanitize_svg", "sanitize-svg.py")
icon_url = _load("icon_url", "icon-url.py")


def view_box_width(root: ET.Element) -> float:
    parts = (root.get("viewBox") or "").replace(",", " ").split()
    if len(parts) == 4:
        return float(parts[2])
    return float(root.get("width", "24").rstrip("px") or 24)


def _fmt(value: float) -> str:
    return f"{value:.4f}".rstrip("0").rstrip(".")


def harmonize(sanitized: bytes, *, color: str, paint: str, stroke: float | None,
              badge: str | None, size: int, css_class: str) -> tuple[bytes, list[str]]:
    """Return canonical sanitized SVG bytes plus a list of human-readable changes."""
    if not HEX_COLOR.fullmatch(color):
        raise ValueError("color must be #RRGGBB")
    if badge is not None and not HEX_COLOR.fullmatch(badge):
        raise ValueError("badge must be #RRGGBB")
    root = ET.fromstring(sanitized)
    changes: list[str] = []
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag == SVG + "path" and BOUNDING_PATH.fullmatch((child.get("d") or "").strip()) \
                    and child.get("stroke") == "none":
                parent.remove(child)
                if "removed invisible bounding path" not in changes:
                    changes.append("removed invisible bounding path")
    recolored = False
    for element in root.iter():
        for attr in ("fill", "stroke"):
            if (element.get(attr) or "").lower() == "currentcolor":
                element.set(attr, color)
                recolored = True
    if paint == "fill" and root.get("fill") is None:
        root.set("fill", color)
        recolored = True
    if recolored:
        changes.append(f"recolored to {color}")
    if paint == "stroke" and stroke is not None:
        target = _fmt(stroke * view_box_width(root) / 24)
        for element in root.iter():
            if element.get("stroke-width") is not None or element is root:
                element.set("stroke-width", target)
        changes.append(f"stroke width normalized to {_fmt(stroke)} on a 24-unit grid")
    root.set("width", str(size))
    root.set("height", str(size))
    root.set("class", css_class)
    if badge is not None:
        outer = ET.Element(SVG + "svg", {
            "viewBox": "0 0 100 100", "width": str(size), "height": str(size), "class": css_class,
        })
        ET.SubElement(outer, SVG + "rect", {"x": "0", "y": "0", "width": "100", "height": "100",
                                            "rx": "22", "fill": badge})
        inner = ET.SubElement(outer, SVG + "svg", {"x": "18", "y": "18", "width": "64", "height": "64",
                                                   "viewBox": root.get("viewBox") or "0 0 24 24"})
        for attr in PRESENTATION:
            if root.get(attr) is not None:
                inner.set(attr, root.get(attr))
        for child in list(root):
            inner.append(child)
        root = outer
        changes.append(f"placed in rounded badge {badge}")
    ET.register_namespace("", SVG_NS)
    return sanitize_svg.sanitize(ET.tostring(root, encoding="utf-8")), changes


def find_renderer(preferred: str = "auto") -> tuple[str, list[str]] | None:
    candidates = ["rsvg-convert", "resvg", "inkscape", "magick", "cairosvg", "chrome"]
    if preferred != "auto":
        candidates = [preferred]
    for name in candidates:
        if name == "cairosvg":
            if importlib.util.find_spec("cairosvg") is not None:
                return name, [sys.executable, "-m", "cairosvg"]
            continue
        if name == "chrome":
            for path in (*CHROME_PATHS, shutil.which("google-chrome"), shutil.which("chromium")):
                if path and Path(path).exists():
                    return name, [path]
            continue
        found = shutil.which(name)
        if found:
            return name, [found]
    return None


def _version(name: str, command: list[str]) -> str:
    try:
        flag = ["--version"] if name != "magick" else ["-version"]
        out = subprocess.run(command + flag, capture_output=True, text=True, timeout=30)
        line = (out.stdout or out.stderr).strip().splitlines()
        return f"{name} {line[0].strip()}" if line else name
    except (OSError, subprocess.SubprocessError):
        return name


def render_png(svg_path: Path, png_path: Path, size: int, preferred: str = "auto", height: int | None = None) -> str:
    found = find_renderer(preferred)
    if found is None:
        raise RuntimeError("no SVG renderer found (rsvg-convert, resvg, inkscape, magick, cairosvg, Chrome)")
    name, command = found
    png_path.parent.mkdir(parents=True, exist_ok=True)
    src, dst, s, h = str(svg_path), str(png_path), str(size), str(height or size)
    if name == "rsvg-convert":
        args = command + ["-w", s, "-h", h, "-o", dst, src]
    elif name == "resvg":
        args = command + ["-w", s, "-h", h, src, dst]
    elif name == "inkscape":
        args = command + [src, "--export-type=png", f"--export-filename={dst}", "-w", s, "-h", h]
    elif name == "magick":
        args = command + ["-background", "none", "-density", "384", src, "-resize", f"{s}x{h}", dst]
    elif name == "cairosvg":
        args = command + [src, "-o", dst, "-W", s, "-H", h]
    else:
        with tempfile.TemporaryDirectory() as profile:
            args = command + ["--headless=new", "--disable-gpu", "--hide-scrollbars",
                              f"--user-data-dir={profile}", f"--screenshot={dst}",
                              f"--window-size={s},{h}", "--default-background-color=00000000",
                              svg_path.resolve().as_uri()]
            subprocess.run(args, capture_output=True, timeout=120, check=False)
        if not png_path.is_file() or png_path.stat().st_size == 0:
            raise RuntimeError("Chrome headless did not write the PNG")
        return _version(name, command)
    result = subprocess.run(args, capture_output=True, text=True, timeout=120)
    if result.returncode != 0 or not png_path.is_file():
        raise RuntimeError(f"{name} failed: {(result.stderr or result.stdout).strip()[:300]}")
    return _version(name, command)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _relative(path: Path, base: Path) -> str:
    try:
        return path.resolve().relative_to(base.resolve()).as_posix()
    except ValueError as exc:
        raise ValueError(f"{path} must sit inside the ledger directory {base}") from exc


def update_ledger(ledger_path: Path, entry: dict) -> None:
    ledger = {"assets": []}
    if ledger_path.is_file():
        ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
        if not isinstance(ledger, dict) or not isinstance(ledger.get("assets"), list):
            raise ValueError("existing ledger must be an object with an assets array")
    ledger["assets"] = [a for a in ledger["assets"] if a.get("asset_id") != entry["asset_id"]] + [entry]
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def register(args: argparse.Namespace) -> int:
    config = icon_url.load_config()
    record = icon_url.icon_record(config, args.library, args.name, args.style)
    source_url = args.source_url or record["urls"][0]
    if source_url not in record["urls"]:
        raise ValueError(f"source URL must be one of the pinned mirrors: {record['urls']}")
    asset_id = args.asset_id or f"{record['library']}-{record['name']}".replace("_", "-")
    if not ASSET_ID.fullmatch(asset_id):
        raise ValueError("asset id must be lowercase letters, digits, '-' or '_'")
    stroke = args.stroke if args.stroke is not None else config.get("default_stroke")
    raw = args.input.read_bytes()
    sanitized = sanitize_svg.sanitize(raw)
    harmonized, changes = harmonize(
        sanitized, color=args.color, paint=record["paint"], stroke=stroke, badge=args.badge,
        size=args.size, css_class=f"rkv-icon rkv-{record['library']}",
    )
    out = args.out_dir
    raw_path = out / "raw" / f"{asset_id}.svg"
    clean_path = out / "sanitized" / f"{asset_id}.svg"
    png_path = out / "rendered" / f"{asset_id}.png"
    raw_path.parent.mkdir(parents=True, exist_ok=True)
    clean_path.parent.mkdir(parents=True, exist_ok=True)
    if args.input.resolve() != raw_path.resolve():
        raw_path.write_bytes(raw)
    clean_path.write_bytes(harmonized)
    renderer = None
    status = 0
    if not args.no_render:
        try:
            renderer = render_png(clean_path, png_path, args.render_size, args.renderer)
        except (RuntimeError, OSError, subprocess.SubprocessError) as exc:
            print(f"WARN: PNG not rendered: {exc}. Render the sanitized SVG with another tool, "
                  "or use a native shape and record the reason.", file=sys.stderr)
            status = 2
    print(f"ok {asset_id} {record['library']}/{record['style']}/{record['name']} -> {clean_path}")
    if args.ledger:
        base = args.ledger.parent
        derivatives = [{"role": "sanitized", "local_path": _relative(clean_path, base), "sha256": sha256(clean_path)}]
        if renderer:
            derivatives.append({"role": "rendered", "local_path": _relative(png_path, base),
                                "sha256": sha256(png_path), "renderer": renderer})
        title = record["name"].replace("-", " ").replace("_", " ")
        entry = {
            "asset_id": asset_id,
            "source_url": source_url,
            "creator": record["creator"],
            "license": record["license"],
            "license_url": record["license_url"],
            "version_or_accessed": f"{record['package']}@{record['version']}",
            "changes": "; ".join(changes) or "none",
            "credit_line": f"{title.capitalize()} icon: {record['creator']}, {record['license']}",
            "local_path": _relative(raw_path, base),
            "sha256": sha256(raw_path),
            "format": "svg",
            "icon": {"library": record["library"], "style": record["style"], "name": record["name"],
                     "language": record["language"]},
            "derivatives": derivatives,
        }
        if args.slides:
            entry["slide_numbers"] = sorted({int(s) for s in args.slides.split(",") if s.strip()})
        elif args.figure:
            entry["figure_use"] = args.figure
        update_ledger(args.ledger, entry)
        print(f"ledger {args.ledger} updated ({asset_id})")
    return status


def contact_sheet(args: argparse.Namespace) -> int:
    cell, icon, columns = 120, 64, max(1, args.columns)
    rows = (len(args.icons) + columns - 1) // columns
    sheet = ET.Element(SVG + "svg", {"viewBox": f"0 0 {columns * cell} {rows * (cell + 20)}",
                                     "width": str(columns * cell), "height": str(rows * (cell + 20))})
    ET.SubElement(sheet, SVG + "rect", {"x": "0", "y": "0", "width": str(columns * cell),
                                        "height": str(rows * (cell + 20)), "fill": "#FFFFFF"})
    used: set[str] = set()
    for index, path in enumerate(args.icons):
        root = ET.fromstring(sanitize_svg.sanitize(path.read_bytes()))
        for element in root.iter():
            if element.get("id"):
                new_id = f"s{index}-{element.get('id')}"
                element.set("id", new_id)
                used.add(new_id)
        x, y = (index % columns) * cell, (index // columns) * (cell + 20)
        nested = copy.deepcopy(root)
        for attr in ("x", "y", "width", "height"):
            nested.attrib.pop(attr, None)
        nested.set("x", str(x + (cell - icon) // 2))
        nested.set("y", str(y + 16))
        nested.set("width", str(icon))
        nested.set("height", str(icon))
        sheet.append(nested)
        label = ET.SubElement(sheet, SVG + "text", {"x": str(x + cell // 2), "y": str(y + cell + 4),
                                                    "font-size": "11", "font-family": "Arial",
                                                    "text-anchor": "middle", "fill": "#475569"})
        label.text = path.stem[:18]
    ET.register_namespace("", SVG_NS)
    data = sanitize_svg.sanitize(ET.tostring(sheet, encoding="utf-8"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(data)
    print(f"ok sheet {args.output} ({len(args.icons)} icons)")
    if args.png:
        try:
            print(f"rendered {args.png} with {render_png(args.output, args.png, columns * cell, args.renderer, rows * (cell + 20))}")
        except (RuntimeError, OSError, subprocess.SubprocessError) as exc:
            print(f"WARN: sheet PNG not rendered: {exc}", file=sys.stderr)
            return 2
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    reg = sub.add_parser("register", help="Sanitize, harmonize, render, and record one downloaded icon")
    reg.add_argument("input", type=Path, help="SVG file the agent already downloaded")
    reg.add_argument("--library", required=True)
    reg.add_argument("--name", required=True)
    reg.add_argument("--style")
    reg.add_argument("--source-url", help="Mirror URL actually used; defaults to the first pinned mirror")
    reg.add_argument("--asset-id")
    reg.add_argument("--out-dir", type=Path, default=Path("assets"))
    reg.add_argument("--ledger", type=Path, help="visual-ledger.json to create or update")
    reg.add_argument("--slides", help="Comma-separated one-based slide numbers using this icon")
    reg.add_argument("--figure", help="Figure use when the icon is not on slides")
    reg.add_argument("--color", default="#123B70", help="Palette color replacing currentColor")
    reg.add_argument("--stroke", type=float, help="Visual stroke width on a 24-unit grid for stroke icons")
    reg.add_argument("--badge", help="Tinted badge color (#RRGGBB) behind the icon")
    reg.add_argument("--size", type=int, default=48, help="Width/height written into the SVG")
    reg.add_argument("--render-size", type=int, default=256, help="PNG edge length in pixels")
    reg.add_argument("--renderer", default="auto",
                     choices=("auto", "rsvg-convert", "resvg", "inkscape", "magick", "cairosvg", "chrome"))
    reg.add_argument("--no-render", action="store_true")
    sheet = sub.add_parser("sheet", help="Lay out sanitized icons side by side for QA")
    sheet.add_argument("output", type=Path)
    sheet.add_argument("icons", type=Path, nargs="+")
    sheet.add_argument("--columns", type=int, default=6)
    sheet.add_argument("--png", type=Path, help="Optional PNG render of the sheet")
    sheet.add_argument("--renderer", default="auto",
                       choices=("auto", "rsvg-convert", "resvg", "inkscape", "magick", "cairosvg", "chrome"))
    args = parser.parse_args(argv)
    try:
        return register(args) if args.command == "register" else contact_sheet(args)
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
