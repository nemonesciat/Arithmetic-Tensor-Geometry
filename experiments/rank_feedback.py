"""Exact small feedback trees. Run with Python 3, no dependencies."""
from itertools import product


def rank(rows, p):
    pivots = {}
    for row in rows:
        a = [x % p for x in row]
        for j in range(len(a)):
            if not a[j]:
                continue
            if j not in pivots:
                inv = pow(a[j], -1, p)
                pivots[j] = [(x * inv) % p for x in a]
                break
            a = [(x - a[j] * y) % p for x, y in zip(a, pivots[j])]
    return len(pivots)


def flatten(gate, n, m):
    basis = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    words = list(product(basis, repeat=m))
    for xs in words:
        row = []
        for ys in words:
            z = list(map(gate, xs, ys))
            while len(z) > 1:
                z = list(map(gate, z[::2], z[1::2]))
            row.extend(z[0])
        yield row


if __name__ == "__main__":
    for p, m in product((2, 3, 5), (1, 2, 4)):
        for swap in (0, 1):
            def gate(x, y):
                return (x[0]*y[swap] + x[1]*y[1-swap], 0, x[2]*y[2])
            a = rank(flatten(gate, 3, m), p)
            assert a == (1 if swap and m > 1 else 2**m + 1)
        def integral(x, y):
            return (3*x[0]*y[0] + x[0]*y[1] + x[1]*y[0], 0)
        rows = list(flatten(integral, 2, m))
        assert rank(rows, p) == (0 if p == 3 and m > 1 else 2**m)
        from math import gcd
        assert gcd(*(x for row in rows for x in row)) == 3**(m-1)
    print("Passed all 27 first-flattening checks and integer content checks.")
