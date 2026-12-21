"""Paper XXXII. Run with Python 3, without -O. All arithmetic is rational."""
from fractions import Fraction as Q
from itertools import product
from math import prod


def mul(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def inverse(a):
    aug = [row + unit for row, unit in zip(a, eye(len(a)))]
    for i in range(len(a)):
        k = next(j for j in range(i, len(a)) if aug[j][i])
        aug[k], aug[i] = aug[i], aug[k]
        aug[i] = [x / aug[i][i] for x in aug[i]]
        for j in range(len(a)):
            if j != i:
                aug[j] = [x - aug[j][i]*y for x, y in zip(aug[j], aug[i])]
    return [row[len(a):] for row in aug]


def model(n, slots, h, gauge=False):
    s = [[Q(1)] + [Q((i == j) - (i == 0)) for j in range(1, n)] for i in range(n)]
    t = [[Q(0)]*n for _ in range(n)]
    for i in range(n):
        t[i][i] = slots[2*i]
        if i:
            t[i-1][i], t[i][i-1] = h, slots[2*i-1]
    if gauge:
        c = eye(n)
        for i in range(1, n):
            for j in range(1, n):
                c[i][j] += h*i*j
        t = mul(mul(inverse(c), t), c)
    a = mul(mul(s, t), inverse(s))
    assert all(0 < x < Q(1, n) for row in a for x in row)
    return ([[Q(1, n)-x for x in row] for row in a], a)


def law(n, mats, length):
    dist = {(): Q(1)}
    frontier = {(): [[Q(1, n)]*n]}
    for _ in range(length):
        frontier = {w+(a,): mul(row, mats[a]) for w, row in frontier.items() for a in (0, 1)}
        dist.update({w: sum(row[0]) for w, row in frontier.items()})
    return dist


def check(n):
    length = 2*n-1
    h = Q(1, 16*n*n)
    slots = [Q(1, 2)] + [h]*(length-1)
    mats = model(n, slots, h)
    p = law(n, mats, length)
    assert p == law(n, model(n, slots, h, True), length)
    hankel = [[p[(1,)*(i+j)] for i in range(n)] for j in range(n)]
    assert mul(hankel, inverse(hankel)) == eye(n)
    for k in range(1, length+1):
        other = slots.copy()
        other[k-1] += h
        q = law(n, model(n, other, h), k)
        j = k//2
        change = h**(j+1)*prod(slots[1:k-1:2])
        assert all(q[w] == p[w] for w in q if len(w) < k)
        parity = Q(0)
        for w in product((0, 1), repeat=k):
            assert q[w]-p[w] == (-1)**w.count(0)*change
            if w.count(0) % 2 == 0:
                parity += q[w]-p[w]
        assert parity == 2**(k-1)*change
    print(f"rank {n}, all {length} slots and gauge checked")


if __name__ == "__main__":
    for size in range(1, 6):
        check(size)
    for t in (Q(0), Q(1, 16)):
        law2 = law(2, model(2, [Q(1, 2), Q(1, 8), t], Q(1, 8)), 3)
        assert law2[1, 1] == Q(17, 64) and law2[1, 1, 1] == (9+t)/64
