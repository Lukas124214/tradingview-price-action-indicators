"""Build summaries.html from the files in summaries/."""
import datetime as dt
import html
import re
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
ICON = ("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>"
        "<text y='.9em' font-size='90'>📈</text></svg>")


def inline(text):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(text, quote=False))


def cell(text, tag):
    cls = ""
    if re.match(r"(\+\d|Rose$|Up$)", text):
        cls = ' class="up"'
    elif re.match(r"(-\d|Fell$|Down$)", text):
        cls = ' class="down"'
    return f"<{tag}{cls}>{inline(text)}</{tag}>"


def convert(markdown):
    body = re.sub(r"\A---\n.*?\n---\n", "", markdown, flags=re.S)
    out, block, kind = [], [], None

    def flush():
        nonlocal block, kind
        if kind == "table":
            rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in block]
            head = "".join(cell(c, "th") for c in rows[0])
            rest = "".join("<tr>" + "".join(cell(c, "td") for c in r) + "</tr>" for r in rows[2:])
            out.append(f'<div class="scroll"><table><tr>{head}</tr>{rest}</table></div>')
        elif kind == "list":
            out.append("<ul>" + "".join(f"<li>{inline(line[2:])}</li>" for line in block) + "</ul>")
        block, kind = [], None

    for line in body.splitlines():
        new = "table" if line.startswith("|") else "list" if line.startswith("- ") else None
        if new != kind:
            flush()
        if new:
            kind = new
            block.append(line)
        elif line.startswith("## "):
            out.append(f"<h3>{inline(line[3:])}</h3>")
        elif line.strip() and not line.startswith("# "):
            out.append(f"<p>{inline(line)}</p>")
    flush()
    return "\n".join(out)


def main():
    notes = sorted((REPO / "summaries").glob("????-??-??.md"), reverse=True)
    if not notes:
        raise SystemExit("No summaries found; page left unchanged.")
    sections, links = [], []
    for path in notes:
        day = dt.date.fromisoformat(path.stem[-10:])
        label = f"{day:%a} {day.day} {day:%b %Y}"
        links.append(f'<a href="#d{day}">📅 {label}</a>')
        sections.append(f'<section class="card script" id="d{day}">\n<h2>📅 {label}</h2>\n'
                        f'{convert(path.read_text(encoding="utf-8"))}\n</section>')
    page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>US Market Summaries</title>
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="style.css">
</head>
<body>
<main>
  <a class="back" href="./">← 🏠 Home</a>
  <h1>📰 US Market Summaries</h1>
  <p class="lead">What the US market did each session, with times in New York and Manila. Newest first.</p>
  <nav class="jump" aria-label="Jump to a day">{"".join(links)}</nav>

{chr(10).join(sections)}

  <p class="note">⚠️ <b>A record of what happened, not financial advice.</b> Data comes from Yahoo Finance and has not been checked against a second source.</p>
  <footer>
    <a href="https://github.com/Lukas124214/tradingview-price-action-indicators">⭐ View on GitHub</a>
  </footer>
</main>
</body>
</html>
"""
    (REPO / "summaries.html").write_text(page, encoding="utf-8")
    print(f"summaries.html built from {len(notes)} summary file(s)")


if __name__ == "__main__":
    main()
