"""Contracts for the declarative-prose checker."""

import importlib.util
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "check-prose.py"
spec = importlib.util.spec_from_file_location("check_prose", SCRIPT)
prose = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prose)


def rules(result, level):
    return [item["rule"] for item in result[level]]


class ProseTests(unittest.TestCase):
    def test_declarative_text_passes_clean(self):
        result = prose.check("# Label quality drives the gain\n\nModel B reached the highest F1 (0.62).\n")
        self.assertEqual({"ok": True, "errors": [], "warnings": []}, result)

    def test_questions_fail_in_each_format_with_line_numbers(self):
        cases = {
            ".md": "Fine.\n\nWhy does it fail? Because of noise.\n",
            ".tex": "Fine.\n\n\\section{Why does it fail?}\n",
            ".html": "<p>Fine.</p>\n\n<p>Vậy vì sao mô hình sai?</p>\n",
        }
        for suffix, text in cases.items():
            result = prose.check(text, suffix)
            self.assertFalse(result["ok"], suffix)
            self.assertEqual(3, result["errors"][0]["line"], suffix)

    def test_non_prose_question_marks_are_ignored(self):
        text = ("See https://example.org/a?id=1 and `x ? y : z`.\n\n```c\na ? b : c;\n```\n\n"
                "> Reviewer: why this split?\n\nItem 1: How often do you read? <!-- prose-ok -->\n\n$p(x?)$ holds.\n")
        self.assertTrue(prose.check(text)["ok"])
        tex = "Text. % why?\n\\begin{equation}\na?\n\\end{equation}\n"
        self.assertTrue(prose.check(tex, ".tex")["ok"])

    def test_multiline_html_keeps_line_numbers(self):
        result = prose.check("<style>\na{}\n</style>\n<h2>\nTitle\n</h2>\n<p>Really?</p>\n", ".html")
        self.assertEqual([7], [e["line"] for e in result["errors"]])

    def test_question_shaped_headings_warn(self):
        self.assertIn("question-heading", rules(prose.check("## Why labels matter\n"), "warnings"))
        self.assertIn("question-heading", rules(prose.check("## Vì sao cần nhãn\n"), "warnings"))

    def test_style_warnings_do_not_fail(self):
        text = ("It is worth noting that we performed an evaluation of the model. This shows a gain.\n\n"
                + " ".join(["word"] * 40) + ".\n")
        result = prose.check(text)
        self.assertTrue(result["ok"])
        self.assertEqual({"filler", "noun-heavy", "bare-this", "long-sentence"}, set(rules(result, "warnings")))

    def test_vietnamese_sentences_get_a_syllable_limit(self):
        sentence = "Chúng tôi huấn luyện mô hình trên dữ liệu " + " ".join(["mới"] * 28) + "."
        self.assertEqual([], prose.check(sentence)["warnings"])

    def test_cli_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "a.md"
            path.write_text("Does it work?\n", encoding="utf-8")
            self.assertEqual(1, prose.main([str(path)]))
            path.write_text("It works.\n", encoding="utf-8")
            self.assertEqual(0, prose.main([str(path)]))
            self.assertEqual(2, prose.main([str(Path(tmp) / "missing.md")]))


if __name__ == "__main__":
    unittest.main()
