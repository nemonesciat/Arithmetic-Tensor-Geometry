"""Exhaustive checks over small prime powers. Run with Python 3.10+."""
from itertools import product, combinations
from collections import Counter


def check(p, h, prices):
    n, d = p**h, len(prices)
    rows = list(product(range(n), repeat=d))
    zero = frozenset([rows[0]])

    def scale(k, x):
        return tuple(k*a % n for a in x)

    def plus(x, y):
        return tuple((a+b) % n for a, b in zip(x, y))

    cyclic = {frozenset(scale(k, x) for k in range(n)): x for x in rows}

    def join(u, v):
        if v <= u:
            return u
        if u <= v:
            return v
        # Translate u once per coset.
        out = set(u)
        for x in v:
            if x not in out:
                out.update(plus(x, y) for y in u)
        return frozenset(out)

    modules = [zero]
    seen = {zero}
    for u in modules:
        for line in cyclic:
            w = join(u, line)
            if w not in seen:
                modules.append(w)
                seen.add(w)
    probes = [tuple(int(j == k) for k in range(d)) for j in range(d)]
    probes += [plus(x, y) for x, y in combinations(probes, 2)]
    menu = [(max(c for a,c in zip(x, prices) if a),
             frozenset(scale(k, x) for k in range(n))) for x in probes]
    spans = {zero: 0}
    for c, line in menu:
        for v, cost in list(spans.items()):
            w = join(v, line)
            spans[w] = min(spans.get(w, cost+c), cost+c)
    dims = {p**k:k for k in range(d+1)}
    values = {}
    for u in modules:
        g = []
        for i in range(h):
            layer = {tuple(a % p for a in x) for x in rows if scale(p**i,x) in u}
            g.append(sum(dims[len({tuple(a for a,c in zip(x, prices) if c > t)
                                   for x in layer})] for t in range(max(prices))))
        # |U+V| = |U||V| / |intersection|, independent of the price formula.
        assert sum(prices)-g[0] == min(cost for v,cost in spans.items()
                                       if len(u)*len(v) == len(rows)*len(u & v))
        values[u] = sum(g)
    hist = Counter(values[join(u,v)]+values[u & v]-values[u]-values[v]
                   for u in modules for v in modules)
    s = sum(max(0,b-a) for a,b in zip(prices,reversed(prices)))
    assert (min(hist),max(hist)) == (-h*s,(h-1)*s)
    print(p, h, prices, len(modules), sum(hist.values()), min(hist), max(hist))


if __name__ == "__main__":
    for case in [(2,1,(1,4)),(2,2,(1,4)),(2,3,(1,4)),(3,2,(1,4)),
                 (2,2,(1,2,4)),(2,1,(1,2,4,6)),(2,2,(2,2,2)),(2,2,(1,1,4))]:
        check(*case)
