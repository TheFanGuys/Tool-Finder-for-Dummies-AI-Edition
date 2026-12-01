"""Create detailed, tool-specific simulated map workspaces for the 119 map records.

These are illustrative project screens, not screenshots of the linked software.
Uses only the Python standard library so GitHub Actions can regenerate them.
"""
import hashlib
import html
import json
import math
import random
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
rows=json.loads((ROOT/'deep-library.json').read_text())
maps=[r for r in rows if r.get('c')=='Maps & GeoJSON']
assert len(maps)==119
OUT=ROOT/'assets/map-screens';OUT.mkdir(exist_ok=True)

REGIONS=[('San Francisco','Mission Bay','Pier 39','Golden Gate'),('New York','Brooklyn','Hudson River','Queens'),('Phoenix','Camelback','Tempe','South Mountain'),('Paris','Seine','Montmartre','Le Marais'),('London','Thames','Camden','Southwark'),('Tokyo','Shinjuku','Sumida','Ginza'),('Zagreb','Upper Town','Sava','Maksimir'),('Seattle','Puget Sound','Ballard','Capitol Hill'),('Chicago','Lake Michigan','The Loop','Hyde Park'),('Lisbon','Tagus','Alfama','Belém'),('Sydney','Harbour','The Rocks','Surry Hills'),('Berlin','Spree','Mitte','Kreuzberg'),('Rome','Tiber','Trastevere','Colosseum'),('Denver','Platte River','Capitol Hill','Golden'),('Boston','Charles River','Back Bay','Cambridge'),('Amsterdam','Canals','Jordaan','De Pijp'),('Mumbai','Marine Drive','Colaba','Bandra'),('Vancouver','Burrard Inlet','Gastown','Kitsilano')]
PALETTES=[('#edf3ec','#d5e8ed','#a6cbbc','#3d817d','#e67c52'),('#e8edf5','#c4d9ed','#a3bbd1','#4879a0','#ec985d'),('#f3eee4','#c4d8d9','#cebf9a','#838b65','#db7462'),('#eaeef0','#c5e4ea','#b0cebd','#318a91','#e5a060'),('#f3eee9','#d3dee8','#a8c9a7','#647b97','#df845f'),('#eaf1eb','#b8d8e0','#c6d4ae','#458f7d','#e39758')]
SCENE_HINTS={
 '99boundaries':'Harbor boundary study','antimeridian':'Date-line island repair','betterknown':'WKT parcel conversion','check-geojson':'Neighborhood geometry check','CoGran':'Census district totals','country-levels':'World administrative levels','csv2geojson':'Store locations from CSV','de9im':'Which parks overlap?','dropchop':'Clip a coastal district','esri2open':'Open an Esri map file','eudr-geojson-fixtures':'Farm plot compliance test','featureserver':'Public parcels API','fiona':'Shapefile import in Python','france-geojson':'French departments atlas','geo-maps':'World map collection','geoassigner':'Assign points to districts','geobuf':'Compact transit routes','GeoJSON editor':'Draw a walking zone','geojson formatter':'Readable map coordinates','geojson minify':'Smaller web map payload','GeoJSON Viewer & Validator':'Boundary and bounding box','geojson-coords':'Extract route coordinates','geojson-extent':'Find map coverage','geojson-flatten':'Split island groups','geojson-id-streaming':'Unique feature IDs','geojson-indoor-tools':'Museum floor plan','geojson-invalid-geometry':'Find self-crossing shape','geojson-jackson':'Java map API response','geojson-join':'Add census data to areas','geojson-js-utils':'Map geometry helper','geojson-mapnikify':'Prepare renderer geometry','geojson-merge':'Combine neighborhood files','geojson-mesh':'Shared county borders','geojson-multiply':'Multi-part map features','geojson-normalize':'Normalize map features','geojson-pick':'Keep selected properties','geojson-polygon-labels':'Place area labels','geojson-pydantic':'Validate Python map model','geojson-random':'Generate test locations','geojson-rewind':'Repair boundary direction','geojson-serializer':'Java feature export','geojson-shave':'Slim a city map','geojson-summary':'Summarize a map file','geojson-svgify':'Make a printable vector map','geojson-to-svg-cli':'Export SVG from GeoJSON','geojson-validation':'Inspect geometry errors','geojson-vt':'Create zoomable map tiles','GeoJSON.org':'Learn map-file structure','geojson.tools':'Draw a town boundary','geojson.xyz':'Natural Earth coastlines','geojson2dsv':'Locations into a table','geojson2image':'Render a map image','geojson2ndjson':'Stream map records','geojson2osm':'Export street edits to OSM','geojson2osm-es6':'Convert boundary for OSM','geojson2rtree':'Fast location search','geojson2svg':'Draw a vector district','geojsonhint':'Fix coordinate warning','geojsonio-cli':'Send a route to a map','geojsonio-extension':'Edit a map from GitHub','geojsonlint':'Check map file online','geojsontools':'Transform features in Python','geojsontoosm':'Prepare OpenStreetMap edit','geomet':'WKT and GeoJSON exchange','geoxform':'Transform big map stream','gimme OSM':'Download selected streets','gjf':'Repair broken boundary','gjv':'Inspect a map on desktop','gtfs2geojson':'Transit stops and routes','historical-basemaps':'Historical borders by year','img2geojson':'Trace a scanned town map','Jest-GeoJSON':'Test expected map shape','koop':'Connect GIS data sources','mapbox-java':'Java map feature model','MapDraw':'Sketch a park map','Mapforge':'Edit a neighborhood map','mapstarter':'Starter map design export','Interline OSM Extracts':'Download city street data','minjur':'Convert OSM streets','More than you ever wanted to know about GeoJSON':'Understand map geometry','ogr2ogr':'Convert shapefile to GeoJSON','openflights-geojson':'Airport routes atlas','osm-and-geojson':'Move OSM data to a map','osmtogeojson':'Render OSM features','play.placemark.io':'Collaborative field map','pointed':'Collect field survey points','python-geojson':'Python map feature export','query-overpass':'Query nearby amenities','RFC 7946 – The GeoJSON Format':'GeoJSON specification guide','rfc7946-to-d3':'Fix polygon winding','rgeo-geojson':'Ruby geometry export','rust-geojson':'Rust map data parser','shp2json':'Unzip a shapefile map','simplify-geojson':'Simplify a winding coastline','Stopwatch Transit':'Transit arrivals map','strava-geojson':'Rides and runs on a map','strava-to-geojsonio':'Share a cycling route','supercluster':'Cluster thousands of points','svg-to-geojson':'Trace a drawing onto a map','tgn-geojson':'Historic place-name map','togeojson':'Convert a GPX hike','tokml':'Open features in Google Earth','topojson':'Shared-border world atlas','topojson for Python':'Python boundary topology','turf':'Measure a walking radius','turfdart':'Mobile map distance tool','umap':'Share a neighborhood map','us-atlas':'US state boundaries','Vector Tile Lab':'Tune street map tiles','vt-geojson':'Inspect vector tile data','Web GIS':'Explore GIS layers','wellknown':'WKT geometry import','whereonearth-airport':'Airport boundary map','whereonearth-building':'Building footprints map','winnow':'Query nearby properties','world-atlas':'Simplified world boundaries','zg3d':'Zagreb 3D buildings'}

# Preserve filenames and scene geometry when the five npm destinations move to source repositories.
SEED_URLS={
 'https://github.com/mapbox/geojson-extent':'https://www.npmjs.com/package/geojson-extent',
 'https://github.com/node-geojson/geojson-pick':'https://www.npmjs.com/package/geojson-pick',
 'https://gitlab.com/mjbecze/GeoJSON-Validation':'https://www.npmjs.com/package/geojson-validation',
 'https://github.com/stevage/geojson2ndjson':'https://www.npmjs.com/package/geojson2ndjson',
 'https://github.com/mbostock/shapefile':'https://www.npmjs.com/package/shp2json',
}

def esc(s):return html.escape(str(s),quote=True)
def rect(x,y,w,h,fill,rx=0,stroke='none',sw=1):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def line(x1,y1,x2,y2,color,width=1,op=1):return f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{color}" stroke-width="{width}" stroke-opacity="{op}" fill="none"/>'
def text(x,y,s,size=14,color='#243746',weight=400,anchor='start'):return f'<text x="{x}" y="{y}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{esc(s)}</text>'
def path(points,fill='none',stroke='none',width=1,op=1,closed=False):
 d='M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in points)+(' Z' if closed else '')
 return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" opacity="{op}" stroke-linejoin="round" stroke-linecap="round"/>'

def map_scene(seed,x,y,w,h,kind,region,palette):
 rng=random.Random(seed);land,water,park,accent,hot=palette
 svg=[rect(x,y,w,h,land,10)]
 # Vary shoreline, parks, streets and features by the individual record seed.
 coast=[(x+w*(.62+0.04*math.sin(j/2+seed)),y+j*h/10) for j in range(11)]
 svg.append(path([(x+w,y),(x+w,y+h)]+coast[::-1],water,water,1))
 for j in range(6):
  cx=x+rng.uniform(.06,.58)*w;cy=y+rng.uniform(.08,.88)*h;rw=rng.uniform(.07,.18)*w;rh=rng.uniform(.05,.14)*h
  pts=[(cx+rw*math.cos(k*math.pi/3),cy+rh*math.sin(k*math.pi/3)) for k in range(6)]
  svg.append(path(pts,park,'#a1bca9',1,.75,True))
 for j in range(25):
  a=x+(j-3)*w/20+rng.uniform(-8,8);pts=[(a+k*rng.uniform(0,3),y+k*h/8) for k in range(9)]
  svg.append(path(pts,'none','#ffffff',4,.72));svg.append(path(pts,'none','#c4d1c7',.8,.8))
 for j in range(17):
  a=y+(j-3)*h/14+rng.uniform(-7,7);pts=[(x+k*w/8,a+k*rng.uniform(-2,2)) for k in range(9)]
  svg.append(path(pts,'none','#ffffff',3,.75))
 for j in range(27):
  bx=x+rng.uniform(.05,.54)*w;by=y+rng.uniform(.08,.87)*h
  svg.append(rect(round(bx,1),round(by,1),round(rng.uniform(6,24),1),round(rng.uniform(5,18),1),'#d5dcd1',2))
 # A convincing thematic overlay specific to the operation.
 if kind in ('data','editors & viewers','resources'):
  for j in range(4):
   cx=x+w*(.16+j*.13);cy=y+h*(.3+((j+seed)%3)*.13)
   pts=[(cx+math.cos(k*math.pi/3)*w*.09,cy+math.sin(k*math.pi/3)*h*.13) for k in range(6)]
   svg.append(path(pts,accent,'none',1,.18,True));svg.append(path(pts,'none',accent,2,1,True))
 if kind in ('operations','conversion','serialization'):
  pts=[(x+w*(.12+k*.09),y+h*(.53+.15*math.sin(k*.85+seed))) for k in range(9)]
  svg.append(path(pts,'none','#ffffff',9,.9));svg.append(path(pts,'none',hot,5,1))
 if kind=='validation':
  pts=[(x+w*.20,y+h*.28),(x+w*.48,y+h*.34),(x+w*.31,y+h*.72),(x+w*.56,y+h*.64),(x+w*.20,y+h*.28)]
  svg.append(path(pts,accent,'none',1,.2,True));svg.append(path(pts,'none',accent,3));svg.append(f'<circle cx="{x+w*.38:.1f}" cy="{y+h*.51:.1f}" r="13" fill="{hot}"/>');svg.append(text(x+w*.38,y+h*.51+5,'!',16,'white',700,'middle'))
 if kind=='services':
  for j in range(6):
   px=x+w*rng.uniform(.13,.58);py=y+h*rng.uniform(.18,.82)
   svg.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="{accent}" stroke="white" stroke-width="2"/>')
 svg.append(text(x+17,y+28,region[1].upper(),11,'#44616a',700));svg.append(text(x+w*.42,y+h*.40,region[2],12,'#44616a',700));svg.append(text(x+w*.08,y+h*.83,region[3],11,'#647b7b'))
 svg.append(rect(x+w-65,y+18,44,44,'#ffffffcc',6));svg.append(text(x+w-43,y+45,'N ↑',12,'#314b55',700,'middle'))
 svg.append(rect(x+16,y+h-29,108,16,'#ffffffc9',3));svg.append(line(x+26,y+h-20,x+89,y+h-20,'#334e59',3));svg.append(text(x+94,y+h-16,'2 km',9,'#334e59'))
 return f'<defs><clipPath id="mapclip-{seed}-{x}-{y}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10"/></clipPath></defs><g clip-path="url(#mapclip-{seed}-{x}-{y})">'+''.join(svg)+'</g>'

def screen(r,i):
 seed=int(hashlib.sha256(SEED_URLS.get(r['u'],r['u']).encode()).hexdigest()[:8],16);rng=random.Random(seed)
 region=REGIONS[(i*7+seed)%len(REGIONS)];pal=PALETTES[(i+seed)%len(PALETTES)];kind=r.get('s','data')
 title=SCENE_HINTS.get(r['n'],r['n']+' sample map')
 if r['n']=='osm2geojson':title+=' · '+('Python' if 'Python' in r.get('d','') else 'JavaScript')
 accent=pal[3];dark='#142331';muted='#778b9c';shapes=[rect(0,0,960,600,'#e9eff3'),rect(0,0,960,48,'#142331'),text(20,30,'◉  MAP PROJECTS',17,'white',700),text(742,29,'Example workspace  •  '+region[0],12,'#b7c8d7'),rect(0,48,960,62,'white'),text(20,76,title[:49],23,'#183244',700),text(21,99,r['n']+'  ·  '+kind.replace('&','and'),13,'#61788a'),rect(0,110,960,490,'#e9eff3')]
 # The workspace arrangements differ by actual task family, not just colors.
 if kind in ('conversion','serialization'):
  shapes += [rect(20,128,255,418,'white',12),text(38,156,'SOURCE FILE',12,accent,700),text(38,182,('stations.csv' if 'csv' in r['n'].lower() else 'districts.geojson'),15,dark,700),line(38,196,254,196,'#dbe4e9')]
  snippet=['{  "type": "FeatureCollection",','   "features": [','     { "type": "Feature",','       "geometry": {','         "type": "LineString",','         "coordinates": [...]','       }','     }','   ]','}']
  if any(k in r['n'].lower() for k in ['csv','dsv']):snippet=['name,latitude,longitude','North Point,37.77,-122.41','River Walk,37.79,-122.39','Central Stop,37.75,-122.43','','→ map features','3 records converted']
  if any(k in r['n'].lower() for k in ['svg','image']):snippet=['<svg viewBox="0 0 800 500">','  <path d="M..." />','  <path d="M..." />','</svg>','','vector paths exported']
  for j,s in enumerate(snippet):shapes.append(text(38,226+j*27,s[:29],12,'#38536a'))
  shapes += [rect(38,480,213,43,accent,7),text(144,507,'CONVERT  →',14,'white',700,'middle'),rect(293,128,647,418,'white',12),text(311,156,'RESULT · '+region[0].upper(),12,accent,700),map_scene(seed,311,172,610,354,kind,region,pal)]
 elif kind=='validation':
  shapes += [rect(20,128,637,418,'white',12),text(38,156,'GEOMETRY INSPECTOR',12,accent,700),map_scene(seed,38,171,601,352,kind,region,pal),rect(675,128,265,418,'white',12),text(692,157,'CHECK RESULTS',13,accent,700)]
  checks=[('File structure','PASS'),('Coordinate order','PASS'),('Polygon closure','CHECK'),('Crossing edges','REPAIR'),('Feature properties','PASS')]
  for j,(label,status) in enumerate(checks):
   yy=196+j*62;shapes += [rect(691,yy,231,51,'#f4f7f8',7),text(704,yy+22,label,13,dark,600),text(704,yy+42,status,11,pal[4] if status!='PASS' else accent,700)]
  shapes += [text(694,518,'3 valid · 1 needs repair',12,'#526a78')]
 elif kind=='operations':
  shapes += [rect(20,128,449,418,'white',12),rect(487,128,453,418,'white',12),text(38,156,'BEFORE · source features',12,'#557185',700),text(505,156,'AFTER · '+title[:26],12,accent,700),map_scene(seed,38,171,413,351,'data',region,pal),map_scene(seed+13,505,171,417,351,kind,region,pal)]
 elif kind=='services':
  shapes += [rect(20,128,604,418,'white',12),text(38,156,'LIVE LAYER · '+region[0].upper(),12,accent,700),map_scene(seed,38,171,568,351,kind,region,pal),rect(642,128,298,418,'#183145',12),text(661,161,'SERVICE RESPONSE',13,'#97e7d6',700),rect(660,184,259,35,'#27495b',6),text(674,206,'GET /features?area='+region[0].lower().replace(' ','-')[:9],11,'white'),text(664,253,'200  OK   •   GeoJSON',13,'#a8e8b9',700)]
  for j,s in enumerate(['{ "type": "FeatureCollection",','  "features": [ ... ],','  "count": 24,','  "updated": "today"','}']):shapes.append(text(662,295+j*27,s,12,'#d5e3ed'))
  shapes += [rect(660,469,260,48,'#2a5665',7),text(790,499,'Refresh map data',13,'white',700,'middle')]
 elif kind=='resources':
  shapes += [rect(20,128,344,418,'white',12),text(38,157,'FIELD GUIDE',12,accent,700),text(38,191,'How a map file works',18,dark,700)]
  for j,s in enumerate(['1  A point marks a location','2  A line connects positions','3  An area has a boundary','4  Properties add context']):shapes += [rect(38,217+j*68,306,55,'#f1f5f5',7),text(52,249+j*68,s,13,'#29465a')]
  shapes += [rect(382,128,558,418,'white',12),text(400,157,'ILLUSTRATED EXAMPLE',12,accent,700),map_scene(seed,400,173,522,351,'data',region,pal)]
 else:
  shapes += [rect(20,128,675,418,'white',12),text(38,156,'MAP CANVAS · '+region[0].upper(),12,accent,700),map_scene(seed,38,171,639,351,kind,region,pal),rect(713,128,227,418,'white',12),text(730,157,'PROJECT LAYERS',12,accent,700)]
  labels=['Places & points','Roads and paths','Area boundaries','Water & terrain','Labels']
  for j,label in enumerate(labels):
   yy=191+j*57;shapes += [rect(729,yy,194,47,'#f2f6f6',7),rect(739,yy+15,17,17,accent,4),text(766,yy+29,label,12,'#314b58')]
  shapes += [rect(729,479,192,42,accent,7),text(825,505,'Export map',13,'white',700,'middle')]
 shapes += [rect(0,562,960,38,'#142331'),text(19,586,'SIMULATED PROJECT • illustrates what this resource could help make',11,'#b5c6d4'),text(931,586,f'{i+1:03d} / 119',11,'#b5c6d4',anchor='end')]
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600" role="img" aria-label="Simulated {esc(title)} project for {esc(r["n"])}">'+''.join(shapes)+'</svg>'

manifest=[]
for i,r in enumerate(maps):
 slug=hashlib.sha256(SEED_URLS.get(r['u'],r['u']).encode()).hexdigest()[:12]
 file=f'{i+1:03d}-{slug}.svg';(OUT/file).write_text(screen(r,i))
 manifest.append({'name':r['n'],'url':r['u'],'image':'assets/map-screens/'+file,'scenario':SCENE_HINTS.get(r['n'],r['n']+' sample map')})
(ROOT/'audit/map-image-manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n')
assert len({a['image'] for a in manifest})==119
print('Created',len(manifest),'distinct, illustrated map-workspace screens')
