"""Finite checks of Paper XII, sections 9-10. Python 3.10+, no dependencies."""
from itertools import permutations, product, combinations_with_replacement
from math import lcm, prod


def group_checks(G, op):
    # Enumerate subgroups directly, then every coset stabilizer.
    subs = [frozenset(x for i, x in enumerate(G) if mask >> i & 1)
            for mask in range(1, 1 << len(G))]
    subs = [s for s in subs if all(op(a, b) in s for a in s for b in s)]
    def stabilizers(s):
        return {frozenset(h for h in G if op(h, g) in {op(g, x) for x in s})
                for g in G}
    orbits = [stabilizers(s) for s in subs]
    kernels = {frozenset.intersection(*o) for o in orbits}
    count = 0
    for x, y in product(kernels, repeat=2):
        # Ignore dimensions here. For each requested orbit, does any
        # available orbit admit a map onto it? Repetition is free here.
        def cover(D):
            return all(any(y & e <= x & c for e in D) for c in D)
        def predicted(D):
            family = {y & c for c in D}
            return all(i <= x for i in family if not any(j < i for j in family))
        for a, b in combinations_with_replacement(orbits, 2):
            assert cover(a | b) == predicted(a | b)
            count += 1
        cost = min(len(G)//len(j) for j in subs if y & j <= x)
        assert cost == min(len(G)//len(j) for j in subs if cover(stabilizers(j)))
    return count


def prime_power(p, t):
    primes = [r for r in range(2, p+1) if all(r % i for i in range(2, r))]
    return prod(power(p, r) for r in primes if t % power(p, r))


def power(n, r):
    v = 1
    while n % (v*r) == 0:
        v *= r
    return v


if __name__ == "__main__":
    v4 = group_checks(range(4), lambda a, b: a ^ b)
    s3 = group_checks(list(permutations(range(3))), lambda a, b: tuple(a[i] for i in b))
    for p, t in product(range(1, 101), repeat=2):
        assert prime_power(p, t) == next(q for q in range(1, p+1) if lcm(t, q) % p == 0)
    print(f"Passed {v4} Klein-four and {s3} symmetric-group tests and 10000 cycle costs.")
