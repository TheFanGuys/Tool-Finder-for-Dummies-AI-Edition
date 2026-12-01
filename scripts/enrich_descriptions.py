"""Collect source-page descriptions for catalog entries with missing summaries.

Output is a review queue; candidates are not silently published as verified facts.
"""
import argparse
import concurrent.futures
import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import threading
import urllib.request
from urllib.parse import urlsplit

ROOT=Path(__file__).resolve().parents[1]
class Metadata(HTMLParser):
    def __init__(self):super().__init__();self.meta={};self.title='';self.in_title=False
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=='title':self.in_title=True
        if tag=='meta':
            key=(d.get('property') or d.get('name') or '').lower()
            if key in ('description','og:description','twitter:description'):
                self.meta[key]=d.get('content','')
    def handle_endtag(self,tag):
        if tag=='title':self.in_title=False
    def handle_data(self,data):
        if self.in_title:self.title+=data

def clean(value):
    return re.sub(r'\s+',' ',html.unescape(value or '')).strip()[:350]

parser=argparse.ArgumentParser()
parser.add_argument('--shard-index',type=int,default=0)
parser.add_argument('--shard-count',type=int,default=1)
parser.add_argument('--workers',type=int,default=16)
args=parser.parse_args()
if not 0<=args.shard_index<args.shard_count:parser.error('invalid shard')
urls={}
for r in json.loads((ROOT/'deep-library.json').read_text()):
    if len((r.get('d') or '').strip())<25:urls[r['u']]=r['n']
for p in (ROOT/'expanded-data').glob('*.json'):
    for r in json.loads(p.read_text()):
        if len((r[2] or '').strip())<25:urls[r[1]]=r[0]
work=[(url,name) for n,(url,name) in enumerate(urls.items()) if n%args.shard_count==args.shard_index]
out=ROOT/'audit'/f'description-shard-{args.shard_index:02d}-of-{args.shard_count:02d}.json'
done=json.loads(out.read_text()) if out.exists() else {}
locks={};guard=threading.Lock()
def check(pair):
    url,name=pair;host=urlsplit(url).hostname or ''
    with guard:sem=locks.setdefault(host,threading.BoundedSemaphore(2))
    try:
        with sem:
            req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; ToolFinderCatalogAudit/1.0)'})
            with urllib.request.urlopen(req,timeout=10) as r:
                if 'html' not in r.headers.get('Content-Type','').lower():return url,{'status':'not-html'}
                body=r.read(96*1024).decode(r.headers.get_content_charset() or 'utf-8','replace')
        meta=Metadata();meta.feed(body)
        description=clean(meta.meta.get('description') or meta.meta.get('og:description') or meta.meta.get('twitter:description'))
        if 'GitHub is where people build software' in description:description=clean(meta.meta.get('og:description'))
        return url,{'status':'candidate' if len(description)>=40 else 'needs-manual-review','title':clean(meta.title),'description':description,'source_url':url}
    except Exception as exc:return url,{'status':'unverified','error':type(exc).__name__}

pending=[pair for pair in work if pair[0] not in done]
with concurrent.futures.ThreadPoolExecutor(max_workers=max(1,min(args.workers,36))) as pool:
    for n,(url,result) in enumerate(pool.map(check,pending),1):
        done[url]=result
        if n%100==0:
            out.write_text(json.dumps(done,separators=(',',':'))+'\n')
            print(f'Inspected {len(done)}/{len(work)}',flush=True)
out.write_text(json.dumps(done,separators=(',',':'))+'\n')
print('Done',len(done),flush=True)
