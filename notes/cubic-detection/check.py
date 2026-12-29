"""Exact finite controls for Paper LXXXII. Python 3.10+, no packages."""
from fractions import Fraction
from itertools import combinations, product


def families(h, parity, level=0, start=0):
    if h == 0:
        return [1 << start]
    a = families(h-1, parity, level+1, start)
    b = families(h-1, parity, level+1, start+(1 << (h-1)))
    return [x | y for x in a for y in b] if level % 2 == parity else a+b


def links(h):
    # Red first differences have even index. Supply the vertex quotient.
    n = 1 << h
    adj = [sum(1 << j for j in range(n)
               if i != j and (h-(i ^ j).bit_length()) % 2 == 0) for i in range(n)]
    indep = set()
    for blue in families(h, 1):
        s = blue
        while s:
            indep.add(s)
            s = (s-1) & blue
    def link(s):
        mask = (1 << n)-1
        for i in range(n):
            if s >> i & 1:
                mask &= ~adj[i]
        return mask
    # Every link lies in a singleton link, so those suffice for comparisons.
    top = [s for s in indep if not any(link(s) != link(1 << i)
           and link(s) & adj[i] == 0 for i in range(n))]
    if h % 2:
        assert set(top) == {1 << i for i in range(n)}
    else:
        assert any(s.bit_count() > 1 for s in top)
    print("depth", h, "independent supports", len(indep), "max-link supports", len(top))


def loss():
    rows, tests = families(4, 1), families(4, 0)
    assert all((r & d).bit_count() == 1 for r,d in product(rows, tests))
    win = 0
    for a in range(1 << 16):
        survives = any(r & a == r for r in rows)
        kills = any(d & a == 0 for d in tests)
        assert survives != kills
        win += survives
    print("depth 4, all allowed sets:", win, "survive,", 65536-win, "killed")


def variation():
    # Uniform target on m atoms against the best uniform subset of size k.
    for j in range(9):
        m = 2**j
        for k in range(1, m+1):
            p = Fraction(1, m)
            tv = (k * abs(Fraction(1, k)-p) + (m-k)*p)/2
            assert tv == 1 - Fraction(k, m)
        for i in range(j+1):
            counts = [0]*(2**i)
            for t in range(m):
                counts[t * (2**i) // m] += 1
            assert all(v * 2**i == m for v in counts)
    print("511 uniform subset comparisons and 45 dyadic marginals verified")


if __name__ == "__main__":
    for depth in (3, 4, 5):
        links(depth)
    loss()
    variation()
