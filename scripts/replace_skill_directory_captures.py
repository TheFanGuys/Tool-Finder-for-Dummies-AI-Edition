"""Replace repeated directory shots with the linked original skill sources."""
import asyncio,json,os,re
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image,ImageStat
from playwright.async_api import async_playwright

root=Path(__file__).resolve().parents[1];catalog=root/'deep-library.json';rows=json.loads(catalog.read_text())
items=[(i,r) for i,r in enumerate(rows) if r.get('c')=='Agent skills' and 'officialskills.sh/' in (r.get('v') or r['u'])]
start=int(os.getenv('DIRECTORY_BATCH_START','0'));end=min(start+int(os.getenv('DIRECTORY_BATCH_SIZE','50')),len(items))
assert 0<=start<end<=len(items)

async def run():
 async with async_playwright() as playwright:
  browser=await playwright.chromium.launch(headless=True,executable_path=os.environ.get('CHROME_PATH'),args=['--no-sandbox'])
  limit=asyncio.Semaphore(5)
  async def inspect(offset,item):
   async with limit:
    index,row=item;directory=row.get('v') or row['u'];page=await browser.new_page(viewport={'width':1280,'height':900})
    result={'index':index,'name':row['n'],'directoryUrl':directory}
    try:
     response=await page.goto(directory,wait_until='domcontentloaded',timeout=16000)
     if not response or response.status>=400:raise ValueError(f'Directory HTTP {response.status if response else "none"}')
     anchors=await page.locator('a').evaluate_all('(nodes)=>nodes.filter(n=>/View on GitHub/i.test(n.textContent)).map(n=>n.href)')
     candidates=[u for u in anchors if urlparse(u).netloc.lower()=='github.com']
     if not candidates:raise ValueError('Original GitHub skill link not present')
     source=candidates[0]
     file_source=source.replace('/tree/','/blob/').rstrip('/')+'/SKILL.md' if '/tree/' in source else source
     codes=await page.locator('code').all_text_contents()
     install=next((re.sub(r'\s+',' ',x).strip() for x in codes if x.strip().startswith('npx skills add ')),None)
     target=await browser.new_page(viewport={'width':1280,'height':900})
     try:
      original=await target.goto(file_source,wait_until='domcontentloaded',timeout=17000)
      await target.wait_for_timeout(650)
      title=await target.title();body=(await target.locator('body').inner_text(timeout=4000))[:950].lower()
      if (not original or original.status>=400 or 'file not found' in title.lower()) and file_source!=source:
       original=await target.goto(source,wait_until='domcontentloaded',timeout=17000)
       await target.wait_for_timeout(500)
       title=await target.title();body=(await target.locator('body').inner_text(timeout=4000))[:950].lower()
      if not original or original.status>=400 or 'file not found' in title.lower() or len(body)<90:raise ValueError(f'Source HTTP {original.status if original else "none"}; {title[:55]}')
      readme=target.locator('article, #readme, [data-testid="readme"]').first
      if await readme.count():
       await readme.scroll_into_view_if_needed(timeout=3000)
       await target.evaluate('window.scrollBy(0,-85)')
       await target.wait_for_timeout(250)
      image=root/row.get('i',f'assets/agent-skill-sources/directory-{index:04d}.webp')
      if not str(image).startswith(str(root/'assets/agent-skill-sources')):raise ValueError('Unexpected image path')
      image.parent.mkdir(parents=True,exist_ok=True);temporary=image.with_suffix('.png')
      await target.screenshot(path=str(temporary),animations='disabled')
      pic=Image.open(temporary).convert('RGB');pic.thumbnail((960,680))
      if sum(ImageStat.Stat(pic.resize((64,48))).stddev)/3<8:raise ValueError('Mostly blank original source image')
      pic.save(image,'WEBP',quality=78,method=5);temporary.unlink()
      row['v']=directory;row['u']=target.url;row['i']=str(image.relative_to(root));row['t']='Original skill source'
      row.pop('x',None)
      if install:
       row['h']='Read the original SKILL.md and its permissions. Install this specific skill with `'+install+'`. In a small test project, ask your assistant for an example covering '+row['d'].rstrip('.')+'. Inspect the result before relying on it.'
      result.update(status='original_source_captured',sourceUrl=target.url,image=row['i'],installCommand=install)
     finally:await target.close()
    except Exception as error:result.update(status='directory_capture_retained',reason=str(error)[:180])
    finally:await page.close()
    print(result['status'],row['n'],result.get('reason',''),flush=True)
    return result
  outcomes=await asyncio.gather(*(inspect(i,item) for i,item in enumerate(items[start:end])))
  await browser.close();return outcomes

results=asyncio.run(run())
catalog.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(root/'audit'/f'agent-skills-originals-{start:04d}-{end-1:04d}.json').write_text(json.dumps({'start':start,'endExclusive':end,'results':results,'categoryComplete':False},indent=2)+'\n')
print('Original-source replacements',sum(r['status']=='original_source_captured' for r in results),'of',len(results))
