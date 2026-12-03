"""Offline completion gate; automated findings are not editorial approval."""
import argparse, csv, gzip, hashlib, json, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

CHECKS = ('destinationChecked','descriptionChecked','instructionsChecked','categoryChecked','imageChecked','exampleChecked')
def norm(s, name=''):
    s = (s or '').casefold()
    if name: s = s.replace(name.casefold(), ' TOOL ')
    return ' '.join(re.findall(r'\w+', s))
def valid_url(s):
    try: return urlsplit(s).scheme in ('http','https') and bool(urlsplit(s).hostname) and not re.search(r'\s',s)
    except ValueError: return False

def validate(rows, root, reviews):
    groups = defaultdict(list); flags = [set() for _ in rows]; hashes = {}
    for i,r in enumerate(rows):
        name=r['name']; url=r['url']; image=r['image']; step=r['first_step']; desc=r['description']
        for field,value in [('description',desc),('instructions',step)]:
            n=norm(value,name)
            if n: groups[field,n].append(i)
            if len(n)<(25 if field=='description' else 30): flags[i].add('missing_or_short_'+field)
        if re.search(r'generic instructions|open .{0,250}read its example and permissions',step,re.I) or r.get('instruction_review','').startswith('reused or generic'): flags[i].add('generic_instructions')
        if not valid_url(url): flags[i].add('invalid_url')
        else: groups['url',url].append(i)
        status=r.get('current_http_check','')
        if status=='broken': flags[i].add('broken_link')
        elif status!='responded': flags[i].add('unverified_link')
        if image.startswith('assets/'):
            p=(root/image).resolve()
            if not p.is_relative_to(root.resolve()) or not p.is_file(): flags[i].add('missing_image_file')
            else:
                if p not in hashes: hashes[p]=hashlib.sha256(p.read_bytes()).hexdigest()
                groups['image_bytes',hashes[p]].append(i)
            groups['image_path',image].append(i)
        elif valid_url(image):
            flags[i].add('unverified_remote_image'); groups['image_path',image].append(i)
        else: flags[i].add('missing_or_placeholder_image')
        review=reviews.get(url,{})
        v=review.get('values',{}); c=review.get('checks',{})
        matches=all(v.get(k)==r.get(f) for k,f in [('url','url'),('description','description'),('instructions','first_step'),('image','image'),('editCategory','main_category'),('example','example_site')])
        if not (review.get('status')=='approved' and review.get('reviewedAt') and str(v.get('notes','')).strip() and all(c.get(k) is True for k in CHECKS) and matches): flags[i].add('missing_current_review_evidence')
    for (kind,key),ids in groups.items():
        if len(ids)>1:
            for i in ids: flags[i].add('duplicate_'+kind)
    categories=defaultdict(lambda:{'total':0,'affected':0,'counts':Counter()}); affected=[]
    for i,r in enumerate(rows):
        cat=r['main_category'] or '(unmapped)'; c=categories[cat]; c['total']+=1
        if flags[i]:
            c['affected']+=1; c['counts'].update(flags[i]); affected.append({'inventory_row':i+1,'category':cat,'source':r['source'],'name':r['name'],'url':r['url'],'image':r['image'],'failures':sorted(flags[i])})
    return {'total':len(rows),'affected':len(affected),'categories':dict(sorted(categories.items())), 'entries':affected,'editorial_approval':'Not established by automated validation'}

def main():
    p=argparse.ArgumentParser(); p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1]); p.add_argument('--reviews',type=Path); p.add_argument('--existing-inventory',action='store_true'); a=p.parse_args(); root=a.root.resolve()
    if not a.existing_inventory: subprocess.run([sys.executable,str(root/'scripts/audit_catalog.py')],cwd=root,check=True)
    with gzip.open(root/'audit/catalog-audit.csv.gz','rt',encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
    if not rows: raise ValueError('Empty inventory; refusing to pass')
    reviews={}
    if a.reviews:
        data=json.loads(a.reviews.read_text()); reviews=data.get('reviews',data)
        if not isinstance(reviews,dict): raise ValueError('Expected URL-keyed review export')
    report=validate(rows,root,reviews); out=root/'audit/completion'; out.mkdir(parents=True,exist_ok=True)
    (out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    with (out/'affected.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['inventory_row','category','source','name','url','image','failures']); w.writeheader(); w.writerows({**r,'failures':';'.join(r['failures'])} for r in report['entries'])
    print(json.dumps({k:v for k,v in report.items() if k!='entries'},indent=2)); return 1 if report['affected'] else 0
if __name__=='__main__': sys.exit(main())
