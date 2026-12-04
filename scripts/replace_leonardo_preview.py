"""Use the actual Leonardo application page instead of an empty capture."""
import io,json,re,urllib.request
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
with urllib.request.urlopen(urllib.request.Request("https://storage.googleapis.com/firecrawl-scrape-media/screenshot-92b4fa1c-35f9-473c-8b32-9efa58f83d63.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796790751&Signature=uMSiceJM6PUgRcIMtp7B%2F1eCstn1ZySx0AApqoe9UNh%2FO8shH51q1jmWA%2FB7RqWmVslviyFmkXNSSBI9Bpklmb2BUG3mQlsvy44PnYftntUfnzZgGRxaHNkdMig2GJIUJE%2B%2FEsYAk1vyZtxgSe7OSH1B%2BjJcXki9lp%2BFLYIGQD1EOhsgddNWKp%2FkPPBczISEdeHBOJiKeAyOMZDZ8l7Brat4MpQCu8tr6sVnXuXXVCzuC8h%2FFpLRhvc9DB%2FdfsUV21etul6Q%2BTBUjL0wmKvG0iFoJ5cfyDj03FIvWH7%2FLs5zOz%2B43%2BZEF8YPZ0LIcLoJpg2ld%2BvqikvJsKWHS8uicw%3D%3D",headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as response:data=response.read()
im=Image.open(io.BytesIO(data)).convert('RGB');assert im.width>=400 and im.height>=200;im.thumbnail((960,690));im.save(root/'assets/design-pages/leonardo-ai.webp','WEBP',quality=82,method=6)
p=root/'classic.html';html=p.read_text();m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S);rows=json.loads(m.group(2))
r=next(y for y in rows if y['category']=='Design' and y['name']=='Leonardo AI');r['url']='https://app.leonardo.ai/';r['accessNote']='Actual Leonardo application page screenshot; check the original for current details.'
p.write_text(html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):])
a=root/'audit/design-captures.json';audit=json.loads(a.read_text())
for entry in audit['actualPageCaptures']:
 if entry['name']=='Leonardo AI':entry.update(source=r['url'],title='Leonardo.Ai App - Generate AI Images, Videos & Designs',method='connected page reader; replaced blank capture')
a.write_text(json.dumps(audit,indent=2)+chr(10))
