"""Merge imported cards for the same GitHub SKILL.md source."""
import collections,json
from pathlib import Path

root=Path(__file__).resolve().parents[1];p=root/'deep-library.json';rows=json.loads(p.read_text())
def canonical(url):
 url=url.lower().rstrip('/')
 return url.replace('/tree/','/blob/')+'/skill.md' if '/tree/' in url else url

groups=collections.defaultdict(list)
for index,row in enumerate(rows):
 if row.get('c')=='Agent skills':groups[canonical(row['u'])].append(index)
duplicates={url:indices for url,indices in groups.items() if len(indices)>1}
assert sum(len(v)-1 for v in duplicates.values())==17, 'Review the new duplicate count before deleting cards'
removed=[];drop=set()
for source,indices in duplicates.items():
 preferred=min(indices,key=lambda i:(rows[i]['h'].startswith('1. Open '),i))
 for index in indices:
  if index==preferred:continue
  drop.add(index);removed.append({'name':rows[index]['n'],'url':rows[index]['u'],'kept':rows[preferred]['n'],'keptUrl':rows[preferred]['u'],'canonicalSource':source})
p.write_text(json.dumps([row for index,row in enumerate(rows) if index not in drop],ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit/agent-skills-duplicate-sources.json').write_text(json.dumps({'removed':removed,'count':len(removed)},indent=2)+'\n')
print('Removed',len(removed),'duplicate source cards')
