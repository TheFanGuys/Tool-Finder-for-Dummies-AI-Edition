"""Capture real page previews for all Present cards."""
import json
import os
import re
from pathlib import Path
from PIL import Image, ImageStat
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
p = root/'classic.html'
html = p.read_text()
m = re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)', html, re.S)
rows = json.loads(m.group(2))
cards = [r for r in rows if r.get('category') == 'Present']
assert len(cards) == 16
prior_path = root/'audit/present-captures.json'
prior = {r['name']:r for r in json.loads(prior_path.read_text())} if prior_path.exists() else {}
alternates={'Gamma':'https://help.gamma.app/en/articles/18343586-what-is-gamma-and-how-do-i-get-started',
            'Beautiful.ai':'https://www.beautiful.ai/presentations',
            'Google Slides':'https://workspace.google.com/products/slides/',
            'diagrams.net':'https://www.drawio.com/docs/integrations/',
            'Pitch':'https://help.pitch.com/en/articles/14844265-create-a-new-presentation'}
audit=[]
with sync_playwright() as playwright:
    browser=playwright.chromium.launch(headless=True, executable_path=os.environ.get('CHROME_PATH'), args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},device_scale_factor=1)
    for r in cards:
        name,url=r['name'],r['url']
        if name!='Pitch' and prior.get(name,{}).get('status')=='captured':
            audit.append(prior[name]);continue
        result={'name':name,'url':url}
        slug=re.sub('[^a-z0-9]+','-',name.lower()).strip('-')
        target=root/'assets/present-sources'/f'{slug}.webp'
        target.parent.mkdir(parents=True,exist_ok=True)
        try:
            capture_url=alternates.get(name,url)
            response=page.goto(capture_url,wait_until='domcontentloaded',timeout=20000)
            page.wait_for_timeout(850)
            title=page.title();body=page.locator('body').inner_text(timeout=4000)[:1200].lower()
            blocked=any(x in (title+' '+body[:350]).lower() for x in ('access denied','just a moment','verify you are human','site unavailable','404 not found','403 forbidden'))
            if not response or response.status>=400 or blocked or len(body)<80:
                raise ValueError(f'HTTP {response.status if response else "none"}; title {title[:70]}')
            if 'github.com/' in page.url:
                readme=page.locator('article, #readme').first
                if readme.count():
                    readme.scroll_into_view_if_needed(timeout=4000)
                    page.evaluate('window.scrollBy(0,-95)')
                    page.wait_for_timeout(350)
            tmp=target.with_suffix('.png')
            page.screenshot(path=str(tmp),animations='disabled')
            img=Image.open(tmp).convert('RGB');img.thumbnail((960,680))
            if sum(ImageStat.Stat(img.resize((64,48))).stddev)/3<8:raise ValueError('Mostly blank screenshot')
            img.save(target,'WEBP',quality=82,method=6);tmp.unlink()
            note=('Official related-page capture from '+page.url+'; the original editor restricted automated capture.' if capture_url != url else 'Actual source-page capture from '+page.url+'; check current usage terms.')
            r.update(preview=str(target.relative_to(root)),linkStatus='inconclusive' if capture_url != url else 'reviewed',accessNote=note)
            r.pop('imagePending',None)
            result.update(status='captured',captureUrl=page.url,title=title,image=r['preview'],relatedPage=capture_url!=url)
        except Exception as err:
            r.update(preview='',imagePending=True,linkStatus='inconclusive',accessNote='Automated source-page capture unavailable; visit the original link directly.')
            result.update(status='unavailable',reason=str(err)[:220])
            target.with_suffix('.png').unlink(missing_ok=True)
        audit.append(result)
        print(result['status'],name,result.get('reason',''),flush=True)
    browser.close()
html=html[:m.start(2)]+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+html[m.end(2):]
html=html.replace("if(r.imagePending&&r.category==='Data')", "if(r.imagePending&&(r.category==='Data'||r.category==='Present'))")
html=html.replace("r.category==='Motion'||r.category==='Data')&&!r.imagePending", "r.category==='Motion'||r.category==='Data'||r.category==='Present')&&!r.imagePending")
p.write_text(html)
prior_path.write_text(json.dumps(audit,indent=2)+'\n')
