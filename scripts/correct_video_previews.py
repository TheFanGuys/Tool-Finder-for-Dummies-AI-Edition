"""Replace blank previews, use active repos, and correct changed Video products."""
import io,json,re,urllib.request,os
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];p=root/'classic.html';h=p.read_text();m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',h,re.S);rows=json.loads(m.group(2));a=root/'audit/video-captures.json';audit=json.loads(a.read_text())
shots=json.loads("[{\"name\":\"Adobe Firefly\",\"url\":\"https://storage.googleapis.com/firecrawl-scrape-media/screenshot-900d7705-c882-4b1a-9091-8f02e56487da.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796791346&Signature=loxqOc3ef7Ih269fSOa9R5qJjGsaSNyKa8R4v%2FHw50l9G9AvzXkabKzjumZB1ESq5a%2FnOS2sWqGbE9u9o1yVbWm%2Fw0osWIsjr9%2FPXnwucvo7rQ%2BBM0EHbmNFLyAkMLEafQ1Dm92CihdcbgNKP8tJH8Zcct6xy43YUtV8%2BzcNWC%2Fs9yAV%2Bd2oEKCiOh9IocwgHJH0TnmsFSGAI%2Fv6wMFqmgX311Qe4QzCdj3maigkeosT%2B0v7fIkna%2Bd%2BoEYfIc%2FbhIga74It%2F0tfUJZkzgp4aG7M%2FgVQVq4WRdjuNIGR10gVv%2BcLyfTQkHN5ghA6MCthvrywUyKetu%2FLMFUkYFDi3Q%3D%3D\",\"title\":\"Adobe Firefly: Your all-in-one AI creative studio\"},{\"name\":\"DaVinci Resolve\",\"url\":\"https://storage.googleapis.com/firecrawl-scrape-media/screenshot-91019d2e-7b65-49e0-a1e0-0efe981bd3e7.png?GoogleAccessId=fire-engine%40firecrawl.iam.gserviceaccount.com&Expires=1796791344&Signature=PyrOzWuLYWsX8JoeNVcu8L8PBHkE0tnZgVqMuv0wXD%2FxWYt39%2B8yjNTnIeNkuo4Ghac40zRw0aYeP1F0bd8lIAkWQJKqJ%2FHZx1OhEnrRSne5Mg1IpsBGAL4LgUyAecWVUvkNQnJaqvdQqmWMM9b4okMJxs01y5rCHYpkSsBAGa8Ow55pI3fyq54soZ0fmuunnn%2B4PQmPfdIbHK7bzLJwXwiUqafbQCAvSYKqPNEhq39N4FUrUBcgv8TvfgUc%2BqB2nZhGJGl3AywaTEGvJZobJqFk7YTGnl9PKw2tW8A4IySKEL4Cb2CBwfUiYRDPEm2%2B818OUcAVPPi8gLZVfnNSkw%3D%3D\",\"title\":\"DaVinci Resolve | Blackmagic Design\"}]")
for x in shots:
 row=next(r for r in rows if r['category']=='Video & audio' and r['name']==x['name'])
 with urllib.request.urlopen(urllib.request.Request(x['url'],headers={'User-Agent':'Mozilla/5.0'}),timeout=45) as response:data=response.read()
 im=Image.open(io.BytesIO(data)).convert('RGB');assert im.width>=400 and im.height>=200;im.thumbnail((960,690));im.save(root/row['preview'],'WEBP',quality=82,method=6)
 for entry in audit['actualPageCaptures']:
  if entry['name']==x['name']:entry.update(title=x['title'],method='connected page reader; replaced blank capture')
 print('REPLACED',x['name'],flush=True)
updates=[('Piper TTS','https://github.com/OHF-Voice/piper1-gpl','Piper TTS','Current local speech engine; check the GPL license and available voice models before installation.'),('LTX Video','https://github.com/Lightricks/LTX-2','LTX-2 / LTX-2.5 source','Current LTX audio and video generation code; check hardware and model terms before trying it.')]
with sync_playwright() as runtime:
 browser=runtime.chromium.launch(headless=True,executable_path=os.environ['CHROME_PATH'],args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':920},device_scale_factor=1)
 for old,url,name,desc in updates:
  row=next(r for r in rows if r['category']=='Video & audio' and r['name']==old)
  source=url+'/blob/main/README.md';response=page.goto(source,wait_until='domcontentloaded',timeout=25000);page.wait_for_timeout(700)
  assert response and response.status==200 and 'README' in page.title(),old
  dest=root/row['preview'];tmp=dest.with_suffix('.png');page.screenshot(path=str(tmp),animations='disabled');im=Image.open(tmp).convert('RGB');im.thumbnail((960,690));im.save(dest,'WEBP',quality=82,method=6);tmp.unlink()
  row.update(name=name,url=url,description=desc,accessNote='Current official project README captured from '+source+'; check current requirements and terms.',linkStatus='reviewed')
  for entry in audit['actualPageCaptures']:
   if entry['name']==old:entry.update(name=name,source=source,title=page.title(),method='current project README')
  print('CURRENT',name,flush=True)
 browser.close()
you=next(r for r in rows if r['category']=='Video & audio' and r['name']=='YouArt');you['description']='Use several image and video generation models through one hosted service, with prices listed by model and output size.';you['firstStep']='Compare the listed model prices and output sizes, then make a short test clip if the current interface permits it.'
assert sum(r['category']=='Video & audio' for r in rows)==64 and len(audit['actualPageCaptures'])==64 and not audit['unavailable']
p.write_text(h[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+h[m.end(2):]);a.write_text(json.dumps(audit,indent=2)+chr(10))
(root/'audit/video-category.md').write_text(chr(10).join(['# Video & audio category','','Original: 67 cards. Grok moved to AI tools and Wispr Flow to Productivity; discontinued Sora removed. The 64 retained cards have specific beginner actions and real source-page captures.','', 'Adobe Firefly and DaVinci blank captures were replaced. Piper and LTX changed to their current official repositories and README captures. YouArt copy was updated to its current model service.','', 'See video-captures.json for capture sources and the Sora removal reason.','']))
