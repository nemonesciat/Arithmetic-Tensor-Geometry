"""LXXV, exact finite identities only. Run with Python 3.10+."""
from itertools import combinations, product
from collections import Counter
from math import gcd


def ray(k):
    # Bits indicate selected edges; vertex 0 is the sole charge.
    n = 1 << k
    defects = [s ^ (s << 1) ^ 1 for s in range(n)]
    assert sum(s.bit_count() for s in range(n)) == k * n // 2
    # Every proper nonempty test on the first k+1 vertices.
    for test in range(1, 2*n - 1):
        assert sum((d & test).bit_count() % 2 for d in defects) == n//2
    for d in defects:
        assert sum((d & t).bit_count() % 2 for t in range(1, 2*n - 1)) == n-1
    # Prefix tests depend only on the corresponding edge.
    for i in range(k):
        assert all(((d & ((2 << i)-1)).bit_count() + (s >> i)) % 2 == 1
                   for s, d in enumerate(defects))
    return n * (2*n-2)


def modular():
    count = 0
    for m in range(2, 10):
        for t in range(1, m):
            r = m // gcd(t, m)
            group = sorted({(t*i) % m for i in range(m)})
            for k in range(1, 4):
                for a in product((0, 1), repeat=k+1):
                    if min(a) == max(a):
                        continue
                    outcomes = Counter(sum(x*(u-v) for x, u, v in zip(xs, a, a[1:])) % m
                                       for xs in product(group, repeat=k))
                    assert outcomes[t*a[0]] == r**(k-1)
                    count += 1
    return count


def pair_tests(n):
    edges = list(combinations(range(n), 2))
    pairs = [(1 << i) | (1 << j) for i, j in edges]
    count = 0
    for graph in range(1 << len(edges)):
        odd = [0]
        for i, edge in enumerate(pairs):
            if graph >> i & 1:
                odd += [x ^ edge for x in odd]
        for i, pair in enumerate(pairs):
            adjacent = graph >> i & 1
            for mask, boundary in enumerate(odd):
                successes = (pair & boundary).bit_count()
                assert successes <= (1 + adjacent) * mask.bit_count()
                count += 1
    return count


def amplification():
    count = 0
    for n in range(1, 8):
        for k in range(1, 6):
            # Draw k times from n sites and one blank. Cancel repeats.
            hist = Counter({0: 1})
            for _ in range(k):
                nxt = hist.copy()
                for x, weight in hist.items():
                    for j in range(n):
                        nxt[x ^ (1 << j)] += weight
                hist = nxt
            for d in range(1, 1 << n):
                hits = sum(w for x, w in hist.items() if (x & d).bit_count() % 2)
                assert 2*hits == (n+1)**k - (n+1-2*d.bit_count())**k
                assert (n+1+2*k)*hits >= k*(n+1)**k
                count += 1
    return count


if __name__ == "__main__":
    print("ray test/rule pairs", sum(ray(k) for k in range(1, 10)))
    print("modular tests", modular())
    print("graph/pair/subset cases", pair_tests(5))
    print("amplification cases", amplification())
