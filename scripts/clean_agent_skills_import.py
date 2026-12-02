"""Remove scraped advertisements and correct misleading imported skill headings."""
import json
from collections import Counter
from pathlib import Path

root=Path(__file__).resolve().parents[1]
path=root/'deep-library.json'
records=json.loads(path.read_text())
before=[r for r in records if r.get('c')=='Agent skills']
removed=[]
for r in before:
    if r.get('s')=='Sponsors':
        removed.append({'name':r['n'],'url':r['u'],'reason':'Advertisement imported from a third-party list, not an agent skill'})
records=[r for r in records if not (r.get('c')=='Agent skills' and r.get('s')=='Sponsors')]
for r in records:
    if r.get('c')!='Agent skills':continue
    if r.get('s')=='Official Skills by':r['s']='Publisher skill listings'
    if r.get('s')=='TypeScript Skills':r['s']='Developer skills'
    if 'officialskills.sh/' in r['u']:
        r['t']='Community directory entry'
    if r['n']=='Agent Trust Hub':
        r['c']='Dev tools, APIs & lists'
        r['s']='AI security resources'
    if r['n']=='crawlbase/crawlbase-mcp':
        r['c']='MCP servers'
        r['s']='Web data connectors'
    if r['n']=='busabase/busabase':
        r['c']='AI agents'
        r['s']='Database agents'
    if r['n']=='career-ops-hq/career-ops':
        r['c']='AI agents'
        r['s']='Career agents'
after=[r for r in records if r.get('c')=='Agent skills']
assert len(before)==1411 and len(removed)==3 and len(after)==1404
assert len({r['u'] for r in after})==len(after)
path.write_text(json.dumps(records,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-import-cleanup.json').write_text(json.dumps({
 'before':len(before),'after':len(after),'removed':removed,
 'moved':[{'name':n,'destination':next(r['c'] for r in records if r['n']==n)} for n in ('Agent Trust Hub','crawlbase/crawlbase-mcp','busabase/busabase','career-ops-hq/career-ops')],
 'subcategories':dict(Counter(r['s'] for r in after)),
 'remaining_status':'Unreviewed individually; not complete'
},indent=2)+'\n')
print('Cleaned',len(before),'to',len(after),'Agent skills; individual review pending')
