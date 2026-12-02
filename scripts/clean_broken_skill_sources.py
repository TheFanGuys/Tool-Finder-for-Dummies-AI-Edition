"""Remove imported skill cards whose original source is confirmed gone."""
import glob
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
catalog = root / 'deep-library.json'
rows = json.loads(catalog.read_text())
directory_audits = sorted(glob.glob(str(root / 'audit' / 'agent-skills-originals-*.json')))
assert len(directory_audits) == 12, 'Review all directory batches before cleanup'
failures = []
for path in directory_audits:
    failures.extend(json.loads(Path(path).read_text())['results'])

gone = {x['index']: x for x in failures if x.get('reason', '').startswith('Source HTTP 404')}
first_pass = []
for path in glob.glob(str(root / 'audit' / 'agent-skills-batch-*.json')):
    first_pass.extend(json.loads(Path(path).read_text())['results'])
gone.update({x['index']: x for x in first_pass if x.get('reason', '').startswith('HTTP 404')})

removed = []
for index in sorted(gone):
    item = rows[index]
    assert item.get('c') == 'Agent skills'
    removed.append({'index': index, 'name': item['n'], 'url': item['u'], 'reason': gone[index]['reason']})
kept = [row for index, row in enumerate(rows) if index not in gone]
catalog.write_text(json.dumps(kept, ensure_ascii=False, separators=(',', ':')) + '\n')
(root / 'audit' / 'agent-skills-removed-broken-sources.json').write_text(json.dumps({'removed': removed, 'count': len(removed)}, indent=2) + '\n')
print('Removed confirmed missing original skill paths:', len(removed))
