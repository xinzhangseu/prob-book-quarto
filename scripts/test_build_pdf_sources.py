"""Regression checks for merging independently rendered book sections."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import build_pdf_sources as book


class BookSourcesTest(unittest.TestCase):
    def test_shift_preserves_callouts_and_code(self):
        text = "## Topic\n::: {.callout-note}\n## Note\n:::: {.nested}\n### Title\n::::\n:::\n```md\n## Code\n```\n### Detail\n"
        shifted = book.shift_headings(text, 1)
        self.assertTrue(shifted.startswith("### Topic\n"))
        self.assertIn("## Note\n", shifted)
        self.assertIn("### Title\n", shifted)
        self.assertIn("```md\n## Code\n```", shifted)
        self.assertTrue(shifted.endswith("#### Detail\n"))
        self.assertEqual(book.shift_headings(shifted, -1), text)

    def test_rebase_keeps_links_and_images_valid(self):
        text = "![Figure](../assets/a.svg) [Page](02.qmd#topic) [Web](https://example.com/a) [Anchor](#topic)"
        result = book.rebase_links(text, Path("/book/chapter/P1"), Path("/book/pdf-merged"))
        self.assertEqual(result, "![Figure](../chapter/assets/a.svg) [Page](../chapter/P1/02.qmd#topic) [Web](https://example.com/a) [Anchor](#topic)")

    def test_merge_removes_html_metadata_and_restores_levels(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "01.qmd"
            path.write_text("---\nnumber-sections: false\n---\n\n# Topic {#sec-topic .unnumbered .book-section}\n\n## Detail\n\n::: {.callout-note}\n## Note\nText\n:::\n")
            with patch.object(book, "OUTPUT_DIR", Path(directory)):
                result = book.section_for_pdf(path)
            self.assertEqual(result, "## Topic {#sec-topic}\n\n### Detail\n\n::: {.callout-note}\n## Note\nText\n:::\n")

    def test_review_does_not_add_a_pdf_section(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "review.qmd"
            path.write_text("# Review {.unnumbered .book-review}\n\n## Summary {.unnumbered}\n\nSummary text.\n")
            with patch.object(book, "OUTPUT_DIR", Path(directory)):
                result = book.section_for_pdf(path)
            self.assertEqual(result, "## Summary {.unnumbered}\n\nSummary text.\n")

    def test_groups_follow_the_config_order(self):
        chapters = ["index.qmd", "chapter/P1.qmd", "chapter/P1/02.qmd", "chapter/P1/01.qmd", "chapter/P1/review.qmd", "chapter/chap1.qmd", "chapter/chapter2/01.qmd"]
        groups, parents = book.discover_groups(chapters)
        self.assertEqual(groups["P1"]["sections"], chapters[2:5])
        self.assertEqual(parents, {"chapter/P1.qmd": "P1", "chapter/chap1.qmd": "chapter2"})


if __name__ == "__main__":
    unittest.main()
