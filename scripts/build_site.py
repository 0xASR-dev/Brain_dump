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
    return "A document from the archive."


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
    return "Note"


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


def _article_from(path: Path) -> Article:
    original = path.read_text(encoding="utf-8")
    metadata, body = _front_matter(original)
    title = _title_from(path.name, body, metadata)
    heading = re.compile(r"^\s*#\s+.+?\s*#*\s*(?:\r?\n|$)")
    article_body = heading.sub("", body, count=1)
    rendered = markdown.markdown(article_body, extensions=MARKDOWN_EXTENSIONS)
    word_count = len(re.findall(r"\b[\w'-]+\b", re.sub(r"<[^>]+>", " ", article_body)))
    slug = metadata.get("slug") or _slug_from(path.name)
    return Article(
        source=path,
        slug=slug,
        title=title,
        description=_description_from(body, metadata),
        category=_category_from(path.name, metadata),
        date=_date_from(path, metadata),
        body=rendered,
        reading_minutes=max(1, (word_count + 219) // 220),
    )


def _date_label(date: datetime | None) -> str:
    return date.strftime("%b %d, %Y") if date else "Date not set"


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
        f'<article class="archive-card" data-card data-category="{category}" '
        f'data-search="{html.escape((article.title + " " + article.description + " " + article.category).lower(), quote=True)}" '
        f'style="--card-index: {index % 4}">'
        f'<a class="archive-card__link" href="{href}">'
        '<span class="archive-card__art" aria-hidden="true"><span></span></span>'
        f'<span class="archive-card__meta"><span>{category}</span><time>{date}</time></span>'
        f'<h3>{title}</h3><p>{description}</p>'
        f'<span class="archive-card__read">{article.reading_minutes} min read <span aria-hidden="true">↗</span></span>'
        "</a></article>"
    )


def _render_feature(article: Article, index: int, *, base: str) -> str:
    title = html.escape(article.title)
    description = html.escape(article.description)
    category = html.escape(article.category)
    date = html.escape(_date_label(article.date))
    href = html.escape(base + _article_href(article), quote=True)
    return (
        f'<article class="feature-slide" data-slide{" hidden" if index else ""}>'
        '<div class="feature-slide__art" aria-hidden="true"><span></span><i></i></div>'
        '<div class="feature-slide__copy">'
        f'<p class="eyebrow">{category}<span aria-hidden="true"> / </span>{date}</p>'
        f'<h3><a href="{href}">{title}</a></h3>'
        f'<p>{description}</p>'
        f'<a class="text-link" href="{href}">Read the note <span aria-hidden="true">↗</span></a>'
        "</div></article>"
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
    category_items = "".join(
        f'<a class="subject-link" href="#archive" data-filter-category="{html.escape(category, quote=True)}">'
        f'{html.escape(category)}<span>{sum(item.category == category for item in articles):02}</span></a>'
        for category in categories
    )
    marquee_items = "".join(
        f'<span>{html.escape(category)}</span><i aria-hidden="true">·</i>' for category in categories
    )
    cards = "".join(_render_card(article, index, base="./") for index, article in enumerate(articles))
    features = "".join(_render_feature(article, index, base="./") for index, article in enumerate(articles[:3]))
    latest_href = "./" + _article_href(articles[0]) if articles else "#archive"
    latest_label = html.escape(articles[0].title) if articles else "Browse the archive"
    archive_empty = (
        '<p class="empty-state" data-empty>No Markdown documents found yet.</p>'
        if not articles
        else '<p class="empty-state" data-empty hidden>No notes match that search. Try another term.</p>'
    )
    index_html = index_template.substitute(
        archive_cards=cards,
        archive_empty=archive_empty,
        article_count=f"{len(articles):02}",
        category_items=category_items,
        feature_items=features,
        latest_href=html.escape(latest_href, quote=True),
        latest_label=latest_label,
        marquee_items=marquee_items or "<span>Fieldnotes</span>",
        subject_count=f"{len(categories):02}",
    )
    (output_dir / "index.html").write_text(index_html, encoding="utf-8")

    for article in articles:
        article_dir = output_dir / "articles" / article.slug
        article_dir.mkdir(parents=True, exist_ok=True)
        article_html = article_template.substitute(
            article_body=article.body,
            article_category=html.escape(article.category),
            article_date=html.escape(_date_label(article.date)),
            article_description=html.escape(article.description, quote=True),
            article_reading_minutes=article.reading_minutes,
            article_title=html.escape(article.title),
            article_word_count=f"{article.reading_minutes} min read",
        )
        (article_dir / "index.html").write_text(article_html, encoding="utf-8")

    shutil.copytree(ASSETS_SOURCE, output_dir / "assets")
    return articles


if __name__ == "__main__":
    built = build_site()
    print(f"Built {len(built)} Markdown articles into {OUTPUT}")
