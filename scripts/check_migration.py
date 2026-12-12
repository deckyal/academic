from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
root = Path('public')
errors = []
class Check(HTMLParser):
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key not in ('href','src','data-url','poster') or not value: continue
            u = urlsplit(value)
            if u.netloc and u.netloc != 'deckyal.github.io': continue
            if u.scheme and u.scheme not in ('http','https'): continue
            if not u.path.startswith('/'): continue
            if not u.path.startswith('/academic/'):
                errors.append(f'{self.file}: outside academic prefix: {value}')
                continue
            target = root / unquote(u.path[len('/academic/'):])
            if not target.is_file() and not (target / 'index.html').is_file():
                errors.append(f'{self.file}: missing target: {value}')
for f in root.rglob('*.html'):
    if f.relative_to(root).parts[0] == 'admin': continue
    p = Check(); p.file = f; p.feed(f.read_text(encoding='utf-8'))
for name in ('index.html','publications/index.html','research-overview/index.html','admin/index.html','sitemap.xml'):
    if not (root/name).is_file(): errors.append('Missing '+name)
if errors: raise SystemExit('\n'.join(errors))
print('Academic URL audit passed')
