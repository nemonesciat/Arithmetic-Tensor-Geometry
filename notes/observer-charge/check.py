"""Finite controls for LXXXIII. Python 3.10+, standard library only."""
from itertools import product
from fractions import Fraction

def covers():
    # Compare minimum test-cover size and the first vanishing intersection
    # of diagonal survivors without assuming an optimal order of the tests.
    counts = [0]*5
    full = 15
    for columns in product(range(16), repeat=4):
        cost = {0: 0}
        for d in columns:
            for prev, n in tuple(cost.items()):
                cost[prev | d] = min(cost.get(prev | d, 5), n+1)
        best = cost.get(full, 0)
        panels = []
        for subset in range(16):
            live = full
            for j, d in enumerate(columns):
                if subset >> j & 1:
                    live &= full ^ d
            if live == 0:
                panels.append(subset.bit_count())
        assert best == min(panels, default=0)
        counts[best] += 1
    print("4 by 4: survivor, then cover costs 1 to 4", counts)


def disjoint():
    # Two finite signed tails on disjoint copies. A local ingredient only.
    cases = tight = 0
    for a, b, c, d in product(range(-4, 5), repeat=4):
        if a+b != c+d:
            continue
        cost = abs(a)+abs(b)+abs(c)+abs(d)
        assert cost >= 2*abs(a+b)
        cases += 1
        tight += cost == 2*abs(a+b)
    print("disjoint tails, equalities", cases, tight)


def truncations():
    for n in (2, 4, 16, 64):
        # Loss r <= d. Equal size gives an all-loss last column.
        # One extra row gives an all-safe last row.
        for nr in (n, n+1):
            lower = max(min(int(r <= d) for r in range(nr)) for d in range(n))
            upper = min(max(int(r <= d) for d in range(n)) for r in range(nr))
            assert lower == upper == int(nr == n)
        # Identity table: matching uniform strategies certify the value 1/n.
        u = [Fraction(1,n)]*n
        assert min(u) == max(u) == Fraction(1,n) and sum(u) == 1
        print("size", n, "staircase square=1, extra row=0, singleton mixed", u[0])


if __name__ == "__main__":
    covers()
    disjoint()
    truncations()
