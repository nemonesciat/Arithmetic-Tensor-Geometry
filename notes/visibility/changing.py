"""Independent small-depth integer checks for Paper XIII. Python 3.10+."""
from itertools import combinations
from math import gcd
from fractions import Fraction


def apply(L, x):
    return tuple(sum(a*b for a, b in zip(row, x)) for row in L)


def step(x, T):
    L = [apply(row, x) for row in T]
    return apply(L, x), [[[sum(L[k][i]*T[i][u][v] for i in range(3))
            for v in range(3)] for u in range(3)] for k in range(3)]


def det(a, b, c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))


def index(x, T):
    cols = [x]+[tuple(row[i][j] for row in T) for i in range(3) for j in range(i, 3)]
    assert any(a[0]*b[1] != a[1]*b[0] for a, b in combinations(cols, 2))
    return gcd(*(det(*t) for t in combinations(cols, 3)))


def val(z, p):
    assert z
    v = 0
    while z % p == 0:
        v += 1
        z //= p
    return v


B = [[[1,0,0],[0,0,0],[0,0,0]], [[1,1,0],[1,0,0],[0,0,0]], [[0,0,0],[0,0,1],[0,1,0]]]
for N in range(7):
    x, T = (3**N+1, 1-3**N, 0), B
    for n in range(N+3):
        assert (index(x, T) == 0) == (n > N)
        if n < N+2:
            x, T = step(x, T)

x, T = (2,1,0), B
primes = [p for p in range(5, 100) if all(p % q for q in range(2, p))]
for n in range(9):
    delta = index(x, T)
    assert delta
    for p in primes:
        assert val(delta, p) == sum(2**(n-m)*val(3**m-1, p) for m in range(1, n+1))
    if n < 8:
        x, T = step(x, T)

depth = 500
for p in primes:
    r = next(i for i in range(1, p) if pow(3, i, p) == 1)
    a = val(3**r-1, p)
    expected = 0
    jump = r
    while jump <= depth:
        expected += (a if jump == r else 1)*sum(1 << (depth-m) for m in range(jump, depth+1, jump))
        jump *= p
    actual = sum(val(3**m-1, p) << (depth-m) for m in range(1, depth+1))
    assert actual == expected
    if p in (5, 7):
        print(p, float(Fraction(actual, 2**depth)))
print("Passed delays 0..6, integer minors through step 8 and 500 terms at", len(primes), "primes.")
