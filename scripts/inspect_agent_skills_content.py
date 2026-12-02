"""Collect maker README or SKILL.md excerpts for a bounded editorial batch."""
import base64,json,os,re,urllib.request,urllib.error
from pathlib import Path
from urllib.parse import urlparse,unquote

root=Path(__file__).resolve().parents[1]
rows=[x for x in json.loads((root/'deep-library.json').read_text()) if x.get('c')=='Agent skills']
start=int(os.getenv('AGENT_EDITORIAL_START','0'));size=int(os.getenv('AGENT_EDITORIAL_SIZE','50'))
batch=rows[start:start+size];assert batch
token=os.getenv('GITHUB_TOKEN','')

def get(url):
 req=urllib.request.Request(url,headers={'Accept':'application/vnd.github+json','Authorization':'Bearer '+token,'User-Agent':'Tool-Finder-editorial-audit'})
 with urllib.request.urlopen(req,timeout=18) as response:return json.load(response)

results=[]
for position,row in enumerate(batch,start):
 url=row['u'];parts=urlparse(url);item={'position':position,'name':row['n'],'url':url,'description':row['d'],'currentSteps':row['h']}
 try:
  if parts.netloc.lower()!='github.com':
   item.update(status='non_github_source',note='Requires reading the linked page');results.append(item);continue
  seg=[unquote(s) for s in parts.path.strip('/').split('/')];owner,repo=seg[:2]
  if len(seg)>=5 and seg[2] in ('blob','tree'):
   path='/'.join(seg[4:]);path=path if path.lower().endswith(('.md','.mdx')) else path.rstrip('/')+'/SKILL.md'
   candidates=[f'https://api.github.com/repos/{owner}/{repo}/contents/{path}']
  else:candidates=[f'https://api.github.com/repos/{owner}/{repo}/readme',f'https://api.github.com/repos/{owner}/{repo}/contents/SKILL.md']
  data=None
  for candidate in candidates:
   try:data=get(candidate);break
   except urllib.error.HTTPError as error:
    if error.code!=404 or candidate==candidates[-1]:raise
  body=base64.b64decode(data['content']).decode('utf-8','replace')
  lines=[line.strip() for line in body.splitlines() if line.strip()]
  selected=[line[:240] for line in lines if re.search(r'^(#{1,4}\s|```|(?:npx|npm|pip|uv|claude|git|curl)\s|[-*] )',line,re.I)][:35]
  item.update(status='read',documentUrl=data.get('html_url'),documentLines=len(lines),excerpt='\n'.join(lines[:22])[:3400],headingsAndCommands=selected)
 except Exception as error:item.update(status='unavailable',reason=str(error)[:180])
 results.append(item);print(position,item['status'],row['n'],flush=True)

out=root/'audit'/f'agent-skills-editorial-source-{start:04d}-{start+len(batch)-1:04d}.json'
out.write_text(json.dumps({'start':start,'endExclusive':start+len(batch),'results':results},ensure_ascii=False,indent=2)+'\n')
