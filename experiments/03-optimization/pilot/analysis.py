import csv, statistics as st, math, pathlib, json
def data(f):
 with open(f+'.csv',encoding='utf8') as src:return list(csv.DictReader(src))
def rank(v):return [sum(y<x for y in v)+sum(y==x for y in v)/2 for x in v]
def corr(x,y):
 a,b=rank(x),rank(y)
 return st.correlation(a,b)
rows=[]
for name in ['iris','wine']:
 summary=data(name+'-summary')
 runs=data(name+'-runs')
 assert len(runs)==11200
 if name=='iris' and pathlib.Path('original.csv').exists():
  old=data('original')
  assert [r for r in runs if r['name'] in {v['name'] for v in old[:24]}]==old
 for eta in [.05,.2]:
  for label in ['ordered','scrambled']:
   group=[r for r in summary if float(r['eta'])==eta and r['layout']==label]
   strides=[r for r in group if r['name'].startswith('stride')]
   assert len(strides)==32
   x=[int(r['name'][6:]) for r in strides]
   y=[float(r['medianRatio']) for r in strides]
   def distance(s):return min(min((s*f)%120,120-(s*f)%120) for f in (1,2,3))
   d=[distance(s) for s in x]
   print(name,label,eta,'rho',round(corr(d,y),3),'without 1,119',round(corr(d[1:-1],y[1:-1]),3),'peak d',[(s,round(v,2)) for s,v in zip(x,y) if distance(s)==max(d)])
   rows.extend(dict(dataset=name,layout=label,eta=eta,stride=s,clearance=k,medianRatio=v) for s,k,v in zip(x,d,y))
with open('clearance.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
