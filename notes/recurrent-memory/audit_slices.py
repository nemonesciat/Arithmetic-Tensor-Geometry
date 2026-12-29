from audit_margins import *
def measure(rows):
 assert len(rows)==18 and len(set(t['id'] for t in rows))==18
 for t in rows:
  t['lost']=float(t['m150'])<0
  for k in ['wide','rival','near','short','local']:t[k]=[float(t[k])]
 for k in ['wide','rival','near','short','local']:
  print(k,score(rows,k))
 print('Larger rival forecast than wide',sum(t['rival']>t['wide'] for t in rows))
 for t in rows:
  print(t['id'],*[round(float(t[m]),3) for m in ['m0','m100','m125','m1375','m150']],*[round(t[k][0],3) for k in ['wide','rival','short','local']])
if __name__=='__main__':
 with Path(__file__).with_name('slices.csv').open(encoding='utf8') as f:measure(list(csv.DictReader(f)))
