"""Remove obvious URL variants of featured tools from the imported catalogs."""
import json
import re
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

root = Path(__file__).resolve().parents[1]
page = (root / 'classic.html').read_text()
featured = json.loads(re.search(r'<script id="resource-data" type="application/json">(.*?)</script>', page, re.S).group(1))

def identity(url):
    p = urlsplit(url)
    return (p.netloc.lower().removeprefix('www.'), p.path.rstrip('/').lower(), parse_qs(p.query).get('id', [''])[0])

featured_keys = {identity(r['url']) for r in featured}
removed = []
paths = [root / 'deep-library.json', *sorted((root / 'expanded-data').glob('*.json'))]
for path in paths:
    rows = json.loads(path.read_text())
    url_at = (lambda r: r['u']) if path.name == 'deep-library.json' else (lambda r: r[1])
    keep = []
    for row in rows:
        if identity(url_at(row)) in featured_keys:
            removed.append({'url': url_at(row), 'source': str(path.relative_to(root))})
        else:
            keep.append(row)
    if len(keep) != len(rows):
        path.write_text(json.dumps(keep, ensure_ascii=False, separators=(',', ':')) + '\n')

meta_path = root / 'expanded-meta.json'
meta = json.loads(meta_path.read_text())
updated = []
for topic in meta:
    path = root / 'expanded-data' / (topic['slug'] + '.json')
    rows = json.loads(path.read_text())
    if not rows:
        path.unlink()
        continue
    topic['count'] = len(rows)
    topic['withDescriptions'] = sum(bool((r[2] or '').strip()) for r in rows)
    updated.append(topic)
meta_path.write_text(json.dumps(updated, ensure_ascii=False, separators=(',', ':')) + '\n')
(root / 'audit' / 'duplicate-removals.json').write_text(json.dumps(removed, indent=2) + '\n')
print('Removed', len(removed), 'featured URL variants; remaining expanded topics:', len(updated))
