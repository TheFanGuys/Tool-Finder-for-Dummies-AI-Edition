"""Build small static review batches from the reproducible catalog audit."""
import csv
import gzip
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'audit' / 'review-queue'
OUT.mkdir(parents=True, exist_ok=True)
SIZE = 500

def issues(row):
    found = []
    if row['current_http_check'] == 'broken': found.append('broken')
    elif row['current_http_check'] == 'unverified': found.append('unverified')
    if row['description_review'] == 'needs review': found.append('description')
    if row['instruction_review'].startswith('reused or generic'): found.append('instructions')
    if row['image_review'].startswith('generated'): found.append('image')
    if row['real_world_example'] != 'verified example': found.append('example')
    return found

def priority(row):
    return (0 if row['current_http_check'] == 'broken' else
            1 if row['description_review'] == 'needs review' else
            2 if row['current_http_check'] == 'unverified' else
            3 if row['source'] == 'main' else 4)

with gzip.open(ROOT / 'audit' / 'catalog-audit.csv.gz', 'rt', newline='') as file:
    rows = list(csv.DictReader(file))
rows.sort(key=lambda r: (priority(r), r['main_category'], r['name'].casefold(), r['url']))
manifest = {'version': 1, 'total': len(rows), 'batch_size': SIZE,
            'categories': sorted({r['main_category'] for r in rows}), 'batches': []}
for start in range(0, len(rows), SIZE):
    group = rows[start:start + SIZE]
    filename = f'{start // SIZE:04d}.json'
    payload = [{
        'name': r['name'], 'url': r['url'], 'source': r['source'],
        'category': r['main_category'], 'subcategory': r['subcategory'],
        'description': r['description'], 'instructions': r['first_step'],
        'image': r['image'], 'example': r['example_site'],
        'http': r['current_http_check'], 'code': r['current_http_code'],
        'issues': issues(r)
    } for r in group]
    (OUT / filename).write_text(json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + '\n')
    counts = Counter(tag for item in payload for tag in item['issues'])
    manifest['batches'].append({'file': filename, 'start': start + 1,
                                'count': len(group), 'issues': counts,
                                'categories': dict(Counter(r['category'] for r in payload))})
(OUT / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, separators=(',', ':')) + '\n')
print(f'Built {len(manifest["batches"])} review batches for {len(rows)} records')
