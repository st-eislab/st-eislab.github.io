"""Quarto post-render hook. Handle links in Markdown, raw HTML and generated menus."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from html import escape
import re
import yaml

root = Path(__file__).resolve().parents[1]
domain = urlsplit(yaml.safe_load((root / '_quarto.yml').read_text(encoding='utf8'))['website']['site-url']).hostname

class Outbound(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.edits = []
        self.offsets = [0] + [m.end() for m in re.finditer('\n', source)]
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attributes):
        if tag != 'a':
            return
        attrs = dict(attributes)
        url = urlsplit(attrs.get('href') or '')
        # GitHub Pages projects (RuleCOSI and lecture slides) are separate sites
        # even though their URLs share the personal account's hostname.
        project = domain == 'jobregon1212.github.io' and url.path.split('/')[1:2] in (['rulecosi'], ['lecture-slides'])
        if not url.hostname or (url.hostname == domain and not project) or url.scheme not in ('', 'https', 'http'):
            return
        rel = (attrs.get('rel') or '').split()
        rel = [s for s in rel if s.lower() != 'opener']
        for flag in ['noopener', 'noreferrer']:
            if flag not in rel:
                rel.append(flag)
        attrs.update(target='_blank', rel=' '.join(rel))
        line, col = self.getpos()
        start = self.offsets[line - 1] + col
        end = start + len(self.get_starttag_text())
        new = '<a' + ''.join(' ' + k + ('="' + escape(v, quote=True) + '"' if v is not None else '') for k, v in attrs.items()) + '>'
        self.edits.append((start, end, new))

for path in (root / '_site').rglob('*.html'):
    source = path.read_text(encoding='utf8')
    result = source
    for i, j, text in reversed(Outbound(source).edits):
        result = result[:i] + text + result[j:]
    if result != source:
        path.write_text(result, encoding='utf8')
