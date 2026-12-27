#!/usr/bin/env python3
"""Check a hand-written or generated SVG figure for crowding before visual inspection.

Finds blocks (rect/circle/ellipse) that overlap or face each other with too little
gap, estimated text that overflows its block, arrows (line/polyline/path with
marker-start/marker-end) whose final stem is too short to read or that end deep inside
a block, wires crossing labels, and figures with many words but no pictogram.

With --profile (paper, paper-wide, slide, blog) it also enforces the figure contract in
references/figure-constraints.md: a pictogram in every labelled block, label and figure
word budgets, readable text and icon size at the final printed or displayed width, and no
icon credit drawn inside the figure. Mark a block that must stay iconless (equation, code,
data value) with class="rkv-plain".

Text width is estimated from font size, so treat a near-miss as a prompt to look
closely at the render; this script supplements the render-inspect-repair gate and
never replaces it. Icons count as pictograms when they are nested <svg>, <image>,
<use>, or any element whose class contains "icon" (register-icon.py writes rkv-icon).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


SVG_NS = "http://www.w3.org/2000/svg"
FORBIDDEN = re.compile(rb"<!\s*(?:DOCTYPE|ENTITY)\b", re.IGNORECASE)
NUMBER = re.compile(r"[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
PATH_TOKEN = re.compile(r"[MmLlHhVvCcSsQqTtAaZz]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?")
TRANSFORM = re.compile(r"(matrix|translate|scale|rotate|skewX|skewY)\s*\(([^)]*)\)")
IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
ICON_TAGS = {"svg", "image", "use"}
SKIP_TAGS = {"defs", "marker", "clipPath", "mask", "pattern", "symbol", "title", "desc", "style", "metadata"}
CHAR_WIDTH = 0.56
# Final width in points, then minimum text and icon size in points, then the word budget.
PROFILES = {
    "paper": {"width": 252.0, "text": 7.0, "icon": 14.0, "words": 40},
    "paper-wide": {"width": 516.0, "text": 7.0, "icon": 16.0, "words": 80},
    "slide": {"width": 960.0, "text": 14.0, "icon": 32.0, "words": 35},
    "blog": {"width": 570.0, "text": 9.0, "icon": 18.0, "words": 80},
}
UNIT_POINTS = {"pt": 1.0, "px": 0.75, "in": 72.0, "mm": 72 / 25.4, "cm": 72 / 2.54}
BLOCK_WORDS = 10
# Vietnamese writes one word as one to three spaced syllables.
SYLLABLE_FACTOR = 1.5
VIETNAMESE = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)
WORD = re.compile(r"[^\W\d_][\w'’-]*")
ICON_CREDIT = re.compile(
    r"\b(?:tabler|phosphor|lucide|iconoir|material symbols|bootstrap icons)\b"
    r"|\bicons? ?(?::|by\b|from\b|credit)|\b(?:MIT|ISC|Apache(?:-| )2\.0) licen[sc]e", re.I)
BOLD_FACTOR = 1.06
WIDE_CHAR = re.compile(r"[\u1100-\u115F\u2E80-\uA4CF\uAC00-\uD7A3\uF900-\uFAFF\uFF00-\uFF60]")


def local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def mul(m: tuple, n: tuple) -> tuple:
    a, b, c, d, e, f = m
    g, h, i, j, k, l = n
    return (a * g + c * h, b * g + d * h, a * i + c * j, b * i + d * j, a * k + c * l + e, b * k + d * l + f)


def apply(m: tuple, x: float, y: float) -> tuple[float, float]:
    return m[0] * x + m[2] * y + m[4], m[1] * x + m[3] * y + m[5]


def parse_transform(value: str | None) -> tuple:
    result = IDENTITY
    for name, raw in TRANSFORM.findall(value or ""):
        v = [float(n) for n in NUMBER.findall(raw)]
        if name == "matrix" and len(v) == 6:
            m = tuple(v)
        elif name == "translate":
            m = (1, 0, 0, 1, v[0] if v else 0, v[1] if len(v) > 1 else 0)
        elif name == "scale":
            sx = v[0] if v else 1
            m = (sx, 0, 0, v[1] if len(v) > 1 else sx, 0, 0)
        elif name == "rotate" and v:
            r = math.radians(v[0])
            m = (math.cos(r), math.sin(r), -math.sin(r), math.cos(r), 0, 0)
            if len(v) == 3:
                m = mul(mul((1, 0, 0, 1, v[1], v[2]), m), (1, 0, 0, 1, -v[1], -v[2]))
        elif name == "skewX" and v:
            m = (1, 0, math.tan(math.radians(v[0])), 1, 0, 0)
        elif name == "skewY" and v:
            m = (1, math.tan(math.radians(v[0])), 0, 1, 0, 0)
        else:
            continue
        result = mul(result, m)
    return result


def num(value: str | None, default: float = 0.0) -> float:
    if value is None:
        return default
    found = NUMBER.match(value.strip())
    return float(found.group()) if found else default


def style_value(element: ET.Element, name: str) -> str | None:
    style = element.get("style") or ""
    for part in style.split(";"):
        if ":" in part:
            key, value = part.split(":", 1)
            if key.strip() == name:
                return value.strip()
    return element.get(name)


def box_of(points: list[tuple[float, float]]) -> tuple[float, float, float, float]:
    xs, ys = [p[0] for p in points], [p[1] for p in points]
    return min(xs), min(ys), max(xs), max(ys)


def transformed_box(m: tuple, x0: float, y0: float, x1: float, y1: float) -> tuple:
    return box_of([apply(m, x, y) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])


def path_points(d: str) -> list[list[tuple[float, float]]]:
    """Return subpaths as lists of on-curve points (control points are dropped)."""
    tokens = PATH_TOKEN.findall(d or "")
    subpaths: list[list[tuple[float, float]]] = []
    current: list[tuple[float, float]] = []
    x = y = sx = sy = 0.0
    i, command = 0, ""
    sizes = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "T": 2, "A": 7, "Z": 0}
    while i < len(tokens):
        token = tokens[i]
        if token.isalpha():
            command = token
            i += 1
            if command in "Zz":
                if current:
                    current.append((sx, sy))
                x, y = sx, sy
                continue
        if not command:
            break
        size = sizes[command.upper()]
        args = tokens[i:i + size]
        if len(args) < size or any(a.isalpha() for a in args):
            break
        values = [float(a) for a in args]
        i += size
        rel = command.islower()
        upper = command.upper()
        if upper == "M":
            x, y = (x + values[0], y + values[1]) if rel else (values[0], values[1])
            if current:
                subpaths.append(current)
            current = [(x, y)]
            sx, sy = x, y
            command = "l" if rel else "L"
            continue
        if upper == "H":
            x = x + values[0] if rel else values[0]
        elif upper == "V":
            y = y + values[0] if rel else values[0]
        else:
            nx, ny = values[-2], values[-1]
            x, y = (x + nx, y + ny) if rel else (nx, ny)
        current.append((x, y))
    if current:
        subpaths.append(current)
    return subpaths


def text_lines(element: ET.Element) -> list[tuple[str, float | None, float | None, float]]:
    """Return (text, x, y, dy) per visual line of a <text> element."""
    lines = []
    if element.text and element.text.strip():
        lines.append((element.text.strip(), None, None, 0.0))
    for child in element:
        if local(child.tag) == "tspan":
            text = "".join(child.itertext()).strip()
            if text:
                x = num(child.get("x")) if child.get("x") is not None else None
                y = num(child.get("y")) if child.get("y") is not None else None
                lines.append((text, x, y, num(child.get("dy"))))
        if child.tail and child.tail.strip():
            lines.append((child.tail.strip(), None, None, 0.0))
    return lines


def text_width(text: str, size: float, bold: bool) -> float:
    units = sum(1.0 if WIDE_CHAR.match(ch) else (0.32 if ch in " .,:;'!|il" else 1.12 if ch.isupper() else 1.0) for ch in text)
    return units * size * CHAR_WIDTH * (BOLD_FACTOR if bold else 1.0)


class Layout:
    def __init__(self) -> None:
        self.blocks: list[dict] = []
        self.texts: list[dict] = []
        self.icons: list[dict] = []
        self.connectors: list[dict] = []


def inherited(stack: list[ET.Element], name: str, default: str | None = None) -> str | None:
    for element in reversed(stack):
        value = style_value(element, name)
        if value is not None:
            return value
    return default


def collect(root: ET.Element) -> tuple[Layout, tuple[float, float, float, float]]:
    layout = Layout()
    vb = (root.get("viewBox") or "").replace(",", " ").split()
    if len(vb) == 4:
        canvas = tuple(float(v) for v in vb)
    else:
        canvas = (0.0, 0.0, num(root.get("width"), 800), num(root.get("height"), 600))

    def visit(element: ET.Element, matrix: tuple, stack: list[ET.Element]) -> None:
        for child in element:
            tag = local(child.tag)
            if tag in SKIP_TAGS:
                continue
            m = mul(matrix, parse_transform(child.get("transform")))
            name = child.get("id") or f"{tag}#{len(layout.blocks) + len(layout.texts) + len(layout.connectors)}"
            css = (child.get("class") or "").lower()
            if tag in ICON_TAGS or "icon" in css:
                if tag in {"svg", "image", "use"} and child.get("width") and child.get("height"):
                    x, y = num(child.get("x")), num(child.get("y"))
                    bbox = transformed_box(m, x, y, x + num(child.get("width")), y + num(child.get("height")))
                else:
                    points = _element_points(child, m)
                    bbox = box_of(points) if points else None
                if bbox:
                    painted = tag == "image" or any(style_value(e, "fill") or style_value(e, "stroke")
                                                    for e in (*stack, *child.iter()))
                    layout.icons.append({"name": name, "box": bbox, "painted": painted})
                continue
            if tag in {"g", "a"}:
                visit(child, m, stack + [child])
                continue
            stack_here = stack + [child]
            markers = [k for k in ("marker-start", "marker-end") if style_value(child, k) not in (None, "none")]
            if tag in {"line", "polyline", "path"} and markers:
                points = _element_points(child, m, subpaths=True)
                for sub in points:
                    if len(sub) >= 2:
                        layout.connectors.append({"name": name, "points": sub, "markers": markers})
                continue
            if tag in {"rect", "circle", "ellipse"}:
                fill = inherited(stack_here, "fill", "black")
                stroke = inherited(stack_here, "stroke", "none")
                if fill == "none" and stroke == "none":
                    continue
                if tag == "rect":
                    x, y = num(child.get("x")), num(child.get("y"))
                    w, h = num(child.get("width")), num(child.get("height"))
                    bbox = transformed_box(m, x, y, x + w, y + h)
                else:
                    cx, cy = num(child.get("cx")), num(child.get("cy"))
                    rx = num(child.get("r")) if tag == "circle" else num(child.get("rx"))
                    ry = num(child.get("r")) if tag == "circle" else num(child.get("ry"))
                    bbox = transformed_box(m, cx - rx, cy - ry, cx + rx, cy + ry)
                if bbox[2] - bbox[0] > 0 and bbox[3] - bbox[1] > 0:
                    plain = any("rkv-plain" in (e.get("class") or "").split() for e in stack_here)
                    layout.blocks.append({"name": name, "box": bbox, "plain": plain})
                continue
            if tag == "text":
                size = num(inherited(stack_here, "font-size", "16"), 16)
                bold = (inherited(stack_here, "font-weight", "normal") or "").lower() in {"bold", "600", "700", "800", "900"}
                anchor = inherited(stack_here, "text-anchor", "start")
                x0, y0 = num(child.get("x")), num(child.get("y"))
                cx, cy = x0, y0
                for index, (text, lx, ly, dy) in enumerate(text_lines(child)):
                    cx = lx if lx is not None else (x0 if index else cx)
                    cy = ly if ly is not None else cy + (dy if index or dy else 0)
                    width = text_width(text, size, bold)
                    left = cx - (width / 2 if anchor == "middle" else width if anchor == "end" else 0)
                    bbox = transformed_box(m, left, cy - 0.8 * size, left + width, cy + 0.25 * size)
                    layout.texts.append({"name": name, "box": bbox, "text": text, "size": size})
                continue

    visit(root, IDENTITY, [root])
    return layout, canvas


def _element_points(element: ET.Element, m: tuple, subpaths: bool = False):
    tag = local(element.tag)
    groups: list[list[tuple[float, float]]] = []
    if tag == "line":
        groups = [[(num(element.get("x1")), num(element.get("y1"))), (num(element.get("x2")), num(element.get("y2")))]]
    elif tag in {"polyline", "polygon"}:
        values = [float(v) for v in NUMBER.findall(element.get("points") or "")]
        groups = [list(zip(values[0::2], values[1::2]))]
    elif tag == "path":
        groups = path_points(element.get("d") or "")
    elif tag == "rect":
        x, y, w, h = (num(element.get(k)) for k in ("x", "y", "width", "height"))
        groups = [[(x, y), (x + w, y + h)]]
    elif tag in {"circle", "ellipse"}:
        cx, cy = num(element.get("cx")), num(element.get("cy"))
        rx = num(element.get("r") or element.get("rx"))
        ry = num(element.get("r") or element.get("ry"))
        groups = [[(cx - rx, cy - ry), (cx + rx, cy + ry)]]
    elif tag == "g":
        for child in element:
            sub = _element_points(child, mul(m, parse_transform(child.get("transform"))), subpaths=True)
            groups.extend(sub)
        return groups if subpaths else [p for g in groups for p in g]
    groups = [[apply(m, x, y) for x, y in g] for g in groups]
    return groups if subpaths else [p for g in groups for p in g]


def gap_between(a: tuple, b: tuple) -> tuple[float, float]:
    return max(b[0] - a[2], a[0] - b[2]), max(b[1] - a[3], a[1] - b[3])


def area(b: tuple) -> float:
    return max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])


def contains(outer: tuple, inner: tuple, tol: float = 0.5) -> bool:
    return outer[0] - tol <= inner[0] and outer[1] - tol <= inner[1] and inner[2] <= outer[2] + tol and inner[3] <= outer[3] + tol


def segment_hits_box(p: tuple, q: tuple, b: tuple) -> bool:
    """Liang-Barsky clip test for a segment against an axis-aligned box."""
    x0, y0, x1, y1 = b
    dx, dy = q[0] - p[0], q[1] - p[1]
    t0, t1 = 0.0, 1.0
    for edge_p, edge_q in ((-dx, p[0] - x0), (dx, x1 - p[0]), (-dy, p[1] - y0), (dy, y1 - p[1])):
        if edge_p == 0:
            if edge_q < 0:
                return False
            continue
        t = edge_q / edge_p
        if edge_p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 > t1:
            return False
    return True


def parse_width(value: str) -> float:
    found = re.fullmatch(r"\s*(\d+(?:\.\d+)?)\s*(pt|px|in|mm|cm)\s*", value)
    if not found or float(found.group(1)) <= 0:
        raise argparse.ArgumentTypeError("use a positive width with a unit, such as 89mm, 6.5in, or 760px")
    return float(found.group(1)) * UNIT_POINTS[found.group(2)]


def center_in(inner: tuple, outer: tuple) -> bool:
    x, y = (inner[0] + inner[2]) / 2, (inner[1] + inner[3]) / 2
    return outer[0] <= x <= outer[2] and outer[1] <= y <= outer[3]


def check_contract(layout: Layout, blocks: list[dict], canvas_width: float, profile: str,
                   final_width: float | None, chart: bool) -> tuple[list[str], list[str]]:
    """Apply the pictogram, wording, and final-size rules of one output profile."""
    limits = PROFILES[profile]
    points = (final_width or limits["width"]) / canvas_width
    errors: list[str] = []
    warnings: list[str] = []
    factor = SYLLABLE_FACTOR if any(VIETNAMESE.search(t["text"]) for t in layout.texts) else 1.0

    small = [t for t in layout.texts if t["size"] * points < limits["text"] - 0.05]
    if small:
        worst = min(small, key=lambda t: t["size"])
        errors.append(f"{len(small)} labels below {limits['text']:g} pt at final width; smallest is "
                      f"{worst['text'][:30]!r} at {worst['size'] * points:.1f} pt")
    for text in layout.texts:
        if ICON_CREDIT.search(text["text"]):
            errors.append(f"icon credit drawn in the figure: {text['text'][:50]!r}; keep it in the ledger")
    total = sum(len(WORD.findall(t["text"])) for t in layout.texts)
    if total > limits["words"] * factor:
        errors.append(f"figure has {total} words, over the {profile} budget of {limits['words'] * factor:.0f}; "
                      "shorten labels, move detail to the caption, or split the figure")

    if chart:
        return errors, warnings
    leaves = [b for b in blocks if not any(o is not b and contains(b["box"], o["box"]) and area(o["box"]) < area(b["box"])
                                           for o in blocks)]
    for block in leaves:
        labels = [t for t in layout.texts if center_in(t["box"], block["box"])]
        words = sum(len(WORD.findall(t["text"])) for t in labels)
        # Pills such as Yes/No sit on one text line and stay iconless.
        height = block["box"][3] - block["box"][1]
        if not words or block["plain"] or height < 2.2 * max(t["size"] for t in labels):
            continue
        if words > BLOCK_WORDS * factor:
            errors.append(f"block {block['name']} holds {words} words (limit {BLOCK_WORDS * factor:.0f})")
        if not any(center_in(i["box"], block["box"]) for i in layout.icons):
            errors.append(f"block {block['name']} ({labels[0]['text'][:30]!r}) has no pictogram; add one or mark it rkv-plain")
    if any(not icon["painted"] for icon in layout.icons):
        warnings.append("an icon has no fill or stroke and renders solid black unless CSS paints it; "
                        "keep the root attributes when nesting the sanitized SVG")
    sizes = []
    for icon in layout.icons:
        box = icon["box"]
        size = max(box[2] - box[0], box[3] - box[1])
        sizes.append(size)
        if size * points < limits["icon"] - 0.05:
            errors.append(f"icon {icon['name']} is {size * points:.1f} pt at final width (minimum {limits['icon']:g})")
        for text in layout.texts:
            sx, sy = gap_between(box, text["box"])
            if sx < -1 and sy < -1:
                errors.append(f"icon {icon['name']} touches label {text['text'][:30]!r}")
                break
    if len({round(s / max(sizes) * 10) for s in sizes}) > 2:
        warnings.append("icons use more than two sizes; use one size per level")
    return errors, warnings


def check(root: ET.Element, *, min_gap: float | None, arrow_min: float | None, min_words: int,
          profile: str | None = None, final_width: float | None = None, chart: bool = False) -> dict:
    layout, canvas = collect(root)
    cw, ch = canvas[2], canvas[3]
    scale = max(cw, ch)
    gap_limit = min_gap if min_gap is not None else max(4.0, 0.015 * scale)
    arrow_limit = arrow_min if arrow_min is not None else max(14.0, 0.03 * scale)
    errors: list[str] = []
    warnings: list[str] = []
    canvas_area = cw * ch
    blocks = [b for b in layout.blocks if area(b["box"]) < 0.9 * canvas_area]

    for i, a in enumerate(blocks):
        for b in blocks[i + 1:]:
            if contains(a["box"], b["box"]) or contains(b["box"], a["box"]):
                continue
            sx, sy = gap_between(a["box"], b["box"])
            if sx < 0 and sy < 0:
                errors.append(f"blocks overlap: {a['name']} and {b['name']}")
            elif (sx < 0 <= sy or sy < 0 <= sx):
                gap = sy if sx < 0 else sx
                if gap < gap_limit:
                    errors.append(f"blocks too close: {a['name']} and {b['name']} (gap {gap:.1f} < {gap_limit:.1f})")

    for text in layout.texts:
        tb = text["box"]
        center = ((tb[0] + tb[2]) / 2, (tb[1] + tb[3]) / 2)
        owners = [b for b in blocks if b["box"][0] <= center[0] <= b["box"][2] and b["box"][1] <= center[1] <= b["box"][3]]
        if not owners:
            continue
        owner = min(owners, key=lambda b: area(b["box"]))
        ob = owner["box"]
        pad = 0.25 * text["size"]
        overflow = max(ob[0] + pad - tb[0], tb[2] - (ob[2] - pad), ob[1] + pad / 2 - tb[1], tb[3] - (ob[3] - pad / 2), 0.0)
        if overflow > 0:
            message = f"text {text['text'][:40]!r} may overflow {owner['name']} (by ~{overflow:.1f})"
            (errors if overflow > 0.1 * (tb[2] - tb[0]) else warnings).append(message)

    for i, a in enumerate(layout.texts):
        for b in layout.texts[i + 1:]:
            sx, sy = gap_between(a["box"], b["box"])
            if sx < -1 and sy < -1:
                warnings.append(f"labels may overlap: {a['text'][:30]!r} and {b['text'][:30]!r}")

    for arrow in layout.connectors:
        pts = arrow["points"]
        total = sum(math.dist(pts[k], pts[k + 1]) for k in range(len(pts) - 1))
        need = arrow_limit * (1.5 if len(arrow["markers"]) == 2 else 1.0)
        ends = []
        if "marker-end" in arrow["markers"]:
            ends.append((pts[-2], pts[-1]))
        if "marker-start" in arrow["markers"]:
            ends.append((pts[1], pts[0]))
        if total < need:
            errors.append(f"arrow {arrow['name']} too short to read ({total:.1f} < {need:.1f}); widen the gap")
        else:
            for before, tip in ends:
                if math.dist(before, tip) < arrow_limit * 0.6:
                    errors.append(f"arrow {arrow['name']} final stem too short ({math.dist(before, tip):.1f}); "
                                  "the head will hide it")
        depth = gap_limit
        for _, tip in ends:
            for block in blocks:
                b = block["box"]
                if b[0] + depth < tip[0] < b[2] - depth and b[1] + depth < tip[1] < b[3] - depth:
                    owners_start = b[0] <= pts[0][0] <= b[2] and b[1] <= pts[0][1] <= b[3]
                    if not owners_start:
                        errors.append(f"arrow {arrow['name']} ends inside {block['name']}; stop at its edge")
                        break
        for k in range(len(pts) - 1):
            for text in layout.texts:
                if segment_hits_box(pts[k], pts[k + 1], text["box"]):
                    warnings.append(f"arrow {arrow['name']} crosses label {text['text'][:30]!r}")
                    break

    words = sum(len(t["text"].split()) for t in layout.texts)
    if profile:
        extra_errors, extra_warnings = check_contract(layout, blocks, cw, profile, final_width, chart)
        errors += extra_errors
        warnings += extra_warnings
    elif not layout.icons and words >= min_words:
        warnings.append(
            f"figure has {words} words and no pictogram; consider an icon, glyph, or chart in place of some text"
        )
    return {
        "ok": not errors,
        "errors": errors,
        "warnings": warnings,
        "stats": {"blocks": len(blocks), "texts": len(layout.texts), "words": words,
                  "icons": len(layout.icons), "arrows": len(layout.connectors)},
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("svg", type=Path)
    parser.add_argument("--min-gap", type=float, help="Minimum gap between facing blocks in SVG units")
    parser.add_argument("--arrow-min", type=float, help="Minimum one-headed arrow length in SVG units")
    parser.add_argument("--min-words", type=int, default=15, help="Words that trigger the no-pictogram warning")
    parser.add_argument("--profile", choices=sorted(PROFILES), help="Enforce the figure contract for this output")
    parser.add_argument("--final-width", type=parse_width,
                        help="Printed or displayed width when it differs from the profile, such as 89mm or 6.5in")
    parser.add_argument("--chart", action="store_true", help="Data chart: skip the pictogram-per-block rules")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    if (args.final_width or args.chart) and not args.profile:
        parser.error("--final-width and --chart need --profile")
    try:
        raw = args.svg.read_bytes()
        if FORBIDDEN.search(raw):
            raise ValueError("DTD or entity declarations are not allowed")
        root = ET.fromstring(raw)
        if local(root.tag) != "svg":
            raise ValueError("root element must be <svg>")
        result = check(root, min_gap=args.min_gap, arrow_min=args.arrow_min, min_words=args.min_words,
                       profile=args.profile, final_width=args.final_width, chart=args.chart)
    except (OSError, ValueError, ET.ParseError) as exc:
        result = {"ok": False, "errors": [f"cannot check {args.svg}: {exc}"], "warnings": [], "stats": {}}
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for error in result["errors"]:
            print(f"ERROR: {error}", file=sys.stderr)
        for warning in result["warnings"]:
            print(f"WARN: {warning}", file=sys.stderr)
        if result["ok"]:
            print(f"PASS: SVG layout checks passed {result['stats']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
