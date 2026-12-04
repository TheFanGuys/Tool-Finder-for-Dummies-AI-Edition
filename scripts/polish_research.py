"""Remove duplicate Research copy and show verified source status."""
import json,re
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'classic.html';h=p.read_text();m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',h,re.S);rows=json.loads(m.group(2))
items=[x for x in rows if x['category']=='Research'];assert len(items)==36
for x in items:
 x['linkStatus']='unavailable' if x['name']=='Project Gutenberg' else 'reviewed'
h=h[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+h[m.end(2):]
old="r.description+' '+(r.plain||'Explore this resource and see whether it helps your project.')"
new="(r.category==='Research'?r.plain:r.description+' '+(r.plain||'Explore this resource and see whether it helps your project.'))"
assert h.count(old)==1;h=h.replace(old,new)
old="r.linkStatus==='reviewed'?'✓ Official page reviewed':'○ Link not verified'"
new="r.linkStatus==='reviewed'?'✓ Official page reviewed':r.linkStatus==='unavailable'?'○ Site temporarily unavailable':'○ Link not verified'"
assert h.count(old)==1;h=h.replace(old,new)
p.write_text(h)
