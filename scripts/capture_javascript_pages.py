"""Capture real page previews for the JavaScript AI catalog cards."""
import json,os
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
rows=[x for x in json.loads((root/'deep-library.json').read_text()) if x.get('c')=='JavaScript']
assert len(rows)==16
chrome=os.environ['CHROME_PATH']
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path=chrome,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':920},device_scale_factor=1)
 for row in rows:
  url=row['u'];dest=root/row['i'];dest.parent.mkdir(parents=True,exist_ok=True)
  response=page.goto(url,wait_until='domcontentloaded',timeout=45000)
  page.wait_for_timeout(1200)
  title=page.title()
  if not response or response.status>=400 or not title or '404' in title.lower():raise RuntimeError(f'Cannot capture {row["n"]}: {response.status if response else "no response"} {title}')
  if 'github.com' in url:
   page.evaluate('''() => {
     const node=document.querySelector('article.markdown-body') || document.querySelector('#readme .markdown-body') || document.querySelector('#readme');
     if (node) window.scrollTo(0, Math.max(0, node.getBoundingClientRect().top + window.scrollY - 80));
     else window.scrollTo(0, Math.min(1000, document.body.scrollHeight / 2));
    }''')
   print('scroll',row['n'],page.evaluate('window.scrollY'),flush=True)
  raw=dest.with_suffix('.png');page.screenshot(path=str(raw),animations='disabled')
  im=Image.open(raw).convert('RGB')
  # Preserve an unaltered viewport capture, scaled to a practical card size.
  im.thumbnail((960,690));im.save(dest,'WEBP',quality=82,method=6);raw.unlink()
  row['i']=str(dest.relative_to(root))
  row['p']='A code library or developer project for an AI-related JavaScript workflow. The preview is a capture of its linked page at review time; inspect the project documentation for current behavior.'
  print(row['n'],response.status,title[:90],dest.stat().st_size,flush=True)
 browser.close()
assert len({r['i'] for r in rows})==16
all_rows=json.loads((root/'deep-library.json').read_text())
by_name={r['n']:r for r in rows}
for r in all_rows:
 if r.get('c')=='JavaScript':r['p']=by_name[r['n']]['p']
(root/'deep-library.json').write_text(json.dumps(all_rows,ensure_ascii=False,separators=(',',':'))+'\n')
index=root/'index.html';html=index.read_text()
html=html.replace('deep-library.json?v=javascript-16-reviewed','deep-library.json?v=javascript-real-pages')
html=html.replace("visual.append(image);return visual}const img=el('img','exampleImage')", "visual.append(image);return visual}if(r.category==='JavaScript')visual.classList.add('realCapture');const img=el('img','exampleImage')")
html=html.replace("'Simulated project example for ')+r.name", "(r.category==='JavaScript'?'Actual project page for ':'Simulated project example for '))+r.name")
html=html.replace(".examplePreview:after{content:'SIMULATED EXAMPLE'", ".examplePreview.realCapture:after{content:'ACTUAL PROJECT PAGE'}.examplePreview:after{content:'SIMULATED EXAMPLE'")
index.write_text(html)

