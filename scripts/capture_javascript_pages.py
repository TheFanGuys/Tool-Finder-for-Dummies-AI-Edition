"""Capture real page previews for the JavaScript AI catalog cards."""
import json,os
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
rows=[x for x in json.loads((root/'deep-library.json').read_text()) if x.get('c')=='JavaScript']
assert len(rows)==16
chrome=os.environ['CHROME_PATH']
readme_branches={'Brain.js':'master','DN2A':'main','Factor':'dev','JS-PyTorch':'main','KaibanJS':'main','liter-llm':'main','m2cgen':'master','Markstream':'main','OpenAI SDK':'main','Synapses':'main','Synaptic.js':'master','tracking.js':'master'}
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True,executable_path=chrome,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':920},device_scale_factor=1)
 for row in rows:
  url=row['u'];dest=root/row['i'];dest.parent.mkdir(parents=True,exist_ok=True)
  capture_url=url
  if 'github.com' in url:
   readme_url=url.rstrip('/')+'/blob/'+readme_branches.get(row['n'],'main')+'/README.md'
   try:
    test=page.goto(readme_url,wait_until='domcontentloaded',timeout=25000)
    if test and test.status==200 and '/blob/' in page.url:capture_url=readme_url
   except Exception:pass
  response=page.goto(capture_url,wait_until='domcontentloaded',timeout=45000)
  page.wait_for_timeout(1200)
  title=page.title()
  if not response or response.status>=400 or not title or '404' in title.lower():raise RuntimeError(f'Cannot capture {row["n"]}: {response.status if response else "no response"} {title}')
  raw=dest.with_suffix('.png');page.screenshot(path=str(raw),animations='disabled')
  im=Image.open(raw).convert('RGB')
  # Preserve an unaltered viewport capture, scaled to a practical card size.
  im.thumbnail((960,690));im.save(dest,'WEBP',quality=82,method=6);raw.unlink()
  row['i']=str(dest.relative_to(root))
  row['p']='A code library or developer project for an AI-related JavaScript workflow. The preview is captured from its project page or README at review time; inspect the current documentation for behavior.'
  print(row['n'],response.status,capture_url,title[:90],dest.stat().st_size,flush=True)
 browser.close()
assert len({r['i'] for r in rows})==16
all_rows=json.loads((root/'deep-library.json').read_text())
by_name={r['n']:r for r in rows}
for r in all_rows:
 if r.get('c')=='JavaScript':r['p']=by_name[r['n']]['p']
(root/'deep-library.json').write_text(json.dumps(all_rows,ensure_ascii=False,separators=(',',':'))+'\n')
index=root/'classic.html';html=index.read_text()
html=html.replace('deep-library.json?v=javascript-16-reviewed','deep-library.json?v=javascript-real-pages')
html=html.replace("visual.append(image);return visual}const img=el('img','exampleImage')", "visual.append(image);return visual}if(r.category==='JavaScript')visual.classList.add('realCapture');const img=el('img','exampleImage')")
html=html.replace("'Simulated project example for ')+r.name", "(r.category==='JavaScript'?'Actual project page for ':'Simulated project example for '))+r.name")
html=html.replace(".examplePreview:after{content:'SIMULATED EXAMPLE'", ".examplePreview.realCapture:after{content:'ACTUAL PROJECT PAGE'}.examplePreview:after{content:'SIMULATED EXAMPLE'")
index.write_text(html)

