"""Tests for build-page.py and check-page.py."""

import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1]
EXAMPLE = SCRIPTS.parent / "assets" / "example"


def load(name):
    spec = importlib.util.spec_from_file_location(name.replace("-", "_"), SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


builder, checker = load("build-page"), load("check-page")
PARTS = "".join(f'<section data-part="{p}"><h2>Part {p}</h2><p>Text.</p></section>' for p in checker.PARTS)
CONTENT = f"<h1>A claim</h1>{PARTS}"
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10" role="img" aria-label="Flow">'
       '<defs><marker id="head"/></defs><path marker-end="url(#head)" d="M0 0H9"/></svg>')


def build(content=CONTENT, figures=Path("."), **options):
    return builder.build(content, lang=options.pop("lang", "en"), figures=figures, **options)


class BuildTests(unittest.TestCase):
    def test_minimal_page_passes_with_floating_contents(self):
        page = build()
        result = checker.check(page)
        self.assertEqual([], result["errors"])
        self.assertIn('popovertarget="toc"', page)
        self.assertIn('href="#part-summary"', page)

    @unittest.skipUnless(shutil.which("pandoc"), "pandoc not installed")
    def test_example_passes_without_warnings(self):
        page = build((EXAMPLE / "content.html").read_text(encoding="utf-8"), EXAMPLE / "figures",
                     script=(EXAMPLE / "labs.js").read_text(encoding="utf-8"))
        result = checker.check(page)
        self.assertEqual(([], []), (result["errors"], result["warnings"]))
        self.assertIn("<math", page)

    def test_repeated_marker_ids_are_scoped_per_figure(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ("one", "two"):
                Path(folder, f"{name}.svg").write_text(SVG, encoding="utf-8")
            page = build(CONTENT + '<figure data-figure="one">First.</figure><figure data-figure="two">Second.</figure>',
                         Path(folder))
        self.assertIn("url(#one--head)", page)
        self.assertIn('id="two--head"', page)
        self.assertEqual([], checker.check(page)["errors"])

    def test_unsafe_or_missing_figure_is_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            Path(folder, "bad.svg").write_text(SVG.replace("<defs>", "<script>1</script><defs>"), encoding="utf-8")
            for name in ("bad", "absent", "../bad"):
                with self.assertRaises(builder.BuildError):
                    build(CONTENT + f'<figure data-figure="{name}">Caption.</figure>', Path(folder))

    def test_vietnamese_ids_labels_and_literal_dollar(self):
        page = build(CONTENT + "<h2>Đánh giá mô hình</h2><h2>Đánh giá mô hình</h2><p>Giá \\$5.</p>", lang="vi")
        self.assertIn('id="danh-gia-mo-hinh"', page)
        self.assertIn('id="danh-gia-mo-hinh-2"', page)
        self.assertIn("Mục lục", page)
        self.assertIn("Giá $5.", page)

    def test_unknown_language_needs_labels(self):
        with self.assertRaises(builder.BuildError):
            build(lang="fr")
        self.assertIn("Sommaire", build(lang="fr", labels=("Sommaire", "Thème")))

    def test_code_is_not_read_as_math(self):
        page = build(CONTENT + "<pre><code>echo $HOME $PATH</code></pre>")
        self.assertIn("echo $HOME $PATH", page)


class CheckTests(unittest.TestCase):
    def assert_error(self, page, text):
        errors = checker.check(page)["errors"]
        self.assertTrue(any(text in error for error in errors), errors)

    def test_question_is_an_error_unless_marked(self):
        self.assert_error(build(CONTENT + "<p>Why does it work?</p>"), "direct question")
        self.assert_error(build(CONTENT + "<div>Why does it work?</div>"), "direct question")
        page = build(CONTENT + "<p data-prose-ok>Item 3: How do you feel?</p>")
        self.assertEqual([], checker.check(page)["errors"])

    def test_missing_part_broken_link_and_external_resource(self):
        self.assert_error(build(CONTENT.replace('data-part="limits"', "")), 'data-part="limits"')
        self.assert_error(build(CONTENT + '<p><a href="#nowhere">x</a></p>'), "broken link")
        self.assert_error(build(CONTENT + '<img src="https://example.org/a.png" alt="x">'), "external resource")

    def test_contents_button_is_required(self):
        self.assert_error(build().replace('popovertarget="toc"', ""), "contents button")

    def test_control_needs_label_and_figure_needs_name(self):
        self.assert_error(build(CONTENT + '<input type="range" id="r">'), "no label")
        self.assert_error(build(CONTENT + '<figure id="f"><svg viewBox="0 0 1 1"></svg><figcaption>C</figcaption></figure>'),
                          "aria-label")

    def test_icon_credit_in_caption_is_an_error(self):
        self.assert_error(build(CONTENT + '<figure id="f"><svg viewBox="0 0 1 1" aria-label="x"></svg>'
                                          "<figcaption>Icons: Tabler, MIT</figcaption></figure>"), "icon credit")


if __name__ == "__main__":
    unittest.main()
