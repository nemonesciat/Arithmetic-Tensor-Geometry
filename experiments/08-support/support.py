"""Independent counts, plus numerical checks of the variational equation."""
from itertools import accumulate, product
from fractions import Fraction
from math import asinh, comb, exp, log, log2, expm1, sqrt
import json


def count(m, writable):
    # Entry j counts occupations with at most j units of excess energy.
    row = [1] * (m + 1)
    sizes = [1]
    for n in range(1, m + 1):
        for _ in range(1 + writable):
            row = list(accumulate(row))
        sizes.append(row[m - n])
        assert sizes[n] == comb(m + writable * n, n * (1 + writable))
    a, b = 0, 1
    for _ in range(2 * m + 1):
        a, b = b, a + b
    assert sum(sizes) == (a if writable else 2**m)
    d = max(sizes)
    beta = log((1 + sqrt(5))/2 if writable else sqrt(2))
    return dict(m=m, writable=bool(writable), registers=sizes.index(d, 1),
                labels=d, bits_per_cost=log2(d)/(2*m),
                corrected=log(d)-2*m*beta+log(2*m)/2)


def root(q, gamma, w):
    def scores(t):
        for r in range(1, 33):
            z = log(r) - log(-expm1(-2*q*t))
            if w:
                z -= sum(log(-expm1(-2*q*t*gamma*j)) for j in range(1, r+1))
            yield z - t*(1+gamma*r*r), r
    lo, hi = 0, 10
    assert max(scores(hi))[0] < 0
    for _ in range(75):
        mid = (lo+hi)/2
        if max(scores(mid))[0] > 0:
            lo = mid
        else:
            hi = mid
    ranks = [r for v,r in scores(hi) if abs(v)<1e-10]
    if gamma == 1:
        assert ranks == [1]
        assert abs(exp(-2*hi)-(1-exp(-2*q*hi))**(1+w)) < 1e-12
    return dict(success=q, gamma=gamma, writable=bool(w), beta=hi, ranks=ranks)


def protection():
    # Enumerate survival patterns. Verify the erasure ceiling with uniform guesses.
    s, q = Fraction(9,10), Fraction(4,5)
    rows = []
    for d in (2, 4, 16, 256):
        allowed = []
        for n in range(1, 9):
            success = Fraction()
            for pattern in product((0,1), repeat=n):
                k = sum(pattern)
                success += s**k*(1-s)**(n-k)*(1 if k == n else Fraction(1,d))
            assert success == s**n + (1-s**n)/d
            assert (success >= q) == (s**n >= (q*d-1)/(d-1))
            if success >= q:
                allowed.append(n)
        assert max(allowed) < 8
        rows.append(dict(labels=d, max_registers=max(allowed)))
    for n in range(1,129):
        assert (1-(1-q)/n)**n >= q
    return rows


def run():
    for r in range(1, 65):
        base = sum(range(1, 2*r, 2))
        for d in range(1, 257):
            signal = sum(2*(i//r)+1 for i in range(d))
            a,b = divmod(d,r)
            assert base == r*r and signal == r*a*a+b*(2*a+1)
            assert r*signal == d*d+b*(r-b)
    rows = [count(m,w) for m in range(1,129) for w in (0,1)]
    tie = root(1,log(2)/(3*asinh(2**(-1/3)/2)),0)
    assert tie['ranks'] == [1,2]
    return dict(survival=protection(), counts=[row for row in rows if row['m'] in (8,16,32,64,128)],
                first_tie=tie, numerical=[root(q,g,w) for g in (1,0.25,0.05)
                for q in (1,0.9,0.5) for w in (0,1)])


if __name__ == '__main__':
    print(json.dumps(run(), indent=2))
