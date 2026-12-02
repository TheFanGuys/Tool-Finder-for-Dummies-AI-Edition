"""Capture real pages for the curated AI discovery category."""
import json,re,os
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1];p=root/'index.html';html=p.read_text()
m=re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)',html,re.S);rows=json.loads(m.group(2))
items=[r for r in rows if r['category']=='Discover'];assert len(items)==21
with sync_playwright() as browser_runtime:
 browser=browser_runtime.chromium.launch(headless=True,executable_path=os.environ['CHROME_PATH'],args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':920},device_scale_factor=1)
 for r in items:
  url=r['url'];capture=url
  if 'github.com/' in url and '/topics/' not in url:
   # Use the project README where present; otherwise keep the real repository page.
   for branch in ('main','master'):
    candidate=url.rstrip('/')+'/blob/'+branch+'/README.md'
    try:
     test=page.goto(candidate,wait_until='domcontentloaded',timeout=15000)
     if test and test.status==200 and '/blob/' in page.url:
      capture=candidate;break
    except Exception:pass
  try:response=page.goto(capture,wait_until='domcontentloaded',timeout=45000)
  except Exception as e:raise RuntimeError(f'{r["name"]} page did not load: {e}')
  page.wait_for_timeout(900)
  title=page.title()
  if not response or response.status>=400 or not title or '404' in title.lower():raise RuntimeError(f'{r["name"]}: {response.status if response else "no response"}, {title}')
  dest=root/r['preview'];dest.parent.mkdir(parents=True,exist_ok=True)
  tmp=dest.with_suffix('.png');page.screenshot(path=str(tmp),animations='disabled')
  im=Image.open(tmp).convert('RGB');im.thumbnail((960,690));im.save(dest,'WEBP',quality=82,method=6);tmp.unlink()
  r['accessNote']='Actual page capture from '+capture+' at review time. Verify the listing and terms at the maker’s site.'
  print(r['name'],capture,title[:65],dest.stat().st_size,flush=True)
 browser.close()
assert len({r['preview'] for r in items})==21
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
html=html.replace("if(r.category==='JavaScript')visual.classList.add('realCapture')", "if(r.category==='JavaScript'||r.category==='Discover')visual.classList.add('realCapture')")
html=html.replace("r.category==='JavaScript'?'Actual project page for '", "(r.category==='JavaScript'||r.category==='Discover')?'Actual project page for '")
p.write_text(html)
