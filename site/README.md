# Brain dumps

Brain dumps is a personal collection of prompts used in my work. The site copy describes that collection and its Markdown source files rather than presenting it as a general writing blog.

The site is generated from every top-level Markdown file in the repository. New or updated Markdown files are included automatically the next time the Pages workflow runs; article pages and the archive index are generated together.

The interface uses a restrained editorial type scale: 12.8px labels, 16px UI/body text, a 1.25 modular size ratio, and a 17px long-form reading size. Body text stays comfortably readable and article columns are kept to a measured line length. Cabinet Grotesk is self-hosted from Fontshare under its free-font license for consistent, fast-loading typography.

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

The archive uses the structural ideas of filterable component galleries and reading progress controls as inspiration, implemented as native HTML, CSS, and JavaScript for this static site. It does not import paid Framer Marketplace or 21st.dev component code.

The site is static and needs no server at runtime. Visitors receive generated HTML pages; Markdown changes become visible after the GitHub Actions deployment completes.
