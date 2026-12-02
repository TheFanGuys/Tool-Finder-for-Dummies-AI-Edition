"""Remove the last confirmed dead or irrelevant Agent skills import entries."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
catalog=root/'deep-library.json';rows=json.loads(catalog.read_text())
retries=json.loads((root/'audit/agent-skills-retries.json').read_text())['results']
dead={(x['name'],x['url']):x['reason'] for x in retries if x.get('reason','').startswith('HTTP 404')}
removed=[];kept=[]
for row in rows:
 key=(row['n'],row.get('v') or row['u'])
 reason=dead.get(key)
 if row.get('c')=='Agent skills' and row['n']=='Claude Community':reason='Outdated community URL; not an individual skill'
 if row.get('c')=='Agent skills' and row['n']=='notiondevs/Notion Skills for Claude':reason='Source page has no accessible content after retry'
 if reason and row.get('c')=='Agent skills':removed.append({'name':row['n'],'url':row['u'],'reason':reason})
 else:kept.append(row)
catalog.write_text(json.dumps(kept,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-final-link-cleanup.json').write_text(json.dumps({'removed':removed,'count':len(removed)},indent=2)+'\n')
print('Removed',len(removed),'remaining invalid links')
