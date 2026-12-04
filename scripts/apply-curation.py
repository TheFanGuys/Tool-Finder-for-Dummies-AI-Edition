"""Merge individually reviewed resources into the static home catalog."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
page = root / 'classic.html'
source = page.read_text()
match = re.search(r'(<script id="resource-data" type="application/json">)(.*?)(</script>)', source, re.S)
if not match:
    raise SystemExit('resource-data script missing')
records = json.loads(match.group(2))
known = {row['url'].rstrip('/').lower() for row in records}
added = 0
for row in json.loads((root / 'curated-additions.json').read_text()):
    url = row['url'].rstrip('/').lower()
    if url not in known:
        records.append(row)
        known.add(url)
        added += 1
if added:
    data = json.dumps(records, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page.write_text(source[:match.start(2)] + data + source[match.end(2):])
print(f'Added {added} reviewed resources')
