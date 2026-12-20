"""Paper XVIII draft 2. Exact finite checks, standard library only."""
from math import gcd
from resources import pulse_word


def dot(x, y):
    return x[0]*y[0]+x[1]*y[1]


def det(x, y):
    return x[0]*y[1]-x[1]*y[0]


def reduce_pair(a, b):
    while True:
        if dot(a, a) > dot(b, b):
            a, b = b, a
        n, p = dot(a, a), dot(a, b)
        if 2*abs(p) <= n:
            return a, b
        k = (2*p+n)//(2*n)
        b = (b[0]-k*a[0], b[1]-k*a[1])


def lattice(u, v, stop):
    # u^z = v (mod 2^m), lift z by one binary digit.
    assert u % 8 == 5 and v % 4 == 1 and gcd(abs(u), abs(v)) == 1
    z = 0
    last = None
    changes = 0
    for m in range(3, stop+1):
        mod, index = 2**m, 2**(m-2)
        if pow(u, z, mod) != v % mod:
            z += index//2
        assert pow(u, z, mod) == v % mod
        a, b = reduce_pair((index, 0), (-z, 1))
        assert abs(det(a, b)) == index
        assert all((x+z*y) % index == 0 for x, y in [a, b])
        assert dot(a, a) <= dot(b, b) and 2*abs(dot(a, b)) <= dot(a, a)
        if last and det(last, a):
            assert 2*dot(last, last) >= index//2
            changes += 1
        if m <= 12:
            # Check the Euclidean shortest length independently.
            best = min(min((z*j) % index, (-z*j) % index)**2+j*j
                       for j in range(1, index+1))
            assert dot(a, a) == min(index*index, best)
        last = a
    print("generators", u, v, "through", stop, "direction changes", changes)


def queries():
    # A nonadaptive batch of linear congruence tests is a family of
    # nested or disjoint residue balls. Each attainable pulse prefix
    # is one ball. Check this directly at the common precision m.
    for m in range(1, 13):
        fibers = {}
        for r in range(1, 2**m, 2):
            w = pulse_word(r, m)
            k = w.count(1)+w.count(0)
            fibers.setdefault(w, []).append(r)
            assert len(w) == m and k <= m
        for w, vals in fibers.items():
            k = w.count(1)+w.count(0)
            assert vals == list(range(vals[0] % (2**k), 2**m, 2**k))
    print("all prefix balls through 12")


if __name__ == '__main__':
    queries()
    for pair in [(-3, 5), (-3, 73), (5, -7)]:
        lattice(*pair, 256)
