"""Exact decision trees and a cyclotomic example for LXIII. Python 3.10+."""
from functools import lru_cache
from itertools import product
from math import isqrt

def table(p,h,d,caps=()):
    n=p**h
    def val(x):
        return next((i for i in range(h) if x%p**(i+1)),h)
    R=list(product(range(n),repeat=d))
    rows=[a for a in R if next((x for x in a if x%p),0)==1]
    assert len(rows)==(p**(d*h)-p**(d*(h-1)))//(n-n//p)
    if caps:
        assert d==1
        tail=list(product(*(range(p**min(h,s)) for s in caps)))
        R=[x+y for x in R for y in tail]
        rows=[(1,)+tuple(z*p**max(h-s,0) for z,s in zip(y,caps)) for y in tail]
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
    if caps:
        assert result==(p-1)*sum(min(s,h) for s in caps)
        return
    assert result==(0 if d==1 else 1+(p-1)*h*(d-1))

def prime(l):
    return l>=2 and all(l%j for j in range(2,isqrt(l)+1))
def demo():
    # Two cyclic degree-nine quotients of cyclotomic groups.
    logs=[{pow(2,j,q):j%9 for j in range(q-1)} for q in (19,37)]
    assert list(map(len,logs))==[18,36]
    xs=[(1,0),(0,1),(-1,1),(-2,1),(-5,1)]
    for x,y in xs:
        l=next(l for l in range(2,100000) if prime(l) and l not in (19,37)
               and [T[l%q] for T,q in zip(logs,(19,37))]==[x%9,y%9])
        a=(x+5*y)%9
        print((x,y),l,'cycle length',1 if not a else 3 if a%3==0 else 9)
if __name__=='__main__':
    demo()
    for args in [(2,1,3),(3,1,3),(5,1,2),(2,2,2),(2,3,2),(3,2,2),(3,2,1),(2,2,3)]:
        table(*args)
    for args in [(2,2,1,(1,2)),(2,3,1,(1,2)),(3,2,1,(1,1)),(3,2,1,(1,2))]:
        table(*args)
