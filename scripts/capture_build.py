"""Take real Build source screenshots, keeping inaccessible sites explicit."""
import json, os, re
from pathlib import Path
from PIL import Image, ImageStat
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]; p=root/'classic.html'; h=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',h,re.S)
rows=json.loads(m.group(2)); items=[r for r in rows if r['category']=='Build']; assert len(items)==24
captured=[]; unavailable=[]
with sync_playwright() as runtime:
 browser=runtime.chromium.launch(headless=True,executable_path=os.environ['CHROME_PATH'],args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':920},device_scale_factor=1)
 for r in items:
  capture=r['url']
  if 'github.com/' in capture:
   for branch in ('main','master'):
    candidate=capture.rstrip('/')+'/blob/'+branch+'/README.md'
    try:
     test=page.goto(candidate,wait_until='domcontentloaded',timeout=12000)
     if test and test.status==200 and '/blob/' in page.url:capture=candidate;break
    except Exception:pass
  try:
   response=page.goto(capture,wait_until='domcontentloaded',timeout=25000);page.wait_for_timeout(700)
   title=page.title();body=page.locator('body').inner_text(timeout=4000)[:1500].lower()
   if not response or response.status>=400 or not title or any(x in title.lower() for x in ('404','just a moment','access denied','sign in','log in')) or 'verify you are human' in body:raise ValueError(f'{response.status if response else "no response"} {title}')
   dest=root/r['preview'];dest.parent.mkdir(parents=True,exist_ok=True);tmp=dest.with_suffix('.png')
   page.screenshot(path=str(tmp),animations='disabled')
   im=Image.open(tmp).convert('RGB');im.thumbnail((960,690))
   if sum(ImageStat.Stat(im.resize((64,48))).stddev)/3 < 9:raise ValueError('Mostly blank page')
   im.save(dest,'WEBP',quality=82,method=6);tmp.unlink()
   r.pop('imagePending',None);r['linkStatus']='reviewed';r['accessNote']='Actual source-page screenshot from '+capture+'; check the original for current details.'
   r.pop('previousPreview',None)
   captured.append({'name':r['name'],'source':capture,'title':title});print('CAPTURE',r['name'],title[:60],flush=True)
  except Exception as e:
   r['imagePending']=True;r['linkStatus']='unverified';r['accessNote']='Source-page screenshot unavailable at review time; open the original site.'
   r['preview']=r.pop('previousPreview','')
   unavailable.append({'name':r['name'],'reason':str(e)[:160]});print('UNAVAILABLE',r['name'],str(e)[:100],flush=True)
 browser.close()
(root/'audit/build-captures.json').write_text(json.dumps({'actualPageCaptures':captured,'unavailable':unavailable},indent=2)+'\n')
h=h[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+h[m.end(2):]
h=h.replace("(r.category==='Discover'||r.category==='Research'||r.category==='Design'||r.category==='Video & audio')&&!r.imagePending","(r.category==='Discover'||r.category==='Research'||r.category==='Design'||r.category==='Video & audio'||r.category==='Build')&&!r.imagePending")
p.write_text(h)
