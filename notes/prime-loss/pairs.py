"""Recover supports blind from a finite Gaussian norm ball, then score via factorization."""
from itertools import product

def norm(z):
    return int(z.real)**2 + int(z.imag)**2

def divide(z,w):
    # Exact nearest Gaussian quotient using integer arithmetic.
    t=z*w.conjugate()
    n=norm(w)
    return complex((2*int(t.real)+n)//(2*n),(2*int(t.imag)+n)//(2*n))

def B(z,w):
    while w:
        z,w=w,z-w*divide(z,w)
    return norm(z)

def infer(table):
    neighbors=[{j for j,v in enumerate(row) if v>1} for row in table]
    pure=[i for i,H in enumerate(neighbors) if H and all(H<=neighbors[j] for j in H)]
    groups={frozenset(neighbors[i].intersection(pure)) for i in pure}
    result={}
    for g in groups:
        D=[max(row[j] for j in g) for row in table]
        q=min(d for d in D if d>1)
        vector=[]
        for d in D:
            e=0
            while d>1:
                assert d%q==0
                d//=q
                e+=1
            vector.append(e)
        result[g]=(q,vector)
    return pure,result

assert __debug__
Z=sorted((complex(a,b) for a,b in product(range(1,11),range(11))
          if a*a+b*b<=100),key=lambda z:(norm(z),z.real,z.imag))
table=[[B(z,w) for w in Z] for z in Z]
pure,groups=infer(table)
def divides(p,z):
    return z==p*divide(z,p)
primes=[p for p in Z if norm(p)>1 and not any(1<norm(q)<norm(p)
         and divides(q,p) for q in Z)]
assert len(primes)==len(groups)
for p in primes:
    g,= [g for g in groups if Z.index(p) in g]
    q,vector=groups[g]
    assert q==norm(p)
    for z,e in zip(Z,vector):
        assert divides(p**e,z) and not divides(p**(e+1),z)
print('probes',len(Z),'pure',len(pure),'prime classes',len(groups),'valuation checks',len(Z)*len(primes))
a,b=2+1j,2-1j
assert B(a,b)==1 and B(a,a)==B(b,b)==5
for probes in [[5,a],[5,a,b]]:
    T=[[B(z,w) for w in probes] for z in probes]
    H=[{j for j,v in enumerate(row) if v>1} for row in T]
    print('pure indices',[i for i,h in enumerate(H) if h and all(h<=H[j] for j in h)])
