"""Paper XXIII. Exact small witnesses. Standard Python 3.9+."""
from fractions import Fraction as F
from itertools import product, combinations
from math import lcm

# Empty, 12, 13, 23 versus 1, 2, 3, 123 (subset notation).
# Coordinates in both integral bases are unconstrained integers.
def points(side, x):
    a, b, c, d = x
    if side == 0:
        return a, 6*b+3*c+d, 5*c+d, d
    return 2*a+d, 3*b+d, 5*c+d, d


def basis(side, x):
    a, b, c, d = x
    if side == 0:
        v = F(c-d, 5)
        return a, F(b-d-3*v, 6), v, d
    return F(a-d, 2), F(b-d, 3), F(c-d, 5), d


def order(side, x):
    return all(F(z).denominator == 1 for z in basis(side, x))


def mul(side, x, y):
    return basis(side, tuple(a*b for a, b in zip(points(side, x), points(side, y))))


def reduce_at(x, m):
    return tuple(F(z).numerator*pow(F(z).denominator, -1, m) % m for z in x)


units = [tuple(int(i == j) for i in range(4)) for j in range(4)]


def local(p, m, x, side):
    # Match the nonsingleton block at this prime by a permutation.
    perm = {2: (1, 0, 3, 2), 3: (0, 1, 2, 3), 5: (0, 1, 2, 3)}.get(p, (0, 1, 2, 3))
    if side:
        perm = tuple(perm.index(i) for i in range(4))
    v = points(side, x)
    return reduce_at(basis(1-side, tuple(v[i] for i in perm)), m)


def check_local():
    for p in (2, 3, 5, 7, 11):
        for j in range(1, 5):
            m = p**j
            for v in units:
                f = local(p, m, v, 0)
                assert local(p, m, f, 1) == v
                for w in units:
                    g = local(p, m, w, 0)
                    assert local(p, m, mul(0, v, w), 0) == reduce_at(mul(1, f, g), m)


def height(side, m):
    # m is a prime power > 4. Below m the coordinate candidates
    # reducing to 0 or 1 are exactly 0, 1 and 1-m.
    hits = []
    for v in product((0, 1, 1-m), repeat=4):
        if sum(v) % m != 1 or not order(side, v):
            continue
        if order(side, tuple(F(z*z-z, m) for z in v)):
            hits.append(max(map(abs, v)))
    return min(hits)


def parity(k):
    words = list(product((0, 1), repeat=k))
    for j in range(k):
        view = lambda b: b[:j]+b[j+1:]
        assert sorted(view(b) for b in words if sum(b) % 2) == sorted(
            view(b) for b in words if not sum(b) % 2)


def split_price(side):
    result = {}
    for r in range(1, 5):
        for indices in combinations(range(4), r):
            v = tuple(int(i in indices) for i in range(4))
            d = lcm(*(F(x).denominator for x in basis(side, v)))
            result[r] = min(result.get(r, d), d)
    return result


def square_masks():
    # Columns of 30 times the inverse star basis. Two copies cost
    # a common factor 900. Gray-code changes update one column.
    from math import gcd
    cols = []
    for a, b in product(units, repeat=2):
        cols.append([int(900*x*y) for x in basis(1, a) for y in basis(1, b)])
    best = {}
    coeff = [0]*16
    prev = 0
    for i in range(1, 1 << 16):
        mask = i ^ (i >> 1)
        bit = mask ^ prev
        sign = 1 if mask & bit else -1
        col = cols[bit.bit_length()-1]
        coeff = [x+sign*y for x, y in zip(coeff, col)]
        d = 900 // gcd(900, *coeff)
        r = bin(mask).count("1")
        best[d] = min(r, best.get(d, 17))
        prev = mask
    for budget in range(1, 901):
        actual = min(s for d, s in best.items() if d <= budget)
        assert actual == (16 if budget == 1 else 4 if budget < 4 else 1)
    print("All 65,535 nonempty two-copy masks passed.")


if __name__ == "__main__":
    for side in (0, 1):
        for v in units:
            assert basis(side, points(side, v)) == v
            for w in units:
                assert all(F(x).denominator == 1 for x in mul(side, v, w))
    check_local()
    square_masks()
    for k in range(3, 10):
        parity(k)
    for m in (5, 7, 9, 11, 25, 27, 49, 81, 125):
        assert (height(0, m), height(1, m)) == (1, m-1)
    for side in (0, 1):
        print("Rank to least denominator:", split_price(side))
        print("Integral idempotents:", sum(order(side, v) for v in product((0, 1), repeat=4)))
    print("Passed local multiplication tables, parity views and height tests.")
