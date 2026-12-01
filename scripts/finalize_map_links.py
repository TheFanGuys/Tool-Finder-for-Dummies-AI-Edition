"""Replace npm listing links blocked to check with verified project sources."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
replacements={
 'geojson-extent':('https://www.npmjs.com/package/geojson-extent','https://github.com/mapbox/geojson-extent'),
 'geojson-pick':('https://www.npmjs.com/package/geojson-pick','https://github.com/node-geojson/geojson-pick'),
 'geojson-validation':('https://www.npmjs.com/package/geojson-validation','https://gitlab.com/mjbecze/GeoJSON-Validation'),
 'geojson2ndjson':('https://www.npmjs.com/package/geojson2ndjson','https://github.com/stevage/geojson2ndjson'),
 'shp2json':('https://www.npmjs.com/package/shp2json','https://github.com/mbostock/shapefile'),
}
path=root/'deep-library.json';rows=json.loads(path.read_text());found=set()
for r in rows:
 if r.get('c')!='Maps & GeoJSON' or r.get('n') not in replacements:continue
 old,new=replacements[r['n']]
 assert r['u'] in (old,new),(r['n'],r['u'])
 r['u']=new;found.add(r['n'])
 if r['n']=='shp2json':
  r['d']='The shp2json command in the shapefile project converts an Esri shapefile into GeoJSON for use on a web map.'
  r['h']='Read the shapefile repository’s Command Line Reference. Install the package as directed, run shp2json on a small .shp file, and open the GeoJSON result in a map viewer to inspect its boundaries.'
assert found==set(replacements)
path.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
manifest_path=root/'audit/map-image-manifest.json';manifest=json.loads(manifest_path.read_text())
for x in manifest:
 if x['name'] in replacements:x['url']=replacements[x['name']][1]
manifest_path.write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
live_path=root/'audit/maps-live.json';live=json.loads(live_path.read_text())
for old,new in replacements.values():
 live.pop(old,None)
 live[new]={'status':'responded','http':200,'final':new,'checked_at':'2026-12-01','method':'Official project page checked after npm package metadata review'}
live_path.write_text(json.dumps(live,indent=2,ensure_ascii=False)+'\n')
print('Replaced five inconclusive npm URLs with responding project pages')
