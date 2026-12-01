"""Apply individually written beginner steps to every curated map entry."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
steps=dict(line.rstrip('\n').split('|',1) for line in (root/'scripts/maps_steps.txt').read_text().splitlines() if '|' in line)
path=root/'deep-library.json'
rows=json.loads(path.read_text())
maps=[r for r in rows if r['c']=='Maps & GeoJSON']
missing={r['n'] for r in maps}-steps.keys()
if missing:raise SystemExit(f'Missing steps for {sorted(missing)}')
for r in maps:r['h']=steps[r['n']]
path.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
print('Applied individual instructions to',len(maps),'map resources')
