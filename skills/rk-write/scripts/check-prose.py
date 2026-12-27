#!/usr/bin/env python3
"""Check a draft for the direct declarative style in references/writing-style.md.

Errors: direct questions in prose, headings, or captions.
Warnings: question-shaped headings, long sentences, filler, noun-heavy phrases,
and a bare "This shows". Reads .md, .tex, .html, and plain text (English or
Vietnamese). Code, math, comments, URLs, and block quotes are ignored. Put
"prose-ok" in a comment on a line to keep a required question.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from pathlib import Path


VIETNAMESE = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)
OPAQUE = [
    r"^---\n.*?\n---\n",
    r"^(```|~~~).*?^\1[^\n]*$",
    r"<!--.*?-->",
    r"<(script|style|svg|pre|code|math|blockquote)\b.*?</\1>",
    r"\\begin\{(equation|align|gather|verbatim|lstlisting|tikzpicture|quote|quotation)(\*?)\}.*?\\end\{\1\2\}",
    r"\$\$.*?\$\$",
    r"\\\[.*?\\\]",
]
INLINE = [r"`[^`\n]*`", r"(?<!\\)\$[^$\n]+(?<!\\)\$", r"\\\(.*?\\\)", r"https?://[^\s)>\]}\"']+"]
HEADING = re.compile(r"^\s*(?:#{1,6}\s+(.*)|\\(?:sub)*(?:section|paragraph)\*?\{(.*)\}.*)$")
HTML_HEADING = re.compile(r"<h[1-6][^>]*>(.*?)</h[1-6]>", re.I | re.S)
QUESTION_HEADING = re.compile(
    r"^(?:[\d.]+\s+)?(?:why|does|do|is|are|can|should"
    r"|(?:how|what|when|where|which|who) (?:is|are|was|were|do|does|did|can|could|should|will|much|many))\b"
    r"|^(?:[\d.]+\s+)?(?:vì sao|tại sao|làm sao|làm thế nào|thế nào|liệu)\b", re.I)
FILLER = [
    "it is worth noting", "it should be noted", "it is important to note", "needless to say",
    "in recent years", "as we all know", "in order to", "due to the fact that", "a large number of",
    "plays an important role", "plays a crucial role", "to the best of our knowledge",
    "cần lưu ý rằng", "có thể thấy rằng", "như chúng ta đã biết", "trong những năm gần đây",
    "đóng vai trò quan trọng", "câu hỏi đặt ra là", "một cách hiệu quả", "một cách đáng kể",
]
NOUN_HEAVY = re.compile(
    r"\b(?:perform(?:s|ed)?|conduct(?:s|ed)?|carr(?:y|ies|ied) out|ma(?:ke|kes|de)) (?:an? |the )?"
    r"(?:\w+ )?\w+(?:tion|sion|ment|ance|ence|ysis|ison)\b"
    r"|\b(?:tiến hành thực hiện|việc thực hiện|việc tiến hành|được thực hiện bởi)\b", re.I)
BARE_THIS = re.compile(r"(?:^|(?<=[.!?] ))(?:This|These|It) (?:shows?|suggests?|means?|indicates?|demonstrates?|implies)\b")
SENTENCE = re.compile(r"(?<=[.!?…])\s+(?=[^\W\d_a-z]|[\"“(\d])")


def blank(match: re.Match) -> str:
    return re.sub(r"[^\n]", " ", match.group())


def prepare(source: str, suffix: str) -> list[str]:
    """Return source lines with non-prose blanked, keeping line numbers."""
    keep = {i for i, line in enumerate(source.splitlines()) if "prose-ok" in line}
    text = source
    for pattern in OPAQUE:
        text = re.sub(pattern, blank, text, flags=re.S | re.M | re.I)
    for pattern in INLINE:
        text = re.sub(pattern, lambda m: "x" + " " * (len(m.group()) - 1), text)
    if suffix == ".tex":
        text = re.sub(r"(?<!\\)%[^\n]*", blank, text)
    if suffix in {".html", ".htm"}:
        text = HTML_HEADING.sub(lambda m: "# " + re.sub(r"\s+", " ", m.group(1)) + "\n" * m.group().count("\n"), text)
        text = re.sub(r"</(?:p|li|td|th|figcaption|summary|div|h\d)>", ". ", text)
        text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    lines = text.splitlines()
    return ["" if i in keep or (suffix in {".md", ".txt"} and line.lstrip().startswith(">")) else line
            for i, line in enumerate(lines)]


def blocks(lines: list[str]) -> list[tuple[int, str]]:
    """Join wrapped prose lines into paragraphs with their first line number."""
    out: list[tuple[int, str]] = []
    start, buffer = 0, []

    def flush() -> None:
        if buffer:
            out.append((start, " ".join(buffer)))
            buffer.clear()

    for number, line in enumerate(lines, 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("|") or HEADING.match(line):
            flush()
            continue
        if re.match(r"(?:[-*+]|\d+[.)])\s|\\item\b", stripped):
            flush()
        if not buffer:
            start = number
        buffer.append(stripped)
    flush()
    return out


def check(source: str, suffix: str = ".md", max_words: int | None = None) -> dict:
    errors: list[dict] = []
    warnings: list[dict] = []
    lines = prepare(source, suffix)

    def add(target: list, line: int, rule: str, text: str) -> None:
        target.append({"line": line, "rule": rule, "text": re.sub(r"\s+", " ", text).strip()[:140]})

    for number, line in enumerate(lines, 1):
        if re.search(r"[^\s?]\s*[?？]", line):
            before = re.split(r"[?？]", line)[0]
            add(errors, number, "question", re.split(r"[.!]\s", before)[-1] + "?")
        heading = HEADING.match(line)
        if heading:
            title = (heading.group(1) or heading.group(2) or "").strip()
            if QUESTION_HEADING.match(title) and "?" not in title:
                add(warnings, number, "question-heading", title)
        low = line.lower()
        for phrase in FILLER:
            if phrase in low:
                add(warnings, number, "filler", phrase)
        for match in NOUN_HEAVY.finditer(line):
            add(warnings, number, "noun-heavy", match.group())
    for start, paragraph in blocks(lines):
        for match in BARE_THIS.finditer(paragraph):
            add(warnings, start, "bare-this", paragraph[match.start():match.start() + 60])
        for sentence in SENTENCE.split(paragraph):
            count = len(re.findall(r"[^\W_][\w'’.-]*", sentence))
            # Vietnamese separates syllables, so its limit is higher than the English word limit.
            limit = max_words or (45 if len(VIETNAMESE.findall(sentence)) >= 3 else 32)
            if count > limit:
                add(warnings, start, "long-sentence", f"{count} words: {sentence}")
    return {"ok": not errors, "errors": errors, "warnings": warnings}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("draft", type=Path, nargs="+")
    parser.add_argument("--max-words", type=int, help="Sentence length that triggers a warning")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    results, status = {}, 0
    for path in args.draft:
        try:
            result = check(path.read_text(encoding="utf-8"), path.suffix.lower(), args.max_words)
        except (OSError, UnicodeDecodeError) as exc:
            print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
            return 2
        results[str(path)] = result
        status |= 0 if result["ok"] else 1
        if not args.json:
            for level, items in (("ERROR", result["errors"]), ("WARN", result["warnings"])):
                for item in items:
                    print(f"{level}: {path}:{item['line']}: {item['rule']}: {item['text']}", file=sys.stderr)
            if result["ok"]:
                print(f"PASS: {path} has no direct question ({len(result['warnings'])} warnings to judge)")
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    return status


if __name__ == "__main__":
    raise SystemExit(main())
