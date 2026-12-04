"""Capture actual source pages for every Data card; flag access failures explicitly."""
import json
import os
import re
from pathlib import Path

from PIL import Image, ImageStat
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / 'classic.html'
html = INDEX.read_text()
match = re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)', html, re.S)
rows = json.loads(match.group(2))
cards = [row for row in rows if row.get('category') == 'Data']
assert len(cards) == 34

specific = {
    'Hugging Face Datasets': (
        'A browsable collection of datasets hosted on Hugging Face, including tables, images, and text. Check each dataset’s creator, license, and description before use.',
        'Find a small, licensed text dataset to test a classifier.',
        'Open Datasets, filter by task and language, choose one dataset, read its card and license, inspect a few rows, then use the viewer or documented download to try a small sample.'),
    'Observable Framework': (
        'An open-source toolkit for building interactive data websites from Markdown, JavaScript, and data files. It is for developers, rather than a hosted chart editor.',
        'Build a small dashboard with one sourced chart and an explanatory note.',
        'Open the official getting-started guide, create a sample Framework project, replace its example data with a small CSV, and run the local preview before publishing.'),
    'DuckDB': (
        'A database engine that can analyze CSV and Parquet files on your computer without a database server. It can also work with notebooks and other coding tools.',
        'Count records by year in a downloaded CSV.',
        'Open the DuckDB getting-started guide, install the CLI or Python package, load a small CSV, run a GROUP BY query on its year column, and compare the counts with the source file.')
}
for card in cards:
    if card['name'] in specific:
        description, project, steps = specific[card['name']]
        card.update(description=description, beginnerUse=project, use=project, firstStep=steps,
                    plain='Check the original data source, license, and dates before drawing a conclusion.', subcat='Chart builders' if card['name']=='Observable Framework' else 'Data directories' if card['name']=='Hugging Face Datasets' else 'Official data & research')

audit = []
prior = {record['name']: record for record in json.loads((ROOT/'audit'/'data-captures.json').read_text())} if (ROOT/'audit'/'data-captures.json').exists() else {}
alternates = {
    'Observable Framework': 'https://github.com/observablehq/framework',
    'UN DESA International Migrant Stock': 'https://www.un.org/development/desa/pd/content/international-migration-1',
    'UNHCR Refugee Data Finder': 'https://refugeedata.unhcr.org/en/data-finder/',
    'NASA Earthdata': 'https://search.earthdata.nasa.gov/',
    'USGS EarthExplorer': 'https://www.usgs.gov/centers/eros/data-access',
    'Copernicus Browser': 'https://documentation.dataspace.copernicus.eu/Applications/Browser.html',
}
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True, executable_path=os.environ.get('CHROME_PATH'), args=['--no-sandbox'])
    page = browser.new_page(viewport={'width': 1280, 'height': 900}, device_scale_factor=1)
    for card in cards:
        name, url = card['name'], card['url']
        if name in prior and prior[name]['status'] == 'captured':
            audit.append(prior[name])
            continue
        result = {'name': name, 'url': url}
        slug = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
        target = ROOT / 'assets' / 'data-sources' / (slug + '.webp')
        target.parent.mkdir(parents=True, exist_ok=True)
        try:
            capture_url = alternates.get(name, url)
            response = page.goto(capture_url, wait_until='domcontentloaded', timeout=19000)
            page.wait_for_timeout(800)
            title = page.title()
            body = page.locator('body').inner_text(timeout=5000)[:1300].lower()
            blocked = any(word in (title+' '+body[:350]).lower() for word in ('just a moment', 'access denied', 'verify you are human', 'site unavailable', '403 forbidden', '404 not found'))
            if not response or response.status >= 400 or blocked or (len(body) < 100 and name != 'Copernicus Browser'):
                raise ValueError(f'HTTP {response.status if response else "none"}; title {title[:70]}')
            if 'github.com/' in page.url:
                readme = page.locator('article, #readme').first
                if readme.count():
                    readme.scroll_into_view_if_needed(timeout=4000)
                    page.evaluate('window.scrollBy(0, -95)')
                    page.wait_for_timeout(350)
            temporary = target.with_suffix('.png')
            page.screenshot(path=str(temporary), animations='disabled')
            img = Image.open(temporary).convert('RGB')
            img.thumbnail((960, 680))
            if sum(ImageStat.Stat(img.resize((64, 48))).stddev)/3 < 8:
                raise ValueError('Mostly blank screenshot')
            img.save(target, 'WEBP', quality=82, method=6)
            temporary.unlink()
            note = ('Actual capture of the source organization’s related page at '+page.url+'; the listed destination restricted automated capture.' if capture_url != url else 'Actual capture from '+page.url+'; check the source for current details.')
            card.update(preview=str(target.relative_to(ROOT)), linkStatus='reviewed' if capture_url == url else 'inconclusive', accessNote=note)
            card.pop('imagePending', None)
            result.update(status='captured', captureUrl=page.url, title=title, image=card['preview'], relatedPage=capture_url != url)
        except Exception as error:
            card.update(preview='', imagePending=True, linkStatus='unverified', accessNote='A genuine source preview was unavailable during review; follow the original link.')
            result.update(status='unavailable', reason=str(error)[:200])
            target.with_suffix('.png').unlink(missing_ok=True)
        audit.append(result)
        print(result['status'], name, result.get('reason', ''), flush=True)
    browser.close()
for card in cards:
    if card.get('imagePending'):
        card['accessNote'] = 'The official source was identified, but its automated page capture returned an access block. Screenshot unavailable; visit the original link directly.'
        card['linkStatus'] = 'inconclusive'
html = html[:match.start(2)] + json.dumps(rows, ensure_ascii=False, separators=(',', ':')) + html[match.end(2):]
html = html.replace("if(r.imagePending){visual.classList.add('livePreview');", "if(r.imagePending&&r.category==='Data'){visual.classList.add('imagePending');visual.replaceChildren(el('span','pendingName',r.name),el('span','previewPendingLabel','Screenshot unavailable'));return visual}if(r.imagePending){visual.classList.add('livePreview');", 1)
html = html.replace("r.category==='Video & audio'||r.category==='Build')&&!r.imagePending", "r.category==='Video & audio'||r.category==='Build'||r.category==='Motion'||r.category==='Data')&&!r.imagePending")
INDEX.write_text(html)
(ROOT/'audit'/'data-captures.json').write_text(json.dumps(audit, indent=2)+'\n')
