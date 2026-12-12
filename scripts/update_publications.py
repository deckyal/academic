#!/usr/bin/env python3
"""Convert Google Scholar-style BibTeX (braced/quoted fields) to Hugo JSON."""
import argparse, json, re, time, unicodedata
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def norm(s):
    return re.sub('[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())

def clean(s):
    s = s.replace('\\&', '&').replace('\\i', 'ı').replace('--', '–')
    accents = {'"': '̈', "'": '́', '`': '̀', '~': '̃', '^': '̂'}
    s = re.sub('\\\\(["\\\'`~^])\\s*\\{?([a-zA-Zı])\\}?', lambda m: unicodedata.normalize('NFC', m[2].replace('ı', 'i') + accents[m[1]]), s)
    return re.sub('\\s+', ' ', s.replace('{', '').replace('}', '')).strip()

def parse(s):
    i = 0

    def ws():
        nonlocal i
        while i < len(s) and (s[i].isspace() or s[i] == ','):
            i += 1
    while True:
        m = re.search('@(\\w+)\\s*([({])', s[i:])
        if not m:
            break
        start = i + m.start()
        i += m.end()
        typ = m[1].lower()
        end = '}' if m[2] == '{' else ')'
        if typ in ('string', 'preamble', 'comment'):
            raise ValueError('BibTeX directives are not supported; export expanded entries from Scholar or Zotero')
        k = re.match('\\s*([^,]+),', s[i:])
        if not k:
            raise ValueError('Missing citation key')
        key = k[1].strip()
        i += k.end()
        fields = {}
        while True:
            ws()
            if i >= len(s):
                raise ValueError('Unclosed entry ' + key)
            if s[i] == end:
                i += 1
                break
            f = re.match('(\\w+)\\s*=\\s*', s[i:])
            if not f:
                raise ValueError('Invalid field in ' + key + ' near ' + s[i:i + 40])
            i += f.end()
            name = f[1].lower()
            opening = s[i]
            j = i
            if opening in '{"':
                i += 1
                j = i
                depth = 0
                while i < len(s):
                    c = s[i]
                    if c == '\\':
                        i += 2
                        continue
                    if c == '}' and depth == 0 and (opening == '{'):
                        break
                    if c == '"' and depth == 0 and (opening == '"'):
                        break
                    if c == '{':
                        depth += 1
                    if c == '}':
                        depth -= 1
                    i += 1
                if i >= len(s):
                    raise ValueError('Unclosed value in ' + key)
                value = s[j:i]
                i += 1
            else:
                m = re.match('\\d+', s[i:])
                if not m:
                    raise ValueError('Unsupported bare value in ' + key)
                value = m[0]
                i += len(value)
            fields[name] = value
        yield (key, typ, fields, s[start:i])

def convert():
    settings = json.loads((ROOT / 'bibliography/settings.json').read_text())
    rules = json.loads((ROOT / 'bibliography/exclusions.json').read_text())
    overrides = json.loads((ROOT / 'bibliography/overrides.json').read_text())
    path = settings.get('file') or 'bibliography/publications.bib'
    source = ROOT / ('static/' + path.lstrip('/') if path.startswith('/uploads/') else path)
    if not source.resolve().is_relative_to(ROOT):
        raise ValueError('Bibliography must be inside project')
    rows = []
    seen = set()
    excluded = set(rules['keys'])
    titles = [norm(x) for x in rules['title_contains']]
    for key, typ, f, raw in parse(source.read_text(encoding='utf-8-sig')):
        title = clean(f.get('title', ''))
        nt = norm(title)
        if key in excluded or any((t in nt for t in titles)):
            continue
        if not title:
            raise ValueError('Missing title: ' + key)
        if nt in seen:
            continue
        seen.add(nt)
        f = {**f, **overrides.get(key, {})}
        venue = clean(f.get('journal', f.get('booktitle', f.get('school', ''))))
        year = clean(f.get('year', ''))
        arxiv = re.search('\\d{4}\\.\\d{4,5}', f.get('eprint', '') + ' ' + venue + ' ' + f.get('arxiv', ''))
        category = 'Preprints and technical reports' if 'arxiv' in venue.lower() or typ in ('techreport', 'unpublished') else 'Conference papers' if typ in ('inproceedings', 'conference') else 'Journal articles' if typ == 'article' else 'PhD thesis' if typ == 'phdthesis' else 'Other publications'
        authors = []
        for a in re.split('\\s+and\\s+', f.get('author', '')):
            a = clean(a)
            parts = a.split(',', 1)
            name = parts[1].strip() + ' ' + parts[0].strip() if len(parts) == 2 else a
            authors.append({'name': name, 'highlight': norm(name) in ('deckyaspandi', 'deckyaspandilatif', 'deckylatif')})
        links = []
        if f.get('doi'):
            links.append({'label': 'DOI', 'url': 'https://doi.org/' + f['doi'].removeprefix('https://doi.org/')})
        if arxiv:
            links.append({'label': 'arXiv', 'url': 'https://arxiv.org/abs/' + arxiv[0]})
        if f.get('url', '').startswith(('https://', 'http://')):
            links.append({'label': 'Article', 'url': f['url']})
        details = ', '.join(filter(None, [venue, clean(f.get('volume', '')) + ('(' + clean(f['number']) + ')' if f.get('number') else ''), clean(f.get('pages', '')), year]))
        rows.append(dict(key=key, title=title, authors=authors, year=year or 'Unknown', category=category, details=details, links=links, bibtex=raw))
    if not rows:
        raise ValueError('No publications found; previous JSON preserved')
    rows.sort(key=lambda r: (r['year'].isdigit(), r['year'], r['title']), reverse=True)
    out = ROOT / 'data/publications.json'
    data = json.dumps(rows, ensure_ascii=False, indent=2) + '\n'
    if not out.exists() or out.read_text() != data:
        tmp = ROOT / 'bibliography/.publications.tmp'
        tmp.write_text(data)
        tmp.replace(out)
        print(f'Updated {len(rows)} publications', flush=True)
    return len(rows)
if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--watch', action='store_true')
    args = p.parse_args()
    if not args.watch:
        convert()
    else:
        print('Watching bibliography (Ctrl+C to stop)', flush=True)
        last = None
        while True:
            try:
                convert()
                last = None
            except Exception as e:
                if str(e) != last:
                    print('Bibliography error:', e, flush=True)
                    last = str(e)
            time.sleep(2)
