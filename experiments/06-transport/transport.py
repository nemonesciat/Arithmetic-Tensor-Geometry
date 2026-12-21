"""Paper XXXVIII. Run with Python 3.11+ and assertions enabled."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
import json

def sets(budget, low=1, prefix=()):
    # All distinct positive integer paths of total cost <= budget.
    yield prefix
    for n in range(low,budget+1):
        yield from sets(budget-n,n+1,prefix+(n,))

def direct(ns, x):
    # Rank via the 2 by 2 minors of the signed endpoint matrix.
    slopes=[(-1)**int(n*x) for n in ns if (n*x).denominator==1]
    rank=int(bool(slopes))+int(any(a!=b for a,b in combinations(slopes,2)))
    return len(slopes)-rank

def first(ns):
    # Scan every possible earlier resonance using reduced rational frequencies.
    counts={}
    for n in ns:
        for j in range(1,n):
            z=F(j,n)
            if counts.get(z,0) & (1<<(j%2)):
                return False
            counts[z]=counts.get(z,0) | (1<<(j%2))
    return direct(ns,F(1))>0

def gcd_test(ns):
    for a,b in combinations(ns,2):
        g=gcd(a,b)
        if g>2 or (g==2 and a%4==b%4):
            return False
    return direct(ns,F(1))>0

def run(limit=46):
    tested=valid=deletions=0
    best={}
    for ns in sets(limit):
        if len(ns)<2:
            continue
        tested+=1
        ok=first(ns)
        assert ok==gcd_test(ns)
        if not ok:
            continue
        valid+=1
        d=direct(ns,F(1))
        r=len(ns)-d
        key=(d,r)
        best[key]=min(best.get(key,(limit+1,())),(sum(ns),ns))
        for f in range(d+1):
            left=[]
            for sub in combinations(ns,len(ns)-f):
                left.append(direct(sub,F(1)))
                deletions+=1
            assert min(left)==d-f
    primes=[3,5,7,11,13,17,19]
    expected={}
    for d in range(1,8):
        for r,c in [(1,1+sum(primes[:d])),(2,6 if d==1 else 7+sum(primes[:d-1]))]:
            if c<=limit:
                expected[d,r]=c
    assert {k:v[0] for k,v in best.items()}==expected
    # Check harmonic multiplicity, detuning and an earlier dark mode.
    ns=(1,2,3,4,5)
    assert direct(ns,F(1))==3 and direct(ns,F(2))==4
    assert direct((1,2,3,4,F(501,100)),F(1))==2
    assert direct((2,4,6),F(1,2))==1
    return dict(budget=limit,sets=tested,first=valid,subsets=deletions,
                minima=[dict(modes=d,rank=r,cost=c,counts=ns)
                        for (d,r),(c,ns) in sorted(best.items())])

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    print(json.dumps(run(),indent=2))
