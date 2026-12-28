"""Finite checks for Paper LXII. Plain Python 3.10+, no packages."""
from itertools import product, combinations
from collections import Counter

def check(d,p):
    V=list(product(range(p),repeat=d))
    basis=[tuple(int(i==j) for j in range(d)) for i in range(d)]
    Ix=list(combinations(range(d),2))
    spaces=[[],[]]
    for diag in V:
        t=sum(diag)%p
        if t>1:
            continue
        for up in product(range(p),repeat=len(Ix)):
            A=[list(v) for v in [tuple(int(i==j)*diag[i] for j in range(d)) for i in range(d)]]
            for (i,j),v in zip(Ix,up):
                A[i][j]=v
            spaces[t].append(tuple(tuple(r) for r in A))
    def matrix_image(A,x):
        return tuple(sum(a*b for a,b in zip(r,x))%p for r in A)
    # Every proper span lies in some hyperplane. Compare the entire
    # restriction distributions, hence all right hand sides at once.
    normals=[a for a in V if next((z for z in a if z),0)==1]
    for a in normals:
        j=next(i for i,v in enumerate(a) if v)
        xs=[tuple((x-y*v*pow(a[j],-1,p))%p for x,y in zip(e,basis[j]))
            for e,v in zip(basis,a) if e!=basis[j]]
        assert len(xs)==d-1
        assert all(sum(i*j for i,j in zip(x,a))%p==0 for x in xs)
        def read(t):
            return Counter(tuple(matrix_image(A,x) for x in xs) for A in spaces[t])
        assert read(0)==read(1)
    assert all(len(s)*len(V)==p**(d*(d+3)//2-1) for s in spaces)
    full=[len(V)*sum(all(matrix_image(A,e)==V[0] for e in basis) for A in s) for s in spaces]
    assert full==[p**d,0]
    print('p,d,degree,hyperplanes,fixed',p,d,len(V)*len(spaces[0]),len(normals),full)

for d,p in [(2,2),(3,2),(4,2),(3,3)]:
    check(d,p)

# Quadratic Frobenius signatures in a fixed multiquadratic extension.
rad=[5,41,821]
def prime(n):
    return n>1 and all(n%i for i in range(2,int(n**.5)+1))
assert all(prime(r) and r%4==1 for r in rad)
assert all(pow(b,(a-1)//2,a)==1 for a,b in combinations(rad,2))
for j in range(3):
    l=next(l for l in range(3,2000,2) if prime(l) and l not in rad and
           [pow(a,(l-1)//2,l)==l-1 for a in rad]==[i==j for i in range(3)])
    print('coordinate',j+1,'prime',l)

# Build every binary subspace independently, then audit all mark differences.
def mark_table(d):
    zero=frozenset([0])
    spaces={zero}
    for v in range(1,2**d):
        spaces.update([U.union(x^v for x in U) for U in spaces])
    def term(U):
        c=d-(len(U).bit_length()-1)
        return (-1)**c * 2**(1+c*(c-1)//2-c)
    weights={U:term(U)*2**d//len(U) for U in spaces}
    for W in spaces:
        assert sum(w for U,w in weights.items() if W<=U)==2*(len(W)==2**d)
    n=sum(max(w,0) for w in weights.values())
    assert n==prod(1+2**i for i in range(d))
    print('binary dimension, marks, labels per side',d,len(spaces),n)

from math import prod
for d in range(2,6):
    mark_table(d)
