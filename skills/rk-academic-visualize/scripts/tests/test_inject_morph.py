"""Unit tests for PowerPoint Morph transition injection on flipbook sequences."""

from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path


SCRIPTS_DIR = Path(__file__).resolve().parents[1]

morph_spec = importlib.util.spec_from_file_location("inject_morph", SCRIPTS_DIR / "inject-morph.py")
inject_morph = importlib.util.module_from_spec(morph_spec)
sys.modules[morph_spec.name] = inject_morph
morph_spec.loader.exec_module(inject_morph)

deck_spec = importlib.util.spec_from_file_location("test_check_deck_helper", Path(__file__).with_name("test_check_deck.py"))
deck_helper = importlib.util.module_from_spec(deck_spec)
deck_spec.loader.exec_module(deck_helper)


class InjectMorphTests(unittest.TestCase):
    def test_sequence_targets_and_xml_injection(self):
        plan = {
            "deck_type": "lecture",
            "slides": [
                {"kind": "cover", "title": "Pipeline", "section": None, "ideas": []},
                {"kind": "content", "title": "Step 1", "section": "Flow", "ideas": [],
                 "visual_only": True, "sequence": {"id": "pipe", "step": 1, "total": 3}},
                {"kind": "content", "title": "Step 2", "section": "Flow", "ideas": [],
                 "visual_only": True, "sequence": {"id": "pipe", "step": 2, "total": 3}},
                {"kind": "content", "title": "Step 3", "section": "Flow", "ideas": [],
                 "visual_only": True, "sequence": {"id": "pipe", "step": 3, "total": 3}},
                {"kind": "conclusion", "title": "Summary", "section": "Flow", "ideas": ["Clean morph"]},
            ],
        }
        self.assertEqual({3, 4}, inject_morph.sequence_target_indices(plan))

        with tempfile.TemporaryDirectory() as directory:
            inp = Path(directory) / "in.pptx"
            out = Path(directory) / "out.pptx"
            inp.write_bytes(deck_helper.make_pptx(plan))
            count = inject_morph.inject_morph(inp, out, {3, 4}, duration_ms=800)
            self.assertEqual(2, count)

            with zipfile.ZipFile(out) as zf:
                s2 = ET.fromstring(zf.read("ppt/slides/slide2.xml"))
                s3 = ET.fromstring(zf.read("ppt/slides/slide3.xml"))
                s4 = ET.fromstring(zf.read("ppt/slides/slide4.xml"))

            self.assertFalse(any(e.tag.endswith("morph") for e in s2.iter()))
            self.assertTrue(any(e.tag.endswith("morph") for e in s3.iter()))
            self.assertTrue(any(e.tag.endswith("fade") for e in s3.iter()))
            self.assertTrue(any(e.tag.endswith("morph") for e in s4.iter()))

            # Output deck must still pass check-deck validation cleanly
            slides, errors = deck_helper.check_deck.inspect_pptx(out)
            self.assertEqual([], errors)
            self.assertEqual([], deck_helper.check_deck.compare_deck(plan, slides))


if __name__ == "__main__":
    unittest.main()
