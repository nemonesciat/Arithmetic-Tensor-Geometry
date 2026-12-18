"""Finite regression tests for the Chapter 31 companion and fixed reading order."""
from itertools import product
from math import gcd, log, sqrt, isclose
from collections import defaultdict
def primes(a):
    s=set()
    p=2
    while p*p<=a:
        while a%p==0:
            s.add(p)
            a//=p
        p+=1
    if a>1:s.add(a)
    return s
def norm(a,p):
    y=1
    while a%p==0:
        a//=p
        y/=p
    return y
tested=0
for a,b,c,d in product(range(-3,4),repeat=4):
    D=abs(a*d-b*c)
    if D==0:continue
    g=gcd(a,b,c,d)
    F=a*a+b*b+c*c+d*d
    u=sqrt((F+sqrt(F*F-4*D*D))/2)
    v=D/u
    for t in (.25,1,2,5):
        s=1+t/2
        P=s*log(u**(t/s)+v**(t/s))
        assert P<=log(2)+t*log(F)/2+1e-10
        surplus=P-log(2)
        for p in primes(D):
            x,y=norm(g,p),norm(D//g,p)
            z=log(x**t+y**t)
            assert z<=log(2)+t*log(max(x,y))+1e-10
            surplus+=z-log(2)
        assert surplus>=t*log(2)/2-1e-10
        tested+=1
for n in range(1,6):
    groups=defaultdict(list)
    for w in product(range(3),repeat=n):
        groups[tuple(w.count(i) for i in range(3))].append(w)
    for x in [(1,-2,0),(-1,3,5),(0,0,1),(1,1,1)]:
        from math import prod
        shares={w:prod(x[i]**2 for i in w) for g in groups.values() for w in g}
        ordered=sorted(shares.values(),reverse=True)
        for m in (1,3,7,32):
            blocks=[g[i:i+m] for i in range(0,max(map(len,groups.values())),m) for g in groups.values() if i<len(g)]
            energies=[len(g)*shares[g[0]] for g in blocks]
            assert sum(energies)==sum(ordered)
            for r in range(1,len(ordered)+1):
                assert sum(energies[:len(groups)*((r+m-1)//m)])>=sum(ordered[:r])
print('Chapter 31 matrix and Chapter 85 universal prefix checks passed.',tested,'matrix/parameter pairs.')
