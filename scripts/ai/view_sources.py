import json,sys
cat,slugf,a,b,n=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
rows=[r for r in json.load(open('deep-library.json')) if r['c']==cat]
src={json.loads(x)['u']:json.loads(x) for x in open(f'content/sources/{slugf}.jsonl')}
for i,r in enumerate(rows[a:b],a):
    s=src.get(r['u'],{})
    t=(s.get('text') or '')[:n]
    print(f"#{i} {r['n']} | {r['u']} | sub={r.get('s')}\n OLD: {r['d'][:160]}\n SRC[{s.get('status')}] {s.get('title','')[:100]} :: {s.get('desc','')[:200]}\n TXT: {t}\n")
