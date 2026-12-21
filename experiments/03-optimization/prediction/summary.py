import csv, statistics as st
def load(name):
 with open(name+'-selections.csv') as f:
  return [{k:v if k in ['layout','precision','method'] else float(v) for k,v in row.items()} for row in csv.DictReader(f)]
output=[]
for name in ('seeds','banknote'):
 rows=load(name)
 assert len(rows)==1600
 for precision in ['float','grid']:
  for layout in ['ordered','scrambled']:
   for eta in [.05,.2]:
    block=[r for r in rows if r['precision']==precision and r['layout']==layout and r['eta']==eta]
    for method in ['scalar','one','two','prefix','pair']:
     a=[r for r in block if r['method']==method]
     assert len(a)==40
     def col(k):return [r[k] for r in a]
     t=dict(data=name,precision=precision,layout=layout,eta=eta,method=method)
     for k in ['ratio','regret','rank','spearman','fixedRatio','oracleRatio','stride73']:t[k]=st.median(col(k))
     for k in ['hit','top8','direction','test','rrTest']:t[k]=st.mean(col(k))
     t['wins']=sum(v<1 for v in col('ratio'))
     output.append(t)
with open('summary.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=output[0].keys());w.writeheader();w.writerows(output)
for r in output:
 if r['method']=='one':
  print(r['data'],r['precision'],r['layout'],r['eta'],*[round(r[k],3) for k in ['ratio','rank','spearman','direction','wins','regret','test','rrTest']])
for precision in ['float','grid']:
 for m in ['scalar','one','two','prefix','pair']:
  a=[r for r in output if r['method']==m and r['precision']==precision]
  print(precision,m,*[round(st.mean(r[k] for r in a),4) for k in ['hit','top8','direction','test','rrTest']],sum(r['wins'] for r in a),[round(r['ratio'],2) for r in a])
