# usage: python mkcards.py <category> <cards_py> <out_json>
import json,sys,runpy
cat,src,out=sys.argv[1:4]
rows=[r for r in json.load(open(sys.argv[4] if len(sys.argv)>4 else 'deep-library.json')) if r['c']==cat]
C=runpy.run_path(src)['CARDS']
res=[]
for i,c in C.items():
    r=rows[i]; c=dict(c); c['u']=r['u']
    if c.pop('x',None): c={'u':r['u'],'keep':False,'why':c['why']}
    res.append(c)
json.dump(res,open(out,'w'),ensure_ascii=False,indent=1)
print(len(res),'cards ->',out)
