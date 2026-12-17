from __future__ import annotations

import html
import re
import shutil
import subprocess
import sys
import unicodedata
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from string import Template

import markdown


ROOT = Path(__file__).resolve().parents[1]
SITE_SOURCE = ROOT / "site"
ASSETS_SOURCE = SITE_SOURCE / "assets"
TEMPLATES_SOURCE = SITE_SOURCE / "templates"
OUTPUT = ROOT / "_site"
MARKDOWN_EXTENSIONS = ["fenced_code", "tables", "sane_lists"]


@dataclass(frozen=True)
class Article:
    source: Path
    slug: str
    title: str
    description: str
    category: str
    date: datetime | None
    body: str
    table_of_contents: str
    reading_minutes: int


def _front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        return {}, text

    end = text.find("\n---", 4)
    if end == -1:
        return {}, text

    metadata: dict[str, str] = {}
    for line in text[4:end].splitlines():
        key, separator, value = line.partition(":")
        if separator:
            metadata[key.strip().lower()] = value.strip().strip("\"'")
    return metadata, text[end + 4 :].lstrip("\r\n")


def _title_from(filename: str, body: str, metadata: dict[str, str]) -> str:
    if metadata.get("title"):
        return metadata["title"]

    for line in body.splitlines():
        heading = re.match(r"^\s*#\s+(.+?)\s*#*\s*$", line)
        if heading:
            return re.sub(r"[*_`]", "", heading.group(1)).strip()

    words = Path(filename).stem.replace("_", " ").replace("-", " ").split()
    return " ".join(word.capitalize() for word in words)


def _description_from(body: str, metadata: dict[str, str]) -> str:
    if metadata.get("description"):
        return metadata["description"]

    for paragraph in re.split(r"\n\s*\n", body):
        candidate = paragraph.strip()
        if (
            not candidate
            or candidate.startswith(("#", "```", "~~~", ">", "|", "<"))
            or re.match(r"^\s*[-*+]\s", candidate)
            or re.fullmatch(r"\s*(?:-{3,}|\*{3,}|_{3,})\s*", candidate)
        ):
            continue
        plain = re.sub(r"!\[.*?\]\(.*?\)|\[([^\]]+)\]\(.*?\)", r"\1", candidate)
        plain = re.sub(r"[`*_~]", "", plain)
        plain = re.sub(r"\s+", " ", plain).strip()
        if plain:
            return plain if len(plain) <= 190 else plain[:187].rsplit(" ", 1)[0] + "..."
    return "A prompt from this collection."


def _category_from(filename: str, metadata: dict[str, str]) -> str:
    if metadata.get("category"):
        return metadata["category"]

    stem = Path(filename).stem.lower().replace("_", "-")
    if "prompt" in stem:
        return "Prompt"
    if "animation" in stem or "motion" in stem:
        return "Motion"
    if "plan" in stem:
        return "Plan"
    if "guide" in stem or "skills" in stem:
        return "Guide"
    return "Prompt"


def _date_from(path: Path, metadata: dict[str, str]) -> datetime | None:
    value = metadata.get("date")
    if value:
        try:
            return datetime.fromisoformat(value.replace("Z", "+00:00"))
        except ValueError as error:
            raise ValueError(f"Invalid date in front matter for {path.name}: {value}") from error

    if not path.resolve().is_relative_to(ROOT):
        return None

    try:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%cI", "--", str(path)],
            cwd=path.parent,
            check=True,
            capture_output=True,
            text=True,
        )
    except (FileNotFoundError, subprocess.CalledProcessError):
        return None

    value = result.stdout.strip()
    return datetime.fromisoformat(value) if value else None


def _slug_from(filename: str) -> str:
    stem = unicodedata.normalize("NFKD", Path(filename).stem)
    ascii_stem = stem.encode("ascii", "ignore").decode("ascii").lower()
    slug = re.sub(r"[^a-z0-9]+", "-", ascii_stem).strip("-")
    return slug or "article"


def _promote_numbered_sections(text: str) -> str:
    lines = text.splitlines()
    pattern = re.compile(r"^\s*(\d{1,2})\.\s+(.+?)\s*$")
    selected: dict[int, str] = {}
    expected = 1

    for index, line in enumerate(lines):
        match = pattern.match(line)
        if not match or int(match.group(1)) != expected:
            continue
        selected[index] = f"## {match.group(1)}. {match.group(2)}"
        expected += 1

    if expected < 5:
        return text

    for index, heading in selected.items():
        lines[index] = heading
    return "\n".join(lines)


def _article_from(path: Path) -> Article:
    original = path.read_text(encoding="utf-8")
    metadata, body = _front_matter(original)
    title = _title_from(path.name, body, metadata)
    heading = re.compile(r"^\s*#\s+.+?\s*#*\s*(?:\r?\n|$)")
    article_body = heading.sub("", body, count=1)
    description = _description_from(body, metadata)
    if "description" not in metadata:
        lead = re.match(r"\s*(.+?)(?:\n\s*\n|\Z)", article_body, flags=re.DOTALL)
        if lead:
            lead_text = re.sub(r"[`*_~]", "", lead.group(1))
            lead_text = re.sub(r"\s+", " ", lead_text).strip()
            if lead_text == description:
                article_body = article_body[lead.end() :].lstrip()
    article_body = _promote_numbered_sections(article_body)
    renderer = markdown.Markdown(
        extensions=[*MARKDOWN_EXTENSIONS, "toc"],
        extension_configs={"toc": {"toc_depth": "2-3"}},
    )
    rendered = renderer.convert(article_body)
    heading_count = len(re.findall(r"^#{2,3}\s", article_body, flags=re.MULTILINE))
    table_of_contents = (
        f'<details class="article-toc"><summary>On this page</summary>{renderer.toc}</details>'
        if heading_count >= 4
        else ""
    )
    word_count = len(re.findall(r"\b[\w'-]+\b", re.sub(r"<[^>]+>", " ", article_body)))
    slug = metadata.get("slug") or _slug_from(path.name)
    return Article(
        source=path,
        slug=slug,
        title=title,
        description=description,
        category=_category_from(path.name, metadata),
        date=_date_from(path, metadata),
        body=rendered,
        table_of_contents=table_of_contents,
        reading_minutes=max(1, (word_count + 219) // 220),
    )


def _date_label(date: datetime | None) -> str:
    return date.strftime("%b %d, %Y") if date else "Date not set"


def _date_iso(date: datetime | None) -> str:
    return date.date().isoformat() if date else ""


def _sort_timestamp(date: datetime | None) -> float:
    if date is None:
        return float("-inf")
    if date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    return date.timestamp()


def _article_href(article: Article) -> str:
    return f"articles/{article.slug}/"


def _render_card(article: Article, index: int, *, base: str) -> str:
    title = html.escape(article.title)
    description = html.escape(article.description)
    category = html.escape(article.category)
    date = html.escape(_date_label(article.date))
    href = html.escape(base + _article_href(article), quote=True)
    return (
        f'<article class="archive-entry" data-card data-category="{category}" '
        f'data-search="{html.escape((article.title + " " + article.description + " " + article.category).lower(), quote=True)}" '
        f'style="--entry-index: {index}">'
        f'<a class="archive-entry__link" href="{href}">'
        f'<span class="archive-entry__index" aria-hidden="true">{index + 1:02}</span>'
        '<span class="archive-entry__content">'
        f'<span class="archive-entry__meta"><span>{category}</span><time datetime="{_date_iso(article.date)}">{date}</time></span>'
        f'<span class="archive-entry__title">{title}</span>'
        f'<span class="archive-entry__description">{description}</span>'
        "</span>"
        f'<span class="archive-entry__reading">{article.reading_minutes} min read</span>'
        '<span class="archive-entry__arrow" aria-hidden="true">↗</span>'
        "</a></article>"
    )


def _render_filters(categories: list[str], articles: list[Article]) -> str:
    filters = [
        '<button class="filter-link is-active" type="button" data-filter-category="" aria-pressed="true">All prompts</button>'
    ]
    for category in categories:
        count = sum(article.category == category for article in articles)
        value = html.escape(category, quote=True)
        label = html.escape(category)
        filters.append(
            f'<button class="filter-link" type="button" data-filter-category="{value}" aria-pressed="false">'
            f"{label}<span>{count:02}</span></button>"
        )
    return "".join(filters)


def _article_navigation(article: Article, articles: list[Article]) -> str:
    index = articles.index(article)
    newer = articles[index - 1] if index > 0 else None
    older = articles[index + 1] if index + 1 < len(articles) else None

    links: list[str] = []
    if older:
        href = html.escape("../../" + _article_href(older), quote=True)
        links.append(
            f'<a class="article-neighbor" href="{href}"><span>Older prompt</span>'
            f"<strong>{html.escape(older.title)}</strong></a>"
        )
    else:
        links.append('<span class="article-neighbor article-neighbor--empty"></span>')
    if newer:
        href = html.escape("../../" + _article_href(newer), quote=True)
        links.append(
            f'<a class="article-neighbor article-neighbor--newer" href="{href}"><span>Newer prompt</span>'
            f"<strong>{html.escape(newer.title)}</strong></a>"
        )
    else:
        links.append('<span class="article-neighbor article-neighbor--empty"></span>')
    return (
        '<nav class="article-neighbors" aria-label="More prompts">'
        + "".join(links)
        + "</nav>"
    )


def _templates() -> tuple[Template, Template]:
    return (
        Template((TEMPLATES_SOURCE / "index.html").read_text(encoding="utf-8")),
        Template((TEMPLATES_SOURCE / "article.html").read_text(encoding="utf-8")),
    )


def build_site(source_dir: Path = ROOT, output_dir: Path = OUTPUT) -> list[Article]:
    source_path = source_dir.resolve()
    resolved_output = output_dir.resolve()
    if output_dir.is_symlink():
        raise ValueError(f"Refusing to replace a symlink: {output_dir}")
    if resolved_output == ROOT or ROOT.is_relative_to(resolved_output):
        raise ValueError(f"Refusing to replace the repository or one of its parents: {output_dir}")
    overlaps_source = (
        resolved_output == source_path
        or resolved_output.is_relative_to(source_path)
        or source_path.is_relative_to(resolved_output)
    )
    if overlaps_source and not (source_path == ROOT and resolved_output == OUTPUT):
        raise ValueError(f"Output directory must not overlap Markdown sources: {output_dir}")

    articles: list[Article] = []
    used_slugs: set[str] = set()
    for path in source_dir.glob("*.md"):
        article = _article_from(path)
        if article.slug in used_slugs:
            raise ValueError(f"Duplicate article slug '{article.slug}' from {path.name}")
        used_slugs.add(article.slug)
        articles.append(article)

    articles.sort(key=lambda item: item.title.casefold())
    articles.sort(key=lambda item: _sort_timestamp(item.date), reverse=True)
    index_template, article_template = _templates()
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True)

    categories = sorted({article.category for article in articles}, key=str.casefold)
    category_filters = _render_filters(categories, articles)
    cards = "".join(_render_card(article, index, base="./") for index, article in enumerate(articles))
    latest_href = "./" + _article_href(articles[0]) if articles else "#archive"
    archive_empty = (
        '<p class="empty-state" data-empty>No prompts have been added yet.</p>'
        if not articles
        else '<p class="empty-state" data-empty hidden>No prompts match. Try another search or topic.</p>'
    )
    index_html = index_template.substitute(
        archive_cards=cards,
        archive_empty=archive_empty,
        article_count=f"{len(articles):02}",
        category_filters=category_filters,
        latest_href=html.escape(latest_href, quote=True),
    )
    (output_dir / "index.html").write_text(index_html, encoding="utf-8")

    for article in articles:
        article_dir = output_dir / "articles" / article.slug
        article_dir.mkdir(parents=True, exist_ok=True)
        article_html = article_template.substitute(
            article_layout_class=(
                "article-layout article-layout--toc" if article.table_of_contents else "article-layout"
            ),
            article_body=article.body,
            article_category=html.escape(article.category),
            article_date=html.escape(_date_label(article.date)),
            article_description=html.escape(article.description, quote=True),
            article_navigation=_article_navigation(article, articles),
            article_table_of_contents=article.table_of_contents,
            article_title=html.escape(article.title),
            article_word_count=f"{article.reading_minutes} min read",
        )
        (article_dir / "index.html").write_text(article_html, encoding="utf-8")

    shutil.copytree(ASSETS_SOURCE, output_dir / "assets")
    return articles


if __name__ == "__main__":
    built = build_site()
    print(f"Built {len(built)} Markdown articles into {OUTPUT}")
