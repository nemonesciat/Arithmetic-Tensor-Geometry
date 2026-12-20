"""Paper XX. Small exact checks, Python 3.10+, standard library only."""
from fractions import Fraction as Q
from math import gcd, lcm
from itertools import product


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def gram(views):
    ids = list(product(range(3), repeat=2))
    return [[sum(Q(p[i]*p[k], dot(p, p)) *
                 ((j == l) - Q(f[j]*f[l], dot(f, f))) for p, f in views)
             for k, l in ids] for i, j in ids]


def rank(M):
    rows = [row[:] for row in M]
    k = 0
    for j in range(len(M[0])):
        pivot = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[k], rows[pivot] = rows[pivot], rows[k]
        for i in range(k+1, len(rows)):
            c = rows[i][j] / rows[k][j]
            rows[i] = [x-c*y for x, y in zip(rows[i], rows[k])]
        k += 1
    return k


def scalar(M, c):
    return all(x == c*(i == j) for i, row in enumerate(M) for j, x in enumerate(row))


def frequencies(n, a, b):
    return {(i*a+j*b) % n for i, j in product(range(-1, 2), repeat=2)}


def overlap(t):
    c = (1-3*t*t)/(1+3*t*t)
    u = (1+2*(4*c**3-3*c))/3
    assert u == ((1-9*t*t)**2-9*t*t*(1-t*t)**2)/(1+3*t*t)**3
    return abs(u)


if __name__ == "__main__":
    x, y, z = axes = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    five = [(x, x), (y, y), ((1, 1, 0), z), (z, x), (z, y)]
    assert rank(gram(five)) == 9
    assert scalar(gram(list(product(axes, repeat=2))), 2)
    p, f = x, (1, 1, 1)
    twelve = []
    for _ in range(12):
        twelve.append((p, f))
        p = p[2], p[0], p[1]
        f = -f[1], f[0], f[2]
    assert scalar(gram(twelve), Q(8, 3))
    assert len(set(twelve)) == 12 and (p, f) == twelve[0]
    for n in range(1, 181):
        assert (len(frequencies(n, 1, 3)) == 9) == (n >= 9)
        allowed = [a for a in range(n) if n//gcd(a, n) in (3, 4, 6)]
        possible = any(len(frequencies(n, a, b)) == 9
                       for a, b in product(allowed, repeat=2))
        assert possible == (n % 12 == 0)
    aligned = gram([(v, v) for v in axes]*3)
    assert sum((x-2*(i == j))**2 for i, row in enumerate(aligned)
               for j, x in enumerate(row)) == 18
    assert rank(aligned) == 6
    for d in (3, 5, 7, 15, 31):
        # Missing order-two frequency for d=5, constant for signed cycles.
        omit = 3 if d == 5 else 0
        N = d*(d+1)
        assert len({(i*(d+1) + j*d) % N for i in range(d)
                    for j in range(d+1) if j != omit}) == d*d
    # Exhaust Galois-stable subsets containing zero for small periods.
    for n in range(1, 49):
        divisors = [a for a in range(2, n+1) if n % a == 0]
        def spectra():
            for mask in range(1 << len(divisors)):
                ds = [a for i, a in enumerate(divisors) if mask >> i & 1]
                A = {0} | {j for j in range(1, n) if n//gcd(n, j) in ds}
                yield len(A), lcm(1, *ds), {(a-b) % n for a in A for b in A if a != b}
        sets = list(spectra())
        for k, r, X in sets:
            for j, s, Y in sets:
                if k*j <= n and X.isdisjoint(Y):
                    assert gcd(r, s) <= 2
                    assert any(a >= k and b >= j and gcd(a, b) == 1
                               and a*b == lcm(r, s)
                               for a in (r, r//2) for b in (s, s//2))
    print("Passed designs, frequencies through 180 and Galois sets through 48.")
    for h in (8, 32, 128):
        u, t = min((overlap(Q(a, b)), Q(a, b))
                   for a in range(h+1) for b in range(1, h+1) if gcd(a, b) == 1)
        assert u > 0
        print(f"H={h}, minimum |u| at ±{t}, loss in [{float(u):.7g}, {float(4*u):.7g}]")
