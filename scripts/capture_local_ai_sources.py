"""Capture actual Local AI pages and mark source restrictions explicitly."""
import json,os,re
from pathlib import Path
from PIL import Image,ImageStat
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1];p=root/'classic.html';html=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S)
rows=json.loads(m.group(2));cards=[r for r in rows if r.get('category')=='Local AI'];assert len(cards)==14
prior_path=root/'audit/local-ai-captures.json'
prior={r['name']:r for r in json.loads(prior_path.read_text())} if prior_path.exists() else {}
audit=[]
with sync_playwright() as playwright:
 browser=playwright.chromium.launch(headless=True,executable_path=os.environ.get('CHROME_PATH'),args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':900},device_scale_factor=1)
 for r in cards:
  name,url=r['name'],r['url'];result={'name':name,'url':url}
  if prior.get(name,{}).get('status')=='captured' and name!='Uncensored AI for your PC':audit.append(prior[name]);continue
  if name=='Uncensored AI for your PC':
   r.update(preview='',imagePending=True,linkStatus='inconclusive',accessNote='The page is a local-model guide, but its captured view was obscured by a sign-in overlay. Screenshot unavailable; visit the original link.')
   audit.append({'name':name,'url':url,'status':'unavailable','reason':'Captured page obscured by sign-in overlay; omitted weak screenshot'})
   continue
  target=root/'assets/local-ai-sources'/(re.sub('[^a-z0-9]+','-',name.lower()).strip('-')+'.webp');target.parent.mkdir(parents=True,exist_ok=True)
  try:
   capture_url='https://github.com/a-ghorbani/pocketpal-ai' if name=='PocketPal AI' else url
   response=page.goto(capture_url,wait_until='domcontentloaded',timeout=19000);page.wait_for_timeout(850)
   title=page.title();body=page.locator('body').inner_text(timeout=4000)[:1200].lower()
   if not response or response.status>=400 or len(body)<90 or any(x in (title+' '+body[:350]).lower() for x in ('just a moment','access denied','verify you are human','site unavailable','404 not found','403 forbidden')):
    raise ValueError(f'HTTP {response.status if response else "none"}; title {title[:80]}')
   if 'github.com/' in page.url:
    readme=page.locator('article, #readme').first
    if readme.count():readme.scroll_into_view_if_needed(timeout=4000);page.evaluate('window.scrollBy(0,-95)');page.wait_for_timeout(350)
   tmp=target.with_suffix('.png');page.screenshot(path=str(tmp),animations='disabled')
   img=Image.open(tmp).convert('RGB');img.thumbnail((960,680))
   if sum(ImageStat.Stat(img.resize((64,48))).stddev)/3<8:raise ValueError('Mostly blank screenshot')
   img.save(target,'WEBP',quality=82,method=6);tmp.unlink()
   r.update(preview=str(target.relative_to(root)),linkStatus='inconclusive' if capture_url!=url else 'reviewed',accessNote=('Actual capture of the official source repository '+page.url+'; the product site restricted automated capture.' if capture_url!=url else 'Actual source-page capture from '+page.url+'; check current device requirements.'))
   r.pop('imagePending',None)
   result.update(status='captured',captureUrl=page.url,title=title,image=r['preview'],relatedPage=capture_url!=url)
  except Exception as err:
   if name=='Uncensored AI for your PC' and r.get('preview','').startswith('assets/discover-pages/'):
    result.update(status='existing_source_capture',captureUrl=url,image=r['preview'],reason=str(err)[:160])
   else:
    r.update(preview='',imagePending=True,linkStatus='inconclusive',accessNote='Automated capture unavailable; follow the original link for current details.')
    result.update(status='unavailable',reason=str(err)[:220])
   target.with_suffix('.png').unlink(missing_ok=True)
  audit.append(result);print(result['status'],name,result.get('reason',''),flush=True)
 browser.close()
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
html=html.replace("r.imagePending&&(r.category==='Data'||r.category==='Present')", "r.imagePending&&(r.category==='Data'||r.category==='Present'||r.category==='Local AI')")
html=html.replace("r.category==='Data'||r.category==='Present')&&!r.imagePending", "r.category==='Data'||r.category==='Present'||r.category==='Local AI')&&!r.imagePending")
p.write_text(html)
(root/'audit/local-ai-captures.json').write_text(json.dumps(audit,indent=2)+'\n')
