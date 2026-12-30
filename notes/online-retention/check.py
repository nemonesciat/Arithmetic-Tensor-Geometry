"""Exact small-instance audit. Python 3.10+, assertions enabled."""
from itertools import combinations, combinations_with_replacement, product
from functools import lru_cache
from retain import rank, retain, finish, observe


def subsets(rows):
    for i in range(len(rows)+1):
        yield from combinations(rows, i)


def span(rows):
    a = {0}
    for v in rows:
        a |= {x ^ v for x in a}
    return tuple(sorted(a))


def flags():
    found = {}
    for x, y, z in product(range(1, 8), repeat=3):
        if rank([x, y, z]) == 3:
            found.setdefault((x, span((x, y))), ((1, x), (3, y), (6, z)))
    return list(found.values())


@lru_cache(None)
def optimal(U, menu, k):
    # Brute force prospective purchases and up to k free historical rows.
    best = 100
    for S in subsets(menu):
        cost = sum(c for c, _ in S)
        for W in combinations(U[1:], min(k, len(U)-1)):
            if rank(W + tuple(x for _, x in S)) == 3:
                best = min(best, cost)
                break
    return best


@lru_cache(None)
def check(U, W, k, menu):
    assert all(v in U for v, _ in W)
    assert len(W) <= k and W == tuple(observe(5, [v for v, _ in W]))
    assert finish(W, menu, 3)[0] == optimal(U, menu, k)


def mergers():
    spaces = {span(a): a for a in subsets(tuple(range(1, 8))) if rank(a) == len(a)}
    inputs = [observe(5, s) for s in spaces.values()]
    count = 0
    for pair in combinations_with_replacement(flags(), 2):
        @lru_cache(None)
        def compress(rows, k):
            return tuple(retain(rows, k, pair))
        for k in range(4):
            left = [compress(tuple(rows), k) for rows in inputs]
            for A, B in combinations_with_replacement(range(len(inputs)), 2):
                U = span([x for x, _ in inputs[A]+inputs[B]])
                for j in range(k+1):
                    W = compress(left[A]+left[B], j)
                    for m in pair:
                        check(U, W, j, m)
                    count += 1
    print(len(flags()), "complete flags,", count, "merge-and-shrink cases")


def change():
    # All maps from two bits to one bit. Cheap forms a, b, a+b.
    for f in product(range(2), repeat=4):
        assert any(len({(f[x], (x & v).bit_count() % 2) for x in range(4)}) < 4
                   for v in (1, 2, 3))
    print("16 one-bit encoders defeated by three schedules")


def single():
    count = 0
    for p in product((0, 1, 2), repeat=7):
        m = tuple((c, v) for v, c in enumerate(p, 1) if c)
        if rank(x for _, x in m) < 3:
            continue
        rows = observe(5, [7, 6, 5, 3, 1])
        saved = []
        for i, k in enumerate((2, 2, 2, 1, 1)):
            saved = retain(saved + [rows[i]], k, [m])
            assert all(pair in rows[:i+1] for pair in saved)
            check(span([x for x, _ in rows[:i+1]]), tuple(saved), k, m)
            count += 1
    print(count, "single-menu stream prefixes")


def blocks():
    # All initial encoders. Verify the hard family and the informed one-bit
    # construction before the final reading-tree counting argument.
    cases = 0
    for L in (3, 4):
        mask = (1 << L) - 1
        def first(x):
            a, b, c = [((x >> (j*L)) & mask).bit_count() % 2 for j in range(3)]
            return (a ^ b) + 2*(b ^ c)
        for f in product(range(2), repeat=4):
            i, j = next((i, j) for i, j in combinations(range(4), 2) if f[i] == f[j])
            t = (1, 3, 2).index(i ^ j)
            others = [h for h in range(3) if h != t]
            count = 0
            for u, v in product(range(1 << L), repeat=2):
                S = (u << (L*others[0])) | (v << (L*others[1]))
                if first(S) not in (i, j):
                    continue
                count += 1
                for T in range(1 << L):
                    y = first(S | (T << (L*t)))
                    assert f[y] == f[i]
                    # Informed observer stores pair parity for T and first other.
                    a, b = y & 1, y >> 1
                    saved = {(0,1): a, (1,2): b, (0,2): a ^ b}[tuple(sorted((t,others[0])))]
                    assert saved ^ (u.bit_count() % 2) == T.bit_count() % 2
            assert count == 1 << (2*L-1)
            cases += 1
    print(cases, "collision-family and informed-parity checks")


if __name__ == "__main__":
    single()
    mergers()
    change()
    blocks()
