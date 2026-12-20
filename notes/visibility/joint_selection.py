"""Paper XXIII draft 2. Exact denominator checks using an integral basis.
Run with Python 3.9+; no third-party dependencies.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, log2


def inverse70(x):
    """70 times basis coordinates, ordered a,b,one common site,others."""
    a, b, c, *rest = x
    return [7*(a-c)-5*(b-c), 10*(b-c), 70*c]+[2*(t-c) for t in rest]


def forward(z):
    x, y, c, *rest = z
    return [10*x+5*y+c, 7*y+c, c]+[35*w+c for w in rest]


def unit(n, i):
    return [int(i == j) for j in range(n)]


def columns(n):
    v = [inverse70(unit(n, i)) for i in range(n)]
    for i, row in enumerate(v):
        assert forward(row) == [70*x for x in unit(n, i)]
    return v


def joint(n):
    a, b = columns(n)[:2]
    v = [x*w+y*z for (x, y), (z, w) in product(zip(a, b), repeat=2)]
    assert 4900 // gcd(4900, *v) == 70
    assert 70 // gcd(70, *a) == 10 and 70 // gcd(70, *b) == 14
    return v


def exhaustive(n):
    cols = columns(n)
    table = [[x*y for x in c for y in d] for c, d in product(cols, repeat=2)]
    coeff, prev, best = [0]*(n*n), 0, {}
    for i in range(1, 1 << (n*n)):
        mask = i ^ (i >> 1)
        bit = mask ^ prev
        sign = 1 if mask & bit else -1
        col = table[bit.bit_length()-1]
        coeff = [x+sign*y for x, y in zip(coeff, col)]
        d = 4900 // gcd(4900, *coeff)
        rank = bin(mask).count("1")
        best[d] = min(rank, best.get(d, n*n))
        prev = mask
    for D in range(1, 101):
        expected = n*n if D < 10 else n if D < 70 else 2 if D < 100 else 1
        assert min(k for d, k in best.items() if d <= D) == expected
    print(n, (1 << (n*n))-1, "nonempty masks checked")


def noise():
    # Uniform independent signs, centered increments at each step.
    a, gamma = F(3, 4), F(1, 4)
    for k in range(1, 10):
        samples = [sum(gamma*a**j*s for j, s in enumerate(path))
                   for path in product((-1, 1), repeat=k)]
        v = sum(x*x for x in samples)/len(samples)
        assert v == gamma**2*(1-a**(2*k))/(1-a*a)
        assert (2*70**2*v)/(100**2*v) == F(49, 50)


if __name__ == "__main__":
    for n in (3, 4):
        exhaustive(n)
    for n in (3, 4, 10, 100):
        joint(n)
    assert 70**2*2 < 100**2
    print("two-copy critical exponent", log2(5000)/log2(70))
    noise()
    print("Basis, correlated mask and scalar variance checks passed.")
