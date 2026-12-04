"""Restore a readable catalog after a malformed blob upload."""
import json,re,subprocess
from pathlib import Path
root=Path(__file__).resolve().parents[1]
html=subprocess.check_output(['git','show','e6abe1d:index.html']).decode('utf-8')
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S)
rows=json.loads(m.group(2));r=next(x for x in rows if x['name']=='Uncensored AI for your PC')
assert r['category']=='Discover';r['category']='Local AI';r['accessNote']='This local AI guide displays an age gate. The source-page preview awaits that review.'
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
assert html.startswith('<!doctype html>') and len(html)>300000
(root/'classic.html').write_text(html)
print('Restored Discover:',sum(x['category']=='Discover' for x in rows))
