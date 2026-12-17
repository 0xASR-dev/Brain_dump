from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.build_site import build_site


class BuildSiteTests(unittest.TestCase):
    def test_new_markdown_file_is_added_to_archive_and_rendered(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "documents"
            output = Path(temporary) / "published"
            source.mkdir()
            (source / "A New Idea.md").write_text(
                "# A New Idea\n\n> An introductory aside.\n\n---\n\n"
                "A useful note added after the site was set up.\n",
                encoding="utf-8",
            )

            articles = build_site(source, output)

            self.assertEqual(len(articles), 1)
            self.assertIn("A New Idea", (output / "index.html").read_text(encoding="utf-8"))
            self.assertEqual(
                articles[0].description,
                "A useful note added after the site was set up.",
            )
            article = output / "articles" / "a-new-idea" / "index.html"
            self.assertIn(
                "A useful note added after the site was set up.",
                article.read_text(encoding="utf-8"),
            )
            self.assertTrue((output / "assets" / "site.css").is_file())

    def test_front_matter_can_supply_article_metadata(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "documents"
            output = Path(temporary) / "published"
            source.mkdir()
            (source / "untitled.md").write_text(
                "---\ntitle: A Chosen Title\nslug: chosen-title\ncategory: Field Guide\n"
                "description: A hand-written summary.\ndate: 2026-12-17\n---\n\n"
                "Body text for the page.\n",
                encoding="utf-8",
            )
            (source / "new-note.md").write_text(
                "# New Note\n\nA note without a date yet.\n",
                encoding="utf-8",
            )

            articles = build_site(source, output)

            self.assertEqual([article.title for article in articles], ["A Chosen Title", "New Note"])
            page = output / "articles" / "chosen-title" / "index.html"
            self.assertIn("A hand-written summary.", page.read_text(encoding="utf-8"))

    def test_duplicate_slugs_fail_instead_of_overwriting_articles(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "documents"
            output = Path(temporary) / "published"
            source.mkdir()
            (source / "idea.md").write_text("# Idea\n", encoding="utf-8")
            (source / "idea!.md").write_text("# Another idea\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "Duplicate article slug"):
                build_site(source, output)


if __name__ == "__main__":
    unittest.main()
