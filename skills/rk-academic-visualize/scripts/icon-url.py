#!/usr/bin/env python3
"""Print release-pinned icon file URLs from references/icon-sources.json, offline.

The script never touches the network. It turns a library/style/name, or a concept,
into static npm file URLs in mirror order (jsDelivr, then unpkg). The agent fetches
the file with its own runtime tools and moves to the next mirror or candidate when a
download fails, then registers the file with register-icon.py.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path


CONFIG = Path(__file__).resolve().parents[1] / "references" / "icon-sources.json"
ICON_NAME = re.compile(r"[a-z0-9][a-z0-9_-]*\Z")


def load_config(path: Path = CONFIG) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def library_style(config: dict, library: str, style: str | None) -> tuple[dict, str, dict]:
    libraries = config["libraries"]
    if library not in libraries:
        raise ValueError(f"unknown library {library!r}; choose from {', '.join(sorted(libraries))}")
    entry = libraries[library]
    styles = entry["styles"]
    chosen = style or next(iter(styles))
    if chosen not in styles:
        raise ValueError(f"{library} has no style {chosen!r}; choose from {', '.join(styles)}")
    return entry, chosen, styles[chosen]


def icon_record(config: dict, library: str, name: str, style: str | None = None) -> dict:
    if not ICON_NAME.fullmatch(name):
        raise ValueError(f"invalid icon name {name!r}")
    entry, chosen, spec = library_style(config, library, style)
    path = spec["path"].format(name=name)
    fields = {"package": entry["package"], "version": entry["version"]}
    urls = [mirror.format(path=path, **fields) for mirror in config["mirrors"]]
    license_urls = [mirror.format(path=entry["license_path"], **fields) for mirror in config["mirrors"]]
    return {
        "library": library,
        "style": chosen,
        "name": name,
        "package": entry["package"],
        "version": entry["version"],
        "creator": entry["creator"],
        "license": entry["license"],
        "license_url": license_urls[0],
        "paint": spec["paint"],
        "language": spec["language"],
        "weight": spec["weight"],
        "urls": urls,
    }


def concept_records(config: dict, concept: str, language: str | None = None) -> list[dict]:
    concepts = config["concepts"]
    if concept not in concepts:
        raise ValueError(f"unknown concept {concept!r}; run --list-concepts")
    records = []
    for library, name in concepts[concept]:
        styles = config["libraries"][library]["styles"]
        style = next(
            (key for key, spec in styles.items() if language is None or spec["language"] == language),
            None,
        )
        if style is not None:
            records.append(icon_record(config, library, name, style))
    return records


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("library", nargs="?", help="Library key, for example phosphor or tabler")
    parser.add_argument("name", nargs="?", help="Icon file name inside that library")
    parser.add_argument("--style", help="Library style; defaults to the first style listed")
    parser.add_argument("--concept", help="Print candidates for a concept across libraries")
    parser.add_argument("--language", choices=("line", "accent"), help="With --concept, keep one visual language")
    parser.add_argument("--list", action="store_true", help="List libraries, versions, and styles")
    parser.add_argument("--list-concepts", action="store_true", help="List concept keys")
    parser.add_argument("--json", action="store_true", help="Print JSON")
    parser.add_argument("--config", type=Path, default=CONFIG, help=argparse.SUPPRESS)
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
        if args.list:
            result: object = {
                key: {"package": lib["package"], "version": lib["version"], "license": lib["license"],
                      "styles": {name: spec["language"] for name, spec in lib["styles"].items()}}
                for key, lib in config["libraries"].items()
            }
        elif args.list_concepts:
            result = sorted(config["concepts"])
        elif args.concept:
            result = concept_records(config, args.concept, args.language)
        elif args.library and args.name:
            result = icon_record(config, args.library, args.name, args.style)
        else:
            parser.error("give LIBRARY NAME, --concept, --list, or --list-concepts")
    except (OSError, KeyError, ValueError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    if args.json or args.list:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    elif args.list_concepts:
        print("\n".join(result))
    else:
        for record in result if isinstance(result, list) else [result]:
            print(f"# {record['library']}/{record['style']}/{record['name']} "
                  f"({record['license']}, {record['language']}, weight {record['weight']})")
            print("\n".join(record["urls"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
