"""Replace simulated featured Agent skills art with source page captures."""
import json,os,re
from pathlib import Path
from PIL import Image,ImageStat
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1];p=root/'classic.html';html=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S)
rows=json.loads(m.group(2));cards=[r for r in rows if r.get('category')=='Agent skills'];assert len(cards)==19
audit=[]
with sync_playwright() as playwright:
 browser=playwright.chromium.launch(headless=True,executable_path=os.environ.get('CHROME_PATH'),args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':900})
 for n,row in enumerate(cards):
  result={'name':row['name'],'url':row['url']}
  image=root/'assets/featured-agent-skills'/f'{n:02d}.webp';image.parent.mkdir(parents=True,exist_ok=True)
  try:
   response=page.goto(row['url'],wait_until='domcontentloaded',timeout=20000);page.wait_for_timeout(800)
   title=page.title();body=page.locator('body').inner_text(timeout=5000)
   if not response or response.status>=400 or len(body)<100 or 'file not found' in title.lower():raise ValueError(f'HTTP {response.status if response else "none"}; {title[:60]}')
   tmp=image.with_suffix('.png');page.screenshot(path=str(tmp),animations='disabled')
   pic=Image.open(tmp).convert('RGB');pic.thumbnail((960,680))
   if sum(ImageStat.Stat(pic.resize((64,48))).stddev)/3<8:raise ValueError('Mostly blank page')
   pic.save(image,'WEBP',quality=80,method=5);tmp.unlink()
   row.update(preview=str(image.relative_to(root)),previewKind='source',linkStatus='reviewed',accessNote='Actual source page captured at '+page.url)
   row.pop('imagePending',None)
   result.update(status='captured',captureUrl=page.url,image=row['preview'])
  except Exception as error:
   row.update(preview='',imagePending=True,accessNote='Source preview unavailable; visit the original link.')
   result.update(status='unavailable',reason=str(error)[:200])
   image.with_suffix('.png').unlink(missing_ok=True)
  audit.append(result);print(result,flush=True)
 browser.close()
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
html=html.replace("||r.category==='JavaScript'", "||r.preview?.startsWith('assets/featured-agent-skills/')||r.category==='JavaScript'")
p.write_text(html)
(root/'audit/featured-agent-skills-captures.json').write_text(json.dumps(audit,indent=2)+'\n')
