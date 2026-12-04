"""Conservative HTTP status check; inconclusive responses stay unverified."""
import argparse
import concurrent.futures
import datetime
import json
import re
import threading
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--main-only',action='store_true')
parser.add_argument('--workers',type=int,default=12)
parser.add_argument('--shard-index',type=int,default=0)
parser.add_argument('--shard-count',type=int,default=1)
args=parser.parse_args()
if not 0<=args.shard_index<args.shard_count: parser.error('shard index must be within shard count')
page=(ROOT/'classic.html').read_text()
main=json.loads(re.search(r'<script id="resource-data" type="application/json">(.*?)</script>',page,re.S).group(1))
urls=[r['url'] for r in main]
if not args.main_only:
    urls.extend(r['u'] for r in json.loads((ROOT/'deep-library.json').read_text()))
    for p in (ROOT/'expanded-data').glob('*.json'):
        urls.extend(r[1] for r in json.loads(p.read_text()))
urls=list(dict.fromkeys(urls))
urls=[url for index,url in enumerate(urls) if index%args.shard_count==args.shard_index]
locks={};guard=threading.Lock()
def check(url):
    host=urlsplit(url).hostname or ''
    with guard: sem=locks.setdefault(host,threading.BoundedSemaphore(3))
    try:
        with sem:
            req=urllib.request.Request(url,method='HEAD',headers={'User-Agent':'Mozilla/5.0 (compatible; ToolFinderCatalogAudit/1.0)'})
            try:
                response=urllib.request.urlopen(req,timeout=8)
                code=response.status;final=response.url
                response.close()
            except urllib.error.HTTPError as e:
                code=e.code;final=e.url
                if code in (404,405):
                    try:
                        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; ToolFinderCatalogAudit/1.0)'})
                        response=urllib.request.urlopen(req,timeout=8)
                        code=response.status;final=response.url;response.close()
                    except urllib.error.HTTPError as other:code=other.code;final=other.url
            status='responded' if 200<=code<400 else 'broken' if code in (404,410) else 'unverified'
            return url,{'status':status,'http':code,'final':final,'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}
    except Exception as exc:
        return url,{'status':'unverified','error':type(exc).__name__,'checked_at':datetime.datetime.now(datetime.timezone.utc).isoformat()}

out=ROOT/'audit';out.mkdir(exist_ok=True)
target=out/('main-live.json' if args.main_only else f'live-shard-{args.shard_index:02d}-of-{args.shard_count:02d}.json')
results=json.loads(target.read_text()) if target.exists() else {}
pending=[url for url in urls if url not in results]
with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,min(args.workers,48))) as pool:
    for n,(url,result) in enumerate(pool.map(check,pending),1):
        results[url]=result
        if n%100==0:
            print(f'Checked {len(results)}/{len(urls)}',flush=True)
            target.write_text(json.dumps(results,separators=(',',':'))+'\n')
target.write_text(json.dumps(results,separators=(',',':'))+'\n')
print('Done',len(results),flush=True)
