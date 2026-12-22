"""Exhaust the balanced masks. Bits of a signature mark detecting queries."""
from itertools import product, combinations
from math import comb


def check(n, widths):
    axes = range(len(n))
    sites = list(product(*(range(m) for m in n)))
    index = {x: i for i, x in enumerate(sites)}
    N = len(sites)
    def shift(x, u):
        return 1 << index[tuple((a+b) % m for a, b, m in zip(x, u, n))]
    edges = [(1 << index[x]) | shift(x, [int(j == i) for j in axes])
             for x in sites for i in axes]
    subsets = list(range(1, 1 << len(n)))
    probes = []
    for q in subsets:
        steps = list(product(*(range(w if q >> i & 1 else 1)
                               for i, w in enumerate(widths))))
        probes.append(({sum(shift(x, u) for u in steps) for x in sites}, len(steps)//2))
    def signature(mask):
        c = sum((mask & edge).bit_count() == 1 for edge in edges)
        detected = sum(1 << j for j, (boxes, half) in enumerate(probes)
                       if any((mask & box).bit_count() != half for box in boxes))
        return c, detected
    stripes = []
    for s in subsets:
        mask = sum(1 << j for j,x in enumerate(sites)
                   if sum(2*x[i]//widths[i] for i in axes if s >> i & 1) % 2)
        expected = (sum(2*N//widths[i] for i in axes if s >> i & 1),
                    sum(1 << j for j,q in enumerate(subsets) if not q & s))
        assert signature(mask) == expected
        stripes.append(expected)
    # A balanced mask may have no active frequency of affordable cost.
    # Include the cheapest balanced split even if it survives every probe.
    i = n.index(max(n))
    slab = sum(1 << j for j,x in enumerate(sites) if x[i] < n[i]//2)
    assert signature(slab)[0] == 2*N//max(n)
    stripes.append(signature(slab))
    for chosen in combinations(range(N), N//2):
        c, detected = signature(sum(1 << j for j in chosen))
        assert any(a <= c and not (b & ~detected) for a,b in stripes)
    print(n, widths, comb(N,N//2), "balanced masks verified")


if __name__ == "__main__":
    check((2,)*4, (2,)*4)
    check((4,4), (2,4))
    check((4,4), (4,4))
    check((6,2), (2,2))
