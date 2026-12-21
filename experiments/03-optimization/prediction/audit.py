"""Reconstruct decisions and denominators from the per-candidate logs."""
from collections import defaultdict
import csv
from statistics import median, mean
def read(n,s):
    with open(n+'-'+s+'.csv') as f: return list(csv.DictReader(f))
def key(r): return tuple(r[k] for k in ('rep','layout','eta','precision'))
def check(n):
    blocks=defaultdict(list)
    for r in read(n,'outcomes'): blocks[key(r)].append(r)
    assert len(blocks)==320
    picked={}
    for s in read(n,'selections'):
        a=blocks[key(s)]
        assert len(a)==32
        m=s['method']
        v=min(a,key=lambda t:float(t[m]))
        assert v['s']==s['stride']
        gap=float(v['gap'])
        assert abs(gap/float(v['rr'])-float(s['ratio']))<1e-12
        assert (gap==min(float(t['gap']) for t in a))==(s['hit']=='1')
        assert v['test']==s['test']
        if m=='one': picked[key(s)]=s
    return picked
for ds in ['seeds','banknote']:
    a,b=check(ds),check('random-'+ds)
    assert all(a[k]['rrTest']==b[k]['rrTest'] for k in a)
    for mode in ['float','grid']:
        for rate in ['0.05','0.2']:
            keys=[k for k in a if k[2:]==(rate,mode)]
            get=lambda d,f:[float(d[k][f]) for k in keys]
            x,y=get(a,'ratio'),get(b,'ratio')
            print(ds,mode,rate,'modular/random median',round(median(x),3),round(median(y),3),
                  'wins',sum(i<j for i,j in zip(x,y)),'hits',int(sum(get(a,'hit'))),'top8',int(sum(get(a,'top8'))),
                  'vs fixed wins',sum(i<j for i,j in zip(x,get(a,'fixedRatio'))),
                  'test vs RR %',round(100*(mean(get(a,'test'))/mean(get(a,'rrTest'))-1),3))
