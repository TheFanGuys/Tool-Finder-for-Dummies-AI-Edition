"""Review ten MCP provider cards and remove a defunct repository entry."""
from pathlib import Path
from xml.sax.saxutils import escape
import json,re,xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'deep-library.json'
CHECKED=ROOT/'audit/mcp-official-checked.json'
ASSETS=ROOT/'assets/mcp-official-examples'
ASSETS.mkdir(parents=True,exist_ok=True)

def t(x,y,value,size=17,color='#eef6f4',bold=False):
 return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{"bold" if bold else "normal"}" font-family="Arial,sans-serif">{escape(value)}</text>'
def b(x,y,w,h,color,r=9):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>'
def scene(name,subtitle,accent,body):
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">{b(0,0,800,500,"#101b29",0)}{b(18,18,764,464,"#1b2d3b",18)}{b(18,18,764,64,"#293d49",18)}<circle cx="49" cy="50" r="7" fill="#f48e92"/><circle cx="72" cy="50" r="7" fill="#f4c579"/><circle cx="95" cy="50" r="7" fill="#8addaa"/>{t(123,57,name,25,"#fff",True)}{t(38,109,subtitle,16,accent,True)}{body}{t(38,464,"Simulated project example • not a product screenshot",13,"#9bb3b9")}</svg>'
 ET.fromstring(svg)
 return svg

def deepwiki():
 s=b(41,135,330,282,'#1b3c4d')+t(59,171,'Public code repository',19,'#b8e5f5',True)
 for i,(n,v) in enumerate([('README','Project overview'),('src/app.ts','Main feature'),('tests/app.test.ts','Example checks')]):
  y=193+i*67;s+=b(59,y,293,56,'#345567')+t(74,y+24,n,16,'#fff',True)+t(74,y+44,v,13)
 s+=b(403,153,353,245,'#254957')+t(423,191,'AI code guide',20,'#b5edd9',True)+t(423,235,'Where is search handled?',18)+b(423,267,311,97,'#35645e')+t(440,298,'Answer: src/app.ts',17,'#fff',True)+t(440,329,'Open cited file to check',15)
 return s
def eleven():
 s=b(42,139,717,276,'#1e304c')+t(62,172,'Sample narration project',20,'#cfcbff',True)
 s+=b(61,197,449,173,'#2c4768')+t(79,228,'Script: A walk through the old city',17)
 for i,h in enumerate([20,36,53,29,65,75,40,26,57,45,32,67,37,21]):s+=b(81+i*28,328-h,14,h,'#a4b4f4',4)
 s+=b(539,195,195,174,'#454c79')+t(557,231,'Voice preview',18,'#fff',True)+t(557,270,'0:28',30,'#d8d0ff',True)+b(557,302,156,42,'#a898ea')+t(585,329,'Play audio',16,'#152345',True)
 return s
def fibery():
 s=b(41,138,717,277,'#1b3943')+t(59,171,'Feedback-to-roadmap example',19,'#b4e8d3',True)
 for i,(heading,items,c) in enumerate([('New',['Search request','Export PDF'],'#a5d6ec'),('Planned',['Mobile layout','Faster filters'],'#f1d092'),('Done',['Saved list','Category menu'],'#a9e4bd')]):
  x=58+i*233;s+=b(x,193,214,177,'#31525d')+t(x+13,224,heading,18,c,True)
  for j,item in enumerate(items):s+=b(x+12,245+j*55,189,43,'#466974')+t(x+22,273+j*55,item,15)
 return s+t(62,398,'Ask which feedback is planned; review before editing.',14,'#c5d7d4')
def financial():
 s=b(42,137,716,280,'#173744')+t(60,171,'Example company financials',20,'#c4e3bc',True)
 for i,(n,v) in enumerate([('Revenue','$12.4M'),('Operating cost','$9.1M'),('Cash flow','$2.2M')]):
  x=60+i*226;s+=b(x,196,207,102,'#2e5661')+t(x+16,227,n,16)+t(x+16,274,v,29,'#b8e6c2',True)
 s+=b(61,319,665,63,'#28505b')+t(80,346,'Source: sample filing',17,'#fff',True)+t(80,371,'Illustrative numbers • verify the real statement and period',14)
 return s
def domain():
 s=b(42,137,717,279,'#183943')+t(60,171,'Name ideas for a new project',20,'#b6ebd1',True)
 for i,(n,status,c) in enumerate([('atlasstudio.dev','Available','#a7e2bd'),('atlasstudio.com','Taken','#f2b9a0'),('atlasstudio.org','Check again','#f1d38d')]):
  y=194+i*66;s+=b(60,y,678,55,'#315762')+t(77,y+34,n,19,'#fff',True)+b(555,y+11,166,34,'#42665f')+t(573,y+34,status,16,c,True)
 return s+t(63,402,'Availability can change before checkout.',14,'#c2d9d6')
def dreamfactory():
 s=b(41,137,715,279,'#183a43')+t(59,171,'Example customer database',20,'#bce9db',True)
 s+=b(60,194,460,43,'#3d6969')
 for x,n in [(76,'Customer'),(274,'Job'),(433,'Status')]:s+=t(x,223,n,15,'#fff',True)
 for i,(a,c,d) in enumerate([('Chris','Patio','Open'),('Alex','Survey','Done'),('Sam','Quote','Review')]):
  y=244+i*49;s+=b(60,y,460,46,'#2b545d' if i%2 else '#345f65')
  for x,n in zip([76,274,433],[a,c,d]):s+=t(x,y+29,n,15)
 s+=b(546,185,186,196,'#315760')+t(561,220,'MCP access',18,'#c2f1db',True)+t(561,260,'Read table',16)+t(561,295,'Answer query',16)+t(561,338,'Limited role',15,'#efd39f',True)
 return s
def firecrawl():
 s=b(40,135,465,281,'#e4eee9')+b(40,135,465,41,'#b2d4c7')+t(57,162,'Public webpage • example',16,'#183a3d',True)
 s+=b(58,194,430,57,'#638f80')+t(73,228,'Product guide and specifications',20,'#fff',True)
 for i,x in enumerate(['Title and date','Key features','Source page URL']):s+=t(75,288+i*32,'•  '+x,16,'#294f51')
 s+=b(532,155,218,241,'#2b5658')+t(550,193,'AI extraction',18,'#c8f2dc',True)
 for i,x in enumerate(['Search','Read page','Extract facts','Check source']):s+=b(548,214+i*42,183,34,'#41716c')+t(562,237+i*42,x,15)
 return s
def cloudrun():
 s=b(41,136,717,279,'#1b3650')+t(59,170,'Sample app deployment',20,'#b8ddf6',True)
 for i,(n,d) in enumerate([('Source code','Small web app'),('Build','Container ready'),('Cloud Run','Test URL live')]):
  x=57+i*237;s+=b(x,208,216,128,'#315574')+t(x+17,247,n,19,'#fff',True)+t(x+17,278,d,16,'#c4e2ef')
  if i<2:s+=t(x+208,281,'→',25,'#d5e9bf',True)
 return s+b(58,360,682,37,'#2c5c6a')+t(76,386,'Review permissions and test before a public release.',15)
def harness():
 s=b(43,138,713,277,'#1c3747')+t(60,172,'Sample software delivery pipeline',19,'#b4e7d7',True)
 for i,(n,v,c) in enumerate([('Build','Passed','#9fe1b8'),('Test','Passed','#9fe1b8'),('Deploy','Needs review','#f2d18c')]):
  x=60+i*229;s+=b(x,208,209,136,'#345564')+t(x+17,245,n,19,'#fff',True)+b(x+16,268,176,49,'#456b69')+t(x+30,300,v,16,c,True)
  if i<2:s+=t(x+209,283,'→',24,'#b8dfd6',True)
 return s+t(61,392,'Ask what failed; approve changes in Harness itself.',15,'#c5d7d8')
def hostinger():
 s=b(41,138,717,278,'#1e3850')+t(59,173,'Example hosting dashboard',20,'#bdd9fb',True)
 for i,(a,d) in enumerate([('Website','tool-demo.example'),('Domain','DNS records'),('VPS','Server status')]):
  y=195+i*66;s+=b(60,y,423,56,'#345878')+t(77,y+23,a,17,'#fff',True)+t(245,y+23,d,16,'#c6e2ee')
 s+=b(511,195,224,191,'#2d5164')+t(529,230,'AI assistant',19,'#c5eaf0',True)+t(529,270,'List my sites',16)+t(529,306,'Check one domain',16)+t(529,351,'Review changes',15,'#f4d19b',True)
 return s

REVIEW={
 'DeepWiki by Devin':('https://docs.devin.ai/work-with-devin/deepwiki-mcp','DeepWiki connects an AI assistant to generated explanations of public code repositories. It can answer questions about a project and point to its files.','1. Open the DeepWiki MCP guide and add its public server to a compatible assistant. 2. Choose one public GitHub project. 3. Ask where a feature is implemented, then open the cited files to confirm.','Find where a sample project handles search and read the related code.','The public server is for public repositories. Private repository access follows a separate authenticated Devin route.','Explain a public code repository','#b4e5ef',deepwiki),
 'ElevenLabs':('https://elevenlabs.io/docs/eleven-api/resources/mcp-server','ElevenLabs’ hosted MCP server lets an AI assistant create speech, sound and other media in an ElevenLabs workspace.','1. Open the official hosted MCP guide and connect a supported assistant. 2. Sign in and approve the workspace permissions. 3. Generate one short sample narration, listen to it, and check the credits used.','Create a 28-second narration preview for a sample project.','The old local MCP repository and player are deprecated. Generations use workspace credits; check the current plan and rights before publishing audio.','Make a short narration preview','#cfc7ff',eleven),
 'Fibery':('https://fibery.com/features/mcp-server','Fibery’s hosted MCP server connects an AI assistant to its project workspace, where it can read feedback, boards and documents and perform permitted updates.','1. Create a small test board in Fibery. 2. Open Settings → Features → Fibery MCP and connect a supported assistant with account authorization. 3. Ask which feedback items are planned, then review the board before allowing edits.','Turn sample customer feedback into a three-column roadmap.','The older local GitHub server is archived. A Fibery account and suitable permissions are required.','Turn feedback into a roadmap','#b5e8d1',fibery),
 'Financial Datasets':('https://www.financialdatasets.ai/','Financial Datasets supplies market, company and filing data to AI assistants through an MCP server.','1. Review the provider’s data coverage and pricing. 2. Connect a compatible assistant using its hosted MCP instructions and account credentials. 3. Request one company’s filed financial statement for a specified year; check the filing and units before using the numbers.','Make a small comparison of revenue, cost and cash flow from a sample company filing.','MCP calls can count toward paid usage. The illustrated dollar figures are invented examples, not investment data or advice.','Compare a company filing','#cce7b4',financial),
 'Find-A-Domain':('https://findadomain.dev/mcp','Find a Domain lets an AI assistant check whether a proposed website name is available under different domain endings.','1. Open its MCP tools page and connect the listed server address to a compatible assistant. 2. Ask it to check one project name under .com, .org and .dev. 3. Recheck availability at a registrar before buying anything.','Compare three domain names for a new sample site.','Availability may change and a result is not a reservation. Domain purchase and pricing happen elsewhere.','Check three domain endings','#b5e8d3',domain),
 'DreamFactory':('https://academy.dreamfactory.com/modules/docs/module-01-full','DreamFactory can expose selected database tables to an AI assistant through an MCP service, using the access rules you configure.','1. Set up a DreamFactory test instance with a sample database. 2. Follow the official MCP service guide to choose tables and a limited access role. 3. Connect a compatible assistant and ask it to list three sample rows; check the permission boundary before using real data.','Ask an assistant which sample customer jobs are still open.','This is a technical setup for a DreamFactory administrator. Current DreamFactory 7.4+ has a built-in MCP service; protect private data with limited roles.','Query a sample customer table','#b7e9d8',dreamfactory),
 'Firecrawl':('https://github.com/firecrawl/firecrawl-mcp-server','Firecrawl’s MCP server lets an AI assistant search the web and turn public pages or documents into usable text for research.','1. Read the provider’s hosted MCP setup. 2. Connect the keyless endpoint for a small test or use account authorization for more tools. 3. Extract one public page and compare the title, date and facts with the original URL.','Extract key facts from a sample public product guide, keeping the source link.','The free keyless endpoint is rate limited and exposes fewer tools. Larger crawling and browser actions can require an account or key.','Extract a public product page','#b4e7d3',firecrawl),
 'Google Cloud Run':('https://docs.cloud.google.com/run/docs/use-cloud-run-mcp','Google’s Cloud Run MCP server lets an AI coding assistant inspect and manage Cloud Run services, including deploying a test app when authorized.','1. Create or choose a Google Cloud test project with Cloud Run enabled. 2. Follow Google’s remote MCP setup and grant only the needed permissions. 3. Ask the assistant to list test services before attempting a deployment; review costs and access settings.','Deploy a small sample web app to a test Cloud Run service.','A Google Cloud account, project and billing may be required. Publishing a service can incur costs and expose it according to the chosen permissions.','Deploy a small test app','#b9ddf7',cloudrun),
 'Harness':('https://developer.harness.io/docs/platform/harness-ai/connect-with-ai/harness-mcp-server/hosted-mcp/','Harness’s hosted MCP server lets a coding assistant inspect permitted pipelines, projects and delivery information in a Harness account.','1. Confirm with your Harness administrator that hosted MCP and OAuth are enabled. 2. Follow Harness’s client setup and sign in. 3. Ask for the status of a test pipeline; inspect any failed stage in Harness before making changes.','Summarize a sample build, test and deployment pipeline.','Hosted MCP is for Harness SaaS accounts with account enablement. Self-hosted setup has a different API-key route.','Inspect a delivery pipeline','#b8e8d5',harness),
 'Hostinger':('https://www.hostinger.com/support/11079316-hostinger-api-mcp-server/','Hostinger’s MCP server lets an AI assistant inspect and manage permitted websites, domains and hosting services in your Hostinger account.','1. Open Hostinger’s MCP setup guide and connect a compatible assistant to its hosted server. 2. Authorize access through your Hostinger account. 3. Ask for a list of your test sites, then review any proposed domain or server changes before approving them.','Check a sample website, its domain records and server status in one place.','Requires a Hostinger account and suitable service access. The Hostinger Agent feature that connects outward to other MCP tools is a different product flow.','Inspect a hosting dashboard','#bddcf2',hostinger),
}

rows=json.loads(DATA.read_text());out=[];found=set();removed=0
for r in rows:
 if r['c']=='MCP servers' and r['n']=='firecrawl/firecrawl-mcp-server':removed+=1;continue
 if r['c']=='MCP servers' and r['s']=='Official Servers':
  if r['n']=='FetchSERP':removed+=1;continue
  if r['n'] in REVIEW:
   name=r['n'];found.add(name)
   u,d,h,e,p,subtitle,accent,draw=REVIEW[name]
   r.update(u=u,d=d,h=h,e=e,p=p)
   filename=re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'.svg'
   r['i']='assets/mcp-official-examples/'+filename
   (ASSETS/filename).write_text(scene(name,subtitle,accent,draw()))
 out.append(r)
assert found==set(REVIEW),(found,set(REVIEW)-found)
assert removed==2
assert len({r['u'].rstrip('/').lower() for r in out})==len(out)
DATA.write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')
checked=json.loads(CHECKED.read_text())
for u,*_ in REVIEW.values():checked[u]={'status':'reviewed','checked_at':'2026-12-01','method':'Official provider page or repository reviewed'}
CHECKED.write_text(json.dumps(checked,ensure_ascii=False,indent=2)+'\n')
page=ROOT/'classic.html';html=page.read_text()
old="fetch('./audit/mcp-official-checked.json?v=official-batch-2')"
assert html.count(old)==1
page.write_text(html.replace(old,"fetch('./audit/mcp-official-checked.json?v=official-batch-3')"))
plan=ROOT/'CONTINUATION-PLAN.md';text=plan.read_text()
note='\n- December 1, 2026: Third official MCP batch reviewed ten more provider cards, removed the defunct FetchSERP repository entry, and merged a duplicate Firecrawl repository row. There are now 29 bespoke official-provider card images and 5,428 imported MCP rows. The remaining entries are provisional. See `audit/mcp-official-batch-3.md`.\n'
if note not in text:plan.write_text(text+note)
print('Reviewed 10 official providers, removed FetchSERP and one Firecrawl duplicate, remaining imported MCP:',sum(r['c']=='MCP servers' for r in out))
