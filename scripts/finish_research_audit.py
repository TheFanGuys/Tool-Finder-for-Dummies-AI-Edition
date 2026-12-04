"""Replace the mistaken Google screenshot and repair the Research audit JSON."""
import io,json,re,urllib.request
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
url="https://storage.googleapis.com/firecrawl-scrape-media/screenshot-86f53484-b4fb-45f2-bee7-ef2ed8c2dca8.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796789901&Signature=lkO7lPmo1jc1QIA%2FX9aNVsBGG6EZs%2B5o2qiii9uT1654bKrYsaT7%2BZJBCM0S3VZjm126spxliNbQlavR3tIEXOVuqh2VJ0at65k0E3KDV8Xq48jV%2Bv9KTWIm30AnC6sq9J6JoNWEHO9AX46JwY%2BheOb8KmE1xDZrWIY9o4AwpMcOsue%2F3BTdIxNj4c6V4lkk7uKPvkSiay1e9qKMRpppSqpVw0xdeMb0tDaDeBk%2B3DoHWuKCyz45K4KrkjeDQmwD1svZHr3aYQrIAQj0Wx8sgIdHzAuHpEKbMmP2W%2BluO9RT66pBZycNdr0gnAg6%2B0axr%2F6A7lVJJdKWCmlJ4gSVbA%3D%3D"
with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as response:data=response.read()
im=Image.open(io.BytesIO(data)).convert('RGB');assert im.width>=400 and im.height>=200
im.thumbnail((960,690));im.save(root/'assets/research-pages/google-books.webp','WEBP',quality=82,method=6)
p=root/'classic.html';html=p.read_text();m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S);rows=json.loads(m.group(2))
row=next(x for x in rows if x['category']=='Research' and x['name']=='Google Books');row['url']='https://books.google.com/books';row['accessNote']='Actual Google Books source-page screenshot; check the original source for current details.'
p.write_text(html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):])
a=root/'audit/research-captures.json';audit=json.loads(a.read_text().rstrip().removesuffix('\\n'))
for x in audit['actualPageCaptures']:
 if x['name']=='Google Books':x.update(source=row['url'],title='Google Books: Find, Preview, and Read Books Online.',method='connected page reader')
a.write_text(json.dumps(audit,indent=2)+'\\n')
print('Repaired Google Books preview and Research audit')
