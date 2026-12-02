"""Publish a reviewed correction for the Zagreb 3D model dataset card."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / 'deep-library.json'
rows = json.loads(path.read_text())
matches = [r for r in rows if r.get('c') == 'Maps & GeoJSON' and r.get('u') == 'https://data.zagreb.hr/dataset/zg3d-2022-3d-model-gz']
assert len(matches) == 1
r = matches[0]
r['d'] = 'City of Zagreb open data with 3D models of existing buildings. The dataset offers GeoJSON, CSV, Excel and geodatabase downloads.'
r['h'] = '1. Open the City of Zagreb dataset page and choose the GeoJSON resource. 2. Download a small sample and open it in a compatible 3D GIS viewer. 3. Explore building shapes, then check the dataset description and dates before interpreting any measured heights.'
r['e'] = 'Explore a sample 3D neighborhood model of Zagreb buildings.'
r['p'] = 'An open dataset, not a ready-to-use AI app. Building models are marked LoD 2.2 and derived from imagery and LiDAR collected in different years. The card image is a simulated city model, not actual dataset output.'
r['i'] = 'assets/map-projects/119-zg3d-reviewed.webp'
assert (root / r['i']).stat().st_size > 5000
rows = [item for item in rows if item.get('u') != 'https://transit.shivrajsinh.in']
path.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n')
manifest = root / 'audit/map-image-manifest.json'
items = json.loads(manifest.read_text())
match = [item for item in items if item['url'] == r['u']]
assert len(match) == 1
match[0]['image'] = r['i']
match[0]['note'] = 'Reviewed simulated 3D city-model example, no fictitious height labels. Not an actual dataset rendering.'
items = [item for item in items if item.get('url') != 'https://transit.shivrajsinh.in']
manifest.write_text(json.dumps(items, ensure_ascii=False, indent=2) + '\n')
page = root / 'index.html'
s = page.read_text()
s = s.replace('deep-library.json?v=mcp-starters-3', 'deep-library.json?v=map-zg3d-reviewed')
s = s.replace('deep-library.json?v=map-zg3d-reviewed', 'deep-library.json?v=map-review-transit-removed')
page.write_text(s)
(root / 'audit/map-card-review.md').write_text(
 '# Maps image quality review\n\n'
 'December 1, 2026: Inspected all 119 card images in six contact sheets. '
 'All 119 paths exist and have distinct bytes. Several images contain tiny or questionable labels, '
 'and the earlier claim of a complete visual review was too strong. '
 'The Zagreb 3D dataset card had garbled text and invented height values. '
 'Replaced it with a text-free simulated city model; updated its description and steps after '
 'reading the City of Zagreb dataset page. The page lists GeoJSON, CSV, XLSX and geodatabase resources '
 'and describes LoD 2.2 models derived from aerial imagery and LiDAR. '
 'No actual dataset was rendered. The remaining 118 need individual source-to-art inspection; '
 'do not count this category complete yet.\n'
)

with (root / 'audit/map-card-review.md').open('a') as note:
 note.write('Stopwatch Transit was removed from Maps: its old URL redirects to a scheduled-timetable site at stopwatchtimetables.com. The destination does not provide the described GeoJSON route download and has no clear AI-tool role. Map entries remaining: 118.\n')
