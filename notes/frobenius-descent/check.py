"""Paper CI. Small finite checks only. Python 3.10+, no dependencies."""
from itertools import product
from math import prod
from collections import Counter
import json

def monic(p,d):
    for a in product(range(p),repeat=d):
        if a[0] or d==1:
            yield a+(1,)

def divides(g,f,p):
    r=list(f)
    for i in reversed(range(len(f)-len(g)+1)):
        c=r[i+len(g)-1]
        for j,x in enumerate(g):
            r[i+j]=(r[i+j]-c*x)%p
    return not any(r)

def irreducible(f,p):
    if len(f)>2 and f[0]%p==0:return False
    return all(not divides(g,f,p) for k in range(1,(len(f)-1)//2+1) for g in monic(p,k))

def example(d,P):
    fs={p:next(f for f in monic(p,d) if irreducible(f,p)) for p in P}
    M=prod(P)
    coeff=[sum(fs[p][j]*(M//p)*pow(M//p,-1,p) for p in P)%M for j in range(d)]+[1]
    for p in P:
        f=tuple(a%p for a in coeff)
        assert f==fs[p] and irreducible(f,p)
    # At a d-cycle a monomial of exponent vector e evaluates at a root
    # of unity with exponent sum(j*e[j]). Test cyclic averaging exactly.
    seen=0
    for e in product(range(-d+1,d),repeat=d):
        if not 0<abs(sum(e)) or sum(map(abs,e))>=d:continue
        residues=Counter(sum(j*e[(j+i)%d] for j in range(d))%d for i in range(d))
        assert all(residues[r]==residues[(r+sum(e))%d] for r in range(d))
        seen+=1
    # Product price for the finite menu of degrees 1..d at each place.
    best=min(prod(p**a for p,a in zip(P,degs))
             for degs in product(range(d+1),repeat=len(P)) if degs.count(d)>=2)
    assert best==6**d
    return dict(d=d,coefficients_low_to_high=coeff,local=fs,nonzero_weights_tested=seen,
                two_full_degree_product=best)

if __name__=='__main__':
    print(json.dumps([example(d,(2,3,5,7)) for d in range(2,7)],indent=2))
