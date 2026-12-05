# Pastora website

Public pages for the Pastora iPhone app (sheep farm management), published with GitHub Pages:

| Page | Source | URL | Used in App Store Connect as |
|------|--------|-----|------------------------------|
| Support | [`content/support.md`](content/support.md) | https://adriencorvasier.github.io/pastora-website/ | Support URL |
| Privacy policy | [`content/privacy.md`](content/privacy.md) | https://adriencorvasier.github.io/pastora-website/privacy/ | Privacy policy URL (App Privacy) |

The app itself lives in a separate, private repository.

## How it works

- Pages are written in Markdown, in French, under `content/`.
- [`scripts/build_site.py`](scripts/build_site.py) turns them into HTML pages in the app's colours (Moss & Stone palette, light and dark mode, readable on a phone), with the app icon from [`assets/app-icon.svg`](assets/app-icon.svg).
- The **Public pages** workflow ([`.github/workflows/pages.yml`](.github/workflows/pages.yml)) builds them and deploys to GitHub Pages.

## Publishing

1. Once: repo → Settings → Pages → *Build and deployment* → Source: **GitHub Actions**.
2. Actions → **Public pages** → Run workflow on `master`. The workflow is manual and only runs from `master`; run it again after each change to a page.

## Building locally

```sh
python3 -m pip install markdown==3.7
python3 scripts/build_site.py _site
open _site/index.html
```

## Updating the privacy policy

Keep it in line with what the app does, and with the answers in App Store Connect → App Privacy. Change the date at the top whenever the content changes.
