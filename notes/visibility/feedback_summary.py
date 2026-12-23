"""Reproduce tables and check paired budgets without ML dependencies."""
from pathlib import Path
import csv
from statistics import mean,stdev
base=Path(__file__).resolve().parent
def table(name):
    with (base/name).open(encoding='utf8') as f:
        return [{k: v if k=='policy' else float(v) for k,v in r.items()} for r in csv.DictReader(f)]
trials=table('feedback_trials.csv')
masks=table('feedback_layouts.csv')
assert len(trials)==144 and len(masks)==48
def by_seed(rows,policy):
    out=sorted([r for r in rows if r['policy']==policy],key=lambda x:x['seed'])
    assert [r['seed'] for r in out]==list(range(12))
    return out
def diff(x,y):
    ds=[a-b for a,b in zip(x,y)]
    print('paired mean, sd, W/T/L',round(mean(ds),4),round(stdev(ds),4),
          sum(d>0 for d in ds),ds.count(0),sum(d<0 for d in ds))
def acc(r): return 100*r['accuracy']
def left(r): return 100*r['left']/r['active']
def live(r): return 100*r['left_live']/r['live']
for b in (2,4):
    scores={}
    for p in 'ABCDEF':
        rows=by_seed([r for r in trials if r['b']==b],p)
        assert all(r['bits']==2368*b*200 for r in rows)
        scores[p]=[acc(r) for r in rows]
        print(b,p,*(round(a,5) for a in [mean(scores[p]),stdev(scores[p]),
              mean(r['nll'] for r in rows),mean(r['nonzero']/200 for r in rows),
              mean(r['cpu'] for r in rows)]))
    for alt in 'BE':
        print(b,'F minus',alt,end=' ')
        diff(scores['F'],scores[alt])
groups={}
for name in ('priceL','priceR','randomL','randomR'):
    rows=groups[name]=by_seed(masks,name)
    assert all(r['bit_hops']==668448 for r in rows)
    assert all((2*r['active']-r['left'] if name.endswith('L') else r['active']+r['left'])==512 for r in rows)
    print(name,*(round(x,4) for x in [mean(r['active'] for r in rows),mean(r['live'] for r in rows),
          mean(map(left,rows)),mean(map(live,rows)),mean(map(acc,rows)),stdev(map(acc,rows))]))
for stat in (left,live,acc):
    print(stat.__name__,end=' ')
    diff(map(stat,groups['priceL']),map(stat,groups['priceR']))
for suffix in 'LR':
    x,y=groups['price'+suffix],groups['random'+suffix]
    assert all((a['active'],a['left'])==(b['active'],b['left']) for a,b in zip(x,y))
    print('selected minus random',suffix,end=' ')
    diff(map(acc,x),map(acc,y))
