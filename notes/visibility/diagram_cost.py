"""Small exact checks for Paper XXIII draft 3 and Paper XXIV. Python 3.9+."""
from itertools import product
from math import gcd, prod
from fractions import Fraction as Q


def binary(r):
    # u=10e_a, v=5e_a+7e_b extend to an integral basis (complete with
    # the unit and 35 times all but one background coordinate).
    # The two columns below are coordinates of 70 e_a and 70 e_b.
    cols = [(7, 0), (-5, 10)]
    words = list(product(range(2), repeat=r))
    matrix = [[prod(cols[a][b] for a, b in zip(w, row)) for row in words]
              for w in words]
    coeff, prev = [0]*len(words), 0
    best = None
    denom = 70**r
    for i in range(1, 1 << len(words)):
        mask = i ^ (i >> 1)
        bit = mask ^ prev
        sign = 1 if mask & bit else -1
        col = matrix[bit.bit_length()-1]
        coeff = [x+sign*y for x, y in zip(coeff, col)]
        d, s = denom // gcd(denom, *coeff), bin(mask).count("1")
        assert any(70**j*10**(r-2*j) <= d and 2**j <= s for j in range(r//2+1))
        best = min(best or d*d*s, d*d*s)
        prev = mask
    assert best == 9800**(r//2)*100**(r % 2)
    print("binary sites", r, "masks", prev*2-1, "minimum squared cost", best)


def clock(n):
    # State number 3*t+i has phase i. The fine camera merges 2 and 5.
    return [int(x%3 == 2) for x in range(3*n)], [2 if x == 5 else x for x in range(3*n)]


def errors(h, m):
    groups = {}
    record = list(zip(h, m))
    for x, y in zip(record, record[1:]+record[:1]):
        counts = groups.setdefault(x, {})
        counts[y] = counts.get(y, 0)+1
    return len(h)-sum(max(c.values()) for c in groups.values())


def test_clock(n):
    h, g = clock(n)
    d = next(i for i in range(2,n+1) if n%i == 0)
    label = [(x//3)%d + d*(x%3 == 1) for x in range(3*n)]
    assert len(set(label)) == 2*d and errors(h,label) == errors(g,label) == 0
    cheap = [int(x%3 == 1 or x == 2) for x in range(3*n)]
    assert errors(h,cheap) == 1 and errors(g,cheap) == 0
    if n <= 4:
        # Enumerate unlabeled partitions with fewer than 2d classes,
        # pruning only inconsistent transitions already encountered.
        def search(m):
            for view in (h,g):
                tab = {}
                rec = list(zip(view,m))
                for a,b in zip(rec,rec[1:]):
                    if tab.setdefault(a,b) != b:
                        return False
            if len(m) == len(h):
                return not errors(h,m) and not errors(g,m)
            return any(search(m+[v]) for v in range(min(2*d-1, max(m)+2)))
        assert not search([0])


def pair_clock():
    h,g = clock(5)
    for cam in (h,g):
        def rec(x,y):
            return cam[x],cam[y],x%3 == 1,y%3 == 1,(y//3-2*(x//3))%5
        records = set()
        for dx,dy in ((1,0),(0,1)):
            tab = {}
            for x,y in product(range(15),repeat=2):
                a,b = rec(x,y), rec((x+dx)%15,(y+dy)%15)
                assert tab.setdefault(a,b) == b
                records.add(a[2:])
        assert len(records) == 20


if __name__ == "__main__":
    for r in range(1,5):
        binary(r)
    for n in range(2,51):
        test_clock(n)
    pair_clock()
    for r in range(1,31):
        for rho in (0, Q(1,100), Q(1,49), Q(1,2), 1):
            costs = [Q(49,50)**j*(1-rho+rho*2**j) for j in range(r//2+1)]
            for j in range(len(costs)-1):
                assert (costs[j+1]<costs[j]) == (rho*(1+48*2**j)<1)
    print("Clock partitions, shared records, independent ticks and noise tests passed.")
