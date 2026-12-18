"""Contracts for offline, release-pinned icon URL lookup."""

import importlib.util
import io
import json
import re
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "icon-url.py"
spec = importlib.util.spec_from_file_location("icon_url", SCRIPT)
icon_url = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = icon_url
spec.loader.exec_module(icon_url)
CONFIG = icon_url.load_config()


class IconUrlTests(unittest.TestCase):
    def test_config_pins_every_library_and_concept(self):
        self.assertGreaterEqual(len(CONFIG["libraries"]), 6)
        for key, library in CONFIG["libraries"].items():
            self.assertRegex(library["version"], r"\A\d+\.\d+\.\d+\Z", key)
            self.assertTrue(library["license"] and library["creator"], key)
            for style in library["styles"].values():
                self.assertIn("{name}", style["path"])
                self.assertIn(style["paint"], {"fill", "stroke"})
                self.assertIn(style["language"], {"line", "accent"})
        for concept, candidates in CONFIG["concepts"].items():
            libraries = {library for library, _ in candidates}
            self.assertGreaterEqual(len(libraries), 3, concept)
            self.assertTrue(libraries <= set(CONFIG["libraries"]), concept)

    def test_record_lists_static_mirrors_in_order(self):
        record = icon_url.icon_record(CONFIG, "phosphor", "brain", "duotone")
        self.assertEqual(
            "https://cdn.jsdelivr.net/npm/@phosphor-icons/core@2.1.1/assets/duotone/brain-duotone.svg",
            record["urls"][0],
        )
        self.assertTrue(record["urls"][1].startswith("https://unpkg.com/@phosphor-icons/core@2.1.1/"))
        for url in record["urls"] + [record["license_url"]]:
            self.assertNotIn("latest", url)
            self.assertNotRegex(url, r"api\.|/search|\?")

    def test_concept_mixes_libraries_and_filters_language(self):
        records = icon_url.concept_records(CONFIG, "dataset")
        self.assertGreaterEqual(len({r["library"] for r in records}), 3)
        accent = icon_url.concept_records(CONFIG, "dataset", "accent")
        self.assertTrue(accent)
        self.assertTrue(all(r["language"] == "accent" for r in accent))

    def test_rejects_unknown_or_unsafe_input(self):
        for args in (("nope", "brain", None), ("tabler", "../etc/passwd", None), ("tabler", "brain", "bold")):
            with self.assertRaises(ValueError):
                icon_url.icon_record(CONFIG, *args)
        with self.assertRaises(ValueError):
            icon_url.concept_records(CONFIG, "not-a-concept")

    def test_cli_prints_urls_without_network(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(0, icon_url.main(["tabler", "database", "--json"]))
        self.assertEqual("tabler", json.loads(out.getvalue())["library"])
        self.assertEqual(1, icon_url.main(["--concept", "missing"]))


if __name__ == "__main__":
    unittest.main()
