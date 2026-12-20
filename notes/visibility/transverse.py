"""Finite checks for Paper XXII. Run with standard Python 3.9+."""
from itertools import combinations_with_replacement, permutations
from random import Random


def resultant(a, c):
    rows = [[1, 2*a, c, 0], [0, 1, 2*a, c], [0, 2, a, 0], [0, 0, 2, a]]
    total = 0
    for perm in permutations(range(4)):
        term = 1
        for i, j in enumerate(perm):
            term *= rows[i][j] * (-1)**sum(k > j for k in perm[:i])
        total += term
    return total


def ranks(m, count):
    """Modular lower bounds on rational ranks for nested integer samples."""
    p = 1000003
    rng = Random(22+m)
    cols = list(combinations_with_replacement(range(m), 3))
    pivots = {}
    for _ in range(count):
        v = [rng.randrange(100) for _ in range(m)]
        for i in range(m):
            row = [sum(v[c[j-2]]*v[c[j-1]] for j in range(3) if c[j] == i) % p
                   for c in cols]
            for k in range(len(row)):
                if not row[k]:
                    continue
                if k not in pivots:
                    inv = pow(row[k], -1, p)
                    pivots[k] = [x*inv % p for x in row]
                    break
                row = [(x-row[k]*y) % p for x, y in zip(row, pivots[k])]
        yield len(pivots)


def path(n, answer, d):
    """Truncate in F5[e]. Prescribe the flag constant and allow local feedback.
    Higher flag terms here are just one test input, not a clock simulation.
    """
    D = 2**n
    tau = n+2
    zero = [0]*(D+1)
    x = [1]+zero[1:]
    z = [None, [0, 1]+zero[2:]] + [zero]*(n-1)
    q = u = zero

    def mul(a, b, scale=1):
        out = zero.copy()
        for i, ai in enumerate(a):
            if ai:
                for j in range(D+1-i):
                    out[i+j] = (out[i+j]+scale*ai*b[j]) % 5
        return out

    def add(a, b):
        return [(i+j) % 5 for i, j in zip(a, b)]

    for t in range(tau+n+6):
        yield x, z
        xx = add(mul(x, x), mul(z[1], z[1], 3))
        zz = [None, add(mul(x, z[1]), mul(z[1], z[2], 2))]
        for i in range(2, n):
            zz.append(add(mul(z[i-1], z[i-1]), mul(z[i], z[i+1], 2)))
        zz.append(add(mul(z[n-1], z[n-1]), mul(q, z[n], 2*d)))
        qq = add(mul(q, q), mul(u, u))
        qq[0] = answer if t+1 == tau else 0
        uu = add(mul(q, u, 2), mul(z[n], z[n], 3*d))
        x, z, q, u = xx, zz, qq, uu


if __name__ == "__main__":
    assert all(resultant(a, c) == 4*c-3*a*a for a in range(-6, 7) for c in range(-6, 7))
    assert all((v**5-v) % 5 == 0 and v**4 % 5 != 4 for v in range(5))
    for m in range(1, 9):
        s = ((m+1)*(m+2)+5)//6 + int(m == 5)
        r = list(ranks(m, s))
        assert r[-1] == m*(m+1)*(m+2)//6
        assert m != 5 or r[-2] == 34
        print(m, r)
    for n in range(2, 8):
        D = 2**n
        T = 2*n+3
        for answer in (0, 1):
            for t, ((x, z), (y, w)) in enumerate(zip(path(n, answer, 1), path(n, answer, -1))):
                assert x[:D] == y[:D]
                for i in range(1, n+1):
                    bound = D-2**(i-1)
                    assert z[i][:bound] == w[i][:bound]
                if t <= T:
                    assert (x[D]-y[D]) % 5 == (2**(n+1)*answer if t == T else 0) % 5
    print("Passed determinant, finite-field, interpolation and path checks.")
