"""Public working papers. No target journals or private submission metadata."""
from pathlib import Path
from html import escape
import yaml

root = Path(__file__).resolve().parents[1]
data = yaml.safe_load((root / "_data/manuscripts.yml").read_text(encoding="utf-8")) or {}
items = []
for p in data.get("preprints") or []:
    url = p.get("preprint", "")
    if not url.startswith("https://"):
        continue
    title = escape(p["title"].rstrip("."))
    authors = escape(p["authors"])
    year = escape(str(p["year"]))
    status = " · Submitted" if p.get("submitted") is True else ""
    links = f'<a href="{escape(url)}">Preprint</a>'
    if p.get("code", "").startswith("https://"):
        links += f'<a href="{escape(p["code"])}">Code</a>'
    items.append(f'<div class="pub-item"><span class="pub-year">{year}</span>'
                 f'<div class="pub-body"><span class="pub-title">{title}.</span> '
                 f'<span class="pub-meta">{authors}{status}</span> '
                 f'<span class="pub-links">{links}</span></div></div>')
result = "## Preprints {.pub-section-title}\n\n" + "\n\n".join(items) if items else ""
(root / "publications/_manuscripts.md").write_text(result+"\n", encoding="utf-8")
print(f"Published {len(items)} preprint links")
