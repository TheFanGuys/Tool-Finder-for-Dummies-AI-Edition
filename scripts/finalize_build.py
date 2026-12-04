"""Install fallback-reader captures and remove retired coding services."""
import json,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];p=root/'classic.html';h=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',h,re.S)
rows=json.loads(m.group(2)); audit_path=root/'audit/build-captures.json';audit=json.loads(audit_path.read_text())
screens={'Lovable':('lovable','https://lovable.dev/'),'Replit':('replit','https://replit.com/'),'Codex by OpenAI':('codex','https://openai.com/codex/')}
for r in rows:
 if r['category']=='Build' and r['name'] in screens:
  slug,url=screens[r['name']]
  r['preview']='assets/build-pages/'+slug+'.webp';r.pop('imagePending',None)
  r['linkStatus']='reviewed';r['accessNote']='Actual landing-page capture from '+url+' using a second reader after the first received an access challenge.'
  audit['actualPageCaptures'].append({'name':r['name'],'source':url,'title':'Official landing page (second reader)'})
 if r['category']=='Build' and r['name']=='Cursor':
  r['accessNote']='Actual product-page screenshot from https://cursor.com/product.'
  next(x for x in audit['actualPageCaptures'] if x['name']=='Cursor')['source']='https://cursor.com/product'
audit['unavailable']=[r for r in audit['unavailable'] if r['name'] not in screens]
retired={'Continue','Sourcegraph Cody'}
rows=[r for r in rows if not(r['category']=='Build' and r['name'] in retired)]
audit['actualPageCaptures']=[x for x in audit['actualPageCaptures'] if x['name'] not in retired]
assert len([r for r in rows if r['category']=='Build'])==22
h=h[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+h[m.end(2):];p.write_text(h)
audit_path.write_text(json.dumps(audit,indent=2)+'\n')
note=root/'audit/build-category.md';s=note.read_text();s+='\n## Later review\n\n- Continue removed: acquired by Cursor; its official site says its open-source code remains available but its repository is read-only.\n- Sourcegraph Cody removed: Sourcegraph announced end of life on January 31, 2027.\n- Lovable, Replit, and Codex screenshots obtained from their official landing pages with a second reader after headless access challenges.\n- Final retained Build cards: 22, with 22 real captures and no unavailable previews.\n';note.write_text(s)
