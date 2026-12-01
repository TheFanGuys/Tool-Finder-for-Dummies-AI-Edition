"""Use meaningful descriptions found on source pages; keep a provenance log."""
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
audit=ROOT/'audit';candidates={}
for p in audit.glob('description-shard-*-of-08.json'):
    candidates.update(json.loads(p.read_text()))

def approved(url):
    data=candidates.get(url) or {}
    if data.get('status')!='candidate':return ''
    text=re.sub(r'\s+',' ',data.get('description','')).strip()
    text=re.split(r'\s+Contribute to [^.]*(?:development|account on GitHub)',text,1)[0].strip(' .')
    if text.startswith(('GitHub is where','Sign in to','Log in to','Redirecting to','Explore the world of')) or 'GitHub Gist: instantly share' in text:return ''
    if len(text)<42 or len(text)>300:return ''
    return text.rstrip('.')+'.'

changes=[]
path=ROOT/'deep-library.json';rows=json.loads(path.read_text());before=0
for row in rows:
    if len((row.get('d') or '').strip())>=25:continue
    text=approved(row['u'])
    if text:
        changes.append({'url':row['u'],'description':text,'source':'linked page metadata'})
        row['d']=text;before+=1
if before:path.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
for path in (ROOT/'expanded-data').glob('*.json'):
    rows=json.loads(path.read_text());n=0
    for row in rows:
        if len((row[2] or '').strip())>=25:continue
        text=approved(row[1])
        if text:
            changes.append({'url':row[1],'description':text,'source':'linked page metadata'})
            row[2]=text;n+=1
    if n:path.write_text(json.dumps(rows,ensure_ascii=False,separators=(',',':'))+'\n')
(audit/'description-updates.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(f'Updated {len(changes)} descriptions from linked-page metadata')
