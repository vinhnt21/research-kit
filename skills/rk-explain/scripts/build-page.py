#!/usr/bin/env python3
"""Assemble a self-contained explainer page from a content fragment.

Reads an HTML fragment (the inside of <main>), then:
  - inlines each <figure data-figure="NAME">caption</figure> from figures/NAME.svg or an image,
    giving SVG ids a per-figure prefix so markers never collide;
  - converts $...$ and $$...$$ to native MathML with pandoc (no web font, no script);
  - gives every h2/h3 an id and builds the floating contents panel;
  - fills assets/explainer-template.html and writes one HTML file.

Use \\$ for a literal dollar sign. Needs pandoc only when the fragment has formulas.
"""

from __future__ import annotations

import argparse
import base64
import html
import re
import shutil
import subprocess
import sys
import unicodedata
import xml.etree.ElementTree as ET
from pathlib import Path


TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "explainer-template.html"
LABELS = {"en": ("Contents", "Switch theme"), "vi": ("Mục lục", "Đổi nền")}
IMAGES = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}
FIGURE = re.compile(r"<figure\b([^>]*\bdata-figure=[\"']([^\"']+)[\"'][^>]*)>(.*?)</figure>", re.S)
MATH = re.compile(r"(?<!\\)\$\$(.+?)(?<!\\)\$\$|(?<!\\)\$(?!\s)([^$]+?)(?<![\\\s])\$", re.S)
OPAQUE = re.compile(r"<(pre|code|script|style|svg)\b.*?</\1>|<!--.*?-->", re.S)
HEADING = re.compile(r"<h([23])\b([^>]*)>(.*?)</h\1>", re.S)
UNSAFE_SVG = re.compile(r"<(?:script|foreignObject|iframe)\b|\son\w+\s*=|javascript:"
                        r"|(?:href|src)\s*=\s*[\"'](?:https?:)?//|url\(\s*[\"']?(?:https?:)?//", re.I)


class BuildError(ValueError):
    pass


def attribute(attrs: str, name: str) -> str | None:
    found = re.search(rf"(?<![\w-]){name}\s*=\s*(\"([^\"]*)\"|'([^']*)')", attrs)
    return None if not found else html.unescape(found.group(2) if found.group(2) is not None else found.group(3))


def slug(text: str) -> str:
    plain = html.unescape(re.sub(r"<[^>]+>", "", text)).replace("đ", "d").replace("Đ", "D")
    plain = unicodedata.normalize("NFKD", plain).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", plain).strip("-") or "section"


def inline_svg(source: str, name: str) -> str:
    """Return an SVG fragment with ids and references prefixed for this figure."""
    try:
        root = ET.fromstring(source)
    except ET.ParseError as exc:
        raise BuildError(f"figure {name}: malformed SVG ({exc})") from exc
    if not root.tag.endswith("svg") or not root.get("viewBox"):
        raise BuildError(f"figure {name}: root must be <svg> with a viewBox")
    if UNSAFE_SVG.search(source):
        raise BuildError(f"figure {name}: scripts, event handlers, and external resources are not allowed")
    source = re.sub(r"<\?xml.*?\?>\s*|<!DOCTYPE[^>]*>\s*", "", source, flags=re.S).strip()
    prefix = f"{slug(name)}--"
    ids = set(re.findall(r"(?<![\w-])id\s*=\s*[\"']([^\"']+)[\"']", source))

    def swap(value: str) -> str:
        return prefix + value if value in ids else value

    source = re.sub(r"(?<![\w-])id(\s*=\s*[\"'])([^\"']+)", lambda m: f"id{m.group(1)}{swap(m.group(2))}", source)
    source = re.sub(r"url\(\s*([\"']?)#([^)\"']+)\1\s*\)", lambda m: f"url(#{swap(m.group(2))})", source)
    source = re.sub(r"((?:xlink:)?href\s*=\s*[\"'])#([^\"']+)", lambda m: f"{m.group(1)}#{swap(m.group(2))}", source)
    return re.sub(r"(aria-(?:labelledby|describedby)\s*=\s*[\"'])([^\"']+)",
                  lambda m: m.group(1) + " ".join(swap(v) for v in m.group(2).split()), source)


def place_figures(content: str, folder: Path) -> str:
    def replace(match: re.Match) -> str:
        attrs, name, caption = match.groups()
        if not re.fullmatch(r"[A-Za-z0-9][\w-]*", name):
            raise BuildError(f"figure name {name!r}: use letters, digits, '-' or '_'")
        if not re.sub(r"<[^>]+>|\s", "", caption):
            raise BuildError(f"figure {name}: write the caption between the <figure> tags")
        svg = folder / f"{name}.svg"
        if svg.is_file():
            art = inline_svg(svg.read_text(encoding="utf-8"), name)
        else:
            image = next((folder / f"{name}{ext}" for ext in IMAGES if (folder / f"{name}{ext}").is_file()), None)
            if image is None:
                raise BuildError(f"figure {name}: no SVG or image in {folder}")
            alt = attribute(attrs, "data-alt")
            if not alt:
                raise BuildError(f"figure {name}: an image needs data-alt text")
            data = base64.b64encode(image.read_bytes()).decode()
            art = f'<img alt="{html.escape(alt)}" src="data:{IMAGES[image.suffix]};base64,{data}">'
        caption = re.sub(r"</?figcaption[^>]*>", "", caption).strip()
        return (f'<figure id="fig-{slug(name)}"><div class="scroll art" tabindex="0">{art}</div>'
                f"<figcaption>{caption}</figcaption></figure>")

    return FIGURE.sub(replace, content)


def pandoc_mathml(formulas: list[tuple[str, bool]]) -> list[str]:
    pandoc = shutil.which("pandoc")
    if pandoc is None:
        raise BuildError("the page has formulas and pandoc is not installed; install pandoc 3.0 or later")

    def run(items: list[tuple[str, bool]]) -> tuple[list[str], str]:
        text = "\n\n".join(f"$${tex}$$" if display else f"${tex}$" for tex, display in items)
        result = subprocess.run([pandoc, "-f", "markdown", "-t", "html", "--mathml", "--wrap=none"],
                                input=text, capture_output=True, text=True, encoding="utf-8", timeout=120)
        return re.findall(r"<math\b.*?</math>", result.stdout, re.S), result.stderr.strip()

    rendered, _ = run(formulas)
    if len(rendered) == len(formulas):
        return rendered
    for item in formulas:
        single, message = run([item])
        if len(single) != 1:
            raise BuildError(f"formula not converted: {item[0]!r} {message}")
    raise BuildError("formula conversion failed")


def convert_math(content: str) -> str:
    kept: list[str] = []

    def stash(match: re.Match) -> str:
        kept.append(match.group())
        return f"\x00{len(kept) - 1}\x00"

    text = OPAQUE.sub(stash, content)
    formulas: list[tuple[str, bool]] = []
    for match in MATH.finditer(text):
        tex = match.group(1) or match.group(2)
        formulas.append((re.sub(r"\s+", " ", html.unescape(tex)).strip(), match.group(1) is not None))
    if formulas:
        rendered = iter(pandoc_mathml(formulas))

        def place(match: re.Match) -> str:
            math = next(rendered)
            return f'<div class="formula">{math}</div>' if match.group(1) is not None else math

        text = MATH.sub(place, text)
    text = text.replace("\\$", "$")
    return re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], text)


def add_contents(content: str) -> tuple[str, str]:
    used = set(re.findall(r"(?<![\w-])id\s*=\s*[\"']([^\"']+)[\"']", content))
    entries: list[str] = []

    def replace(match: re.Match) -> str:
        level, attrs, inner = match.groups()
        name = attribute(attrs, "id")
        if name is None:
            base = name = slug(inner)
            number = 2
            while name in used:
                name, number = f"{base}-{number}", number + 1
            used.add(name)
            attrs += f' id="{name}"'
        # MathML carries a TeX annotation that would repeat the formula in a text label.
        label = re.sub(r"<annotation\b.*?</annotation>", "", inner, flags=re.S)
        label = re.sub(r"<[^>]+>", "", label).strip()
        cls = ' class="sub"' if level == "3" else ""
        entries.append(f'<a{cls} href="#{html.escape(name)}">{label}</a>')
        return f"<h{level}{attrs}>{inner}</h{level}>"

    content = HEADING.sub(replace, content)
    if not entries:
        raise BuildError("the content needs at least one <h2>")
    return content, "\n".join(entries)


def build(content: str, *, lang: str, figures: Path, title: str | None = None, description: str | None = None,
          script: str = "", style: str = "", labels: tuple[str, str] | None = None) -> str:
    heading = re.search(r"<h1\b[^>]*>(.*?)</h1>", content, re.S)
    if heading is None:
        raise BuildError("the content needs one <h1>")
    if re.search(r"</script", script, re.I) or re.search(r"</style", style, re.I):
        raise BuildError("the script or style file must not contain its closing tag")
    plain_title = html.unescape(re.sub(r"<[^>]+>", "", heading.group(1))).strip()
    if labels is None:
        labels = LABELS.get(lang.split("-")[0].lower())
        if labels is None:
            raise BuildError(f"no interface labels for language {lang!r}; pass --toc-label and --theme-label")
    content = place_figures(content, figures)
    content = convert_math(content)
    content, toc = add_contents(content)
    values = {
        "LANG": html.escape(lang), "TITLE": html.escape(title or plain_title),
        "DESCRIPTION": html.escape(description or title or plain_title), "STYLE": style.strip(),
        "CONTENT": content.strip(), "TOC": toc, "TOC_LABEL": html.escape(labels[0]),
        "THEME_LABEL": html.escape(labels[1]), "SCRIPT": f"<script>\n{script.strip()}\n</script>" if script.strip() else "",
    }
    return re.sub(r"\{\{([A-Z_]+)\}\}", lambda m: values.get(m.group(1), m.group()),
                  TEMPLATE.read_text(encoding="utf-8"))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("content", type=Path, help="HTML fragment with one <h1> and the page body")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--lang", required=True, help="Page language, such as vi or en")
    parser.add_argument("--figures", type=Path, help="Figure folder; defaults to figures/ beside the content")
    parser.add_argument("--script", type=Path, help="JavaScript for the interactive labs")
    parser.add_argument("--style", type=Path, help="Extra CSS")
    parser.add_argument("--title", help="Browser title; defaults to the <h1>")
    parser.add_argument("--description")
    parser.add_argument("--toc-label", help="Text of the contents button")
    parser.add_argument("--theme-label", help="Text of the theme button")
    args = parser.parse_args(argv)
    if bool(args.toc_label) != bool(args.theme_label):
        parser.error("pass --toc-label and --theme-label together")
    try:
        if args.out.resolve() == args.content.resolve():
            raise BuildError("--out must not overwrite the content fragment")
        page = build(args.content.read_text(encoding="utf-8"), lang=args.lang,
                     figures=args.figures or args.content.parent / "figures",
                     title=args.title, description=args.description,
                     script=args.script.read_text(encoding="utf-8") if args.script else "",
                     style=args.style.read_text(encoding="utf-8") if args.style else "",
                     labels=(args.toc_label, args.theme_label) if args.toc_label else None)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(page, encoding="utf-8")
    except (BuildError, OSError, UnicodeDecodeError, subprocess.SubprocessError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"ok {args.out} ({len(page.encode()) // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
