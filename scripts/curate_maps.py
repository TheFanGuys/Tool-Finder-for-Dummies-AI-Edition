"""Curate the Maps & GeoJSON category and generate distinct sample-project art."""
import hashlib, html, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'deep-library.json'
OUT=ROOT/'assets'/'map-projects';OUT.mkdir(parents=True,exist_ok=True)
rows=json.loads(SOURCE.read_text())
EXPLAIN={
 'GeoJSON':'GeoJSON (a file of map points, routes, or areas)',
 'WKT':'WKT (a text format for map shapes)',
 'KML':'KML (a Google Earth map file)',
 'GPX':'GPX (a GPS track file)',
 'OSM':'OpenStreetMap',
 'GIS':'mapping',
 'SVG':'SVG (a scalable drawing)',
 'CSV':'CSV (a spreadsheet file)',
 'TopoJSON':'TopoJSON (a compact boundary-map file)',
 'vector tiles':'small map tiles that load as you zoom',
 'shapefile':'shapefile (a traditional mapping file)',
 'bbox':'bounding box (the area a map covers)',
}

def explain(s):
 s=re.sub(r'\s+',' ',s).strip().rstrip(' .')
 for word,meaning in EXPLAIN.items():
  s=re.sub(r'(?<![A-Za-z])'+re.escape(word)+r'(?![A-Za-z])',meaning,s,count=1,flags=re.I)
 s=s.replace('magically ','').replace('anything to anything','one map file format into another')
 return s[:1].upper()+s[1:]+'.'

def task(r):
 d=r['d'].lower();name=r['n'];section=r['s']
 if section=='data':
  return f"Open {name}, download a small sample of its map data, and load that file in a GeoJSON viewer. Try displaying the places or boundaries near a city you recognize; check the source and date before reusing the data."
 if section=='editors & viewers':
  return f"Open {name} and load or draw a sample map with three places near Prescott. Inspect the points or boundaries, then export the result as GeoJSON and reopen it to check your work."
 if section=='validation':
  return f"Follow {name}'s README or open its validator. Start with a small GeoJSON file of three locations, deliberately change one coordinate or bracket, and use its error report to repair the file."
 if section=='resources':
  return f"Read {name}'s example or documentation. Copy a small example of a point, route, or boundary into a GeoJSON viewer, then compare the displayed map with the rules in this resource."
 if section=='serialization':
  return f"Use the {name} setup instructions for its programming language. Encode one sample location as GeoJSON, decode it again, and check that the coordinates and place name survive."
 if section=='services':
  return f"Open {name}'s documentation and try its smallest example with a GeoJSON file containing three places. Inspect the returned map data before connecting it to a larger project."
 if section=='conversion':
  source='a small sample file'
  for token,label in [('gpx','GPX track'),('kml','KML map'),('csv','CSV table'),('shapefile','shapefile'),('osm','OpenStreetMap extract'),('svg','SVG drawing'),('wkt','WKT shape'),('geojson','GeoJSON map')]:
   if token in d:source='a small '+label;break
  return f"Follow {name}'s installation or online instructions and convert {source} with just a few features. Open the result in a GeoJSON viewer to check that the shapes and locations stayed in the right places."
 return f"Follow {name}'s example with a GeoJSON map of three Arizona towns. Apply its operation to the points, routes, or boundaries, then compare the output with your original file in a GeoJSON viewer."

def art(r,index):
 name=r['n'];desc=r['d'];section=r['s'];slug=f'{index:03d}-{hashlib.sha1(r["u"].encode()).hexdigest()[:8]}.svg'
 seed=int(hashlib.sha1(r['u'].encode()).hexdigest()[:8],16)
 colors=['#b9ec75','#76d5eb','#f5b77e','#c7a8f2'];accent=colors[seed%len(colors)]
 labels={'data':'MAP DATA','conversion':'BEFORE  →  AFTER','operations':'TRANSFORMED MAP','validation':'CHECKED GEOMETRY','editors & viewers':'DRAW A MAP','resources':'LEARN THE FORMAT','serialization':'CODE  →  MAP FILE','services':'MAP SERVICE'}
 title=html.escape(name[:32]);line=html.escape(re.sub(r'\s+',' ',desc)[:78]);tag=labels.get(section,'SAMPLE MAP')
 polygons=[]
 for j in range(6):
  x=65+j*92+(seed>>(j*3)&15);y=145+(j%2)*67+(seed>>(j*2)&12)
  pts=f'{x},{y} {x+67},{y-16} {x+80},{y+38} {x+42},{y+56} {x-6},{y+35}'
  polygons.append(f'<polygon points="{pts}" fill="{accent}" fill-opacity="{.12+(j%3)*.06}" stroke="{accent}" stroke-width="2"/>')
 dots=''.join(f'<circle cx="{100+j*82}" cy="{190+(seed>>(j*4)&35)}" r="7" fill="{accent}" stroke="#0d1920" stroke-width="3"/>' for j in range(6))
 overlay='<path d="M80 254 L160 223 L260 235 L340 190 L450 205 L550 165" stroke="'+accent+'" stroke-width="5" fill="none" stroke-dasharray="10 7"/>' if section in ('conversion','operations','data') else ''
 if section=='validation':overlay='<circle cx="494" cy="199" r="36" fill="#142d2c" stroke="'+accent+'" stroke-width="4"/><path d="m477 199 12 12 25-29" stroke="'+accent+'" stroke-width="5" fill="none"/>'
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="420" viewBox="0 0 720 420" role="img" aria-label="Illustrative sample map project for {title}"><rect width="720" height="420" fill="#0e1920"/><rect x="24" y="22" width="672" height="376" rx="22" fill="#172b31" stroke="#48606a"/><text x="48" y="65" fill="{accent}" font-family="Arial,sans-serif" font-size="16" font-weight="bold" letter-spacing="3">{tag}</text><text x="48" y="108" fill="#f3f8f4" font-family="Arial,sans-serif" font-size="30" font-weight="bold">{title}</text><rect x="47" y="127" width="626" height="212" rx="12" fill="#203943"/><path d="M47 179h626M47 232h626M47 285h626M130 127v212M230 127v212M330 127v212M430 127v212M530 127v212M630 127v212" stroke="#3c5860" opacity=".45"/>{''.join(polygons)}{overlay}{dots}<text x="49" y="371" fill="#c6d7d3" font-family="Arial,sans-serif" font-size="17">{line}</text><text x="620" y="66" fill="#9fb6b5" font-family="Arial,sans-serif" font-size="12">SAMPLE</text></svg>'''
 (OUT/slug).write_text(svg)
 return 'assets/map-projects/'+slug

overrides=json.loads((ROOT/'scripts'/'maps_overrides.json').read_text())
count=0;removed=[]
for i,r in enumerate(rows):
 if r['c']!='Maps & GeoJSON':continue
 if r['n']=='point-grouper':removed.append(r['u']);continue
 if r['n']=='shp2json':r['u']='https://www.npmjs.com/package/shp2json'
 if r['n']=='mapstarter':r['u']='https://github.com/veltman/mapstarter'
 if r['n']=='metro-extracts':r['u']='https://app.interline.io/osm_extracts/interactive_view';r['n']='Interline OSM Extracts';r['d']='Download current OpenStreetMap data for a city or region in GeoJSON or PBF format'
 if r['n']=='geobuf':r['u']='https://github.com/mapbox/geobuf'
 r['d']=explain(overrides.get(r['n'],r['d']))
 r['h']=task(r)
 r['p']='A map file can hold places, routes, and boundaries. Try the small example first; this is a sample project, not a screenshot of the software.'
 r['i']=art(r,i)
 count+=1
rows=[r for r in rows if r['u'] not in removed]
SOURCE.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
print('Curated',count,'Maps & GeoJSON entries; removed',len(removed),'unavailable entry; generated',len(list(OUT.glob('*.svg'))),'sample-project images')
