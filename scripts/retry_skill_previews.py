"""Retry transient Agent skills capture failures without fragile README scrolling."""
import asyncio, json, os
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image, ImageStat
from playwright.async_api import async_playwright

root = Path(__file__).resolve().parents[1]
catalog = root / 'deep-library.json'
rows = json.loads(catalog.read_text())
old = []
for audit in sorted((root / 'audit').glob('agent-skills-originals-*.json')):
    old += json.loads(audit.read_text())['results']
retry_directories = {r['directoryUrl']: r for r in old if 'Element is not attached' in r.get('reason', '')}
retry = [(i, r) for i, r in enumerate(rows) if r.get('c') == 'Agent skills' and (r.get('v') or r['u']) in retry_directories or r.get('c') == 'Agent skills' and r.get('x') and not ('404' in str(r['x']))]

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, executable_path=os.environ.get('CHROME_PATH'), args=['--no-sandbox'])
        sem = asyncio.Semaphore(5)
        async def one(index, row):
            async with sem:
                page = await browser.new_page(viewport={'width': 1280, 'height': 900})
                directory = row.get('v') or row['u']
                result = {'name': row['n'], 'url': directory}
                try:
                    source = row['u']
                    if directory in retry_directories:
                        response = await page.goto(directory, wait_until='domcontentloaded', timeout=18000)
                        if not response or response.status >= 400: raise ValueError('Directory unavailable')
                        anchors = await page.locator('a').evaluate_all('(a)=>a.filter(n=>/View on GitHub/i.test(n.textContent)).map(n=>n.href)')
                        candidates = [u for u in anchors if urlparse(u).netloc == 'github.com']
                        if not candidates: raise ValueError('No original source link')
                        source = candidates[0].replace('/tree/', '/blob/').rstrip('/') + '/SKILL.md'
                    response = await page.goto(source, wait_until='domcontentloaded', timeout=20000)
                    await page.wait_for_timeout(1000)
                    title = await page.title()
                    if not response or response.status >= 400 or 'file not found' in title.lower(): raise ValueError(f'HTTP {response.status if response else "none"}; {title[:50]}')
                    body = await page.locator('body').inner_text(timeout=5000)
                    if len(body) < 100: raise ValueError('Insufficient page content')
                    image = root / (row.get('i') or f'assets/agent-skill-sources/retry-{index:04d}.webp')
                    image.parent.mkdir(parents=True, exist_ok=True)
                    png = image.with_suffix('.png')
                    await page.screenshot(path=str(png), animations='disabled')
                    pic = Image.open(png).convert('RGB'); pic.thumbnail((960, 680))
                    if sum(ImageStat.Stat(pic.resize((64, 48))).stddev)/3 < 8: raise ValueError('Mostly blank screenshot')
                    pic.save(image, 'WEBP', quality=78, method=5); png.unlink()
                    row['i'] = str(image.relative_to(root)); row.pop('x', None)
                    if directory in retry_directories: row['v'] = directory; row['u'] = page.url; row['t'] = 'Original skill source'
                    result.update(status='captured', sourceUrl=page.url, image=row['i'])
                except Exception as error:
                    result.update(status='unavailable', reason=str(error)[:180])
                finally: await page.close()
                print(result, flush=True)
                return result
        results = await asyncio.gather(*(one(i, r) for i, r in retry))
        await browser.close()
        return results

results = asyncio.run(run())
catalog.write_text(json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + '\n')
(root / 'audit' / 'agent-skills-retries.json').write_text(json.dumps({'results': results, 'categoryComplete': False}, indent=2) + '\n')
print('Recovered', sum(r['status'] == 'captured' for r in results), 'of', len(results))
