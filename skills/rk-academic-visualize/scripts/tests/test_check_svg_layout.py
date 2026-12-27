"""Contracts for the SVG crowding checker."""

import importlib.util
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "check-svg-layout.py"
spec = importlib.util.spec_from_file_location("check_svg_layout", SCRIPT)
layout = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = layout
spec.loader.exec_module(layout)

HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 300"><defs>'
        '<marker id="h" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
        '<path d="M0,0 L8,4 L0,8z"/></marker></defs><rect width="900" height="300" fill="#fff"/>')


def run(body, **kw):
    options = {"min_gap": None, "arrow_min": None, "min_words": 15}
    options.update(kw)
    return layout.check(ET.fromstring(HEAD + body + "</svg>"), **options)


CARD_A = '<rect id="a" x="40" y="100" width="200" height="100" fill="#E6EEF8"/>'
CARD_B = '<rect id="b" x="340" y="100" width="200" height="100" fill="#E6EEF8"/>'
ARROW = '<line id="ab" x1="240" y1="150" x2="340" y2="150" stroke="#123B70" marker-end="url(#h)"/>'


class SvgLayoutTests(unittest.TestCase):
    def test_clean_icon_led_figure_passes(self):
        result = run(CARD_A + CARD_B + ARROW
                     + '<svg class="rkv-icon" x="116" y="112" width="48" height="48" viewBox="0 0 24 24"><path d="M4 4h16v16H4z"/></svg>'
                     + '<text x="140" y="185" font-size="18" text-anchor="middle">Dataset</text>'
                     + '<text x="290" y="135" font-size="14" text-anchor="middle">train</text>')
        self.assertTrue(result["ok"], result)
        self.assertEqual([], result["warnings"])
        self.assertEqual(1, result["stats"]["icons"])

    def test_close_and_overlapping_blocks_fail(self):
        close = run(CARD_A + '<rect id="b" x="246" y="100" width="200" height="100" fill="#eee"/>')
        self.assertTrue(any("too close" in e for e in close["errors"]))
        overlap = run(CARD_A + '<rect id="b" x="200" y="120" width="200" height="100" fill="#eee"/>')
        self.assertTrue(any("overlap" in e for e in overlap["errors"]))

    def test_nested_container_and_transform_are_understood(self):
        result = run('<rect id="panel" x="20" y="20" width="600" height="260" fill="none" stroke="#999"/>'
                     '<g transform="translate(300 0)">' + CARD_A + '</g>' + CARD_A.replace('id="a"', 'id="a2"'))
        self.assertTrue(result["ok"], result)

    def test_short_arrow_and_buried_tip_fail(self):
        short = run(CARD_A + '<rect id="b" x="262" y="100" width="200" height="100" fill="#eee"/>'
                    '<line id="ab" x1="240" y1="150" x2="262" y2="150" stroke="#000" marker-end="url(#h)"/>')
        self.assertTrue(any("too short" in e for e in short["errors"]))
        buried = run(CARD_B + '<path id="deep" d="M440 10 V 150" stroke="#000" marker-end="url(#h)"/>')
        self.assertTrue(any("ends inside b" in e for e in buried["errors"]))

    def test_two_headed_arrow_needs_more_room(self):
        body = '<line id="x" x1="100" y1="20" x2="130" y2="20" stroke="#000" marker-start="url(#h)" marker-end="url(#h)"/>'
        self.assertFalse(run(body)["ok"])
        self.assertTrue(run(body.replace('marker-start="url(#h)" ', ""))["ok"])

    def test_text_overflow_and_label_on_wire(self):
        result = run(CARD_A + '<text x="140" y="155" font-size="18" text-anchor="middle">'
                     'A very long label that cannot fit in this card</text>')
        self.assertTrue(any("overflow" in e for e in result["errors"]))
        result = run(CARD_A + CARD_B + ARROW + '<text x="270" y="155" font-size="14">on wire</text>')
        self.assertTrue(any("crosses label" in w for w in result["warnings"]))

    def test_text_only_figure_warns_but_passes(self):
        words = " ".join(["word"] * 16)
        result = run(f'<text x="20" y="40" font-size="14">{words}</text>')
        self.assertTrue(result["ok"])
        self.assertTrue(any("no pictogram" in w for w in result["warnings"]))

    ICON = '<svg class="rkv-icon" x="{x}" y="{y}" width="{s}" height="{s}" viewBox="0 0 24 24"><path d="M4 4h16v16H4z"/></svg>'

    def flow(self, icon_b=True, label_b="Model", size=26, extra="", icon=60, cls=""):
        return (CARD_A + CARD_B.replace("/>", f' class="{cls}"/>') + ARROW + self.ICON.format(x=110, y=104, s=icon)
                + (self.ICON.format(x=410, y=104, s=icon) if icon_b else "")
                + f'<text x="140" y="190" font-size="{size}" text-anchor="middle">Dataset</text>'
                + f'<text x="440" y="190" font-size="{size}" text-anchor="middle">{label_b}</text>' + extra)

    def test_profile_accepts_icon_led_flow(self):
        for profile in ("paper", "paper-wide", "slide", "blog"):
            self.assertEqual([], run(self.flow(), profile=profile)["errors"], profile)

    def test_profile_requires_icon_unless_plain_or_chart(self):
        self.assertTrue(any("no pictogram" in e for e in run(self.flow(icon_b=False), profile="blog")["errors"]))
        self.assertTrue(run(self.flow(icon_b=False, cls="rkv-plain"), profile="blog")["ok"])
        self.assertTrue(run(self.flow(icon_b=False), profile="blog", chart=True)["ok"])
        self.assertTrue(run(self.flow(icon_b=False))["ok"], "rules apply only with a profile")

    def test_profile_checks_final_size(self):
        self.assertTrue(any("below 7 pt" in e for e in run(self.flow(size=20), profile="paper")["errors"]))
        self.assertTrue(run(self.flow(size=20), profile="paper", final_width=layout.parse_width("183mm"))["ok"])
        self.assertTrue(any("icon" in e and "minimum" in e for e in run(self.flow(icon=20), profile="paper")["errors"]))

    def test_profile_limits_words_with_vietnamese_allowance(self):
        words = '<text x="20" y="40" font-size="15">{}</text>'
        english = run(self.flow(extra=words.format(" ".join(["word"] * 40))), profile="slide")
        self.assertTrue(any("budget of 35" in e for e in english["errors"]))
        vietnamese = run(self.flow(extra=words.format(" ".join(["dữ"] * 40))), profile="slide")
        self.assertFalse(any("budget" in e for e in vietnamese["errors"]))

    def test_profile_rejects_drawn_icon_credit(self):
        result = run(self.flow(extra='<text x="20" y="40" font-size="26">Icons: Tabler, MIT</text>'), profile="blog")
        self.assertTrue(any("icon credit" in e for e in result["errors"]))

    def test_profile_warns_about_unpainted_icon(self):
        bare = run(self.flow(), profile="blog")
        self.assertTrue(any("solid black" in w for w in bare["warnings"]))
        painted = run(self.flow().replace('class="rkv-icon"', 'class="rkv-icon" fill="none" stroke="#123B70"'), profile="blog")
        self.assertEqual([], painted["warnings"])

    def test_width_units(self):
        self.assertAlmostEqual(252.28, layout.parse_width("89mm"), places=2)
        with self.assertRaises(layout.argparse.ArgumentTypeError):
            layout.parse_width("89")

    def test_path_parser_handles_relative_commands(self):
        self.assertEqual([[(10.0, 10.0), (30.0, 10.0), (30.0, 40.0)]], layout.path_points("m10 10 h20 v30"))

    def test_cli_rejects_doctype(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "x.svg"
            path.write_text('<!DOCTYPE svg [<!ENTITY a "b">]><svg xmlns="http://www.w3.org/2000/svg"/>')
            self.assertEqual(1, layout.main([str(path)]))


if __name__ == "__main__":
    unittest.main()
