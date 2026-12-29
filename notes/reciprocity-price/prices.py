"""Exact worst-path products on eight quadratic characters. Python 3.10+."""
from functools import cache
from math import prod, log
from itertools import combinations

ds=[prod(q for i,q in enumerate((5,13,17)) if mask>>i&1) for mask in range(8)]
# x is the mask of the product. At odd good primes count square roots independently.
def split(d,p):
    if p==2:
        return 1 if d%8==1 else -1
    return 1 if any(a*a%p==d%p for a in range(p)) else -1
def hecke(d,p):
    return prod(1 if pow(p,(q-1)//2,q)==1 else -1 for q in (5,13,17) if d%q==0)

primes=[p for p in range(2,101) if all(p%i for i in range(2,p)) and 1105%p]
def menu(fn):
    return [(p,sum((fn(d,p)==-1)<<i for i,d in enumerate(ds))) for p in primes]

def solver(tests):
    @cache
    def opt(s,g):
        # g=-1 asks for full identification. Other tasks are Boolean truth tables.
        if s.bit_count()<=1 or (g!=-1 and s&g in (0,s)):
            return 1
        return min(p*max(opt(s&r,g),opt(s&~r,g)) for p,r in tests if s&r not in (0,s))
    return lambda g:opt(255,g)

A=menu(split)
assert A==menu(hecke)
base=solver(A)
# A predicate and its complement have the same price. Fix value at the trivial character.
tasks=range(2,256,2)
print('first,tests,identity,static,worstRatio,queryRatio,changed,allEqual')
for k in (0,1,3,6,10):
    B=A[k:]
    cost=solver(B)
    # Full identification by independent binary characters needs three probes.
    static=min(p*q*r for (p,a),(q,b),(r,c) in combinations(B,3)
               if len({(a>>i&1,b>>i&1,c>>i&1) for i in range(8)})==8)
    assert static==cost(-1)
    worst=max(log(cost(g))/log(base(g)) for g in tasks)
    query=max(log(cost(r))/log(p) for p,r in A)
    assert abs(worst-query)<1e-10
    changed=sum(base(g)!=cost(g) for g in tasks)
    print(B[0][0],len(B),cost(-1),static,round(worst,6),round(query,6),changed,changed==0,sep=',')
