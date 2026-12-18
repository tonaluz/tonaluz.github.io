#!/usr/bin/env python3
"""Builds tonaluz's privacy policy page from the two Markdown files in the app.

    python3 make.py [path to the tonaluz app folder]      default: ../tonaluz

The policy lives in the app, in Tonaluz/Resources/Legal/PrivacyPolicy.en.md and
PrivacyPolicy.es-MX.md. This copies both here and writes index.html (English) and
es/index.html (Spanish, Mexico), so the page and the app always say the same thing.
The pages are plain HTML: no scripts, no analytics, no cookies, nothing loaded from elsewhere.
"""
import html
import pathlib
import shutil
import sys

HERE = pathlib.Path(__file__).resolve().parent
APP = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parent / "tonaluz"
LEGAL = APP / "Tonaluz" / "Resources" / "Legal"

# (source file in the app, page written here, its language, the link to the other page)
PAGES = [
    ("PrivacyPolicy.en.md", "index.html", "en", ("Español", "es/", "es-MX")),
    ("PrivacyPolicy.es-MX.md", "es/index.html", "es-MX", ("English", "../", "en")),
]

TEMPLATE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>tonaluz · {title}</title>
<link rel="alternate" hreflang="{other_lang}" href="{other_href}">
<style>
  :root {{ color-scheme: light; }}
  body {{ margin: 0; padding: 28px 20px 72px; background: #fff; color: #113045;
    font: 17px/1.55 -apple-system, BlinkMacSystemFont, "SF Pro Text", "Helvetica Neue", Helvetica, Arial, sans-serif;
    -webkit-text-size-adjust: 100%; }}
  main {{ max-width: 640px; margin: 0 auto; }}
  nav {{ display: flex; justify-content: space-between; align-items: baseline; margin-bottom: 36px; }}
  .wordmark {{ font-weight: 700; font-size: 22px; letter-spacing: -0.02em; }}
  nav a {{ color: #113045; text-underline-offset: 3px; }}
  h1 {{ font-size: 30px; line-height: 1.2; letter-spacing: -0.01em; margin: 0 0 10px; }}
  h2 {{ font-size: 20px; line-height: 1.3; margin: 32px 0 8px; }}
  p {{ margin: 0 0 16px; }}
  .updated {{ color: rgba(17, 48, 69, 0.75); font-size: 15px; margin-bottom: 28px; }}
</style>
</head>
<body>
<main>
<nav><span class="wordmark">tonaluz</span><a href="{other_href}" lang="{other_lang}" hreflang="{other_lang}">{other_text}</a></nav>
<h1>{title}</h1>
{body}</main>
</body>
</html>
"""


def escape(text):
    return html.escape(text, quote=False)


def convert(markdown):
    """The little Markdown the policy uses, as the app reads it: a `# ` title, `## ` headings,
    one `_…_` line (the date) and paragraphs, with a blank line between them."""
    title, parts = "", []
    for block in markdown.split("\n\n"):
        text = block.strip()
        if not text:
            continue
        if text.startswith("## "):
            parts.append(f"<h2>{escape(text[3:])}</h2>")
        elif text.startswith("# "):
            title = escape(text[2:])
        elif text.startswith("_") and text.endswith("_") and len(text) > 2:
            parts.append(f'<p class="updated">{escape(text[1:-1])}</p>')
        else:
            parts.append(f"<p>{escape(' '.join(text.splitlines()))}</p>")
    if not title:
        raise SystemExit("The policy has no `# ` title line.")
    return title, "\n".join(parts) + "\n"


for source, page, lang, (other_text, other_href, other_lang) in PAGES:
    path = LEGAL / source
    if not path.exists():
        raise SystemExit(f"Not found: {path}\nGive the path to the tonaluz app folder as the argument.")
    shutil.copyfile(path, HERE / source)
    title, body = convert(path.read_text(encoding="utf-8"))
    out = HERE / page
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEMPLATE.format(lang=lang, title=title, body=body, other_text=other_text,
                                   other_href=other_href, other_lang=other_lang), encoding="utf-8")
    print(f"{page}: {title}")
