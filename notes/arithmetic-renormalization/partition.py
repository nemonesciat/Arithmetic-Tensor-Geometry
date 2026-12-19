"""Independent finite checks. Run with assertions enabled, standard Python."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from math import prod


def val(x, p):
    assert x > 0
    if p == 2:
        return (x & -x).bit_length() - 1
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def step(w):
    return [x + min(x, w[i-1]-1) for i, x in enumerate(w)]


def forms(p):
    # Powers of x in descending order
    if p == 2:
        yield (1, 1, 1)
        yield (1, 1, 0, 1)
        return
    for d in [2, 3]:
        for a in product(range(p), repeat=d):
            c = (1,) + a
            if all(sum(v * x**(d-i) for i, v in enumerate(c)) % p
                   for x in range(p)):
                yield c
                break


def check(p, B=30):
    two, three = forms(p)
    s = [1, 3, B]
    K = 6*B + 20

    def terms(i, c):
        return [(v*p**(6*j), [i]*j + [(i-1) % 3]*(len(c)-1-j))
                for j, v in enumerate(reversed(c)) if v]

    def form(i, c, x):
        return sum(v*prod(x[j] for j in js) for v, js in terms(i, c))

    x = [p**(6*i) for i in s]
    w, h = s, 0
    counts = []
    for n in range(5 if p == 2 else 3):
        total = sum(p**i * u for i, u in enumerate(x))
        assert val(total, p) == min(h+6*u+i for i, u in enumerate(w))
        counts.append(val(total, p))
        if n == (4 if p == 2 else 2):
            break
        x = [x[i]*form(i, three, x)*form(i-1, two, x)*form(i-2, two, x)
             for i in range(3)]
        nxt = step(w)
        h += 7*h + 6*(7+2*(sum(nxt)-sum(w)))
        w = nxt
    print(p, 'eight-child valuations', counts)

    # Explicit 16-state sparse integer tensor (output, left, right, weight).
    offsets = list(range(3)) + list(range(6))*2
    pairs = list(combinations_with_replacement(range(3), 2))
    rules = [(i, 15, 15, p**(i+6*u)) for i, u in enumerate(s)]

    def add(i, j, k, c):
        rules.append((i, j, k, c*p**(K+offsets[i]-offsets[j]-offsets[k])))

    def quartic(out, c, js):
        js = sorted(js)
        add(out, 3+pairs.index(tuple(js[:2])), 3+pairs.index(tuple(js[2:])), c)

    for j, (a, b) in enumerate(pairs):
        add(3+j, a, b, 1)
    for i in range(3):
        add(i, 9+i, 12+i, 1)
        for v, js in terms(i, three):
            quartic(9+i, v, [i]+js)
        for v, js in terms((i-1) % 3, two):
            for u, ks in terms((i-2) % 3, two):
                quartic(12+i, v*u, js+ks)

    x = [1]*16
    w, h = s, 0
    counts = []
    for r in range(11 if p == 2 else 5):
        y = [0]*16
        for i, j, k, c in rules:
            y[i] += c*x[j]*x[k]
        x = y
        a = [h+6*u for u in w]
        m = [min(u+6, a[i-1]) for i, u in enumerate(a)]
        if r % 3 == 0:
            pred = a
        elif r % 3 == 1:
            pred = [a[i]+a[j] for i, j in pairs]
        else:
            pred = [u+3*m[i] for i, u in enumerate(a)] + [2*(sum(m)-u) for u in m]
            nxt = step(w)
            h = 8*h + 6*(7+2*(sum(nxt)-sum(w)))
            w = nxt
        expected = K*(2**r-1) + min(i+u for i, u in enumerate(pred))
        assert val(sum(x), p) == expected
        counts.append(expected)
    print(p, 'binary valuations', counts)


def clock():
    w = [1, 3, 30]
    for _ in range(3):
        w = step(w)
    for b in [30, 332, 52515]:
        w = w[1:]+w[:1]
        assert [x-w[0] for x in w] == [0, b, 1]
        cut = next(i for i in range(b) if 2**i+i+1 >= b)
        def H(x, y, z):
            return 133*x+112*y+98*z-30
        # Subtract the common doubling term to keep the checks small.
        w = [x-w[0]+10 for x in w]
        for i in range(b+3):
            x, y, z = w
            nxt = step(w)
            R = 8*H(*w)-686*sum(w)-H(*nxt)
            assert R == 133*max(0,x-z+1)+112*max(0,x-1-y)+98*max(0,y-1-z)
            if cut <= i <= b:
                assert R == 0
            if i == b+2:
                assert R >= 112
            w = [v-min(nxt)+10 for v in nxt]
            if i == b:
                saved = w
        w = saved
        print('phase, cut, strict defect', b, cut, R)


def fluctuations():
    for z in [0, 1]:
        # index zero is the interior edge
        vs = {1, 2, 0 if z else 3}
        for n in range(1, 6):
            vals = []
            for initial in [0, 1]:
                for path in product(range(6), repeat=n):
                    x, s = initial, 0
                    for j in path:
                        s += x*(1+(j == 0))
                        x = int(j in vs)
                    vals.append(s)
            mean = Q(sum(vals), len(vals))
            variance = Q(sum(v*v for v in vals), len(vals))-mean**2
            assert mean == Q(7*n, 12)
            assert variance == Q(59*n+14*(2*z-1)*(n-1), 144)
        print('label, five-step variance', z, variance)


if __name__ == '__main__':
    for p in (2, 3, 5):
        check(p)
    clock()
    fluctuations()
