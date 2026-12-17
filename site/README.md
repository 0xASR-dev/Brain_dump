# Fieldnotes site

The site is generated from every top-level Markdown file in the repository. New or updated Markdown files are included automatically the next time the Pages workflow runs; article pages and the archive index are generated together.

## Preview locally

```powershell
python -m pip install -r requirements.txt
python scripts/build_site.py
python -m http.server 8000 --directory _site
```

Open `http://localhost:8000` to preview the generated site.

## Publish with GitHub Pages

Push this repository to GitHub, then select **Settings → Pages → Build and deployment → GitHub Actions** once. The workflow deploys commits pushed to `main` or `master`; use **Actions → Build and deploy GitHub Pages → Run workflow** for a manual deployment.

All top-level Markdown documents are published as public pages. Optional YAML front matter supports `title`, `description`, `category`, `date`, and `slug`. Existing files without front matter use their first H1, an excerpt from the document, and the last Git commit date.

The site is static and needs no server at runtime. Visitors receive generated HTML pages; Markdown changes become visible after the GitHub Actions deployment completes.
