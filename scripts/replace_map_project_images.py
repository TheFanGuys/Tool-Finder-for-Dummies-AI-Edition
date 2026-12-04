"""Publish individually illustrated examples for all Maps & GeoJSON entries.

The ten source sheets were generated as 4x3 grids of concrete map scenarios.
Each cell is assigned to exactly one resource; these are simulations, not
screenshots or geographic data that should be used as evidence.
"""
import hashlib
import json
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
rows_path = ROOT / 'deep-library.json'
rows = json.loads(rows_path.read_text())
maps = [row for row in rows if row.get('c') == 'Maps & GeoJSON']
assert len(maps) == 119, len(maps)

dest = ROOT / 'assets/map-projects'
dest.mkdir(exist_ok=True)
manifest = []
for batch in range(10):
    sheet_path = ROOT / f'assets/map-contact-sheets/sheet-{batch}.webp'
    with Image.open(sheet_path) as sheet:
        assert sheet.size == (1536, 1024), sheet.size
        for cell in range(12):
            index = batch * 12 + cell
            if index >= len(maps):
                break
            row = maps[index]
            col, grid_row = cell % 4, cell // 4
            left = 384 * col
            top = round(1024 * grid_row / 3)
            bottom = round(1024 * (grid_row + 1) / 3)
            slug = hashlib.sha256(row['u'].encode()).hexdigest()[:10]
            filename = f'{index+1:03d}-{slug}.webp'
            with sheet.crop((left, top, left + 384, bottom)) as panel:
                panel.save(dest / filename, 'WEBP', quality=82, method=6)
            row['i'] = f'assets/map-projects/{filename}'
            manifest.append({'name': row['n'], 'url': row['u'], 'image': row['i'],
                             'note': 'Generated illustration of a sample use; not a screenshot or a verified map.'})

assert len(manifest) == len({r['image'] for r in manifest}) == 119
assert all((ROOT / r['image']).stat().st_size > 3000 for r in manifest)
rows_path.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')))
(ROOT / 'audit/map-image-manifest.json').write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')

page = ROOT / 'classic.html'
source = page.read_text()
old = "fetch('./deep-library.json').then(x=>x.json())"
assert source.count(old) == 1
page.write_text(source.replace(old, "fetch('./deep-library.json?v=map-projects-119').then(x=>x.json())"))
