"""Make clearly labeled, entry-specific simulated Data projects as lightweight SVGs."""
import hashlib
import html
import math
import re
from pathlib import Path
from curate_data import ROWS, ROOT

OUT = ROOT / 'assets/data-projects'
OUT.mkdir(parents=True, exist_ok=True)
PALETTES = [('#152b3a','#31c5aa','#f7c76c'),('#24273d','#a7a2fb','#f5a56d'),('#163743','#6bd5e5','#f4ba77'),('#283041','#a8d876','#fa9d87'),('#26304c','#e3adcf','#7fd0bf')]

def t(x,y,s,size=22,color='#eaf5ef',weight=500):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}">{html.escape(str(s))}</text>'
def line(points,color,width=4,fill='none',opacity=1):
    return f'<polyline points="{points}" fill="{fill}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>'
def rect(x,y,w,h,color,r=10,opacity=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}" opacity="{opacity}"/>'
def circle(x,y,r,color,opacity=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" opacity="{opacity}"/>'

def chart(name,index,accent,gold):
    v=[]; seed=int(hashlib.sha256(name.encode()).hexdigest()[:8],16)
    for j in range(6):v.append(30+(seed>>((j%4)*7)&31)+j*5)
    out=[rect(54,203,600,325,'#11232f',16),t(80,240,{'Chart.js':'Monthly spending · USD','Datawrapper':'Three-year change','Flourish':'Country ranking over time','Observable Plot':'Group A / Group B','D3.js':'Five-year migration timeline'}.get(name,'Country comparison'),19,'#d5eae6',700)]
    for j in range(4):out += [line(f'92,{280+j*65} 616,{280+j*65}','#52707b',1,opacity=.45),t(64,284+j*65,str((4-j)*25),12,'#8caeb0')]
    if name in ('Chart.js','Datawrapper','Flourish'):
        for j,val in enumerate(v):
            h=int(val*2.4);x=112+j*80
            out += [rect(x,488-h,38,h,accent if j%2==0 else gold,4),t(x,510,str(2019+j) if name!='Chart.js' else ['Jan','Feb','Mar','Apr','May','Jun'][j],12,'#a6c2c4')]
        if name=='Flourish':out += [rect(100,543,470,4,'#4b6674',2),circle(325,545,10,gold),t(583,550,'▶',20,gold)]
    elif name=='Observable Plot':
        for j,val in enumerate(v):
            x=125+j*83;out += [circle(x,460-val*1.7,9,accent),circle(x,470-(v[5-j]*1.4),8,gold),t(x-12,510,str(2019+j),12,'#a6c2c4')]
    else:
        for k,col in enumerate([accent,gold,'#df9fca']):
            pts=' '.join(f'{114+j*95},{456-(v[(j+k)%6]+k*8)*2}' for j in range(6))
            out.append(line(pts,col,5))
            for pair in pts.split():x,y=pair.split(',');out.append(circle(x,y,5,col))
        out += [t(103,509,'2019',12,'#a6c2c4'),t(572,509,'2024',12,'#a6c2c4')]
    return ''.join(out)

def portal(name,index,accent,gold):
    label={ 'Our World in Data':'Life expectancy · years','UN DESA International Migrant Stock':'Migrant stock · 2024','UNHCR Refugee Data Finder':'Refugees · origin country','World Bank Data':'Population, total','IOM Migration Data Portal':'Definitions before comparison','US Census International Migration':'International migration table','DHS Immigration Statistics':'Lawful permanent residents'}.get(name,'Explore the source')
    out=[rect(54,203,600,325,'#11232f',16),t(81,242,label,19,'#f5f7ec',700),rect(82,267,545,40,'#243f4c',8),t(101,294,'COUNTRY / MEASURE',13,'#c2dad7',700),t(483,294,'YEAR',13,gold,700)]
    row_names={'UN DESA International Migrant Stock':['United States','Germany','Canada','Australia'],'UNHCR Refugee Data Finder':['Ukraine','Syria','Afghanistan','Sudan'],'World Bank Data':['United States','Canada','Germany','Australia'],'IOM Migration Data Portal':['Migrant stock','Annual arrivals','Country of birth','Data source'],'US Census International Migration':['Table 1: population','Geography: United States','Period: annual','International moves'],'DHS Immigration Statistics':['LPR admissions','Naturalizations','Nonimmigrant entries','Removals']}.get(name,['United States','Canada','Germany','Australia'])
    for j in range(4):
        y=330+j*42; out += [rect(83,y,543,35,'#193442' if j%2==0 else '#1b3846',5),t(101,y+24,row_names[j],15,'#cce0d9'),t(510,y+24,'2024' if name=='UN DESA International Migrant Stock' else ['2024','2020','2015','2010'][j],15,gold)]
    out += [rect(84,510,216,28,accent,7,.22),t(99,530,'SOURCE + DEFINITION',12,accent,700)]
    return ''.join(out)

def map_scene(name,index,accent,gold):
    out=[rect(54,203,600,325,'#112d3a',16)]
    if name in ('Mapshaper','GeoJSON.io','QGIS','Tippecanoe'):
        out += [rect(69,218,142,295,'#1b3845',9),t(83,251,'LAYERS',14,accent,700)]
        for j,label in enumerate(['Boundary','Routes','Places','Export']):out += [rect(83,273+j*48,110,37,'#294a55',6),t(96,297+j*48,label,13,'#d4e9e5')]
    else:out += [rect(69,219,163,34,'#21424d',8),t(84,242,'Map preview  ●',14,accent,700)]
    out += [rect(223,216,416,296,'#203f4c',9)]
    offset=index*13
    # Polygon silhouettes, roads, water, and markers vary by subject; decorative, not real coordinates.
    out.append(f'<path d="M{231+offset%30} 263 Q310 231 352 275 L418 252 Q510 239 617 289 L588 378 Q548 364 496 421 L441 398 Q371 452 312 401 L239 416Z" fill="{accent}" opacity=".28" stroke="{accent}" stroke-width="3"/>')
    out.append(f'<path d="M241 447 Q325 344 398 367 T630 282" fill="none" stroke="{gold}" stroke-width="9" opacity=".55"/>')
    out.append(f'<path d="M257 288 Q323 314 355 463 M339 231 Q414 335 602 454 M229 380 Q391 320 617 430" fill="none" stroke="#9bc1b8" stroke-width="2" opacity=".3"/>')
    for j in range(3):
        x=300+j*125+(index*7)%31;y=321+(j%2)*84-(index*3)%29
        out += [circle(x,y,13,gold,.2),circle(x,y,6,gold)]
    out += [rect(250,468,186,30,'#122a37',7),t(263,488,{'Natural Earth':'110m COUNTRY SHAPES','OpenBible Geocoding':'3 PLACE CANDIDATES','MapLibre GL JS':'2 SAVED PLACES','Overture Maps':'BUILDINGS THEME','GeoBoundaries':'REGION LEVEL 1','Tippecanoe':'ZOOM 4 – 12','Mapshaper':'SIMPLIFIED 64%','GeoJSON.io':'3 STOPS · 1 ROUTE'}.get(name,'MAP DATA LAYER'),11,'#d9efe4',700)]
    return ''.join(out)

def satellite(name,index,accent,gold):
    out=[rect(54,203,600,325,'#102b39',16),rect(75,222,560,282,'#31555a',8)]
    for j in range(15):
        x=90+(j*139+index*19)%530;y=236+(j*71+index*13)%255
        out.append(f'<path d="M{x} {y} q35 -19 69 9 t69 13 q-17 18-54 11 t-84 20Z" fill="{[accent,gold,"#6e9380","#ab825f"][j%4]}" opacity=".35"/>')
    out += [f'<path d="M90 350 Q225 220 327 361 T626 300" fill="none" stroke="#9dd1d5" stroke-width="29" opacity=".55"/>',rect(84,466,310,31,'#142a38',7),t(99,488,'SENTINEL-2' if name=='Copernicus Browser' else 'LANDSAT' if name=='USGS EarthExplorer' else 'EARTH OBSERVATION',14,'#e8f5ef',700),rect(463,239,148,43,'#102a39',8),t(478,265,'CLOUD  8%',14,gold)]
    return ''.join(out)

def directory(name,index,accent,gold):
    out=[rect(54,203,600,325,'#11232f',16),t(80,241,'Browse topics  /  select a source',18,'#e6f3ed',700)]
    topics={'Public APIs':['Weather','Maps','Finance','Health'], 'Awesome Public Datasets':['Population','Environment','Transport','Government'], 'Awesome Jupyter AI':['Notebook chat','Code helper','Chart assistant','Local model']}[name]
    for j,label in enumerate(topics):
        y=260+j*61;out += [rect(80,y,548,48,'#1c3a48',9),circle(108,y+24,12,accent),t(135,y+31,label,18,'#e8f4eb',700),t(554,y+31,'OPEN ↗',12,gold,700)]
    return ''.join(out)

def diagram(name,index,accent,gold):
    out=[rect(54,203,600,325,'#11232f',16)]
    for j,label in enumerate(['Find source','Check definition','Draw chart']):
        x=89+j*179;out += [rect(x,318,151,89,'#315263',13),t(x+15,368,label,16,'#e8f4ed',700)]
        if j<2:out += [line(f'{x+152},363 {x+176},363',gold,5),t(x+155,351,'›',25,gold)]
    out += [rect(88,461,270,34,'#1e3e4b',8),t(103,484,'flowchart LR  →  Export PNG',14,accent)]
    return ''.join(out)

for index,(name,(kind,desc,project,steps,note,title,label)) in enumerate(ROWS.items()):
    bg,accent,gold=PALETTES[index%len(PALETTES)]
    body={'chart':chart,'portal':portal,'map':map_scene,'satellite':satellite,'directory':directory,'diagram':diagram}[kind](name,index,accent,gold)
    right=[rect(679,203,226,325,'#12232e',16),t(700,240,'PROJECT NOTES',13,accent,700),t(700,285,label,19,'#fff4df',700),rect(699,310,184,1,'#56717b',0),t(700,345,kind.upper(),12,gold,700)]
    words=project.rstrip('.').split();lines=[];current=''
    for word in words:
        if len(current+' '+word)>24:lines.append(current);current=word
        else:current=(current+' '+word).strip()
    if current:lines.append(current)
    right += [t(700,385+j*25,v,16,'#c8dbd7') for j,v in enumerate(lines[:4])]
    right += [rect(699,490,181,27,accent,7,.19),t(710,509,'SIMULATED EXAMPLE',11,accent,700)]
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600" role="img" aria-label="Simulated example: {html.escape(title)}"><rect width="960" height="600" fill="{bg}"/>{rect(20,19,920,562,'#0b1b27',23)}{rect(20,19,920,43,'#203541',21)}{circle(46,40,6,'#ed9e90')}{circle(67,40,6,'#efcc81')}{circle(88,40,6,'#87d7b5')}{t(117,46,name,16,'#d0e4df',700)}{t(54,108,'DATA LAB  /  {0}'.format(kind.upper()),13,accent,700)}{t(54,157,title,36,'#f5f4e8',700)}{body}{''.join(right)}{t(54,560,'Illustrative project • sample values and geography are fictional',13,'#93aead')}</svg>'''
    slug=re.sub('[^a-z0-9]+','-',name.lower()).strip('-')
    (OUT/(slug+'.svg')).write_text(svg)
print(f'Wrote {len(ROWS)} project SVGs to {OUT}')
