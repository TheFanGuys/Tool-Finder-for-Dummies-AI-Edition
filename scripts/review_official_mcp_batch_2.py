"""Review eleven more official MCP entries on the full repository checkout."""
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'deep-library.json'
ASSETS=ROOT/'assets/mcp-official-examples'
CHECKED=ROOT/'audit/mcp-official-checked.json'
ASSETS.mkdir(parents=True,exist_ok=True)

def t(x,y,s,size=18,color='#eaf5f5',weight='normal'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="Arial,sans-serif">{escape(s)}</text>'
def box(x,y,w,h,color,rad=10):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rad}" fill="{color}"/>'
def line(x1,y1,x2,y2,color='#789eaa',width=2):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="{width}"/>'
def frame(name,caption,accent,scene):
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">
    {box(0,0,800,500,'#101b29',0)}{box(18,18,764,464,'#1b2d3b',18)}
    {box(18,18,764,64,'#293d49',18)}<circle cx="48" cy="50" r="7" fill="#f48e92"/><circle cx="71" cy="50" r="7" fill="#f4c579"/><circle cx="94" cy="50" r="7" fill="#8addaa"/>
    {t(123,57,name,25,'#f2f7f5','bold')}{t(38,109,caption,16,accent,'bold')}
    {scene}{t(38,465,'Simulated project example • not a product screenshot',13,'#94aeb8')}</svg>'''
    ET.fromstring(svg)
    return svg

def folder_scene():
    s=box(40,140,320,270,'#223d58')+t(61,176,'Project folder',20,'#b5d7ff','bold')
    for i,(n,d) in enumerate([('Installation plan.pdf','Site layout and notes'),('Quote.docx','Customer proposal'),('Photos','12 field images')]):
        y=198+i*65;s+=box(60,y,280,55,'#345775')+t(75,y+23,n,16,'#fff','bold')+t(75,y+44,d,13,'#b9d1dd')
    s+=box(395,160,357,211,'#254759')+t(417,200,'Ask the assistant',19,'#bfeadf','bold')+t(417,246,'Summarize the plan and quote.',18)+box(418,273,312,65,'#386763')+t(435,299,'Three differences found',16,'#fff','bold')+t(435,322,'Review source files',14)
    return s
def web_scene():
    s=box(39,135,470,283,'#d9e5e5')+box(39,135,470,43,'#92b6bf')+t(57,164,'Public product pages',16,'#1c3842','bold')
    for i,(n,detail) in enumerate([('Page A','Main headline and date'),('Page B','Price and feature list'),('Page C','Source URL captured')]):
        y=194+i*68;s+=box(58,y,430,56,'#f3f8f4')+t(74,y+23,n,17,'#163541','bold')+t(183,y+23,detail,15,'#385b62')
    s+=box(540,155,212,245,'#284959')+t(558,190,'AI research',19,'#b3e8d9','bold')+t(558,234,'Search',16)+t(558,270,'Extract',16)+t(558,306,'Compare',16)+box(556,337,178,38,'#8bd3b8')+t(569,362,'Check original',15,'#14333a','bold')
    return s
def campaign_scene():
    s=box(43,137,714,281,'#223744')+t(61,171,'Example outreach campaign',20,'#f9ceae','bold')
    for i,(n,val,c) in enumerate([('Contacts','120','#77b8e6'),('Calls made','86','#a5ddba'),('Follow-ups','24','#f1c884')]):
        x=63+i*224;s+=box(x,199,204,120,'#334d5b')+t(x+18,237,n,17)+t(x+18,285,val,34,c,'bold')
    return s+box(62,342,652,47,'#3d5a60')+t(80,372,'Ask for a campaign summary; inspect contact permissions first.',16)
def package_scene():
    s=box(40,136,358,280,'#19303d')+t(60,170,'Search a code package',19,'#b2e6db','bold')+box(60,191,314,45,'#344f5b')+t(74,220,'"date formatting in library"',16)+t(61,267,'Matches in the package',17,'#9cdcc6','bold')
    for i,n in enumerate(['src/format.ts  •  formatDate','src/parser.ts  •  parseDate','README.md  •  examples']):s+=t(72,304+i*30,n,15)
    return s+box(427,153,326,246,'#2a4354')+t(449,187,'Assistant response',18,'#d0e7f2','bold')+t(449,231,'Read the real function',17)+t(449,265,'Check its arguments',17)+t(449,299,'Use the current docs',17)+box(448,329,270,38,'#8ccfbf')+t(461,354,'Verified code excerpt',15,'#163b43','bold')
def coin_scene():
    s=box(41,134,716,282,'#173541')+t(61,169,'Sample crypto market dashboard',19,'#d7ed9a','bold')
    s+=line(66,351,725,351)+line(66,351,66,206)
    pts=[(74,317),(155,298),(242,310),(325,262),(405,280),(492,233),(580,245),(691,192)]
    s+='<polyline points="'+' '.join(f'{x},{y}' for x,y in pts)+'" fill="none" stroke="#b4df80" stroke-width="5"/>'
    for x,y in pts:s+=f'<circle cx="{x}" cy="{y}" r="6" fill="#d9f1a2"/>'
    return s+box(79,194,210,63,'#305463')+t(94,220,'Example price',15)+t(94,246,'$42.10',22,'#fff','bold')+t(67,391,'Ask for current price and time; this is sample data.',14,'#c7d6ce')
def docs_scene():
    s=box(41,138,339,273,'#1d394c')+t(59,173,'Your question',20,'#a5d2f1','bold')+box(59,195,299,67,'#345366')+t(75,225,'How do I configure',17)+t(75,248,'this API client?',17)
    s+=box(420,138,337,273,'#23443d')+t(438,173,'Current documentation',20,'#b1edc4','bold')
    for i,(a,b) in enumerate([('Step 1','Install the package'),('Step 2','Add the configuration'),('Step 3','Run the example')]):
        y=196+i*65;s+=box(438,y,300,53,'#356052')+t(455,y+22,a,16,'#c3efce','bold')+t(455,y+43,b,14)
    return s+line(380,268,418,268,'#f2d28b',4)
def database_scene():
    s=box(40,135,720,280,'#183448')+t(58,169,'Development database • sample project',19,'#b7dfff','bold')
    s+=box(58,191,461,41,'#2e566a')
    for x,v in [(75,'ID'),(185,'Customer'),(374,'Status')]:s+=t(x,218,v,15,'#d8edf7','bold')
    for i,row in enumerate([('01','Patio quote','Open'),('02','Site visit','Booked'),('03','Invoice','Draft')]):
        y=237+i*52;s+=box(58,y,461,49,'#29495c' if i%2 else '#325367')
        for x,v in zip([75,185,374],row):s+=t(x,y+31,v,15)
    return s+box(543,196,191,158,'#2d5763')+t(558,230,'Assistant',17,'#b9eed9','bold')+t(558,266,'Show open',16)+t(558,290,'sample rows',16)+t(558,331,'Dev only',14,'#f3d28d','bold')
def company_scene():
    s=box(41,136,716,281,'#1a3545')+t(61,169,'Sample company research table',19,'#b9ddf2','bold')
    for i,(n,a,b) in enumerate([('Alpha Works','Manufacturing','120 staff'),('Beta Studio','Design','48 staff'),('Gamma Supply','Wholesale','75 staff')]):
        y=192+i*69;s+=box(59,y,682,58,'#304e5d')+t(77,y+25,n,17,'#fff','bold')+t(318,y+25,a,16)+t(619,y+25,b,15,'#b6e8d0')
    return s+t(63,397,'Check the provider record and date before using it.',14,'#b7cdd5')
def security_scene():
    s=box(40,136,447,279,'#172c3c')+t(59,171,'Project scan • example results',19,'#f1c5a8','bold')
    for i,(label,status,c) in enumerate([('Dependencies','Review 2','#f2c487'),('Secrets','No exposed keys','#a8e5c1'),('Code findings','Review 1','#f2c487')]):
        y=194+i*67;s+=box(58,y,405,53,'#2a4454')+t(73,y+32,label,16)+t(282,y+32,status,15,c,'bold')
    return s+box(515,162,237,226,'#294653')+t(533,200,'AI assistant',18,'#bde9df','bold')+t(533,241,'Explain finding',16)+t(533,275,'Suggest a fix',16)+t(533,309,'Human review',16,'#f7d392','bold')
def dart_scene():
    s=box(42,138,713,275,'#1d384c')+t(62,173,'Sample project task board',20,'#a8d7f1','bold')
    for i,(h,cards,col) in enumerate([('To do',['Plan homepage','Draft copy'],'#a8cbe9'),('Doing',['Build layout','Test on phone'],'#f0d497'),('Done',['Choose colors','Collect photos'],'#b5e4bd')]):
        x=59+i*232;s+=box(x,194,213,183,'#2f5264')+t(x+14,225,h,18,col,'bold')
        for j,v in enumerate(cards):s+=box(x+12,246+j*58,189,46,'#456779')+t(x+22,276+j*58,v,15)
    return s+t(61,399,'Ask the assistant to list today’s unfinished tasks.',14,'#bed4dc')
def telemetry_scene():
    s=box(41,137,715,280,'#1a3447')+t(60,170,'Service health • sample telemetry',20,'#b9e4f4','bold')
    for i,(label,val,c) in enumerate([('Requests','4,280','#a5dfbc'),('Errors','18','#f4bc9b'),('Slow calls','7','#f4d48b')]):
        x=61+i*225;s+=box(x,194,204,105,'#2d5062')+t(x+16,226,label,17)+t(x+16,275,val,33,c,'bold')
    s+=line(66,371,720,371)
    pts=[(76,348),(160,345),(249,344),(334,319),(410,338),(500,333),(585,310),(701,326)]
    return s+'<polyline points="'+' '.join(f'{x},{y}' for x,y in pts)+'" fill="none" stroke="#8ccde5" stroke-width="4"/>'+t(64,400,'Investigate a spike, then inspect the original logs.',14,'#c3d5df')

REVIEW={
 'Box':('https://support.box.com/hc/en-us/articles/43847256139923-Managing-Box-MCP-Servers','Box’s hosted MCP server lets an authorized AI assistant search and work with files and Box AI tools in a Box account.','1. Ask your Box administrator whether the MCP integration is available on your plan. 2. Enable the approved integration and connect a compatible assistant through Box’s instructions. 3. Ask it to summarize two files in a test folder and check the originals.','Compare a sample installation plan with its quote and list any differences.','A Box account, an eligible plan, and administrator approval may be needed. The previous community GitHub repository is not the current hosted setup guide.','Compare files in a project folder','#b3dcf2',folder_scene),
 'Bright Data':('https://docs.brightdata.com/ai/mcp-server/overview','Bright Data gives an AI assistant tools to search and extract information from public web pages.','1. Open Bright Data’s MCP guide and choose a supported connection method. 2. Connect an assistant using your Bright Data account or token as instructed. 3. Test one public page, keep the source URL, and check the extracted facts.','Gather the headings and dates from three public product pages into a comparison note.','Account, usage limits, and pricing can apply. Check the current plan before a large crawl.','Research three public pages','#a7e7d1',web_scene),
 'CallHub':('https://github.com/callhub/callhub-mcp','CallHub’s MCP server connects an AI assistant to its outreach platform so it can inspect contacts, campaigns, and reports, and perform permitted actions.','1. Create a small test campaign in CallHub. 2. Follow the repository setup and connect an MCP-compatible assistant with a limited API credential. 3. Ask for a read-only campaign summary; review permissions before allowing contact or message changes.','Summarize a sample outreach campaign’s calls and follow-ups.','This is for people already using CallHub. Contact data and messaging actions need careful permission settings.','Summarize a sample campaign','#f3cda7',campaign_scene),
 'Chroma Package Search':('https://www.trychroma.com/package-search','Chroma Package Search lets a coding assistant search the source code of software packages so it can answer questions about how a library really works.','1. Open Chroma’s Package Search page and choose your coding assistant. 2. Follow its MCP connection guide. 3. Ask where one function lives in a package you use, then read the cited code before copying it.','Find the correct date-formatting function in a sample code library.','This is for coding projects and may require an API key depending on the connection. It is separate from Chroma’s database MCP server.','Find a function in library code','#a9e4d4',package_scene),
 'CoinGecko':('https://mcp.api.coingecko.com/','CoinGecko’s MCP server lets an AI assistant request cryptocurrency market data such as prices, volume, and historical charts.','1. Open the official MCP setup page and choose a supported assistant. 2. Connect the free server or your own Pro API key if needed. 3. Ask for one coin’s current price and timestamp, then verify the result on CoinGecko.','Make a sample market dashboard with a price trend and source time.','Market data changes quickly; the image uses invented sample numbers. Higher limits require a Pro API key.','Build a sample market dashboard','#d9ec9d',coin_scene),
 'Context 7':('https://context7.com/docs/resources/all-clients','Context7 supplies current software documentation to an AI coding assistant when you ask how to use a library or framework.','1. Pick your coding assistant in the official client guide. 2. Add Context7 using its current connection instructions. 3. Ask a specific library question and check the returned documentation and version before changing your code.','Ask how to configure a library and get a short answer grounded in its documentation.','This is most useful while coding. Some client setups use a Context7 API key.','Answer from current documentation','#bbe6bd',docs_scene),
 'Convex':('https://docs.convex.dev/ai/convex-mcp-server','Convex’s MCP server lets an AI coding assistant inspect a Convex app’s development database, functions, logs, and deployment information.','1. Open a Convex development project. 2. Follow the official MCP setup for your coding assistant. 3. Ask it to list tables or show a few sample rows in the development deployment. Check the selected deployment before running any action.','Inspect three sample project records and find which are still open.','A Convex project and a coding assistant are required. Production access has separate safeguards; begin with development data.','Inspect a development database','#a8def7',database_scene),
 'Coresignal':('https://coresignal.com/mcp-server/','Coresignal connects an AI assistant to its company, employee, and job-posting datasets for business research.','1. Open Coresignal’s MCP guide and check the available plan and data coverage. 2. Connect a supported assistant with your account authorization. 3. Ask for a few sample company records and check the source date and fields before using them.','Compare three example companies by industry and size in a research table.','A Coresignal account and applicable data access are required. Data coverage and freshness vary by record.','Compare company records','#acd9ed',company_scene),
 'Cycode':('https://github.com/cycodehq/cycode-cli/blob/main/README.md','Cycode’s CLI can expose security scanning tools to an AI coding assistant through MCP. It can help explain findings about code, dependencies, and secrets.','1. Set up and authenticate the Cycode CLI using its official README. 2. Add the CLI’s MCP command to a compatible coding assistant. 3. Scan a test project and ask for a summary; inspect each finding before changing code.','Review a sample project scan and prioritize two issues for a developer.','Requires a Cycode account and authenticated CLI. Do not paste real secret values into a chat prompt.','Review a security scan','#f3c6aa',security_scene),
 'Dart':('https://www.dartai.com/features/dart-mcp','Dart’s hosted MCP server connects an AI assistant to project tasks, boards, and documents in your Dart workspace.','1. Make a small test board in Dart. 2. Use Dart’s current MCP page to connect a compatible assistant and authorize the workspace. 3. Ask for today’s unfinished tasks and check the board before allowing edits.','Create a simple three-column project board and ask what remains to do.','The old local dart-mcp-server repository is deprecated. The hosted server is available on Dart plans including Personal, subject to current terms.','Organize a sample task board','#b6d8f4',dart_scene),
 'Dash0':('https://www.dash0.com/hub/integrations/int_dash0_mcp/overview','Dash0’s MCP server lets an AI assistant query monitoring data such as logs, metrics, and traces so a team can investigate an app issue.','1. Open Dash0’s MCP integration guide and connect a compatible assistant to an authorized organization. 2. Ask a read-only question about a test service’s error count. 3. Check the underlying logs and time range before drawing a conclusion.','Investigate a sample spike in application errors using a simple health dashboard.','A Dash0 account with telemetry is needed. The separate Agent0 external-MCP integration connects other tools into Dash0.','Investigate a sample error spike','#addfec',telemetry_scene),
}

rows=json.loads(DATA.read_text())
found=set()
for r in rows:
    if r['c']!='MCP servers' or r['s']!='Official Servers' or r['n'] not in REVIEW:continue
    name=r['n'];found.add(name)
    url,description,steps,example,note,caption,accent,scene=REVIEW[name]
    r.update(u=url,d=description,h=steps,e=example,p=note)
    filename=re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'.svg'
    r['i']='assets/mcp-official-examples/'+filename
    (ASSETS/filename).write_text(frame(name,caption,accent,scene()))
assert found==set(REVIEW),set(REVIEW)-found
assert len({r['u'].rstrip('/').lower() for r in rows})==len(rows)
DATA.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
checked=json.loads(CHECKED.read_text())
for name,details in REVIEW.items():
    checked[details[0]]={'status':'reviewed','checked_at':'2026-12-01','method':'Official provider documentation or repository reviewed'}
CHECKED.write_text(json.dumps(checked,ensure_ascii=False,indent=2)+'\n')
page=ROOT/'classic.html'
html=page.read_text()
old="fetch('./audit/mcp-official-checked.json')"
new="fetch('./audit/mcp-official-checked.json?v=official-batch-2')"
assert old in html or new in html
page.write_text(html.replace(old,new))
plan=ROOT/'CONTINUATION-PLAN.md'
text=plan.read_text()
note='\n- December 1, 2026: Second official MCP batch reviewed 11 more provider entries (Box through Dash0), for 19 bespoke official-provider example images total. Updated Box and Dart from older local/community setup to hosted provider guidance, Convex to its current official developer guide, and recorded provider-page reviews in `audit/mcp-official-checked.json`. MCP remains 5,430 imported rows, 5,325 visible after existing broken-link filters. The other entries remain provisional until individually reviewed. See `audit/mcp-official-batch-2.md`.\n'
if note not in text:plan.write_text(text+note)
print('Reviewed',len(found),'official MCP entries; total imported rows',len(rows))
