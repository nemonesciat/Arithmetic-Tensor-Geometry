"""Paper X, sections 7-10. Exact finite checks, Python 3.10+, standard library."""
from collections import Counter
from itertools import product


def order(a, p):
    if not a:
        return float("inf")
    s = 0
    while a % p == 0:
        s += 1
        a //= p
    return s


def H(x, p, d):
    return tuple(a*(p*a**(d-1) + x[i-1]**(d-1)) for i, a in enumerate(x))


def Q(x, p):
    z, a, b = x[:3], x[3:6], x[6:]
    return (tuple(p*t*t + b[i]*a[i-1] for i, t in enumerate(a))
            + tuple(t*t for t in z) + tuple(t*z[i-1] for i, t in enumerate(z)))


def check_regions():
    count = 0
    for p, d, start in product((2, 3, 5), (3, 4, 5), product(range(-3, 4), repeat=3)):
        x = start
        v = tuple(order(a, p) for a in x)
        for _ in range(4):
            x = H(x, p, d)
            v = tuple(a+min(1+(d-1)*a, (d-1)*v[i-1]) for i, a in enumerate(v))
            assert v == tuple(order(a, p) for a in x)
        count += 1
    print(count, "signed integer orbits, four steps")
    for y in product((0, 2, -2), repeat=6):
        z = (1, 2, 2)
        x = z+y
        for _ in range(4):
            x = Q(Q(x, 2), 2)
            z = H(z, 2, 4)
            assert x[:3] == z
            assert min(order(a, 2) for a in x[3:]) > min(order(a, 2) for a in z)
    print(3**6, "auxiliary starts, eight quadratic steps")


def itinerary(z, n):
    # Homogeneous numerical iteration with common factors removed.
    a, b = z, 1
    word = []
    for _ in range(n):
        a, b = a*(a-b), 2*b*(a+2*b)
        e = min(order(a, 2), order(b, 2))
        a, b = a >> e, b >> e
        if b % 2 == 0:
            return None
        word.append(e)
    return tuple(word)


def mul(a, b):
    c = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return c


def ball(z, h, steps):
    # Exact polynomial coefficients after setting Y=1 in a homogeneous pair.
    a, b = [z, 2**h], [1, 0]
    for _ in range(steps):
        a, b = (mul(a, [x-y for x, y in zip(a, b)]),
                mul(b, [2*x+4*y for x, y in zip(a, b)]))
        e = min(order(x, 2) for x in a+b)
        yield e
        a, b = [x >> e for x in a], [x >> e for x in b]


def check_cylinders(n=6):
    words = Counter()
    reps = {}
    for z in range(4**n):
        w = itinerary(z, n)
        if w is not None:
            words[w] += 1
            assert (z-reps.setdefault(w, z)) % (1 << sum(w)) == 0
    assert words == Counter({w: 2**(2*n-sum(w)) for w in product((1, 2), repeat=n)})
    assert sum(words.values()) == 3**n
    count = 0
    for w, z in reps.items():
        for h in range(sum(w)+1):
            left, expected = h, []
            for e in w:
                expected.append(min(left, e))
                left -= expected[-1]
            assert list(ball(z, h, n+1)) == expected+[0]
            count += 1
    print(len(words), "survivor words,", sum(words.values()), "of", 4**n,
          "residues,", count, "polynomial ball checks")


if __name__ == "__main__":
    check_regions()
    check_cylinders()
