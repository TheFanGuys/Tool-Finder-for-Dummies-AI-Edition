"""Illustrate sixteen specific, fictional decks, portfolios, and planning boards."""
from pathlib import Path
import html,math,re
from curate_present import ROWS,ROOT
OUT=ROOT/'assets/present-projects';OUT.mkdir(parents=True,exist_ok=True)
PALETTES=[('#142a37','#e5bd74','#9ad8cf'),('#24283d','#d99ab8','#c4d98c'),('#173a3c','#ffb787','#92d8e2'),('#293147','#9bace8','#e3c976')]
def text(x,y,s,n=20,c='#f3f1e8',w=500):return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{n}" fill="{c}" font-weight="{w}">{html.escape(str(s))}</text>'
def box(x,y,w,h,c,r=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>'
def path(d,c,w=3,fill='none'):return f'<path d="{d}" stroke="{c}" stroke-width="{w}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>'
def slide(name,i,title,bg,a,b):
    # Each resource has its own concrete slide content and visual subject.
    topics={
    'Gamma':('WAREHOUSE AIRFLOW','A proposal in five parts','01  Problem    02  Layout    03  Cost'),
    'Beautiful.ai':('SAFETY FIRST','Inspect · isolate · verify','A field briefing for the crew'),
    'Anthropic PPTX skill':('PROJECT UPDATE','The Focus Word','Editable PowerPoint · 3 slides'),
    'PptxGenJS':('WEEKLY SALES','Jobs won / jobs quoted','Automatically generated from a table'),
    'python-pptx':('SERVICE REPORT','Before  →  After','Photos and work completed'),
    'Slidev':('LEARN TO CODE','One idea per slide','const lesson = "Hello world";'),
    'Marp':('FIELD TRAINING','Three checks before startup','PDF-ready lesson'),
    'Reveal.js':('PRODUCT DEMO','Explore the atlas','Use arrow keys to move through slides'),
    'Pitch':('CLIENT PROPOSAL','A clearer next step','Scope  •  Timeline  •  Price'),
    'Google Slides':('BEFORE / AFTER','A finished installation','Two photos, one honest result'),
    'LibreOffice Impress':('OFFLINE TRAINING','Fan controller setup','No network needed during presentation')}
    h,sub,small=topics[name];out=[box(51,200,621,331,'#f1ede1',13),box(75,223,574,284,bg,11),text(100,271,h,17,a,700),text(101,329,sub,30,'#f8f4e9',700),text(103,368,small,15,'#d3ddd7')]
    if name in ('Gamma','Beautiful.ai','LibreOffice Impress','python-pptx','Google Slides'):
        out += [box(102,399,154,78,a,8),box(267,399,154,78,b,8),box(432,399,190,78,'#446171',8)]
        if name=='Gamma':out += [text(116,438,'FAN 1',16,bg,700),text(283,438,'FAN 2',16,bg,700),text(447,438,'AIRFLOW',16,'#e9f3e9',700)]
        elif name=='Google Slides':out += [text(118,441,'BEFORE',16,bg,700),text(282,441,'AFTER',16,bg,700),text(445,441,'NOTES',16,'#e9f3e9',700)]
        else:out += [path('M113 462l38-37 39 25 43-30',bg,5),path('M277 457l44-29 41 15 43-24',bg,5)]
    elif name in ('PptxGenJS','Pitch'):
        for j,hgt in enumerate([42,75,55,94,71]):out.append(box(133+j*72,476-hgt,39,hgt,a if j%2==0 else b,4))
        out += [path('M104 477H609',b,2),text(495,445,'+ 28%',22,b,700)]
    elif name in ('Slidev','Marp','Reveal.js','Anthropic PPTX skill'):
        out += [box(107,390,476,91,'#142936',7),text(124,423,'# '+h,17,b,700),text(124,453,small[:43],15,a)]
    out += [box(683,200,222,331,'#152a35',13),text(704,237,'SLIDE NAVIGATOR',13,a,700)]
    for j in range(3):out += [box(703,254+j*78,102,61,[a,b,'#5c7380'][j],5),box(814,254+j*78,70,61,'#294451',5),text(820,288+j*78,f'0{j+1}',14,'#d7e8e3',700)]
    return ''.join(out)
def board(name,i,title,bg,a,b):
    out=[box(51,200,854,331,'#e8e4d8',13),text(75,231,{'Excalidraw':'Fan installation sketch','tldraw':'Tool Finder screen flow','diagrams.net':'Panel-to-controller overview','Canva Whiteboards':'Campaign planning board'}[name],17,'#283e48',700)]
    labels={'Excalidraw':['PANEL','CONTROLLER','FAN'], 'tldraw':['SEARCH','TOOL DETAIL','SAVED'], 'diagrams.net':['PANEL','VFD','MOTOR'], 'Canva Whiteboards':['PLAN','MAKE','REVIEW']}[name]
    for j,label in enumerate(labels):
        x=91+j*263;y=309+(j%2)*27;col=[a,b,'#91b9b5'][j]
        out += [box(x+9,y+9,192,119,'#c9c9bc',11),box(x,y,192,119,col,11),text(x+19,y+45,label,21,'#1b303c',700),text(x+19,y+77,['Collect','Explain','Share'][j],15,'#2a4350')]
        if j<2:out.append(path(f'M{x+198} {y+69}l61 {27 if j==0 else -25}', '#3b5964',5))
    out += [text(95,480,'Ideas become a clear visual plan',17,'#2b4551'),box(748,461,119,38,'#294854',7),text(767,486,'EXPORT  ↗',13,'#f6eee4',700)]
    return ''.join(out)
def portfolio(name,i,title,bg,a,b):
    out=[box(51,200,854,331,'#f3eee2',13),box(73,220,280,292,'#294b54',12),text(99,266,'FIELD PORTFOLIO',13,a,700),text(99,311,'Chris / Project work',25,'#f4f3e8',700),text(99,350,'Three projects. Real results.',15,'#d3e5dd')]
    for j,label in enumerate(['Warehouse fans','Controls upgrade','Before & after']):
        x=372+j*168;out += [box(x,242,150,187,['#c2d1bf','#d9b899','#93b8b4'][j],8),box(x+12,255,126,97,'#4b716d',5),path(f'M{x+18} 343l35-51 31 23 28-28 20 43',a,4),text(x+8,391,label,14,'#243b42',700),text(x+8,423,'Problem → result',12,'#526a70')]
    return ''.join(out)
for i,(name,(kind,desc,project,steps,note,title)) in enumerate(ROWS.items()):
    bg,a,b=PALETTES[i%4]
    scene=board(name,i,title,bg,a,b) if kind=='board' else portfolio(name,i,title,bg,a,b) if kind=='portfolio' else slide(name,i,title,bg,a,b)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600" role="img" aria-label="Simulated project: {html.escape(title)}">{box(0,0,960,600,bg,0)}{box(22,18,916,563,"#0d1d28",23)}{box(22,18,916,45,"#29404a",20)}{text(48,47,"●  ●  ●",15,a)}{text(138,46,name,16,"#e9f4e9",700)}{text(52,107,"PRESENT  /  "+kind.upper(),13,a,700)}{text(52,158,title,35,"#f4f1e7",700)}{scene}{text(52,559,"SIMULATED EXAMPLE  •  illustrative project, not a product screenshot",12,"#99b7b6")}</svg>'
    (OUT/(re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'.svg')).write_text(svg)
print('Wrote',len(ROWS),'present project SVGs')
