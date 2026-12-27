#!/usr/bin/env python3
"""Check a built explainer page before it is opened in a browser.

Errors: missing page parts, a broken contents button or link, external resources,
duplicate ids, unlabeled figures or sliders, leftover placeholders or raw TeX, direct
questions in the prose, and icon credits drawn in a figure. Warnings: few figures, no
worked example, and long paragraphs. Put data-prose-ok on an element whose question
must stay, such as a quoted survey item. The check does not judge the science.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


PARTS = ("summary", "problem", "method", "results", "limits", "sources")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SILENT = {"script", "style", "code", "pre", "annotation", "blockquote", "title", "desc"}
TEXT_BLOCKS = {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "figcaption", "summary", "label", "text", "button", "a"}
ICON_CREDIT = re.compile(r"\b(?:tabler|phosphor|lucide|iconoir|material symbols|bootstrap icons)\b"
                         r"|\bicons? ?(?::|by\b|from\b)", re.I)


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, dict]] = []
        self.ids: list[str] = []
        self.anchors: list[tuple[str, bool]] = []
        self.external: list[str] = []
        self.parts: set[str] = set()
        self.kinds: set[str] = set()
        self.headings: list[tuple[str, str | None]] = []
        self.figures: list[dict] = []
        self.blocks: list[dict] = []
        self.sliders: list[dict] = []
        self.label_for: set[str] = set()
        self.meta: dict[str, str] = {}
        self.lang = ""
        self.title = ""
        self.toc_button = ""
        self.popovers: set[str] = set()
        self.loose: list[str] = []

    def inside(self, *tags: str) -> bool:
        return any(tag in tags for tag, _ in self.stack)

    def handle_starttag(self, tag: str, raw: list) -> None:
        attrs = {k: v or "" for k, v in raw}
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        in_toc = any(a.get("id") == "toc" for _, a in self.stack)
        if tag == "html":
            self.lang = attrs.get("lang", "")
        if tag == "meta" and attrs.get("name"):
            self.meta[attrs["name"]] = attrs.get("content", "")
        if attrs.get("href", "").startswith("#"):
            self.anchors.append((attrs["href"][1:], in_toc))
        if tag == "link" and attrs.get("href"):
            self.external.append(attrs["href"])
        if tag in {"script", "img", "iframe", "video", "audio", "source", "embed", "image", "use"}:
            for key in ("src", "srcset", "href", "xlink:href"):
                if attrs.get(key) and not attrs[key].startswith(("data:", "#")):
                    self.external.append(attrs[key])
        if attrs.get("data-part"):
            self.parts.update(attrs["data-part"].split())
        if attrs.get("data-kind"):
            self.kinds.add(attrs["data-kind"])
        if attrs.get("id") == "toc-button":
            self.toc_button = attrs.get("popovertarget", "")
        if "popover" in attrs and attrs.get("id"):
            self.popovers.add(attrs["id"])
        if tag in {"h1", "h2", "h3"}:
            self.headings.append((tag, attrs.get("id")))
        if tag == "figure":
            self.figures.append({"id": attrs.get("id", "?"), "caption": False, "named": False, "art": False})
        if self.figures and self.inside("figure"):
            figure = self.figures[-1]
            if tag == "figcaption":
                figure["caption"] = True
            if tag == "svg" and not self.inside("svg"):
                figure["art"] = True
                figure["named"] = bool(attrs.get("aria-label") or attrs.get("aria-labelledby"))
            if tag == "img":
                figure["art"], figure["named"] = True, bool(attrs.get("alt"))
        if tag == "label" and attrs.get("for"):
            self.label_for.add(attrs["for"])
        if tag in {"input", "select"} and attrs.get("type") != "hidden":
            self.sliders.append({"id": attrs.get("id", ""),
                                 "labeled": self.inside("label") or bool(attrs.get("aria-label"))})
        if tag in VOID:
            return
        self.stack.append((tag, attrs))
        if tag in TEXT_BLOCKS:
            attrs["_block"] = len(self.blocks)
            self.blocks.append({"tag": tag, "text": "", "svg": self.inside("svg"),
                                "ok": any("data-prose-ok" in a for _, a in self.stack)})

    def handle_endtag(self, tag: str) -> None:
        for index in range(len(self.stack) - 1, -1, -1):
            if self.stack[index][0] == tag:
                del self.stack[index:]
                return

    def handle_data(self, data: str) -> None:
        if self.stack and self.stack[-1][0] == "title" and not self.inside("svg"):
            self.title += data
        if self.inside(*SILENT):
            return
        for _, attrs in reversed(self.stack):
            if "_block" in attrs:
                self.blocks[attrs["_block"]]["text"] += data
                return
        if data.strip() and self.inside("main") and not any("data-prose-ok" in a for _, a in self.stack):
            self.loose.append(data.strip())


def check(source: str) -> dict:
    page = Page()
    page.feed(source)
    page.close()
    errors: list[str] = []
    warnings: list[str] = []

    if not page.lang:
        errors.append("<html> needs a lang attribute")
    if not page.title.strip():
        errors.append("the page needs a <title>")
    if "width=device-width" not in page.meta.get("viewport", ""):
        errors.append("the viewport meta tag is missing")
    if sum(tag == "h1" for tag, _ in page.headings) != 1:
        errors.append("the page needs exactly one <h1>")
    for part in PARTS:
        if part not in page.parts:
            errors.append(f"no section carries data-part=\"{part}\"")

    for value in dict.fromkeys(page.external):
        errors.append(f"external resource: {value[:100]}")
    css = "\n".join(re.findall(r"<style\b[^>]*>(.*?)</style>", source, re.S))
    if re.search(r"@import|url\(\s*[\"']?(?!data:|#)[^)\s]", css):
        errors.append("the CSS loads an external resource")

    for value in sorted({i for i in page.ids if page.ids.count(i) > 1}):
        errors.append(f"duplicate id: {value}")
    known = set(page.ids)
    for target in sorted({t for t, _ in page.anchors if t and t not in known}):
        errors.append(f"broken link: #{target}")

    if not page.toc_button or page.toc_button not in page.popovers:
        errors.append("the floating contents button (#toc-button) does not open a popover panel")
    listed = {t for t, in_toc in page.anchors if in_toc}
    for tag, name in page.headings:
        if tag != "h1" and name not in listed:
            errors.append(f"heading missing from the contents panel: {name or tag}")

    for figure in page.figures:
        if not figure["art"]:
            errors.append(f"figure {figure['id']}: no SVG or image")
        elif not figure["named"]:
            errors.append(f"figure {figure['id']}: add aria-label, aria-labelledby, or alt text")
        if not figure["caption"]:
            errors.append(f"figure {figure['id']}: no caption")
    for slider in page.sliders:
        if not slider["labeled"] and slider["id"] not in page.label_for:
            errors.append(f"control {slider['id'] or '?'} has no label")

    for block in page.blocks:
        text = re.sub(r"\s+", " ", block["text"]).strip()
        if re.search(r"\{\{|\}\}|\bTODO\b|\bTKTK\b|lorem ipsum", text, re.I):
            errors.append(f"placeholder left in <{block['tag']}>: {text[:80]}")
        if re.search(r"\$\$|\\(?:frac|sum|log|text|mathbf)\b", text):
            errors.append(f"raw TeX in <{block['tag']}>: {text[:80]}")
        if not block["ok"] and re.search(r"[?？]", text):
            errors.append(f"direct question in <{block['tag']}>: {text[:100]}")
        if (block["svg"] or block["tag"] == "figcaption") and ICON_CREDIT.search(text):
            errors.append(f"icon credit shown in a figure: {text[:80]}")
        if block["tag"] == "p" and len(text.split()) > 140:
            warnings.append(f"long paragraph ({len(text.split())} words): {text[:60]}")
    for text in page.loose:
        if re.search(r"[?？]", text):
            errors.append(f"direct question outside a text block: {text[:100]}")
    if re.search(r"data-figure=", source):
        errors.append("a data-figure placeholder was not built")

    if len(page.figures) < 3:
        warnings.append(f"{len(page.figures)} figures; a detailed page usually needs an overview, a mechanism, and a result")
    if "worked-example" not in page.kinds:
        warnings.append("no element carries data-kind=\"worked-example\"")
    return {"ok": not errors, "errors": errors, "warnings": warnings,
            "stats": {"sections": sum(t == "h2" for t, _ in page.headings), "figures": len(page.figures),
                      "controls": len(page.sliders), "kilobytes": len(source.encode()) // 1024}}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("page", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        result = check(args.page.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError) as exc:
        print(f"ERROR: cannot read {args.page}: {exc}", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        for error in result["errors"]:
            print(f"ERROR: {error}", file=sys.stderr)
        for warning in result["warnings"]:
            print(f"WARN: {warning}", file=sys.stderr)
        if result["ok"]:
            print(f"PASS: page structure checks passed {result['stats']}")
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
