"""Remove unrelated UI frameworks and preserve reviewed source labels."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'classic.html';html=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S);rows=json.loads(m.group(2))
remove={'shadcn/ui','Tailwind CSS','Radix UI primitives'}
removed=[r for r in rows if r['category']=='Design' and r['name'] in remove]
assert len(removed)==3
rows=[r for r in rows if r not in removed]
assert sum(r['category']=='Design' for r in rows)==44
for row in removed:
 (root/row['preview']).unlink(missing_ok=True)
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
old="base.forEach(r=>{r.linkStatus=originalAudit[r.url]?.status||'unverified'})"
new="base.forEach(r=>{r.linkStatus=(r.linkStatus==='reviewed'||r.linkStatus==='unavailable')?r.linkStatus:(originalAudit[r.url]?.status||'unverified')})"
assert html.count(old)==1
html=html.replace(old,new)
p.write_text(html)
a=root/'audit/design-captures.json';audit=json.loads(a.read_text())
audit['actualPageCaptures']=[x for x in audit['actualPageCaptures'] if x['name'] not in remove]
audit['unavailable']=[x for x in audit['unavailable'] if x['name'] not in remove]
a.write_text(json.dumps(audit,indent=2)+'\n')
(root/'audit/design-category.md').write_text('# Design category\n\nOriginal: 48 cards. Moved the Krea video page to Video & audio. Removed three generic UI code frameworks without a direct AI use. Retained 44 Design tools and asset sources for AI-assisted visual work, each with a specific first step and use case. Screenshot capture results are in design-captures.json.\n')
