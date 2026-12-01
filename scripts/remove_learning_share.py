"""Remove an imported social-sharing action masquerading as a learning resource."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
path = root / 'deep-library.json'
rows = json.loads(path.read_text())
url = 'https://toot.kytta.dev/?text=https://github.com/EbookFoundation/free-programming-books'
clean = [r for r in rows if r.get('u') != url]
assert len(clean) == len(rows) - 1, 'Expected one stray Learning share entry'
path.write_text(json.dumps(clean, ensure_ascii=False, separators=(',', ':')) + '\n')
print('Removed stray share URL; retained', len(clean), 'imported resources')
