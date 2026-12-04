"""Review eight official MCP links and replace two deprecated listings.

Sources are in audit/mcp-official-batch.md. Run on a full checkout because
deep-library.json is too large for the GitHub contents connector.
"""
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'deep-library.json'
ASSETS = ROOT / 'assets' / 'mcp-official-examples'
ASSETS.mkdir(parents=True, exist_ok=True)

def text(x, y, value, size=18, color='#eaf5f5', weight='normal'):
    from xml.sax.saxutils import escape
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" font-family="Arial,sans-serif">{escape(value)}</text>'

def rect(x,y,w,h,fill,rx=12,stroke='none'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"/>'

def frame(title, subtitle, accent, scene):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500">
    <rect width="800" height="500" fill="#101b29"/>
    {rect(18,18,764,464,'#1b2d3b',18,'#466070')}
    {rect(18,18,764,64,'#293d49',18)}
    <circle cx="47" cy="50" r="7" fill="#f48e92"/><circle cx="70" cy="50" r="7" fill="#f4c579"/><circle cx="93" cy="50" r="7" fill="#8addaa"/>
    {text(123,56,title,25,'#f2f7f5','bold')}
    {text(38,110,subtitle,16,accent,'bold')}
    {scene}
    {text(38,465,'Simulated project example • not a product screenshot',13,'#94aeb8')}
    </svg>'''

def scene_semgrep():
    return (rect(39,132,445,292,'#132430')+
      text(59,164,'checkout.ts • security review',18,'#e4f5f1','bold')+
      rect(59,184,405,42,'#493a40',7)+text(76,211,'- const key = process.env.SECRET_KEY',16,'#ffadb2')+
      rect(59,231,405,42,'#274c43',7)+text(76,258,'+ use restricted token scope',16,'#a6e7bf')+
      rect(59,294,405,95,'#213844',9)+text(75,322,'Finding: exposed credential',16,'#f5c47b','bold')+
      text(75,349,'Severity  HIGH   •   Fix suggested',15)+
      rect(507,132,254,292,'#213746')+
      text(526,171,'AI review summary',19,'#a8dbed','bold')+
      text(526,216,'1 finding in this branch',16)+text(526,250,'Suggested patch ready',16)+
      rect(528,287,206,46,'#6ec3a9',8)+text(544,317,'Review proposed fix',15,'#10262b','bold'))

def scene_stripe():
    return (rect(40,134,319,286,'#192b4b')+
      text(62,169,'Payment workspace',19,'#bdccff','bold')+
      rect(61,188,277,102,'#344e7b')+text(78,223,'Invoice INV-1048',17)+
      text(78,255,'Amount due  $125.00',22,'#ffffff','bold')+
      rect(61,307,277,78,'#284d47')+text(78,340,'Status  •  Open',18,'#a4e5c9')+
      text(78,367,'Customer  Demo Studio',15)+
      rect(391,143,360,65,'#354667')+text(413,171,'Assistant asks:',15,'#bed0fd')+
      text(413,195,'Which test invoices are open?',16)+
      rect(391,226,360,165,'#253b58')+text(413,258,'Stripe responds',18,'#d0d9ff','bold')+
      text(413,295,'INV-1048 • Demo Studio',16)+text(413,327,'$125.00 due • test mode',16)+
      rect(413,352,186,26,'#7666c7',8)+text(425,371,'Read only example',13,'#fff'))

def scene_tinybird():
    bars=''.join(rect(88+i*59,359-h,35,h,'#7edbbd',5) for i,h in enumerate([78,120,94,156,187,148,213,180]))
    return (rect(40,132,720,289,'#162e3a')+text(62,165,'Daily active users • sample analytics',19,'#b6f0d8','bold')+
      '<path d="M73 361H728 M73 301H728 M73 241H728 M73 181H728" stroke="#385666" stroke-width="2"/>'+
      bars+text(84,397,'Mon',14)+text(264,397,'Thu',14)+text(496,397,'Sun',14)+
      rect(560,172,168,74,'#2b4b4b')+text(576,201,'Latest total',14,'#b5ddcf')+
      text(576,230,'12,480',25,'#fff','bold')+
      text(64,448,'Ask the AI assistant for a trend; check the source data before sharing.',14,'#b7cbd0'))

def scene_zapier():
    nodes=[(45,'New email','#e4ac78'),(300,'AI summary','#a7bbef'),(555,'Task created','#a9dfb8')]
    s=rect(38,145,724,260,'#152936')
    for x,label,c in nodes:
        s+=rect(x,206,200,120,'#284451',15,c)+text(x+18,243,label,18,'#fff','bold')+text(x+18,278,'Sample workflow step',14,'#b5ced1')
    s+='<path d="M246 265h49m-13-11 13 11-13 11 M501 265h49m-13-11 13 11-13 11" fill="none" stroke="#c8edca" stroke-width="4"/>'
    return s+text(55,377,'Review each proposed action before the assistant sends or creates anything.',15,'#c8d6d5')

def scene_azure():
    s=rect(38,131,724,291,'#172b3d')
    cols=[('To do',['#2048 Login issue','#2051 API docs'],'#8ec4fa'),
          ('In progress',['#2034 Tests','#2042 Mobile layout'],'#f2c980'),
          ('Done',['#2009 Release notes','#2018 Search fix'],'#9ae1b7')]
    for i,(heading,items,color) in enumerate(cols):
        x=56+i*233
        s+=rect(x,157,216,232,'#284354')+text(x+14,190,heading,18,color,'bold')
        for j,item in enumerate(items):
            s+=rect(x+12,212+j*70,192,53,'#385364',8)+text(x+22,244+j*70,item,15)
    return s+text(58,445,'AI assistant: summarize open work items for this sprint.',15,'#b8d2df')

def scene_baserow():
    s=rect(37,132,726,283,'#152c34')+rect(54,155,692,46,'#335b57',5)
    for x,label in [(68,'Project'),(273,'Owner'),(432,'Status'),(602,'Due date')]:
        s+=text(x,185,label,16,'#d1f2dd','bold')
    rows=[('Patio estimate','Chris','In review','Dec 8'),('Site survey','Alex','Ready','Dec 12'),('Quote follow-up','Sam','Waiting','Dec 15')]
    for i,row in enumerate(rows):
        y=207+i*62;s+=rect(54,y,692,58,'#23414a' if i%2==0 else '#2c4d54',2)
        for x,val in zip([68,273,432,602],row):s+=text(x,y+36,val,15)
    return s+text(58,447,'Ask: Which sample projects are still waiting?',15,'#b9d8d4')

def scene_browserbase():
    return (rect(39,132,520,288,'#eef2ee',9)+rect(39,132,520,43,'#c7d5d4',9)+
      text(61,160,'example.com  /  product guide',15,'#244048')+
      rect(60,194,478,76,'#496e78')+text(77,227,'A sample web page',24,'#fff','bold')+
      text(77,255,'Research notes and product details',16)+
      rect(61,287,213,92,'#d8e7e2')+text(79,316,'Key facts',18,'#244048','bold')+
      text(79,344,'Three useful headings',14,'#42626a')+
      rect(290,287,247,92,'#d8e7e2')+text(309,316,'Source captured',18,'#244048','bold')+
      text(309,344,'Page title and URL',14,'#42626a')+
      rect(581,149,176,251,'#264759')+text(599,187,'AI browser',18,'#a9dbef','bold')+
      text(599,231,'Navigate',15)+text(599,266,'Read heading',15)+text(599,301,'Extract facts',15)+
      rect(597,337,140,35,'#86cce1',8)+text(611,360,'Review result',14,'#13323d','bold'))

def scene_browserstack():
    s=rect(40,132,720,286,'#142d3d')+text(61,167,'Cross-browser test matrix • example app',19,'#bfe7f2','bold')
    devices=[(65,'Desktop Chrome',True),(295,'Mobile Safari',True),(525,'Android Chrome',False)]
    for x,label,ok in devices:
        s+=rect(x,197,207,167,'#284658',12)+text(x+16,230,label,16,'#e6f5f2','bold')
        s+=rect(x+26,247,155,62,'#e5eff0',5)+rect(x+36,257,135,11,'#aac7d0',3)
        s+=rect(x+36,280,91,12,'#93b3bd',3)
        s+=text(x+17,340,'PASS' if ok else 'CHECK',17,'#9ce3b9' if ok else '#f3c07a','bold')
    return s+text(62,391,'Review one layout mismatch before changing your app.',15,'#b9d9dc')

SCENES={
 'Semgrep':scene_semgrep,'Stripe':scene_stripe,'Tinybird':scene_tinybird,
 'Zapier':scene_zapier,'Azure DevOps':scene_azure,'Baserow':scene_baserow,
 'Browserbase':scene_browserbase,'BrowserStack':scene_browserstack}
COLORS={'Semgrep':'#9be3c0','Stripe':'#c3bbff','Tinybird':'#8ee9ce',
        'Zapier':'#f3cf8a','Azure DevOps':'#a5d9fc','Baserow':'#b4efd3',
        'Browserbase':'#9addf3','BrowserStack':'#b9e7ed'}
REVIEW={
 'Semgrep':{
   'u':'https://semgrep.dev/blog/2026/semgrep-mcp-server/',
   'd':'Connect an AI coding assistant to Semgrep security findings and scans so it can explain risks and propose fixes.',
   'h':'1. Read Semgrep’s current MCP setup and check that your organization has access to the beta. 2. Connect a supported AI coding assistant using the permission scope your team allows. 3. Ask it to summarize findings for a test branch. Review suggested fixes before changing code.',
   'e':'Ask an assistant to compare a test branch with the main branch and summarize new security findings.',
   'p':'This is a security connection for a coding assistant. The current hosted beta requires an eligible Semgrep organization; the older standalone repository is deprecated.',
   'subtitle':'A code finding becomes a reviewable fix'},
 'Stripe':{
   'u':'https://github.com/stripe/ai/blob/main/tools/modelcontextprotocol/README.md',
   'd':'Stripe’s MCP connection lets an AI assistant work with Stripe payment information and tools under the access you grant.',
   'h':'1. Open Stripe’s current MCP guide and choose a compatible AI client. 2. Connect the hosted Stripe MCP server using an appropriately restricted key or the authentication method in the guide. 3. Start in Stripe test mode: ask for a list of test invoices and review the result before allowing changes.',
   'e':'Ask an assistant to list open test invoices and draft a payment follow-up summary without charging anyone.',
   'p':'For payment experiments, use test mode and narrowly scoped access. The old stripe/agent-toolkit URL moved to stripe/ai.',
   'subtitle':'A test invoice summarized in an AI workspace'},
 'Tinybird':{
   'u':'https://www.tinybird.co/docs/forward/query-data/mcp',
   'd':'Connect an AI assistant to a Tinybird analytics workspace so it can explore data and call published data endpoints.',
   'h':'1. Create a Tinybird workspace with sample data and a token limited to the data you want to expose. 2. Follow Tinybird’s MCP guide to add its hosted server to a compatible AI client. 3. Ask for the trend in a sample metric, then compare the answer with the source table.',
   'e':'Ask an assistant to chart the last week of sample daily active users and explain the trend.',
   'p':'The older mcp-tinybird repository is deprecated. Current setup uses Tinybird’s hosted MCP server and a scoped workspace token.',
   'subtitle':'A data question becomes an analytics chart'},
 'Zapier':{
   'u':'https://docs.zapier.com/mcp/quickstart',
   'd':'Connect an AI assistant to selected actions in other apps through Zapier, such as finding an email or adding a task.',
   'h':'1. Create a Zapier MCP server and choose your AI client. 2. Add only the app actions you need, connect those accounts, and follow the Connect instructions. 3. Ask the assistant what actions are available. Test a read-only action first, and review any send or create action before it runs.',
   'e':'Have an assistant summarize a sample email and prepare a task for you to review.',
   'p':'A Zapier account, a compatible AI client, and at least one connected app are needed. Actions available to the assistant depend on what you enable.',
   'subtitle':'Email → AI summary → task draft'},
 'Azure DevOps':{
   'u':'https://learn.microsoft.com/en-us/azure/devops/mcp-server/remote-mcp-server?view=azure-devops',
   'd':'Microsoft’s MCP server lets an AI coding assistant read Azure DevOps projects, work items, repositories and other team information.',
   'h':'1. Check Microsoft’s supported clients and confirm your Azure DevOps organization uses Microsoft Entra ID. 2. Add the hosted MCP URL for your organization in a supported client and sign in. 3. Ask it to list work items in a test project; check its permissions before enabling edits.',
   'e':'Ask an assistant to summarize the open work items in a sample sprint board.',
   'p':'The hosted server is Microsoft’s recommended route. Some AI clients need the local server or extra Entra setup; follow the client-specific table.',
   'subtitle':'A sprint board summarized for a team'},
 'Baserow':{
   'u':'https://baserow.io/user-docs/mcp-server',
   'd':'Baserow’s MCP server lets an AI assistant search and work with tables, apps and automations in a Baserow workspace.',
   'h':'1. Make a small test table in Baserow. 2. Follow its MCP guide to connect a compatible assistant and select the workspace it may access. 3. Ask for rows with a test status such as “Waiting”; check the answer before granting edit access.',
   'e':'Ask an assistant which rows in a sample project tracker still need follow-up.',
   'p':'You need a Baserow account and access to the workspace. Direct ChatGPT and Claude connections use account authorization rather than a manually copied API token.',
   'subtitle':'A project table answers a plain-language question'},
 'Browserbase':{
   'u':'https://www.browserbase.com/mcp',
   'd':'Browserbase’s hosted MCP server gives an AI assistant a cloud browser to open pages, read content and perform web tasks.',
   'h':'1. Open Browserbase’s MCP setup and obtain an API key. 2. Add its hosted server to a compatible MCP client using the authentication method shown in the guide. 3. Ask it to open a public test page and report the main heading; inspect the result and session before allowing form actions.',
   'e':'Ask an assistant to open a public product page and extract its title and three key details.',
   'p':'The old self-hosted GitHub reference repository is archived. Browserbase recommends its hosted server for the simplest setup.',
   'subtitle':'A browser agent collects a page summary'},
 'BrowserStack':{
   'u':'https://github.com/browserstack/mcp-server',
   'd':'BrowserStack’s MCP server lets an AI coding assistant manage and inspect tests on its browser and device testing platform.',
   'h':'1. Read BrowserStack’s MCP setup and connect your BrowserStack account in a supported AI client. 2. Choose a small test project. 3. Ask the assistant to list recent test results or run a test on a sample page; review failures before changing code.',
   'e':'Ask an assistant to compare a sample app on desktop Chrome, mobile Safari and Android Chrome.',
   'p':'This is for testing sites and apps, not a general chat assistant. A BrowserStack account and permitted test project are needed.',
   'subtitle':'One app checked across three browsers'}
}

rows=json.loads(DATA.read_text())
removed={'E2B','AWS Nova Canvas'}
out=[]
found=set()
for row in rows:
    if row['c']!='MCP servers' or row['s']!='Official Servers':
        out.append(row);continue
    name=row['n']
    if name in removed:
        continue
    if name in REVIEW:
        found.add(name)
        info=REVIEW[name]
        row.update({k:info[k] for k in ('u','d','h','e','p')})
        filename=re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'.svg'
        row['i']='assets/mcp-official-examples/'+filename
        svg=frame(name,info['subtitle'],COLORS[name],SCENES[name]())
        (ASSETS/filename).write_text(svg)
        ET.fromstring(svg)
    out.append(row)
assert found==set(REVIEW),set(REVIEW)-found
assert len(rows)-len(out)==2
assert len({r['u'].rstrip('/').lower() for r in out})==len(out)
DATA.write_text(json.dumps(out,ensure_ascii=False,separators=(',',':'))+'\n')

page=ROOT/'classic.html'
s=page.read_text()
s=s.replace('use:importExample(r),firstStep:r.h||importStep(r),beginnerUse:importExample(r)',
            'use:r.e||importExample(r),firstStep:r.h||importStep(r),beginnerUse:r.e||importExample(r)')
s=s.replace("'MCP servers':[['Web & research'",
            "'MCP servers':[['Official providers','MCP connections maintained by their product makers.',r=>r.subcat==='Official Servers'],['Web & research'")
assert 'beginnerUse:r.e||importExample(r)' in s
assert "'MCP servers':[['Official providers'" in s
page.write_text(s)
print('Reviewed eight official MCP entries, removed two deprecated entries.')
