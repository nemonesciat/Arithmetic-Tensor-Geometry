"""Run with python check.py. No model files, external packages or training."""
from itertools import product
from math import cos, sin, pi, exp, tanh


def check(q, d, ell):
    points = [v for v in product(range(q), repeat=d) if next(filter(bool, v), 0) == 1]
    rows = [[int(sum(a*b for a, b in zip(x, y)) % q == 0) for x in points]
            for y in points]
    n = len(rows)
    k, h = (q**(d-1)-1)//(q-1), q**(d-1)
    delta = q**(d-2)
    assert n == k+h and all(sum(r) == k for r in rows)
    directions = [(1, i) for i in range(ell)] + [(0, 1)]
    # Enumerate both maps up to independent scale. Test actual row products.
    maps = [[[u if a else v for a in r] for r in rows] for u, v in directions]
    best = float("inf")
    for a, b in product(maps, repeat=2):
        scale = sum(x*y for x, y in zip(a[0], b[0])) % ell
        if scale and all(sum(x*y for x, y in zip(r, s)) % ell == scale*(i == j)
                         for i, r in enumerate(a) for j, s in enumerate(b)):
            best = min(best, sum(map(bool, a[0]))*sum(map(bool, b[0])))
    predicted = float("inf")
    if delta % ell:
        predicted = h*(n if (h-delta) % ell else h)
        if k % ell:
            predicted = min(predicted, k*(n if (k-delta) % ell else k))
    assert best == predicted, (q, d, ell, best, predicted)
    return best


def attention(z, params):
    terms = [(exp(k*z[0]), v) for k, v in params]
    return sum(w*v for w, v in terms)/sum(w for w, v in terms)


if __name__ == "__main__":
    fields = (2, 3, 5, 7, 11, 13)
    print("coefficient primes", fields)
    for q, d in [(2, 3), (2, 4), (3, 3), (5, 3)]:
        print(q, d, [check(q, d, ell) for ell in fields])
    params = ((1, 1), (-1, -1))
    angles = [2*pi*(i+.5)/256 for i in range(256)]
    for label, transform in [("identity", lambda x: x), ("flip", lambda x: -x),
                             ("fold", abs)]:
        hits = [0, 0]
        for t in angles:
            x, y = cos(t), sin(t)
            out = attention((transform(x), y), params)
            for j, target in enumerate([tanh(abs(x)), tanh(x)]):
                hits[j] += abs(out-target) < 1e-12
        print(label, "unsigned, signed", hits)
    assert params == ((1, 1), (-1, -1))
