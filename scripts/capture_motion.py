"""Capture genuine Motion repository pages and record exceptions."""
import json
import os
import re
from pathlib import Path

from PIL import Image, ImageStat
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
index = root / 'classic.html'
html = index.read_text()
match = re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)', html, re.S)
rows = json.loads(match.group(2))
cards = [row for row in rows if row.get('category') == 'Motion']
assert len(cards) == 12
results = []
prior = {record['name']: record for record in json.loads((root / 'audit' / 'motion-captures.json').read_text())} if (root / 'audit' / 'motion-captures.json').exists() else {}
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True, executable_path=os.environ.get('CHROME_PATH'), args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 1280, 'height': 900}, device_scale_factor=1)
    for row in cards:
        if row['name'] != 'PixiJS' and row.get('preview', '').startswith('assets/motion-sources/'):
            results.append(prior.get(row['name'], {'name': row['name'], 'url': row['url'], 'status': 'captured', 'captureUrl': row['url'], 'image': row['preview']}))
            continue
        source = 'https://pixijs.com/' if row['name'] == 'PixiJS' else row['url']
        record = {'name': row['name'], 'url': source}
        try:
            response = page.goto(source, wait_until='domcontentloaded', timeout=30000)
            page.wait_for_timeout(1100)
            title = page.title()
            expected_host = 'pixijs.com' if row['name'] == 'PixiJS' else 'github.com'
            if not response or response.status != 200 or expected_host not in page.url or (row['name'] != 'PixiJS' and not page.locator('article, #readme, [data-testid="repository-container-header"]').count()):
                raise ValueError(f'Unexpected response {response.status if response else "none"}: {title}')
            readme = page.locator('article, #readme').first
            if readme.count():
                readme.scroll_into_view_if_needed(timeout=5000)
                page.evaluate('window.scrollBy(0, -95)')
                page.wait_for_timeout(450)
            target = root / 'assets' / 'motion-sources' / (('pixijs' if row['name'] == 'PixiJS' else Path(row['preview']).stem) + '.webp')
            target.parent.mkdir(parents=True, exist_ok=True)
            temporary = target.with_suffix('.png')
            page.screenshot(path=str(temporary), animations='disabled')
            picture = Image.open(temporary).convert('RGB')
            picture.thumbnail((960, 680))
            if sum(ImageStat.Stat(picture.resize((64, 48))).stddev) / 3 < 9:
                raise ValueError('Mostly blank screenshot')
            picture.save(target, 'WEBP', quality=82, method=6)
            temporary.unlink()
            if row['name'] == 'PixiJS':
                for stale in (target.parent / '.webp', target.parent / 'pixijs.png'):
                    stale.unlink(missing_ok=True)
            row['preview'] = str(target.relative_to(root))
            row['linkStatus'] = 'reviewed'
            row['accessNote'] = 'Actual screenshot of the official project site.' if row['name'] == 'PixiJS' else 'Actual screenshot of the linked source repository; check its current README for setup and license.'
            row.pop('imagePending', None)
            record.update(status='captured', captureUrl=page.url, title=title, image=row['preview'])
        except Exception as error:
            row['imagePending'] = True
            row['preview'] = ''
            row['linkStatus'] = 'unverified'
            row['accessNote'] = 'Source screenshot unavailable during review; open the linked repository.'
            record.update(status='unavailable', reason=str(error)[:240])
        results.append(record)
        print(record['status'], row['name'], record.get('reason', ''), flush=True)
    browser.close()
index.write_text(html[:match.start(2)] + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + html[match.end(2):])
(root / 'audit' / 'motion-captures.json').write_text(json.dumps(results, indent=2) + '\n')
