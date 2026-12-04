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

fiona = [item for item in rows if item.get('u') == 'https://github.com/toblerity/fiona']
assert len(fiona) == 1
fiona[0].update(
 d='Fiona is a Python library for reading and writing GIS data files such as Shapefiles, GeoPackages and GeoJSON. It handles file formats; geometry calculations need a separate library.',
 h='1. Read Fiona’s official README and install it for your Python environment. 2. Open a small sample Shapefile with fiona.open() and inspect its features. 3. Write a copy as GeoJSON, reopen it, and compare the feature count and shapes.',
 e='Convert a sample park boundary from a Shapefile to GeoJSON and check that the geometry is preserved.',
 p='Code to install, not a ready-made website or AI model. Some GDAL drivers depend on your installation. The illustration is a simulated format-conversion example, with no real geographic or demographic data.',
 i='assets/map-projects/013-fiona-reviewed.webp'
)
assert (root / fiona[0]['i']).stat().st_size > 5000

history = [item for item in rows if item.get('u') == 'https://github.com/aourednik/historical-basemaps']
assert len(history) == 1
history[0].update(
 d='A collection of historical country and region boundaries in GeoJSON for making maps of different periods. Its maintainers call it a work in progress; boundaries can be disputed or uncertain.',
 h='1. Open the repository and use index.json to choose a year and GeoJSON file. 2. Load that file in QGIS or a compatible map viewer. 3. Check the dataset notes and another historical source before presenting any boundary as certain.',
 e='Compare two historical region layers and mark areas where the underlying boundary evidence is uncertain.',
 p='A downloadable research dataset, not an AI app or a definitive historical atlas. The image is an illustrative research workspace, not a rendering of the repository data or an assertion about a specific border.',
 i='assets/map-projects/070-historical-reviewed.webp'
)
assert (root / history[0]['i']).stat().st_size > 5000
rows = [item for item in rows if item.get('u') != 'https://transit.shivrajsinh.in']
path.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n')
manifest = root / 'audit/map-image-manifest.json'
items = json.loads(manifest.read_text())
match = [item for item in items if item['url'] == r['u']]
assert len(match) == 1
match[0]['image'] = r['i']
match[0]['note'] = 'Reviewed simulated 3D city-model example, no fictitious height labels. Not an actual dataset rendering.'
fiona_manifest = [item for item in items if item.get('url') == 'https://github.com/toblerity/fiona']
assert len(fiona_manifest) == 1
fiona_manifest[0]['image'] = 'assets/map-projects/013-fiona-reviewed.webp'
fiona_manifest[0]['note'] = 'Reviewed simulated shapefile-to-GeoJSON example, no invented demographic values.'
history_manifest = [item for item in items if item.get('url') == 'https://github.com/aourednik/historical-basemaps']
assert len(history_manifest) == 1
history_manifest[0]['image'] = 'assets/map-projects/070-historical-reviewed.webp'
history_manifest[0]['note'] = 'Illustrative historical-map research scene with uncertainty, not a factual border map.'
items = [item for item in items if item.get('url') != 'https://transit.shivrajsinh.in']
manifest.write_text(json.dumps(items, ensure_ascii=False, indent=2) + '\n')
page = root / 'classic.html'
s = page.read_text()
s = s.replace('deep-library.json?v=mcp-starters-3', 'deep-library.json?v=map-zg3d-reviewed')
s = s.replace('deep-library.json?v=map-zg3d-reviewed', 'deep-library.json?v=map-review-transit-removed')
s = s.replace('deep-library.json?v=map-review-transit-removed', 'deep-library.json?v=map-fiona-reviewed')
s = s.replace('deep-library.json?v=map-fiona-reviewed', 'deep-library.json?v=map-history-reviewed')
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

with (root / 'audit/map-card-review.md').open('a') as note:
 note.write('Fiona was checked against its repository README; its earlier art included invented median-income values and an unrelated place label. Replaced with a text-free simulated GIS format-conversion workspace and revised its beginner directions.\n')

with (root / 'audit/map-card-review.md').open('a') as note:
 note.write('Historical Basemaps: replaced the unverified Europe 1815 border map with an illustrative uncertainty-aware research scene. Updated instructions from the project README, which warns about disputed, overlapping and changing boundaries.\n')

import finalize_map_category

# Refresh canonical Maps link-status keys during publication.
# Keep beginner type labels aligned with the actual map resources.

import finalize_javascript_category
# Refresh JavaScript link-status badges from reviewed direct destinations.
