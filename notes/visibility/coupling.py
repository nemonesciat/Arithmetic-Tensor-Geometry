"""Finite checks for Paper XVI. Python 3, standard library."""
from itertools import product
from math import gcd


def val(x, p):
    if not x:
        return float("inf")
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def returns():
    count = 0
    for p, a in [(3, 4), (3, 10), (5, 6)]:
        s = val(a-1, p)
        for k in range(1, 5):
            m = p**k
            for x in range(1, m):
                for f in [lambda z: z, lambda z: z**p-z, lambda z: p*z*z]:
                    u, y = x, 0
                    while True:
                        u, y = a*u % m, (y+f(u)) % m
                        if u == x:
                            break
                    d = max(0, min(k, s+val(x, p))-val(f(x), p))
                    assert m//gcd(y, m) == p**d
                    count += 1
    print(count, "first returns")


def words():
    # P/x = b+c*x^2. Include equal rules, delayed growth and cancellation.
    for rules in [((0, 0), (3, 0)), ((1, -1), (0, 3)),
                  ((0, 0), (9, 0)), ((1, 3), (1, 3))]:
        def j(b, c):
            return 1-min(val(b+c*x*x, 3) for x in range(3))
        D = max(0, *(j(*q) for q in rules))
        J = j(*(u-v for u, v in zip(*rules)))
        for n in range(1, 10):
            s = val(4**n-1, 3)
            largest = 0
            for w in product(rules, repeat=n):
                for x in range(3**s):
                    value = sum(4**i*(b+c*(4**i*x)**2)
                                for i, (b, c) in enumerate(w))
                    largest = max(largest, s-val(value, 3))
            assert largest == max(D, val(n, 3)+J)
    print("36 switching maxima")


def addresses():
    for r in range(2, 10):
        m = 3**r
        h = m//3
        weights = [pow(4, j, m) for j in range(h)]
        assert set(weights) == set(range(1, m, 3))
        if r < 4:
            sums = {0}
            for x in weights*2:
                sums |= {(s+x) % m for s in sums}
            assert len(sums) == m
            continue
        free = set(weights)
        sums = {0}
        for j in range((h-1).bit_length()):
            step = 3*2**j
            a = next(x for x in free if (x+step) % m in free)
            b = (a+step) % m
            free.difference_update([a, b])
            sums = {(s+x) % m for s in sums for x in [a, b]}
        for _ in range(2):
            x = free.pop()
            sums |= {(s+x) % m for s in sums}
        assert len(sums) == m
    print("all correction residues, r = 2 through 9")


if __name__ == "__main__":
    returns()
    words()
    addresses()
