"""Finite checks for LXIX. Python 3.10 or later, no dependencies."""
from itertools import combinations
from math import prod, isqrt

def extend(t,v):
    return t | frozenset(x^v for x in t)

def spaces(n):
    found={frozenset([0])}
    for v in range(1,1<<n):
        found |= {extend(t,v) for t in found}
    return found

def matrices(n):
    edges=list(combinations(range(n),2))
    for m in range(1<<len(edges)):
        cols=[0]*n
        for b,(i,j) in enumerate(edges):
            if m>>b & 1:
                cols[i]|=1<<j
                cols[j]|=1<<i
        yield tuple(cols)

def ambiguous(t,cols):
    return all(c in t or (c^(1<<i)) in t for i,c in enumerate(cols))

def predicted(t,n):
    d=len(t).bit_length()-1
    return d*(d+1)//2-sum((1<<i) in t for i in range(n))

def exact(t,n,s):
    return all(x==0 or (x&s).bit_count()>=2 or x.bit_count()==1 and x&s
               for x in t) or predicted(t,n)==0

def brute(H,s):
    return all(any((s>>j)&1 and c&s for j,c in enumerate(cols))
               for cols in H[1:])

def direct(t,cols):
    # For each support, compare the visible set of replies to that of the zero matrix.
    for s in range(1<<len(cols)):
        y=0
        for j,c in enumerate(cols):
            if s>>j&1: y^=c
        if {(y^u)&~s for u in t}!={u&~s for u in t}: return False
    return True

def test(n):
    mats=list(matrices(n))
    ts=spaces(n)
    for t in ts:
        H=[c for c in mats if ambiguous(t,c)]
        assert len(H)==1<<predicted(t,n)
        if n<=4:
            assert H==[c for c in mats if direct(t,c)]
        assert all(brute(H,s)==exact(t,n,s) for s in range(1<<n))
    print(n,len(ts),len(mats),len(ts)*len(mats),len(ts)*(1<<n))

def cost():
    P=(17,41,73,89,97,113)
    t=frozenset([0])
    mats=list(matrices(len(P)))
    for q in (5,13,29,37,53,61,149):
        v=sum(1<<i for i,p in enumerate(P) if pow(q,(p-1)//2,p)==p-1)
        t=extend(t,v)
        H=[c for c in mats if ambiguous(t,c)]
        assert len(H)==1<<predicted(t,len(P))
        best=min((prod(sel),sel) for s in range(64) if brute(H,s)
                 for sel in [tuple(p for i,p in enumerate(P) if s>>i&1)])
        assert all(brute(H,s)==exact(t,6,s) for s in range(64))
        print(q,len(t),predicted(t,6),best)

def redei():
    assert (-19)**2-17*4**2==89
    for r in (257,409):
        assert all(p%j for p in (17,89,r) for j in range(2,isqrt(p)+1))
        assert all(pow(p,(q-1)//2,q)==1 for p,q in combinations((17,89,r),2))
        roots=[x for x in range(r) if x*x%r==17]
        signs=[pow(-19+4*x,(r-1)//2,r) for x in roots]
        assert signs==([1,1] if r==257 else [408,408])
        print(r,roots,signs)

if __name__=='__main__':
    print('n spaces matrices comparisons vertex_masks')
    for n in range(1,6): test(n)
    print('last_aux offset_count hidden_bits (min_product, probes)')
    cost()
    redei()
