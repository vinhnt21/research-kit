#!/usr/bin/env python3
"""Validate PPTX structure, geometry, collisions, contrast, and slide-plan alignment.

Checks OOXML structure, slide-plan contracts (including Harvard CS flipbook sequences
and optional TOC), shape bounds, sibling shape overlaps/collisions, minimum gaps
between facing content shapes, readable connector/arrow length, WCAG AA text
contrast against backgrounds, and absence of stray slide numbers. Always follow
automated checks with PDF/PNG visual inspection.
"""

from __future__ import annotations

import argparse
import json
import math
import posixpath
import re
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
P = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
PKG_REL = "{http://schemas.openxmlformats.org/package/2006/relationships}"
MC = "{http://schemas.openxmlformats.org/markup-compatibility/2006}"
M = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"

KINDS = {"cover", "toc", "section", "content", "recap", "conclusion", "qa"}
BODY_KINDS = {"content", "recap", "conclusion"}
DECK_TYPES = {"research_talk", "conference_talk", "lecture", "internal_report"}
QA_PATTERN = re.compile(
    r"(?:q\s*(?:&|and)\s*a|questions?(?:\s*(?:&|and)\s*answers?)?\??|câu\s+hỏi\??|hỏi\s*(?:&|và)?\s*đáp\??)",
    re.I,
)
SLIDE_MEMBER = re.compile(r"ppt/slides/[^/]+\.xml\Z")
HEX_RGB = re.compile(r"^[0-9A-Fa-f]{6}$")
EPSILON = 1  # One EMU accommodates integer rounding in group transforms.
OVERLAP_RATIO_THRESHOLD = 0.12
CONTAINER_ENCLOSURE_RATIO = 0.85
CONTAINER_AREA_RATIO = 1.8
TEXT_DENSITY_WARN_WORDS = 40
EMU_PER_INCH = 914400
# Spacing limits scale with slide height so they hold for any canvas size. On a
# 7.5 in tall 16:9 slide they are 0.09 in between facing blocks, 0.30 in for a
# one-headed arrow, and 0.45 in for a two-headed arrow.
MIN_GAP_RATIO = 0.012
MIN_ARROW_RATIO = {1: 0.04, 2: 0.06}
ARROW_PRESETS = {
    "rightArrow": 1, "leftArrow": 1, "upArrow": 1, "downArrow": 1,
    "leftRightArrow": 2, "upDownArrow": 2, "notchedRightArrow": 1, "stripedRightArrow": 1,
}


def normal(value: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", value).casefold().split())


def roman(number: int) -> str:
    pieces = []
    for value, symbol in ((1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
                          (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
                          (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        count, number = divmod(number, value)
        pieces.append(symbol * count)
    return "".join(pieces)


def _is_research_talk(deck_type: str) -> bool:
    return deck_type in {"research_talk", "conference_talk"}


def validate_plan(plan: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(plan, dict) or not isinstance(plan.get("slides"), list):
        return ["Plan must be a JSON object with a 'slides' array."]
    slides = plan["slides"]
    deck_type = plan.get("deck_type", "research_talk")
    if not isinstance(deck_type, str) or deck_type not in DECK_TYPES:
        errors.append(
            f"Invalid deck_type {deck_type!r}; use research_talk, conference_talk, lecture, or internal_report."
        )
    if len(slides) < 3:
        errors.append("Plan needs at least a cover, body content, and a closing slide.")

    seq_steps: dict[str, list[tuple[int, int, int]]] = {}

    for number, slide in enumerate(slides, 1):
        label = f"Plan slide {number}"
        if not isinstance(slide, dict):
            errors.append(f"{label} must be an object.")
            continue
        kind = slide.get("kind")
        if not isinstance(kind, str) or kind not in KINDS:
            errors.append(f"{label} has invalid kind {kind!r}.")
            continue
        title = slide.get("title")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"{label} needs a nonempty 'title' string.")

        section = slide.get("section")
        if kind == "section":
            if not isinstance(section, str) or not section.strip():
                errors.append(f"{label} (section) needs a nonempty 'section' string.")
        elif kind in BODY_KINDS:
            if section is not None and (not isinstance(section, str) or not section.strip()):
                errors.append(f"{label} ({kind}) 'section' must be a nonempty string or null.")
        elif section is not None:
            errors.append(f"{label} ({kind}) must have null or absent 'section'.")

        sequence = slide.get("sequence")
        has_sequence = sequence is not None
        if has_sequence:
            if not isinstance(sequence, dict):
                errors.append(f"{label}: 'sequence' must be an object with id, step, total.")
            else:
                seq_id = sequence.get("id")
                step = sequence.get("step")
                total = sequence.get("total")
                if not isinstance(seq_id, str) or not seq_id.strip():
                    errors.append(f"{label}: sequence.id must be a nonempty string.")
                elif (
                    type(step) is not int or type(total) is not int
                    or step < 1 or total < step
                ):
                    errors.append(f"{label}: sequence.step and sequence.total must satisfy 1 <= step <= total.")
                else:
                    seq_steps.setdefault(seq_id, []).append((number, step, total))

        visual_only = bool(slide.get("visual_only", False))
        ideas = slide.get("ideas", [])
        if not isinstance(ideas, list) or any(not isinstance(x, str) or not x.strip() for x in ideas):
            errors.append(f"{label} 'ideas' must be an array of nonempty strings.")
        elif kind in {"content", "recap"}:
            min_ideas = 0 if (visual_only or has_sequence) else 1
            if not min_ideas <= len(ideas) <= 3:
                errors.append(f"{label} ({kind}) needs {min_ideas}–3 key ideas; found {len(ideas)}.")
        elif kind == "conclusion":
            max_ideas = 2 if _is_research_talk(deck_type) else 3
            min_ideas = 0 if visual_only else 1
            if not min_ideas <= len(ideas) <= max_ideas:
                errors.append(f"{label} (conclusion) needs {min_ideas}–{max_ideas} key ideas; found {len(ideas)}.")
        elif kind not in BODY_KINDS and ideas:
            errors.append(f"{label} ({kind}) must not list key ideas.")

        if kind == "toc":
            sections = slide.get("sections")
            if not isinstance(sections, list) or not sections or any(
                not isinstance(x, str) or not x.strip() for x in sections
            ):
                errors.append(f"{label} needs a nonempty 'sections' array of names.")
            elif len({normal(x) for x in sections}) != len(sections):
                errors.append(f"{label} lists a TOC section more than once.")
        elif "sections" in slide:
            errors.append(f"{label} may use 'sections' only on the TOC slide.")

    for seq_id, entries in seq_steps.items():
        steps = [step for _, step, _ in entries]
        totals = {total for _, _, total in entries}
        if len(totals) != 1:
            errors.append(f"Sequence {seq_id!r} has inconsistent 'total' values: {sorted(totals)}.")
        if steps != sorted(steps) or len(steps) != len(set(steps)):
            errors.append(f"Sequence {seq_id!r} steps must be strictly increasing without duplicates.")

    cover_count = sum(isinstance(s, dict) and s.get("kind") == "cover" for s in slides)
    if cover_count != 1:
        errors.append(f"Plan must contain exactly one cover slide; found {cover_count}.")
    elif not (slides and isinstance(slides[0], dict) and slides[0].get("kind") == "cover"):
        errors.append("Plan cover slide is in the wrong position.")

    toc_indices = [i for i, s in enumerate(slides) if isinstance(s, dict) and s.get("kind") == "toc"]
    if len(toc_indices) > 1:
        errors.append(f"Plan may contain at most one toc slide; found {len(toc_indices)}.")
    elif toc_indices and toc_indices[0] != 1:
        errors.append("Plan toc slide is in the wrong position.")

    qa_count = sum(isinstance(s, dict) and s.get("kind") == "qa" for s in slides)
    if qa_count > 1 or (qa_count == 1 and (not isinstance(slides[-1], dict) or slides[-1].get("kind") != "qa")):
        errors.append("Plan may contain one Q&A slide, and it must be last.")

    conclusion_count = sum(isinstance(s, dict) and s.get("kind") == "conclusion" for s in slides)
    if conclusion_count != 1:
        errors.append(f"Plan must contain exactly one closing slide (kind conclusion); found {conclusion_count}.")

    if errors:
        return errors

    # Validate TOC-to-divider alignment when TOC is present
    if toc_indices:
        toc_names = slides[1]["sections"]
        expected = [normal(x) for x in toc_names]
        final_section = expected[-1]
        dividers = [normal(s["section"]) for s in slides if s["kind"] == "section"]
        if dividers != expected:
            errors.append(
                "Section dividers must occur exactly once in TOC order: " + ", ".join(toc_names) + "."
            )
        for ordinal, slide in enumerate((s for s in slides if s["kind"] == "section"), 1):
            match = re.match(r"^([IVXLCDM]+)\.\s+(.+)$", slide["title"].strip(), re.I)
            if match and (
                match.group(1).upper() != roman(ordinal)
                or normal(match.group(2)) != normal(slide["section"])
            ):
                errors.append(
                    f"Section divider {ordinal} must use '{roman(ordinal)}. {slide['section']}' numbering."
                )
        current: str | None = None
        body_counts = {name: 0 for name in expected}
        for number, slide in enumerate(slides, 1):
            kind = slide["kind"]
            if kind == "section":
                current = normal(slide["section"])
                if current not in body_counts:
                    errors.append(f"Plan slide {number} is an orphan section outside the TOC.")
            elif kind in BODY_KINDS:
                raw_sec = slide.get("section")
                if not raw_sec:
                    errors.append(f"Plan slide {number} ({kind}) needs a section matching the TOC.")
                    continue
                section = normal(raw_sec)
                if current is None or section != current or section not in body_counts:
                    errors.append(
                        f"Plan slide {number} ({kind}) is outside its section; "
                        "place it after the matching divider."
                    )
                else:
                    body_counts[section] += 1
                if kind == "conclusion" and section != final_section:
                    errors.append(f"Plan slide {number}: closing slide must belong to the final TOC section.")
                if _is_research_talk(deck_type) and section == final_section and kind != "conclusion":
                    errors.append(
                        f"Plan slide {number}: research-talk closing section may contain only its conclusion slide."
                    )
        for raw_name, key in zip(toc_names, expected):
            if body_counts[key] == 0:
                errors.append(f"TOC section {raw_name!r} has no body slide.")

    closing_index = len(slides) - (2 if qa_count else 1)
    if slides[closing_index]["kind"] != "conclusion":
        errors.append("The final content slide must be the closing slide (kind conclusion).")
    if toc_indices and _is_research_talk(deck_type):
        final_section = normal(slides[1]["sections"][-1])
        if (
            closing_index < 1
            or slides[closing_index - 1]["kind"] != "section"
            or normal(slides[closing_index - 1].get("section") or "") != final_section
        ):
            errors.append("Research talk with TOC must end with its closing divider and one conclusion slide.")
    if qa_count and not QA_PATTERN.fullmatch(normal(slides[-1]["title"])):
        errors.append("Final Q&A title must be 'Q&A', 'Questions?', or equivalent.")
    return errors


# Six-number affine transforms let bounds and overlap checks work for ordinary
# shapes, rotated shapes, and shapes inside scaled/rotated groups.
IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


def affine_apply(m: tuple[float, ...], x: float, y: float) -> tuple[float, float]:
    a, b, c, d, e, f = m
    return a * x + c * y + e, b * x + d * y + f


def affine_mul(left: tuple[float, ...], right: tuple[float, ...]) -> tuple[float, ...]:
    a, b, c, d, e, f = left
    g, h, i, j, k, l = right
    return (
        a * g + c * h, b * g + d * h,
        a * i + c * j, b * i + d * j,
        a * k + c * l + e, b * k + d * l + f,
    )


def geometry_transform(xfrm: ET.Element, *, group: bool) -> tuple[tuple[float, ...], int, int]:
    off, ext = xfrm.find(A + "off"), xfrm.find(A + "ext")
    if off is None or ext is None:
        raise ValueError("missing offset or extent")
    x, y = int(off.get("x", "0")), int(off.get("y", "0"))
    width, height = int(ext.get("cx", "-1")), int(ext.get("cy", "-1"))
    if width < 0 or height < 0:
        raise ValueError("negative or missing shape extent")
    if group:
        child_off, child_ext = xfrm.find(A + "chOff"), xfrm.find(A + "chExt")
        if child_off is None or child_ext is None:
            raise ValueError("group missing child offset or extent")
        child_width, child_height = int(child_ext.get("cx", "0")), int(child_ext.get("cy", "0"))
        if child_width <= 0 or child_height <= 0:
            raise ValueError("group child extent must be positive")
        sx, sy = width / child_width, height / child_height
        local = (
            sx, 0.0, 0.0, sy,
            x - int(child_off.get("x", "0")) * sx,
            y - int(child_off.get("y", "0")) * sy,
        )
    else:
        local = (1.0, 0.0, 0.0, 1.0, float(x), float(y))
    flip_h, flip_v = xfrm.get("flipH") in {"1", "true"}, xfrm.get("flipV") in {"1", "true"}
    angle = math.radians(int(xfrm.get("rot", "0")) / 60000)
    if flip_h or flip_v or angle:
        cx, cy = x + width / 2, y + height / 2
        cosine, sine = math.cos(angle), math.sin(angle)
        fh, fv = (-1.0 if flip_h else 1.0), (-1.0 if flip_v else 1.0)
        turn = (
            cosine * fh, sine * fh, -sine * fv, cosine * fv,
            cx - cosine * fh * cx + sine * fv * cy,
            cy - sine * fh * cx - cosine * fv * cy,
        )
        local = affine_mul(turn, local)
    return local, width, height


def shape_xfrm(element: ET.Element) -> ET.Element | None:
    for path in (f"./{P}spPr/{A}xfrm", f"./{P}xfrm", f"./{P}grpSpPr/{A}xfrm"):
        xfrm = element.find(path)
        if xfrm is not None:
            return xfrm
    return None


def _shape_name(element: ET.Element, fallback: str) -> str:
    for path in (f"./{P}nvSpPr/{P}cNvPr", f"./{P}nvPicPr/{P}cNvPr", f"./{P}nvGraphicFramePr/{P}cNvPr"):
        cnv = element.find(path)
        if cnv is not None and cnv.get("name"):
            return cnv.get("name", fallback)
    return fallback


def _element_has_text(element: ET.Element) -> bool:
    for node in element.iter():
        if node.tag in {A + "t", M + "t"} and node.text and node.text.strip():
            return True
    return False


def _collect_shape_boxes(
    slide: ET.Element, width: int, height: int, number: int
) -> tuple[list[dict], list[str]]:
    errors: list[str] = []
    boxes: list[dict] = []
    tree = slide.find(f"./{P}cSld/{P}spTree")
    if tree is None:
        return [], [f"Slide {number}: missing shape tree."]

    def visit(parent: ET.Element, transform: tuple[float, ...], in_group: bool, group: int | None = None) -> None:
        for idx, element in enumerate(parent):
            kind = element.tag.rsplit("}", 1)[-1]
            if kind == "AlternateContent":
                for choice in element:
                    if choice.tag.rsplit("}", 1)[-1] == "Choice":
                        visit(choice, transform, in_group, group)
                continue
            if kind not in {"sp", "pic", "cxnSp", "graphicFrame", "grpSp"}:
                continue
            xfrm = shape_xfrm(element)
            if xfrm is None:
                errors.append(f"Slide {number}: {kind} has no transform; bounds cannot be checked.")
                continue
            try:
                own, shape_width, shape_height = geometry_transform(xfrm, group=(kind == "grpSp"))
                combined = affine_mul(transform, own)
                if kind == "grpSp":
                    visit(element, combined, True, id(element) if group is None else group)
                    continue
                corners = [
                    affine_apply(combined, x, y)
                    for x, y in ((0, 0), (shape_width, 0), (shape_width, shape_height), (0, shape_height))
                ]
                xs, ys = [p[0] for p in corners], [p[1] for p in corners]
                x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
                if x0 < -EPSILON or y0 < -EPSILON or x1 > width + EPSILON or y1 > height + EPSILON:
                    errors.append(
                        f"Slide {number}: {kind} exceeds slide bounds "
                        f"({round(x0)}, {round(y0)})–({round(x1)}, {round(y1)}) vs {width} × {height} EMU."
                    )
                heads, arrow_shape = _arrow_heads(element, kind)
                if heads and not (kind == "sp" and _element_has_text(element)):
                    start = affine_apply(combined, 0, 0)
                    end = affine_apply(combined, shape_width, shape_height)
                    if arrow_shape:
                        length = max(x1 - x0, y1 - y0)
                    else:
                        length = math.hypot(end[0] - start[0], end[1] - start[1])
                    boxes.append({
                        "x0": x0, "y0": y0, "x1": x1, "y1": y1, "area": 0.0, "kind": "connector",
                        "name": _shape_name(element, f"{kind}#{idx}"), "has_text": False,
                        "has_content": False, "in_group": in_group, "group": group,
                        "heads": heads, "length": length,
                        "ends": [] if arrow_shape else [start, end],
                    })
                    continue
                if kind in {"sp", "pic", "graphicFrame"} and (x1 - x0) > 0 and (y1 - y0) > 0:
                    has_text = _element_has_text(element) if kind == "sp" else False
                    has_content = has_text or kind in {"pic", "graphicFrame"}
                    boxes.append({
                        "x0": x0, "y0": y0, "x1": x1, "y1": y1,
                        "area": (x1 - x0) * (y1 - y0),
                        "kind": kind,
                        "name": _shape_name(element, f"{kind}#{idx}"),
                        "has_text": has_text,
                        "has_content": has_content,
                        "in_group": in_group,
                        "group": group,
                    })
            except (TypeError, ValueError, ZeroDivisionError) as exc:
                errors.append(f"Slide {number}: cannot check {kind} bounds: {exc}.")

    visit(tree, IDENTITY, False)
    return boxes, errors


def _arrow_heads(element: ET.Element, kind: str) -> tuple[int, bool]:
    """Return (arrowhead count, drawn as a block-arrow preset) for connectors and arrow shapes."""
    if kind not in {"sp", "cxnSp"}:
        return 0, False
    sp_pr = element.find(f"./{P}spPr")
    if sp_pr is None:
        return 0, False
    preset = sp_pr.find(f"./{A}prstGeom")
    if kind == "sp" and preset is not None and preset.get("prst") in ARROW_PRESETS:
        return ARROW_PRESETS[preset.get("prst")], True
    line = sp_pr.find(f"./{A}ln")
    heads = 0
    if line is not None:
        for tag in ("headEnd", "tailEnd"):
            end = line.find(A + tag)
            if end is not None and end.get("type", "none") != "none":
                heads += 1
    if kind == "cxnSp" or (preset is not None and preset.get("prst") in {"line", "straightConnector1"}):
        return heads, False
    return 0, False


def _enclosed_container(a: dict, b: dict, inter: float) -> bool:
    min_area, max_area = min(a["area"], b["area"]), max(a["area"], b["area"])
    if min_area <= 0:
        return False
    larger = a if a["area"] >= b["area"] else b
    return (
        inter / min_area >= CONTAINER_ENCLOSURE_RATIO
        and max_area / min_area >= CONTAINER_AREA_RATIO
        and not larger["has_text"]
    )


def _inches(emu: float) -> str:
    return f"{emu / EMU_PER_INCH:.2f} in"


def check_shape_spacing(boxes: list[dict], number: int, slide_height: int) -> list[str]:
    """Flag facing content shapes that touch or sit closer than the minimum gap."""
    errors: list[str] = []
    min_gap = MIN_GAP_RATIO * slide_height
    content = [b for b in boxes if b["has_content"]]
    for i in range(len(content)):
        a = content[i]
        for b in content[i + 1:]:
            if a.get("group") is not None and a.get("group") == b.get("group"):
                continue
            sx = max(b["x0"] - a["x1"], a["x0"] - b["x1"])
            sy = max(b["y0"] - a["y1"], a["y0"] - b["y1"])
            if sx < 0 and sy < 0:
                ix = min(a["x1"], b["x1"]) - max(a["x0"], b["x0"])
                iy = min(a["y1"], b["y1"]) - max(a["y0"], b["y0"])
                inter = ix * iy
                if _enclosed_container(a, b, inter):
                    continue
                ratio = inter / min(a["area"], b["area"]) if min(a["area"], b["area"]) > 0 else 0
                if ratio <= OVERLAP_RATIO_THRESHOLD:
                    errors.append(f"Slide {number}: shapes touch or overlap slightly ({a['name']} vs {b['name']}).")
                continue
            if sx >= 0 and sy >= 0:
                continue
            gap = sy if sx < 0 else sx
            if gap < min_gap:
                errors.append(
                    f"Slide {number}: shapes too close ({a['name']} vs {b['name']}, "
                    f"gap {_inches(gap)} < {_inches(min_gap)})."
                )
    return errors


def check_connectors(boxes: list[dict], number: int, slide_height: int) -> list[str]:
    """Flag arrows whose stem is too short to read, or whose ends sit deep inside a shape."""
    errors: list[str] = []
    content = [b for b in boxes if b["has_content"]]
    depth = MIN_GAP_RATIO * slide_height
    for arrow in (b for b in boxes if b["kind"] == "connector"):
        need = MIN_ARROW_RATIO[min(arrow["heads"], 2)] * slide_height
        if arrow["length"] < need:
            errors.append(
                f"Slide {number}: arrow {arrow['name']} is too short to read "
                f"({_inches(arrow['length'])} < {_inches(need)}); widen the gap between the connected blocks."
            )
        for x, y in arrow["ends"]:
            for box in content:
                if box.get("group") is not None and box.get("group") == arrow.get("group"):
                    continue
                if box["x0"] + depth < x < box["x1"] - depth and box["y0"] + depth < y < box["y1"] - depth:
                    errors.append(
                        f"Slide {number}: arrow {arrow['name']} ends inside {box['name']}; "
                        "attach it to the shape edge."
                    )
                    break
    return errors


def check_shape_bounds(slide: ET.Element, width: int, height: int, number: int) -> list[str]:
    _, errors = _collect_shape_boxes(slide, width, height, number)
    return errors


def check_shape_overlaps(boxes: list[dict], number: int) -> list[str]:
    """Flag colliding sibling content shapes (ignoring clean background containers)."""
    errors: list[str] = []
    content_boxes = [b for b in boxes if b["has_content"]]
    for i in range(len(content_boxes)):
        a = content_boxes[i]
        for j in range(i + 1, len(content_boxes)):
            b = content_boxes[j]
            ix0 = max(a["x0"], b["x0"])
            iy0 = max(a["y0"], b["y0"])
            ix1 = min(a["x1"], b["x1"])
            iy1 = min(a["y1"], b["y1"])
            if ix1 <= ix0 or iy1 <= iy0:
                continue
            inter = (ix1 - ix0) * (iy1 - iy0)
            min_area = min(a["area"], b["area"])
            max_area = max(a["area"], b["area"])
            if min_area <= 0:
                continue
            ratio = inter / min_area
            # Allow a non-text container (e.g. background image/frame) enclosing a smaller child
            larger = a if a["area"] >= b["area"] else b
            if (
                ratio >= CONTAINER_ENCLOSURE_RATIO
                and (max_area / min_area) >= CONTAINER_AREA_RATIO
                and not larger["has_text"]
            ):
                continue
            if ratio > OVERLAP_RATIO_THRESHOLD:
                errors.append(
                    f"Slide {number}: overlapping shapes ({a['name']} vs {b['name']}, "
                    f"{round(ratio * 100)}% overlap)."
                )
    return errors


def _relative_luminance(hex_rgb: str) -> float:
    r = int(hex_rgb[0:2], 16) / 255.0
    g = int(hex_rgb[2:4], 16) / 255.0
    b = int(hex_rgb[4:6], 16) / 255.0

    def lin(c: float) -> float:
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def wcag_contrast_ratio(fg_hex: str, bg_hex: str) -> float:
    l1 = _relative_luminance(fg_hex)
    l2 = _relative_luminance(bg_hex)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def _solid_srgb(parent: ET.Element | None) -> str | None:
    if parent is None:
        return None
    fill = parent.find(f"./{A}solidFill/{A}srgbClr")
    if fill is not None:
        val = fill.get("val", "")
        if HEX_RGB.fullmatch(val):
            return val.upper()
    return None


def check_text_contrast(slide: ET.Element, number: int) -> list[str]:
    """Verify explicit RGB text runs meet WCAG 2.1 AA contrast against their background."""
    errors: list[str] = []
    bg_pr = slide.find(f"./{P}cSld/{P}bg/{P}bgPr")
    slide_bg = _solid_srgb(bg_pr) or "FFFFFF"

    tree = slide.find(f"./{P}cSld/{P}spTree")
    if tree is None:
        return errors

    for sp in tree.iter(P + "sp"):
        sp_pr = sp.find(f"./{P}spPr")
        shape_bg = _solid_srgb(sp_pr) or slide_bg
        name = _shape_name(sp, "shape")
        for run in sp.iter(A + "r"):
            text_el = run.find(A + "t")
            if text_el is None or not text_el.text or not text_el.text.strip():
                continue
            rpr = run.find(A + "rPr")
            fg = _solid_srgb(rpr)
            if fg is None:
                continue
            sz_raw = rpr.get("sz") if rpr is not None else None
            sz = int(sz_raw) if sz_raw and sz_raw.isdigit() else 1800
            bold = (rpr.get("b") in {"1", "true"}) if rpr is not None else False
            large = sz >= 1800 or (sz >= 1400 and bold)
            required = 3.0 if large else 4.5
            ratio = wcag_contrast_ratio(fg, shape_bg)
            if ratio < required:
                errors.append(
                    f"Slide {number}: low text contrast ({ratio:.2f}:1 < {required:.1f}:1, "
                    f"#{fg} on #{shape_bg}) in {name}."
                )
    return errors


def check_slide_numbers(slide: ET.Element, number: int) -> list[str]:
    """Flag stray slide-number fields or placeholders."""
    for elem in slide.iter():
        tag = elem.tag.rsplit("}", 1)[-1]
        if tag == "fld" and (elem.get("type") or "").casefold() == "slidenum":
            return [f"Slide {number}: stray slide number field found (slides must not show page numbers)."]
        if tag == "ph" and (elem.get("type") or "").casefold() == "sldnum":
            return [f"Slide {number}: stray slide number placeholder found (slides must not show page numbers)."]
    return []


def slide_paragraphs(root: ET.Element) -> list[str]:
    paragraphs: list[str] = []

    def collect(parent: ET.Element) -> None:
        for elem in parent:
            kind = elem.tag.rsplit("}", 1)[-1]
            if kind == "Fallback":
                continue
            if elem.tag == A + "p":
                parts = [
                    node.text for node in elem.iter()
                    if node.tag in {A + "t", M + "t"} and node.text
                ]
                text = "".join(parts).strip()
                if text:
                    paragraphs.append(text)
            else:
                collect(elem)

    collect(root)
    return paragraphs


def slide_order(parts: dict[str, ET.Element], members: set[str]) -> list[str]:
    presentation = parts["ppt/presentation.xml"]
    rels = parts["ppt/_rels/presentation.xml.rels"]
    relationships = {rel.get("Id"): rel for rel in rels.iter(PKG_REL + "Relationship")}
    slide_list = presentation.find(P + "sldIdLst")
    if slide_list is None:
        raise ValueError("presentation.xml has no slide ID list")
    paths = []
    for item in slide_list.findall(P + "sldId"):
        rid = item.get(R + "id")
        rel = relationships.get(rid)
        if rel is None or not rel.get("Type", "").endswith("/slide"):
            raise ValueError(f"slide relationship {rid!r} is missing or is not a slide")
        if rel.get("TargetMode") == "External":
            raise ValueError(f"slide relationship {rid!r} points outside the PPTX")
        target = rel.get("Target", "")
        path = posixpath.normpath(target.lstrip("/") if target.startswith("/") else posixpath.join("ppt", target))
        if not SLIDE_MEMBER.fullmatch(path) or path not in members:
            raise ValueError(f"slide relationship {rid!r} points to missing/invalid part {path!r}")
        paths.append(path)
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("presentation has no slides or refers to a slide more than once")
    return paths


def inspect_pptx(path: Path) -> tuple[list[list[str]], list[str]]:
    errors: list[str] = []
    try:
        with zipfile.ZipFile(path) as archive:
            bad_member = archive.testzip()
            if bad_member:
                return [], [f"PPTX ZIP CRC check failed for {bad_member!r}."]
            members = set(archive.namelist())
            required = {"[Content_Types].xml", "ppt/presentation.xml", "ppt/_rels/presentation.xml.rels"}
            missing = required - members
            if missing:
                return [], [f"PPTX is missing required part(s): {', '.join(sorted(missing))}."]
            parts: dict[str, ET.Element] = {}
            for member in sorted(members):
                if member.endswith((".xml", ".rels")):
                    try:
                        parts[member] = ET.fromstring(archive.read(member))
                    except ET.ParseError as exc:
                        errors.append(f"Invalid XML in {member}: {exc}.")
            if errors:
                return [], errors
            try:
                paths = slide_order(parts, members)
                size = parts["ppt/presentation.xml"].find(P + "sldSz")
                if size is None:
                    raise ValueError("presentation.xml has no slide size")
                width, height = int(size.get("cx", "0")), int(size.get("cy", "0"))
                if width <= 0 or height <= 0:
                    raise ValueError("presentation slide size must be positive")
            except (KeyError, TypeError, ValueError) as exc:
                return [], [f"Invalid PPTX presentation structure: {exc}."]
            slides = []
            for number, member in enumerate(paths, 1):
                root = parts[member]
                if root.tag != P + "sld":
                    errors.append(f"Slide {number}: {member} is not a slide XML part.")
                    slides.append([])
                    continue
                slides.append(slide_paragraphs(root))
                boxes, box_errors = _collect_shape_boxes(root, width, height, number)
                errors.extend(box_errors)
                errors.extend(check_shape_overlaps(boxes, number))
                errors.extend(check_shape_spacing(boxes, number, height))
                errors.extend(check_connectors(boxes, number, height))
                errors.extend(check_text_contrast(root, number))
                errors.extend(check_slide_numbers(root, number))
            return slides, errors
    except (OSError, zipfile.BadZipFile, RuntimeError, ValueError) as exc:
        return [], [f"Cannot read PPTX ZIP {path}: {exc}."]


def compare_deck(plan: dict, actual: list[list[str]]) -> list[str]:
    errors: list[str] = []
    planned = plan["slides"]
    if len(actual) != len(planned):
        errors.append(f"Slide count mismatch: plan has {len(planned)}, PPTX has {len(actual)}.")
    for number, (slide, paragraphs) in enumerate(zip(planned, actual), 1):
        text = normal(" ".join(paragraphs))
        if normal(slide["title"]) not in text:
            errors.append(f"Slide {number} ({slide['kind']}): title {slide['title']!r} is absent or out of order.")
        if slide["kind"] == "toc":
            cursor = -1
            for section in slide["sections"]:
                found = text.find(normal(section), cursor + 1)
                if found < 0:
                    errors.append(f"Slide {number} (TOC): section {section!r} is absent or out of order.")
                else:
                    cursor = found
        elif slide["kind"] == "section" and normal(slide["section"]) not in text:
            errors.append(f"Slide {number} (section): name {slide['section']!r} is absent.")
        if not slide.get("visual_only", False):
            for idea in slide.get("ideas", []):
                if normal(idea) not in text:
                    errors.append(f"Slide {number} ({slide['kind']}): key idea {idea!r} is absent from slide text.")
        if slide["kind"] == "qa" and (
            not (1 <= len(paragraphs) <= 2) or not QA_PATTERN.fullmatch(normal(paragraphs[0]))
        ):
            errors.append(f"Slide {number} (Q&A): must lead with a Q&A headline and at most one short resource line.")
    return errors


def check_text_density_warnings(plan: dict, actual: list[list[str]]) -> list[str]:
    warnings: list[str] = []
    for number, (slide, paragraphs) in enumerate(zip(plan.get("slides", []), actual), 1):
        if slide.get("kind") in BODY_KINDS:
            word_count = len(" ".join(paragraphs).split())
            if word_count > TEXT_DENSITY_WARN_WORDS:
                warnings.append(
                    f"Slide {number}: {word_count} words exceeds {TEXT_DENSITY_WARN_WORDS}-word target; "
                    "consider splitting into a flipbook sequence or replacing prose with a visual."
                )
    return warnings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pptx", type=Path, help="PPTX presentation to check")
    parser.add_argument("plan", type=Path, help="JSON slide plan")
    parser.add_argument("--json", action="store_true", help="Write a machine-readable result")
    args = parser.parse_args(argv)
    try:
        plan = json.loads(args.plan.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors = [f"Cannot read JSON plan {args.plan}: {exc}."]
        plan = None
    else:
        errors = validate_plan(plan)
    count = 0
    warnings: list[str] = []
    if not errors:
        actual, pptx_errors = inspect_pptx(args.pptx)
        count = len(actual)
        errors.extend(pptx_errors)
        if actual:
            errors.extend(compare_deck(plan, actual))
            warnings.extend(check_text_density_warnings(plan, actual))
    result: dict[str, object] = {"ok": not errors, "slide_count": count, "errors": errors}
    if warnings:
        result["warnings"] = warnings
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif errors:
        print("FAIL: deck validation", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
    else:
        for warning in warnings:
            print(f"WARN: {warning}", file=sys.stderr)
        print(
            f"PASS: {count} slides match the plan; ZIP/XML, bounds, overlaps, spacing, arrows, contrast, "
            "and slide-number checks passed."
        )
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
