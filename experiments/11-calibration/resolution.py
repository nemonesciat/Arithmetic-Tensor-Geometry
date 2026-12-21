"""Rational checks of arc reduction, finite mesh error and communication."""
from fractions import Fraction as Q
from itertools import product
import json


def relax(r,c):
    return [(1-c)*x+c*sum(r)/len(r) for x in r]


def blocks(r,d):
    return [sum(r[i:i+d]) for i in range(0,len(r),d)]


def metric(x,y):
    gap = abs(x-y) % 1
    return gap*(1-gap)


def mesh(n):
    # Odd subdivisions avoid ties in nearest-site assignment.
    ticks = 15*n
    points = [Q(i,ticks) for i in range(ticks)]
    nearest = [Q(round(n*x),n) % 1 for x in points]
    # By rotation it suffices to fix the first point in cell 0.
    err = max(abs(metric(x,y)-metric(a,b))
              for x,a in zip(points,nearest) if a==0 for y,b in zip(points,nearest))
    assert err == Q(14,15*n)*(1-Q(14,15*n)) and err<=Q(1,n)
    return [n,str(err),str(n*n*err**2)]


def communication(n,L):
    sizes = set()
    for r in product(range(1,L+1),repeat=n):
        partial = 0
        for x in r:
            partial += x-1
            assert partial.bit_length() <= (n*(L-1)).bit_length()
        total = partial+n
        assert [(total-x) for x in r]==[sum(r[:i]+r[i+1:]) for i in range(n)]
        if r[0]==1:
            sizes.add(total-r[0])
    assert len(sizes)==(n-1)*(L-1)+1
    return dict(n=n,L=L,lower=n*((n-1)*(L-1)).bit_length(),
                upper=2*(n-1)*(n*(L-1)).bit_length())


if __name__=='__main__':
    tested = 0
    for m,d in product(range(3,13),range(2,8)):
        r = list(map(Q,range(1,m*d+1)))
        for c in (Q(0),Q(1,3),Q(1)):
            assert blocks(relax(r,c),d)==relax(blocks(r,d),c)
            tested += 1
        assert blocks(relax(r,Q(m*d,m*d-1)),d)!=relax(blocks(r,d),Q(m,m-1))
    print(json.dumps(dict(commuting=tested, mesh=[mesh(n) for n in (3,4,6,8,12,24,48)],
                          bits=[communication(n,3) for n in range(3,9)]),indent=2))
