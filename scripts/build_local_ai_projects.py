"""Illustrative Local AI projects: phone, desktop chat, server and code scenes."""
from pathlib import Path
import html,re
from curate_local_ai import ROWS,ROOT
OUT=ROOT/'assets/local-ai-projects';OUT.mkdir(parents=True,exist_ok=True)
COLORS=[('#152c3b','#8fdbbd','#f0bd78'),('#252b44','#b5a7ea','#eeb38b'),('#163a3e','#87d5e0','#efc583'),('#2b3440','#c1d985','#dfa4ca')]
def t(x,y,s,size=18,c='#e9f4ed',w=500):return f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{c}" font-weight="{w}">{html.escape(str(s))}</text>'
def r(x,y,w,h,c,rad=8):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{c}"/>'
def p(d,c,w=3):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
PROMPTS={
'Ollama':('Plan a weekend trip','Three stops near Prescott','Route • time • supplies'),
'LM Studio':('Summarize this note','Jobsite inspection summary','Tasks • dates • questions'),
'Jan':('Explain a concept','How does a VFD work?','A plain-language study answer'),
'GPT4All':('Ask the manual','Where is the reset procedure?','Source: page 12, maintenance'),
'AnythingLLM':('Three project notes','What was decided for Site B?','Notes 01  ·  Notes 02  ·  Notes 03'),
'Open WebUI':('Household AI','Ask the local model','Connected to Ollama · local'),
'llama.cpp':('Terminal test','What is an inverter?','model.gguf → answer'),
'KoboldCpp':('Interactive story','You reach a fork in the trail','Choose: bridge / forest / river'),
'LocalAI':('Private app endpoint','POST /v1/chat/completions','200 OK  ·  answer returned'),
'Msty':('Compare two drafts','Which is clearer for a customer?','Version A  /  Version B'),
'Google AI Edge Gallery':('On-device gallery','Describe this trail photo','Image → text on this device'),
'WebLLM':('Browser-only assistant','Ask without a server','Model cached in browser'),
'PocketPal AI':('Pocket travel checklist','What should I pack?','Water · map · first aid')}
def phone(name,accent,gold):
    title,prompt,answer=PROMPTS[name]
    out=[r(283,190,322,353,'#0b171e',37),r(298,205,292,323,'#1c3642',26),r(399,209,90,13,'#0b171e',8),t(319,251,'9:41',14,'#b7d9d3',700),t(544,251,'▰  ▰',12,'#b7d9d3'),t(320,294,title,23,'#f4f0e6',700),r(318,320,250,55,'#31515b',14),t(334,352,prompt[:29],15,'#ecf5ee'),r(318,392,250,73,'#274347',14),t(334,420,answer[:31],14,accent),t(334,448,'Local model · offline',12,'#a8d2c7'),r(320,486,244,28,'#385d5d',14),t(333,505,'Ask a follow-up…',12,'#bad1cf'),r(638,255,240,215,'#16313d',17),t(660,291,'ON THIS DEVICE',14,accent,700),t(661,329,'Downloaded model',17,'#f1f0e5'),t(661,365,'Airplane Mode test',16,'#d3e1dc'),r(660,390,191,36,gold,9),t(676,414,'●  READY OFFLINE',13,'#193039',700)]
    return ''.join(out)
def desktop(name,accent,gold):
    title,prompt,answer=PROMPTS[name]
    out=[r(49,191,852,339,'#182e3a',15),r(49,191,852,38,'#35515b',14),t(72,216,'●  ●  ●',12,accent),t(163,216,name+'  /  Local workspace',14,'#e5f0e9'),r(66,244,177,270,'#203e49',9),t(83,274,'YOUR WORKSPACE',12,accent,700)]
    rows=['New chat','Local model','Saved conversations','Settings'];
    for j,label in enumerate(rows):out += [r(80,292+j*46,148,34,'#345461' if j==1 else '#274753',7),t(94,315+j*46,label,13,'#dcebe5')]
    out += [t(271,281,title,25,'#f2efe4',700),r(271,308,565,54,'#294853',13),t(289,341,prompt,18,'#f2f3e9'),r(271,378,565,87,'#254549',13),t(291,412,answer,17,accent),t(291,441,'A draft answer to check against your own sources.',13,'#bacfc9'),r(271,480,565,31,'#35525d',9),t(290,501,'Ask a follow-up question…',13,'#a9c6c5'),r(671,251,178,33,gold,16),t(686,273,'●  LOCAL MODEL',12,'#20333c',700)]
    return ''.join(out)
def server(name,accent,gold):
    title,prompt,answer=PROMPTS[name]
    out=[r(50,191,851,338,'#172e3a',15),r(71,213,221,293,'#213f4b',10),t(91,253,'LOCAL SERVICES',16,accent,700)]
    for j,label in enumerate(['Model runner','Chat interface','Private API','Connected app']):out += [r(91,275+j*51,181,39,'#33535f',7),t(105,300+j*51,label,14,'#e1eee7')]
    out += [t(330,254,title,25,'#f4f0e8',700),r(332,282,517,112,'#254650',14),t(354,322,prompt,19,'#f0eee5'),t(354,355,answer,16,accent),r(332,416,236,77,'#345a61',11),t(353,445,'DEVICE / LOCALHOST',12,gold,700),t(353,471,'127.0.0.1',16,'#edf3e7'),r(584,416,265,77,'#33515d',11),t(605,445,'CONNECTION',12,accent,700),t(605,472,'Internet disconnected',15,'#edf3e7')]
    return ''.join(out)
def developer(name,accent,gold):
    title,prompt,answer=PROMPTS[name]
    out=[r(50,191,851,338,'#152c37',15),r(50,191,851,41,'#304a56',14),t(72,217,'●  ●  ●',13,accent),t(156,217,'sample-project / '+name,15,'#dcebe7'),r(71,251,527,252,'#1b3540',10),t(94,284,'# '+title,17,accent,700)]
    lines=({'llama.cpp':['$ ./llama-cli -m model.gguf','> What is an inverter?','< A device that changes DC into AC…'], 'WebLLM':['import { CreateMLCEngine } from "@mlc-ai/web-llm"','const model = await loadCachedModel()','await model.chat("Ask without a server")']}[name]);
    for j,line in enumerate(lines):out.append(t(94,330+j*51,line,16,'#e2eadf'))
    out += [r(622,251,250,252,'#23434c',11),t(643,284,'RESULT',14,gold,700),t(643,332,prompt[:26],17,'#f2f2e8'),t(643,376,answer[:27],15,accent),r(641,449,211,33,gold,7),t(656,471,'LOCAL TEST PASSED',12,'#1a333e',700)]
    return ''.join(out)
for i,(name,(kind,desc,project,steps,access,title)) in enumerate(ROWS.items()):
    bg,accent,gold=COLORS[i%4];scene=phone(name,accent,gold) if kind=='phone' else desktop(name,accent,gold) if kind=='desktop' else server(name,accent,gold) if kind=='server' else developer(name,accent,gold)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600" role="img" aria-label="Simulated project: {html.escape(title)}">{r(0,0,960,600,bg,0)}{r(20,18,920,564,"#0a1b26",22)}{r(20,18,920,43,"#263e49",21)}{t(47,46,"●  ●  ●",14,accent)}{t(148,46,name,16,"#e8f2ec",700)}{t(51,103,"LOCAL AI  /  "+kind.upper(),13,accent,700)}{t(51,158,title,35,"#f6f0e7",700)}{scene}{t(51,559,"SIMULATED EXAMPLE  •  local model shown for illustration, not a product screenshot",12,"#94b7b1")}</svg>'
    (OUT/(re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'.svg')).write_text(svg)
print('Wrote',len(ROWS),'local AI illustrations')
