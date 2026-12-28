"""Exact decision trees and a cyclotomic example for LXIV, mixed registers without a reference. Python 3.10+."""
from functools import lru_cache
from itertools import product

def table(p,h,d,caps=()):
    n=p**h
    def val(x):
        return next((i for i in range(h) if x%p**(i+1)),h)
    R=list(product(range(n),repeat=d))
    rows=[a for a in R if next((x for x in a if x%p),0)==1]
    assert len(rows)==(p**(d*h)-p**(d*(h-1)))//(n-n//p)
    if caps:
        assert d>=2 and max(caps)<h
        tail=list(product(*(range(p**min(h,s)) for s in caps)))
        R=[x+y for x in R for y in tail]
        rows=[a+tuple(z*p**(h-s) for z,s in zip(y,caps)) for a in rows for y in tail]
    tests=set()
    for x in R: # include all nonprimitive queries
        blocks=[0]*(h+1)
        for j,a in enumerate(rows):
            blocks[val(sum(u*v for u,v in zip(x,a)))] |= 1<<j
        tests.add(tuple(sorted(t for t in blocks if t)))
    @lru_cache(None)
    def can(S,b):
        m=S.bit_count()
        if m<=1: return True
        if (h+1)**b<m: return False
        parts={tuple(sorted((S&t for t in q if S&t),key=int.bit_count,reverse=True))
               for q in tests}
        for c in sorted(parts,key=lambda z:z[0].bit_count()):
            if len(c)>1 and all(can(t,b-1) for t in c): return True
        return False
    result=next(b for b in range(len(rows)) if can((1<<len(rows))-1,b))
    print(p,h,d,caps,len(rows),result,flush=True)
    assert result==1+(p-1)*(h*(d-1)+sum(caps))

for args in [(2,2,2,(1,)),(2,2,2,(1,1)),(2,3,2,(1,)),(3,2,2,(1,))]: table(*args)
