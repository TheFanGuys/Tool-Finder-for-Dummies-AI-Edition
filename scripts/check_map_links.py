"""Recheck all current Maps & GeoJSON URLs after curation."""
import concurrent.futures
import datetime
import json
import urllib.error
import urllib.request
from pathlib import Path

root=Path(__file__).resolve().parents[1]
rows=[r for r in json.loads((root/'deep-library.json').read_text()) if r['c']=='Maps & GeoJSON']
def check(row):
 url=row['u'];head={'User-Agent':'Mozilla/5.0 (compatible; ToolFinderCatalogAudit/1.0)'}
 try:
  try:
   with urllib.request.urlopen(urllib.request.Request(url,method='HEAD',headers=head),timeout=12) as resp:code,final=resp.status,resp.url
  except urllib.error.HTTPError as e:
   code,final=e.code,e.url
   if code in (404,405,410):
    try:
     with urllib.request.urlopen(urllib.request.Request(url,headers=head),timeout=12) as resp:code,final=resp.status,resp.url
    except urllib.error.HTTPError as other:code,final=other.code,other.url
  status='responded' if 200<=code<400 else 'broken' if code in (404,410) else 'unverified'
  return url,{'status':status,'http':code,'final':final,'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 except Exception as e:return url,{'status':'unverified','error':type(e).__name__,'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}

with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:results=dict(pool.map(check,rows))
(root/'audit/maps-live.json').write_text(json.dumps(results,indent=2)+'\n')
from collections import Counter
print('Checked',len(results),'map URLs:',dict(Counter(x['status'] for x in results.values())))
