"""Finish the 118 reviewed Maps & GeoJSON cards after the source/link audit."""
import json
from pathlib import Path
from map_specific_examples import EXAMPLES

root = Path(__file__).resolve().parents[1]
rows_path = root / 'deep-library.json'
rows = json.loads(rows_path.read_text())
maps = [r for r in rows if r.get('c') == 'Maps & GeoJSON']
assert len(maps) == len(EXAMPLES) == 118
checks = json.loads((root / 'audit/map-live-recheck-20261201.json').read_text())
assert len(checks) == 118
canonical = {x['url']: x['final'] for x in checks}
canonical['https://github.com/dmfenton/winnow'] = 'https://github.com/koopjs/koop/tree/master/packages/winnow'
images = {97, 98, 99, 101, 103, 104, 106, 107}
subcategories = {'geojson minify':'conversion', 'geojson2image':'conversion', 'geojsonio-cli':'operations', 'geojsonio-extension':'editors & viewers', 'mapstarter':'resources', 'supercluster':'operations', 'strava-to-geojsonio':'conversion'}
contexts = {
 'data': 'Downloadable geographic data to inspect and cite. Check its source, date and coverage before using it for an AI map or answer.',
 'conversion': 'A file or geometry conversion tool. It prepares map inputs or outputs for an AI-assisted mapping project; inspect the resulting coordinates and shapes.',
 'operations': 'A geometry or data operation for a mapping workflow. Start with a small example and compare its output with the input before automating it.',
 'editors & viewers': 'An interactive map workspace. You can inspect a small sample here before using that data in a larger AI-assisted project.',
 'validation': 'A map-data checker. Run a deliberately flawed small example, fix the reported issue, and validate the output again.',
 'services': 'A component for serving map data to an application. Setup requires following its documentation; it is not a finished consumer AI app.',
 'serialization': 'Code that reads or writes geographic formats. Use a small sample first, then reopen the output to check that it preserved the geometry.',
 'resources': 'Reference material for a mapping workflow. Use it to understand the format or method before asking an AI assistant to produce map data.'
}
overrides = {
 '99boundaries': {'d': 'Python package and downloadable data for generating land or maritime boundaries in formats including GeoJSON.', 'h': '1. Read the repository README and install nintynine-boundaries in Python. 2. Select a country and boundary type from its documented options. 3. Export GeoJSON and inspect the outline and source notes in a viewer.'},
 'strava-geojson': {'d': 'A Node.js and web experiment for exporting your own Strava activities as GeoJSON routes. It needs access to your Strava data.', 'h': '1. Read the repository setup and Strava API access requirements. 2. Authorize access to your own activities. 3. Export a small route sample as GeoJSON and inspect the line on a map.'},
 'supercluster': {'d': 'JavaScript library for clustering large sets of GeoJSON point markers as a map zooms.', 'h': '1. Install supercluster in a JavaScript project with npm install supercluster. 2. Load a sample GeoJSON point collection with new Supercluster({radius: 40, maxZoom: 16}).load(points). 3. Request clusters for a bounding box and zoom level and compare with the original points.'},
 'tgn-geojson': {'d': 'Work in progress converting Getty Thesaurus of Geographic Names place records to GeoJSON point features with IDs and multilingual names.', 'h': '1. Read the repository README and check its dataset license and coverage. 2. Download a sample GeoJSON file. 3. Map a few centroids and verify the place names against the source; these points are not historical boundaries.'},
 'winnow': {'d': 'Koop Winnow package for querying and filtering GeoJSON features with SQL-like syntax. The former standalone repository is deprecated.', 'h': '1. Open the current Koop monorepo package README. 2. Install @koopjs/winnow in a JavaScript project. 3. Query a small GeoJSON feature collection by one property and inspect the selected records.'},
 'tokml': {'d': 'JavaScript library that converts GeoJSON features to KML for a compatible earth or map viewer.'},
 'turf': {'d': 'JavaScript geospatial library for operations such as buffering points, intersecting polygons and measuring distances on GeoJSON.'},
 'turfdart': {'d': 'Dart port of Turf geospatial operations for processing GeoJSON geometry in a Dart or Flutter app.'}
}
for i, r in enumerate(maps, 1):
 assert r['u'] in (checks[i-1]['url'], canonical[checks[i-1]['url']]) and checks[i-1]['status'] == 200
 r['u'] = canonical[checks[i-1]['url']]
 r['e'] = EXAMPLES[i-1]
 if r['n'] in overrides: r.update(overrides[r['n']])
 if r['n'] in subcategories: r['s'] = subcategories[r['n']]
 if i in images: r['i'] = f'assets/map-projects/{i:03d}-reviewed.webp'
 assert (root / r['i']).stat().st_size > 5000
 r['p'] = contexts[r['s']] + ' The illustration shows a simulated use of ' + r['n'] + ', not verified geographic results.'
 assert r['d'] and r['h'] and r['e']
assert len({r['u'] for r in maps}) == len({r['i'] for r in maps}) == 118
rows_path.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n')
manifest_path = root / 'audit/map-image-manifest.json'
manifest = json.loads(manifest_path.read_text())
assert len(manifest) == 118
for item, r in zip(manifest, maps):
 item['url'] = r['u']; item['image'] = r['i']
 item['note'] = 'Distinct simulated project illustration; not a screenshot or verified geographic result.'
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
live_path = root / 'audit/maps-live.json'
live = json.loads(live_path.read_text())
for old, new in canonical.items():
 if old in live:
  record = live.pop(old)
  record['final'] = new
  live[new] = record
live.pop('https://transit.shivrajsinh.in', None)
assert len(live) == 118 and all(r['u'] in live for r in maps)
live_path.write_text(json.dumps(live, ensure_ascii=False, indent=2) + '\n')
page = root / 'index.html'; html = page.read_text()
import re
html, count = re.subn(r'deep-library\.json\?v=map-history-reviewed', 'deep-library.json?v=maps-118-source-review', html)
assert count == 1 or 'deep-library.json?v=maps-118-source-review' in html
page.write_text(html)
(root / 'audit/map-card-review.md').write_text(
 '# Maps & GeoJSON category review\n\n'
 'December 1, 2026: 118 retained cards after removing unrelated Stopwatch Transit. '
 'Every card has a unique image file, specific first project, beginner steps, plain-language description and an AI-mapping context. '
 'All 118 URLs returned HTTP 200 in a direct fetch; redirect destinations were applied. '
 'The deprecated Winnow standalone repository points to the maintained Koop package. '
 'Eight questionable late-batch images were replaced with distinct project illustrations. '
 'Images are simulated examples, not screenshots or assertions of real measurements. '
 'Source notes and the direct-link recheck are in audit/map-source-reviews-20261201.json and audit/map-live-recheck-20261201.json.\n'
)
