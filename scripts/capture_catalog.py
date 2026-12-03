"""Staged source screenshots; never modifies catalog or existing assets."""
import argparse, hashlib, io, json, os, re, time, shutil
from pathlib import Path
from urllib.parse import urlsplit, unquote
from datetime import datetime, timezone
from PIL import Image, ImageStat
from playwright.sync_api import sync_playwright

def digest(b): return hashlib.sha256(b).hexdigest()
def fingerprint(im):
    p=list(im.convert('L').resize((9,8)).getdata()); return sum((p[y*9+x]>p[y*9+x+1])<< (y*8+x) for y in range(8) for x in range(8))
def atomic(path,obj):
    tmp=path.with_suffix('.tmp'); tmp.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n'); os.replace(tmp,path)
def identity(r): return digest(json.dumps([r.get('category'),r['name'],r['url']],ensure_ascii=False).encode())
def host(u): return (urlsplit(u).hostname or '').lower().removeprefix('www.')
def destination(source, final, status, title, body):
    if status!=200: raise ValueError(f'HTTP {status}')
    if host(source)!=host(final): raise ValueError('Unexpected redirect host')
    a,b=urlsplit(source),urlsplit(final)
    if a.scheme not in ('http','https') or b.scheme not in ('http','https'): raise ValueError('Unsupported scheme')
    if a.scheme=='https' and b.scheme!='https': raise ValueError('HTTPS downgrade')
    if a.path.rstrip('/') and not b.path.rstrip('/'): raise ValueError('Redirect to homepage')
    if host(source)=='github.com' and unquote(a.path).rstrip('/').lower()!=unquote(b.path).rstrip('/').lower(): raise ValueError('GitHub path changed')
    if re.search(r'just a moment|access denied|page not found|verify you are human|sign in|log in|captcha',title,re.I) or re.search(r'^(verify you are human|checking your browser|access denied)',body.strip(),re.I): raise ValueError('Challenge, login or error page')
    if len(body.strip())<40: raise ValueError('Insufficient visible content')
def load(root):
    html=(root/'index.html').read_text(); m=re.search(r'<script\b[^>]*\bid=[\"\']resource-data[\"\'][^>]*>(.*?)</script>',html,re.S); rows=json.loads(m.group(1))
    def read(name, default):
        p=root/name
        return json.loads(p.read_text()) if p.exists() else default
    broken=read('audit/broken-links.json',{})
    audit=read('link-audit.json',{})
    images=read('imported-preview-map.json',{})
    rows=[r for r in rows if not broken.get(r['url'])]
    for r in read('deep-library.json',[]):
        if broken.get(r['u']) or audit.get(r['u'],{}).get('status')=='broken': continue
        rows.append(dict(name=r['n'],url=r['u'],category=r['c'],origin='imported',preview=r.get('i') or (images.get(r['u']) if r['c']=='Maps & GeoJSON' else None),imagePending=bool(r.get('x'))))
    # Expanded archive uses the same category mapping as audit_catalog.py.
    mapping={'Back-End Development':'Build','Big Data':'Data','Books':'Learning','Business':'Productivity','Computer Science':'Learning','Content Management Systems':'Build','Databases':'Data','Decentralized Systems':'Dev tools, APIs & lists','Development Environment':'Dev tools, APIs & lists','Editors':'Dev tools, APIs & lists','Entertainment':'Discover','Events':'Discover','Front-End Development':'Build','Gaming':'Design resources','Hardware':'IoT','Health and Social Science':'Research','Learn':'Learning','Maps & GeoJSON':'Maps & GeoJSON','Media':'Video & audio','Miscellaneous':'Discover','Networking':'Dev tools, APIs & lists','Platforms':'Dev tools, APIs & lists','Programming Languages':'Dev tools, APIs & lists','Security':'Dev tools, APIs & lists','Testing':'Dev tools, APIs & lists','Theory':'Learning','Work':'Productivity'}
    if getattr(load,'include_expanded',False):
        for meta in read('expanded-meta.json',[]):
            for a in read('expanded-data/'+meta['slug']+'.json',[]):
                if a[0] and a[1] and not broken.get(a[1]):
                    rows.append(dict(name=a[0],url=a[1],category=mapping[meta['name']],origin='expanded'))
    return rows
def local(root,p):
    if not isinstance(p,str) or not p.startswith('assets/'): return None
    f=(root/p).resolve(); return f if f.is_relative_to(root.resolve()) and f.is_file() else None

def run(args):
    root=Path(args.root).resolve(); out=Path(args.out).resolve(); out.mkdir(parents=True,exist_ok=True)
    if out==root or out.is_relative_to(root): raise ValueError('Stage outside repository')
    load.include_expanded=getattr(args,'include_expanded',False); rows=load(root); state=out/'state.json'; records=json.loads(state.read_text()) if state.exists() else {}
    evidence={}
    for f in (root/'audit').glob('*.json'):
        try:
            data=json.loads(f.read_text())
            if isinstance(data,list):
                for r in data:
                    if isinstance(r,dict) and r.get('status')=='captured' and r.get('image') and r.get('url'): evidence[(r.get('name'),r['url'],r['image'])]=r
        except (ValueError,OSError): continue
    hashes=[]; seen=set()
    for r in rows:
        p=local(root,r.get('preview'))
        if p and p not in seen:
            seen.add(p)
            try:
                with Image.open(p) as im: hashes.append((digest(p.read_bytes()),fingerprint(im),str(p)))
            except (OSError,ValueError): pass
    for p in out.glob('*.webp'):
        with Image.open(p) as im: hashes.append((digest(p.read_bytes()),fingerprint(im),str(p)))
    def save(k,r):
        records[k]=r; atomic(state,records); atomic(out/'captures.json',list(records.values())); atomic(out/'exceptions.json',[v for v in records.values() if v['status'] in ('unavailable','duplicate','preserved_unverified')])
    count=0; last={}
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chrome or os.environ.get('CHROME_PATH') or shutil.which('chromium'),headless=True)
        for row in rows:
            if args.category and row.get('category') not in args.category: continue
            k=identity(row); old=records.get(k,{}); p=local(root,row.get('preview')); base={**{x:row.get(x) for x in ('name','url','category')},'id':k,'previousPreview':row.get('preview'),'editorialApproved':False,'checkedAt':datetime.now(timezone.utc).isoformat()}
            if p:
                ev=evidence.get((row['name'],row['url'],row.get('preview')))
                # Only explicitly selected, non-evidenced SVG placeholders may be replaced.
                approved=getattr(args,'replace_paths',set())
                eligible=(getattr(args,'replace_svg',False) and p.suffix.lower()=='.svg') or row.get('preview') in approved
                if ev or not eligible or row.get('previewKind')=='source' or 'actual source' in row.get('accessNote','').lower() or 'actual screenshot' in row.get('accessNote','').lower():
                    save(k,{**base,'status':'preserved_verified' if ev else 'preserved_unverified','image':row['preview'],'reason':'Existing image retained; audit match' if ev else 'Existing image retained; provenance needs review'}); continue
            if old.get('status')=='captured' and (out/(k+'.webp')).is_file() and digest((out/(k+'.webp')).read_bytes())==old.get('sha256'): continue
            if old.get('status') in ('unavailable','duplicate') and not args.retry: continue
            if count>=args.limit: break
            count+=1; page=None; context=None
            try:
                u=row['url']; parsed=urlsplit(u)
                if parsed.scheme not in ('http','https') or not parsed.hostname or parsed.username or parsed.password: raise ValueError('Invalid public URL')
                h=host(u); time.sleep(max(0,args.delay-(time.monotonic()-last.get(h,0)))); last[h]=time.monotonic()
                context=browser.new_context(viewport={'width':1280,'height':900},accept_downloads=False,service_workers='block'); page=context.new_page()
                response=page.goto(u,wait_until='domcontentloaded',timeout=30000); page.wait_for_timeout(1000)
                title=page.title(); body=page.locator('body').inner_text(timeout=5000); status=response.status if response else None
                base.update(captureUrl=page.url,title=title,httpStatus=status)
                destination(u,page.url,status,title,body)
                if h=='github.com' and not page.locator('article, #readme, [data-testid="repository-container-header"], [data-testid="blob-viewer"] ').count(): raise ValueError('GitHub source content not detected')
                im=Image.open(io.BytesIO(page.screenshot(animations='disabled',timeout=15000))).convert('RGB'); im.thumbnail((960,680))
                if sum(ImageStat.Stat(im.resize((64,48))).stddev)/3<9: raise ValueError('Mostly blank screenshot')
                buf=io.BytesIO(); im.save(buf,'WEBP',quality=82,method=6); data=buf.getvalue(); sha=digest(data); fp=fingerprint(im)
                matches=[x for x in hashes if x[0]==sha or (x[1]^fp).bit_count()<=args.distance]
                if matches: save(k,{**base,'status':'duplicate','reason':'Exact or perceptual match; manual review required','matches':[x[2] for x in matches]}); continue
                target=out/(k+'.webp'); tmp=target.with_suffix('.tmp'); tmp.write_bytes(data); os.replace(tmp,target); hashes.append((sha,fp,str(target)))
                save(k,{**base,'status':'captured','image':'assets/source-captures/'+k+'.webp','stagedFile':target.name,'sha256':sha,'dhash':f'{fp:016x}','linkStatus':'automated_checked'})
            except Exception as e: save(k,{**base,'status':'unavailable','reason':str(e)[:500]})
            finally:
                if context: context.close()
                time.sleep(args.delay)
        browser.close()
    print(json.dumps({'attempted':count,'records':len(records),'statusCounts':{s:sum(v['status']==s for v in records.values()) for s in sorted({v['status'] for v in records.values()})}},indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--root',required=True); p.add_argument('--out',required=True); p.add_argument('--category',action='append'); p.add_argument('--limit',type=int,default=25); p.add_argument('--delay',type=float,default=3); p.add_argument('--distance',type=int,default=4); p.add_argument('--retry',action='store_true'); p.add_argument('--replace-svg',action='store_true'); p.add_argument('--include-expanded',action='store_true'); p.add_argument('--replace-list',type=Path); p.add_argument('--chrome'); a=p.parse_args();
    if a.limit<1 or a.delay<1 or not 0<=a.distance<=64: p.error('Invalid limit, delay or distance')
    a.replace_paths=set(json.loads(a.replace_list.read_text())) if a.replace_list else set()
    run(a)