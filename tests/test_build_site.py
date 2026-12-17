from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.build_site import build_site


class BuildSiteTests(unittest.TestCase):
    def test_site_uses_brain_dumps_brand_and_prompt_collection_copy(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "documents"
            output = Path(temporary) / "published"
            source.mkdir()
            (source / "work-prompt.md").write_text(
                "# Work prompt\n\nA prompt used in my work.\n",
                encoding="utf-8",
            )

            build_site(source, output)

            homepage = (output / "index.html").read_text(encoding="utf-8")
            article = (output / "articles" / "work-prompt" / "index.html").read_text(encoding="utf-8")
            self.assertIn("Brain dumps — Prompts from my work", homepage)
            self.assertIn("Prompts I've used", homepage)
            self.assertIn("All prompts", homepage)
            self.assertNotIn("Fieldnotes", homepage + article)
            self.assertIn("Work prompt — Brain dumps", article)
            self.assertIn("Brain dumps home", article)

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
            self.assertIn("article-layout", page.read_text(encoding="utf-8"))

    def test_long_articles_get_a_linked_table_of_contents(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "documents"
            output = Path(temporary) / "published"
            source.mkdir()
            (source / "long-note.md").write_text(
                "# Long note\n\n"
                "## First chapter\n\nSome text.\n\n"
                "### A detail\n\nMore text.\n\n"
                "## Second chapter\n\nSome text.\n\n"
                "## Third chapter\n\nSome text.\n",
                encoding="utf-8",
            )

            build_site(source, output)

            page = (output / "articles" / "long-note" / "index.html").read_text(encoding="utf-8")
            self.assertIn('class="article-layout article-layout--toc"', page)
            self.assertIn('href="#first-chapter"', page)
            self.assertIn('id="first-chapter"', page)

    def test_long_numbered_outlines_become_navigable_sections(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "documents"
            output = Path(temporary) / "published"
            source.mkdir()
            (source / "outline.md").write_text(
                "Introductory note.\n\n"
                "1. First section\n\nFirst section text.\n\n"
                "2. Second section\n\nSecond section text.\n\n"
                "3. Third section\n\nThird section text.\n\n"
                "4. Fourth section\n\nFourth section text.\n",
                encoding="utf-8",
            )

            build_site(source, output)

            page = (output / "articles" / "outline" / "index.html").read_text(encoding="utf-8")
            self.assertIn('href="#1-first-section"', page)
            self.assertIn('id="1-first-section"', page)

    def test_lead_summary_is_not_repeated_at_the_start_of_the_article(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            source = Path(temporary) / "documents"
            output = Path(temporary) / "published"
            source.mkdir()
            (source / "note.md").write_text(
                "# Note\n\nA short lead used as the description.\n\n## Details\n\nFull article text.\n",
                encoding="utf-8",
            )

            build_site(source, output)

            page = (output / "articles" / "note" / "index.html").read_text(encoding="utf-8")
            body = page.split('<article class="prose">', 1)[1].split("</article>", 1)[0]
            self.assertNotIn("A short lead used as the description.", body)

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
