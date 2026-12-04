"""Builds the public pages (support and privacy policy) from content/*.md into a folder for GitHub Pages.

Usage: python3 scripts/build_site.py <output folder>
Needs the `markdown` package.
"""

import html
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parents[1]

# (source, output path, page title, path back to the site root)
PAGES = [
    ("content/support.md", "index.html", "Pastora · Assistance", "./"),
    ("content/privacy.md", "privacy/index.html", "Pastora · Politique de confidentialité", "../"),
]

TEMPLATE = """<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="icon" href="{root}icon.svg" type="image/svg+xml">
<style>
:root {{
  --bg: #F5F5F4; --card: #FFFFFF; --text: #1A2008; --muted: #57534E;
  --tint: #4D7C0F; --border: #E4E4E0;
}}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg: #1A2008; --card: #262D14; --text: #F5F5F4; --muted: #A8A29E; --tint: #65A30D; --border: #343C1E; }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--text);
  font: 17px/1.6 -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, system-ui, sans-serif; }}
header {{ max-width: 760px; margin: 0 auto; padding: 24px 16px 0; display: flex; align-items: center; gap: 12px; }}
header img {{ width: 44px; height: 44px; border-radius: 10px; }}
header a {{ color: var(--text); text-decoration: none; font-weight: 700; font-size: 20px; }}
nav {{ margin-left: auto; display: flex; gap: 16px; font-size: 15px; }}
nav a {{ font-weight: 500; font-size: 15px; color: var(--tint); }}
main {{ max-width: 760px; margin: 16px auto 48px; padding: 32px 24px; background: var(--card);
  border: 1px solid var(--border); border-radius: 20px; }}
@media (max-width: 600px) {{ main {{ margin: 12px 16px 32px; padding: 24px 16px; }} }}
h1 {{ margin-top: 0; font-size: 32px; line-height: 1.2; }}
h2 {{ margin-top: 32px; font-size: 22px; }}
a {{ color: var(--tint); }}
em {{ color: var(--muted); }}
table {{ width: 100%; border-collapse: collapse; margin: 16px 0; font-size: 15px; display: block; overflow-x: auto; }}
th, td {{ text-align: left; vertical-align: top; padding: 10px 12px; border-bottom: 1px solid var(--border); }}
th {{ color: var(--muted); font-weight: 600; }}
footer {{ text-align: center; color: var(--muted); font-size: 14px; padding: 0 16px 32px; }}
</style>
</head>
<body>
<header>
  <img src="{root}icon.svg" alt="">
  <a href="{root}">Pastora</a>
  <nav><a href="{root}">Assistance</a><a href="{root}privacy/">Confidentialité</a></nav>
</header>
<main>
{content}
</main>
<footer>Pastora · Gestion d'élevage</footer>
</body>
</html>
"""


def main() -> None:
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1])
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    for source, target, title, root in PAGES:
        text = (ROOT / source).read_text(encoding="utf-8")
        # Links between the pages are written relative to the site root in the Markdown.
        content = markdown.markdown(text, extensions=["tables"])
        content = content.replace('href="privacy/"', f'href="{root}privacy/"')
        page = out / target
        page.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(TEMPLATE.format(title=html.escape(title), root=root, content=content), encoding="utf-8")
        print(f"{source} -> {page}")

    shutil.copy(ROOT / "assets/app-icon.svg", out / "icon.svg")
    # No Jekyll processing on GitHub Pages.
    (out / ".nojekyll").touch()


if __name__ == "__main__":
    main()
