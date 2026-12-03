"""Validate staged capture evidence without changing repository or editorial approvals."""
import argparse, csv, gzip, hashlib, json
from pathlib import Path
from validate_completion import validate

def check(root, stage, inventory):
    records=json.loads((stage/'captures.json').read_text())
    by_key={}
    for rec in records:
        if rec['status']!='captured': continue
        f=(stage/rec['stagedFile']).resolve()
        if not f.is_relative_to(stage.resolve()) or not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=rec['sha256']:
            raise ValueError('Missing or altered staged image: '+rec['name'])
        if rec.get('httpStatus')!=200 or rec.get('editorialApproved') is not False:
            raise ValueError('Invalid automated evidence')
        key=(rec['name'],rec['url'],rec['category'])
        if key in by_key: raise ValueError('Ambiguous capture identity')
        by_key[key]=rec
    baseline=validate(inventory,root,{})
    matches=[]
    for row in inventory:
        rec=by_key.get((row['name'],row['url'],row['main_category']))
        if rec:
            matches.append(dict(name=row['name'],url=row['url'],category=row['main_category'],previous_image=row['image'],proposed_image=rec['image'],automated_http_check='responded',editorialApproved=False))
    return dict(inventory_total=len(inventory),baseline_affected=baseline['affected'],matched_proposals=matches,unmatched_capture_count=len(set(by_key)-{(x['name'],x['url'],x['category']) for x in matches}),editorial_approval='Not established; staged images are not published')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,required=True)
    p.add_argument('--stage',type=Path,required=True)
    a=p.parse_args()
    with gzip.open(a.root/'audit/catalog-audit.csv.gz','rt',encoding='utf-8') as f: rows=list(csv.DictReader(f))
    report=check(a.root,a.stage,rows)
    (a.stage/'validator-proposals.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='matched_proposals'},indent=2))
