"""Review a bounded batch of imported Agent skills using real source pages."""
import asyncio,json,os,re
from pathlib import Path
from PIL import Image,ImageStat
from playwright.async_api import async_playwright

root=Path(__file__).resolve().parents[1];catalog=root/'deep-library.json';records=json.loads(catalog.read_text())
skills=[r for r in records if r.get('c')=='Agent skills']
start=int(os.getenv('SKILL_BATCH_START','0'));end=min(start+int(os.getenv('SKILL_BATCH_SIZE','50')),len(skills))
assert 0<=start<end<=len(skills)
batch=skills[start:end];audit=[]

async def run():
 async with async_playwright() as playwright:
  browser=await playwright.chromium.launch(headless=True,executable_path=os.environ.get('CHROME_PATH'),args=['--no-sandbox'])
  semaphore=asyncio.Semaphore(5)
  async def inspect(offset,row):
   async with semaphore:
    page=await browser.new_page(viewport={'width':1280,'height':900},device_scale_factor=1)
    result={'index':start+offset,'name':row['n'],'url':row['u'],'category':row['c']}
    target=root/'assets/agent-skill-sources'/f'{start+offset:04d}.webp';target.parent.mkdir(parents=True,exist_ok=True)
    try:
     response=await page.goto(row['u'],wait_until='domcontentloaded',timeout=14000)
     await page.wait_for_timeout(700)
     title=await page.title();body=(await page.locator('body').inner_text(timeout=4500))[:1400].lower()
     if not response or response.status>=400 or len(body)<80 or any(x in (title+' '+body[:300]).lower() for x in ('just a moment','access denied','verify you are human','site unavailable','404 not found','403 forbidden')):
      raise ValueError(f'HTTP {response.status if response else "none"}; title {title[:65]}')
     if 'github.com/' in page.url:
      readme=page.locator('article, #readme').first
      if await readme.count():
       await readme.scroll_into_view_if_needed(timeout=3000)
       await page.evaluate('window.scrollBy(0,-95)')
       await page.wait_for_timeout(260)
     temporary=target.with_suffix('.png')
     await page.screenshot(path=str(temporary),animations='disabled')
     pic=Image.open(temporary).convert('RGB');pic.thumbnail((960,680))
     if sum(ImageStat.Stat(pic.resize((64,48))).stddev)/3<8:raise ValueError('Mostly blank screenshot')
     pic.save(target,'WEBP',quality=75,method=5);temporary.unlink()
     row['i']=str(target.relative_to(root))
     row.pop('x',None)
     result.update(status='captured',captureUrl=page.url,title=title,image=row['i'])
    except Exception as error:
     result.update(status='unavailable',reason=str(error)[:180])
     row['x']=True
     target.with_suffix('.png').unlink(missing_ok=True)
    finally:
     await page.close()
    print(result['status'],result['index'],result['name'],result.get('reason',''),flush=True)
    return result
  outcomes=await asyncio.gather(*(inspect(i,r) for i,r in enumerate(batch)))
  await browser.close()
  return outcomes

audit=asyncio.run(run())
catalog.write_text(json.dumps(records,ensure_ascii=False,separators=(',',':'))+'\n')
index=root/'classic.html';markup=index.read_text()
markup=markup.replace("r.category==='Local AI')){visual.classList.add('imagePending')", "r.category==='Local AI'||r.category==='Agent skills')){visual.classList.add('imagePending')")
markup=markup.replace("r.category==='JavaScript'||((r.category", "(r.origin==='imported'&&r.preview?.startsWith('assets/agent-skill-sources/'))||r.category==='JavaScript'||((r.category")
markup=markup.replace("imagePending:false}));categoryCounts=", "imagePending:!!r.x}));categoryCounts=")
index.write_text(markup)
(root/'audit'/f'agent-skills-batch-{start:04d}-{end-1:04d}.json').write_text(json.dumps({'start':start,'endExclusive':end,'results':audit,'categoryComplete':False},indent=2)+'\n')
print('Batch',start,end,'captures',sum(r['status']=='captured' for r in audit),'unavailable',sum(r['status']=='unavailable' for r in audit))
