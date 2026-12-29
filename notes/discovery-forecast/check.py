"""Exact finite audit. Python 3.10+, standard library, run without -O."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import prod
from collections import Counter, defaultdict


def gauss(p, n, k):
    if not 0 <= k <= n:
        return 0
    return prod(p**n-p**i for i in range(k)) // prod(p**k-p**i for i in range(k))


def forecast(p, h, n, r, gaps):
    # gaps[t] = codimension after removing the affordable and known directions
    D, K = gaps[0], n-r
    dist = {0: Q(1)}
    mean = Q(0)
    for _ in range(h-1):
        new = defaultdict(Q)
        for a, prob in dist.items():
            m, l = D-a, K-a
            for j in range(min(m,l)+1):
                count = gauss(p,m,j)*prod(p**l-p**i for i in range(j))
                new[a+j] += prob*Q(count, p**(m*l))
        assert sum(new.values()) == 1
        dist = new
        for a, prob in dist.items():
            for g in gaps:
                for j in range(min(g,a)+1):
                    ways = gauss(p,g,j)*gauss(p,D-g,a-j)*p**(j*(D-g-a+j)) if a-j <= D-g else 0
                    mean += prob*j*Q(ways,gauss(p,D,a))
    return 0, mean, (h-1)*sum(min(K,g) for g in gaps)


def span(rows, d, modulus):
    out = {(0,)*d}
    for row in rows:
        out = {tuple((x+c*y) % modulus for x,y in zip(v,row))
               for v in out for c in range(modulus)}
    return out


def audit(p,h,prices,base,a=1):
    d, n, m = len(prices), len(base), p**h
    dims = {p**j:j for j in range(d+1)}

    def profile(space):
        return [dims[len({tuple(x % p for x,c in zip(v,prices) if c > t)
                          for v in space})] for t in range(max(prices))]

    partial = span(base,d,p**a)
    k0 = p**(a-1)
    initial = profile([tuple(x//k0 for x in v) for v in partial if all(x%k0 == 0 for x in v)])
    gaps = [sum(c > t for c in prices)-a for t,a in enumerate(initial)]
    target = forecast(p,h-a+1,n,initial[0],gaps)
    hist = Counter()
    # Membership p^i v in the span is equivalent to taking all vectors
    # divisible by p^i in that span and reading their i-th digits.
    for digits in product(range(m//p**a), repeat=n*d):
        lifted = [tuple(x+p**a*z for x,z in zip(row,digits[j*d:(j+1)*d]))
                  for j,row in enumerate(base)]
        u = span(lifted,d,m)
        value = 0
        for i in range(a,h):
            k = p**i
            layer = [tuple(x//k for x in v) for v in u if all(x%k == 0 for x in v)]
            value += sum(profile(layer))-sum(initial)
        hist[value] += 1
    size = sum(hist.values())
    assert target == (min(hist),Q(sum(x*y for x,y in hist.items()),size),max(hist))
    print(m,a,prices,base,size,*target)
    return size


if __name__ == '__main__':
    e,f = (1,0,0),(0,1,0)
    total = sum(audit(2,2,(1,3,7),s) for s in
                [(e,e),(f,f),(e,f),(e,f,(1,1,0)),(e,e,e),(e,e,f)])
    total += audit(2,3,(1,3,7),(e,e))
    total += audit(3,2,(1,4),((1,0),(1,0)))
    total += audit(2,3,(1,4),((1,0),)*3)
    total += audit(2,3,(1,3,7),(e,(0,2,0),(1,2,0)),2)
    total += audit(2,4,(1,4),((2,0),(2,0)),2)
    print("lifts",total)
    # Smallest pure coalition with a genuinely higher-order gain.
    triple = [e,f,(1,1,2)]
    for k in (1,2,3):
        for s in combinations(triple,k):
            assert ((0,0,2) in span(s,3,4)) == (k == 3)
