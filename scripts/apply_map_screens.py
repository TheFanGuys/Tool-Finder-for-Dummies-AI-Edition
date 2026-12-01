"""Point each Maps & GeoJSON catalog record to its generated project screen."""
import json
from pathlib import Path

root=Path(__file__).resolve().parents[1]
path=root/'deep-library.json'
rows=json.loads(path.read_text())
manifest=json.loads((root/'audit/map-image-manifest.json').read_text())
by_url={m['url']:m['image'] for m in manifest}
assert len(by_url)==119
count=0
for r in rows:
 if r.get('c')!='Maps & GeoJSON':continue
 r['i']=by_url[r['u']]
 assert (root/r['i']).is_file()
 count+=1
assert count==119
path.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
print('Applied',count,'unique map screen images')
