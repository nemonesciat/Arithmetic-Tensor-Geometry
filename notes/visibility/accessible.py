"""Paper XXI. Small finite checks only. Python 3.10+, no dependencies."""
from itertools import product
from random import Random
from math import prod


def steps(f, x, n):
    for _ in range(n):
        x = f(x)
    return x


def dyadic():
    rng = Random(21)
    for d in (2, 3, 4):
        for k in range(1, 7):
            mod = 2**k
            for _ in range(12):
                rows = [[(i, j, rng.randrange(mod)*(1 if i == j else 2))
                         for i in range(d) for j in range(i, d)] for _ in range(d)]

                def f(x):
                    return tuple(sum(c*x[i]*x[j] for i, j, c in row) % mod for row in rows)

                seed = tuple(rng.randrange(mod) for _ in range(d))
                n = rng.randrange(k, 100)
                bits = steps(lambda x: tuple(t % 2 for t in f(x)),
                             tuple(t % 2 for t in seed), n-k+1)
                assert steps(f, bits, k-1) == steps(f, seed, n)

                # Boolean Mobius inversion recovers every multilinear coefficient.
                for fn in (lambda x: steps(f, x, k-1),
                           lambda x: tuple(z % 2 for z in f(x))):
                    table = [fn(tuple((s >> i) & 1 for i in range(d)))
                             for s in range(1 << d)]
                    for i in range(d):
                        for s in range(1 << d):
                            if s >> i & 1:
                                table[s] = tuple((a-b) % mod for a, b in
                                                 zip(table[s], table[s ^ (1 << i)]))
                    for s in range(1, 1 << d):
                        assert all(a % (1 << (s.bit_count()-1)) == 0 for a in table[s])


def clocks():
    # (x AND NOT y) AND z or its unsatisfiable variant with y replacing z.
    primes = (2, 3, 5)
    for sat in (False, True):
        rings = [[1]+[0]*(p-1) for p in primes]
        l1, l2, out = (0,)*4, (0,)*3, 0
        results = []
        for t in range(prod(primes)+3):
            x, y, z = (row[0] for row in rings)
            a, b, c, s = l1
            e, f, _ = l2
            out = 2*e*f % 256
            l2 = (2*a*b, 2*c*s, 2*s*s)
            l1 = (2*x*x, 2-2*y*y, 2*(z if sat else y)**2, 2)
            rings = [[row[-1]**2]+row[:-1] for row in rings]
            if t >= 2:
                results.append(out)
        assert bool(any(results)) == sat
        assert all(y % 128 == 0 for y in results)


def sensor():
    for p in (3, 5):
        for r in (1, 2, 3):
            mod = p**(r+1)
            for bit in (0, 1):
                def invariant(u, v, b):
                    y = 0
                    for a in (1-bit, bit, bit):
                        y = (y*y+p**r*(u*v+b*a)) % mod
                        assert y % p**r == 0
                    return y == 0
                pts = list(product(range(p), repeat=3))
                periods = [(i, j, k) for i, j, k in pts if all(
                    invariant(u+i, v+j, b+k) == invariant(u, v, b)
                    for u, v, b in pts)]
                assert periods == [(0, 0, i) for i in range(1 if bit else p)]
                for k in range(1, 7):
                    digits = [sum(x*p**i for i, x in enumerate(xs))
                              for xs in product((0, 1), repeat=k)]
                    limits = [steps(lambda y: (y*y+p**r*b*bit) % p**k, 0, k)
                              for b in digits]
                    assert len(set(limits)) == (2**max(0, k-r) if bit else 1)


def pipeline():
    # Successor (x,y) -> (NOT x, x AND y), split into two layers and a copy.
    # Partial evaluation at start avoids unrelated streams between returns.
    def successor(s):
        return 1-s[0], s[0]*s[1]
    for start in product((0, 1), repeat=2):
        bank = start
        first = second = successor(start)
        for t in range(25):
            assert bank == steps(successor, start, (t+2)//3)
            bank, first, second = second, successor(bank), first


if __name__ == "__main__":
    for check in (dyadic, clocks, sensor, pipeline):
        check()
        print(check.__name__, "passed")
