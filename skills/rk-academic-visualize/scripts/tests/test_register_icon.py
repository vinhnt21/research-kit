"""Contracts for offline icon registration and cross-library harmonizing."""

import hashlib
import importlib.util
import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


HERE = Path(__file__).resolve().parents[1]


def load(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


register = load("register_icon", "register-icon.py")
sanitizer = load("sanitize_svg_for_register", "sanitize-svg.py")
checker = load("check_visual_plan_for_register", "check-visual-plan.py")
NS = "{http://www.w3.org/2000/svg}"

TABLER = b"""<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none"
 stroke="currentColor" stroke-width="2" class="icon icon-tabler"><path stroke="none" d="M0 0h24v24H0z" fill="none"/>
 <path d="M4 17v2a2 2 0 0 0 2 2h12"/></svg>"""
LUCIDE = b"""<!-- @license lucide-static v1.94.0 - ISC -->
<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none"
 stroke="currentColor" stroke-width="2"><path d="M3 5v14"/></svg>"""
PHOSPHOR = b"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" fill="currentColor">
<path d="M40 40h176v176H40z" opacity="0.2"/><path d="M48 48h160v160H48z"/></svg>"""
MATERIAL = b"""<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 -960 960 960">
<path d="M480-120q-151 0-255-46z"/></svg>"""


def harmonize(raw, paint, **kw):
    options = {"color": "#123B70", "paint": paint, "stroke": 1.5, "badge": None, "size": 48, "css_class": "rkv-icon"}
    options.update(kw)
    data, changes = register.harmonize(sanitizer.sanitize(raw), **options)
    return ET.fromstring(data), data, changes


class HarmonizeTests(unittest.TestCase):
    def test_stroke_icons_share_weight_and_color(self):
        for raw in (TABLER, LUCIDE):
            root, data, changes = harmonize(raw, "stroke")
            self.assertEqual("1.5", root.get("stroke-width"))
            self.assertEqual("#123B70", root.get("stroke"))
            self.assertNotIn(b"currentColor", data)
            self.assertNotIn(b"M0 0h24v24H0z", data)
            self.assertEqual(data, sanitizer.sanitize(data))
        self.assertIn("removed invisible bounding path", harmonize(TABLER, "stroke")[2])

    def test_fill_icons_keep_shape_and_gain_color(self):
        root, _, _ = harmonize(PHOSPHOR, "fill")
        self.assertEqual("#123B70", root.get("fill"))
        self.assertIsNone(root.get("stroke-width"))
        root, _, changes = harmonize(MATERIAL, "fill")
        self.assertEqual("#123B70", root.get("fill"))
        self.assertEqual("48", root.get("width"))
        self.assertTrue(any("recolored" in c for c in changes))

    def test_badge_wraps_icon_without_breaking_sanitizer(self):
        root, data, changes = harmonize(TABLER, "stroke", badge="#E6EEF8")
        self.assertEqual("0 0 100 100", root.get("viewBox"))
        self.assertEqual("#E6EEF8", root.find(NS + "rect").get("fill"))
        inner = root.find(NS + "svg")
        self.assertEqual("0 0 24 24", inner.get("viewBox"))
        self.assertEqual("#123B70", inner.get("stroke"))
        self.assertEqual(data, sanitizer.sanitize(data))

    def test_rejects_bad_colors(self):
        with self.assertRaises(ValueError):
            harmonize(TABLER, "stroke", color="navy")
        with self.assertRaises(ValueError):
            harmonize(TABLER, "stroke", badge="red")


class RegisterTests(unittest.TestCase):
    def test_register_writes_files_and_ledger_without_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            raw = base / "download.svg"
            raw.write_bytes(TABLER)
            code = register.main([
                "register", str(raw), "--library", "tabler", "--name", "database",
                "--out-dir", str(base / "assets"), "--ledger", str(base / "visual-ledger.json"),
                "--slides", "3,2", "--no-render",
            ])
            self.assertEqual(0, code)
            entry = json.loads((base / "visual-ledger.json").read_text())["assets"][0]
            self.assertEqual("tabler-database", entry["asset_id"])
            self.assertEqual([2, 3], entry["slide_numbers"])
            self.assertIn("@tabler/icons@", entry["source_url"])
            self.assertEqual("MIT", entry["license"])
            self.assertEqual(hashlib.sha256(TABLER).hexdigest(), entry["sha256"])
            sanitized = base / entry["derivatives"][0]["local_path"]
            self.assertEqual(sanitized.read_bytes(), sanitizer.sanitize(sanitized.read_bytes()))
            errors = []
            checker.check_ledger({"assets": [entry]}, base, {"tabler-database": {2, 3}}, errors)
            self.assertEqual(["Asset 'tabler-database': SVG needs one sanitized and one rendered derivative."], errors)

    def test_register_rejects_unpinned_source_and_unsafe_svg(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            raw = base / "download.svg"
            raw.write_bytes(TABLER)
            bad_url = "https://cdn.jsdelivr.net/npm/@tabler/icons@latest/icons/outline/database.svg"
            self.assertEqual(1, register.main(["register", str(raw), "--library", "tabler", "--name", "database",
                                               "--source-url", bad_url, "--out-dir", str(base), "--no-render"]))
            raw.write_bytes(b'<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>')
            self.assertEqual(1, register.main(["register", str(raw), "--library", "tabler", "--name", "database",
                                               "--out-dir", str(base), "--no-render"]))

    def test_contact_sheet_is_sanitized(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            icons = []
            for index, raw in enumerate((TABLER, PHOSPHOR, MATERIAL)):
                path = base / f"icon{index}.svg"
                path.write_bytes(harmonize(raw, "stroke" if raw is TABLER else "fill")[1])
                icons.append(str(path))
            self.assertEqual(0, register.main(["sheet", str(base / "sheet.svg"), *icons]))
            data = (base / "sheet.svg").read_bytes()
            self.assertEqual(data, sanitizer.sanitize(data))
            self.assertEqual(3, len(ET.fromstring(data).findall(NS + "svg")))


if __name__ == "__main__":
    unittest.main()
