"""Public scorecard analysis. Python 3.10+, no third-party packages."""
from pathlib import Path
from collections import Counter
import csv,math,statistics
positions=(1,2,3,4,5,6)
def parse(rows):
 for r in rows:
  r['u']=[float(r[f'u{j}']) for j in positions]
  r['v']=[float(r[f'v{j}']) for j in positions]
  r['w']=[1.2*b-.2*a for a,b in zip(r['u'],r['v'])]
  r['lost']=int(r['first_change'])!=0
  r['ok']=r['original_correct']=='1'
  r['final']=r['target_correct']=='1'
  assert all(math.isfinite(x) for x in r['u']+r['v'])
  assert min(r['u'])>=0
  if r['ok']:assert r['lost']!=r['final']
  if not r['lost']:assert r['ok']==r['final']
 return rows
def score(rows,key):
 # A larger lead is a prediction of stability.
 def lead(r):return min(r[key])
 bad=[lead(r) for r in rows if r['lost']]
 good=[lead(r) for r in rows if not r['lost']]
 ordered=sum((x<y)+.5*(x==y) for x in bad for y in good)
 n=len(good)*len(bad)
 return dict(ordered=ordered,pairs=n,auc=round(ordered/n,4) if n else None,
  flagged_damage=sum(x<=0 for x in bad),missed_damage=sum(x>0 for x in bad),
  false_alarm=sum(x<=0 for x in good),retained=sum(x>0 for x in good))
def report(rows):
 print('cases',len(rows),'baseline',sum(r['ok'] for r in rows),'target',sum(r['final'] for r in rows))
 for name,sub in [('successful',[r for r in rows if r['ok']]),('all',rows)]:
  print(name,len(sub),'changed',sum(r['lost'] for r in sub))
  for key in ['u','v','w']:print(key,score(sub,key))
  print('first change',Counter(int(r['first_change']) for r in sub))
  for k in ['v','w']:
   flags=[r for r in sub if r['lost'] and min(r[k])<=0]
   print('first predicted crossing, correct among detected',k,sum(next(j for j,x in enumerate(r[k],1) if x<=0)==int(r['first_change']) for r in flags),len(flags))
  print('probe signs versus extrapolated signs',Counter((min(r['v'])>0,min(r['w'])>0) for r in sub))
 for k in ['v','w']:
  for condition in [True,False]:
   use=[r for r in rows if (min(r[k])>0)==condition]
   gains=sum(r['final'] and not r['ok'] for r in use)
   losses=sum(r['ok'] and not r['final'] for r in use)
   print(k,'positive' if condition else 'nonpositive',len(use),gains,losses)
if __name__=='__main__':
 with Path(__file__).with_name('margins.csv').open(encoding='utf8') as f:rows=parse(list(csv.DictReader(f)))
 assert [int(r['id']) for r in rows]==list(range(48))
 report(rows)
