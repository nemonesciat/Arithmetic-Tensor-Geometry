"""Compare to independent full coefficient enumeration. No training."""
import random,sys
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path(__file__).resolve().parent))
from recursive_discovery import closure,verify,solve,infer

rng=random.Random(83001)
tried=0
for h in range(1,5):
    m=2**h
    for _ in range(36):
        rows=[[rng.randrange(m) for _ in range(4)] for _ in range(3)]
        loads=[rng.randrange(4) for _ in rows]
        actual=set()
        for c in product(range(m),repeat=3):
            tried+=1
            if any(sum(a*((b>>j)&1) for a,b in zip(c,loads))%2 for j in range(2)):
                continue
            vec=tuple(sum(a*b for a,b in zip(c,col))%m for col in zip(*rows))
            if all(x%(m//2)==0 for x in vec):
                actual.add(tuple(x//(m//2) for x in vec))
        certs,trace=closure(rows,h,loads,trace=True)
        span={(0,)*4}
        for v,c,ref in certs:
            assert verify(rows,h,loads,v,c)
            assert trace[ref]['coefficients']==list(c)
            span |= {tuple(a^b for a,b in zip(x,v)) for x in span}
        assert span==actual
        for depth in range(h):
            limited,_=closure(rows,h,loads,depth)
            assert all(verify(rows,h,loads,v,c) for v,c,_ in limited)
        assert all(x['parent']<i and all(j<i for j in x['subtract'])
                   for i,x in enumerate(trace) if 'level' in x)
kw=dict(rows=[[1,0,0],[1,2,0],[0,1,2],[0,1,0]],h=3,prices=[1,3,7],
        error_bound=1,calibrations=[[1,1,0,0]],features=[[1,0],[0,1],[1,1]])
a=solve(**kw,held=[0,1],budget=1)
assert a['purchased']==[2] and a['gain']==7 and a['prior_value']==4
assert a['certificates'][-1]['boolean_monomials']==[[1,1]]
assert not infer(3,2,[[1,1,1]])[2]
for bad in [dict(held=[0,0]),dict(error_bound=0),dict(calibrations=[[1]]),dict(h=True)]:
    try:
        solve(**(kw|bad),budget=1)
    except ValueError:
        continue
    raise AssertionError(bad)
print(tried,'tuples across 144 menus. All checks passed.')
