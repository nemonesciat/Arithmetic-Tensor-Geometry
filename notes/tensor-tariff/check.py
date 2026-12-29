"""Paper CII. Python 3.10+, standard library, assertions enabled."""
from itertools import combinations,product
from math import gcd,prod
from collections import Counter
import json

def norm(v):
    return sum(map(abs,v))

def first(weights,N,limit):
    # All shorter signed words as exponent vectors, one of each +/- pair.
    for d in range(1,limit+1):
        for a in range(d+1):
            for b in range(a-d,d-a+1):
                c=d-a-abs(b)
                for u in {(a,b,c),(a,b,-c)}:
                    w=sum(i*j for i,j in zip(u,weights))
                    if w%N==0 and w%(N*N)!=0:return d
    raise AssertionError(weights)

def finite(m):
    L=3**m-1
    k=L//2
    N=(L+1)**2
    M=N-L
    assert all(gcd(w,N)==1 for w in (1,2,L,M))
    assert first((1,2,M),N,k+1)==k+1
    assert first((1,L,M),N,2)==2
    # Direct binomial expansion of (1+e)^N mod 3.
    if m<=3:
        f=[1]
        for _ in range(N):
            f=[(x+y)%3 for x,y in zip([0]+f,f+[0])]
        assert f==[1]+[0]*(N-1)+[1]
    return dict(m=m,N=N,fast=2,slow=k+1,first_jet_length=N+1)

def det(a):
    if len(a)==1:return a[0][0]
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in a[1:]])
               for j,v in enumerate(a[0]) if v)

def check(n,D):
    rows=[r for r in product(range(-D,D+1),repeat=n) if 3<=norm(r)<=D
          and min(r)<0<max(r) and next(x for x in r if x)>0]
    counts=Counter()
    for a in combinations(rows,n-1):
        c=[(-1)**j*det([r[:j]+r[j+1:] for r in a]) for j in range(n)]
        if max(c)<0:c=[-v for v in c]
        if min(c)<=0:continue
        counts['positive']+=1
        h=prod(norm(r)-1 for r in a)
        assert max(c)<=min(c)*h
        if max(c)==min(c)*h:
            counts['sharp']+=1
            order=sorted(range(n),key=c.__getitem__)
            assert len(set(c))==n
            expect=set()
            for i,j in zip(order,order[1:]):
                assert c[j]%c[i]==0
                r=[0]*n
                r[i]=c[j]//c[i]
                r[j]=-1
                expect.add(tuple(r if i<j else [-x for x in r]))
            assert set(a)==expect
    return dict(n=n,D=D,**counts)
if __name__=='__main__':
    print(json.dumps(dict(probes=[finite(m) for m in range(2,6)],
                          rows=[check(3,7),check(4,4)]),indent=2))
