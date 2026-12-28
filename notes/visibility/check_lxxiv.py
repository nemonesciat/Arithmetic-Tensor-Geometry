"""Exact small checks for LXXIV. Standard Python, no network or solver."""
from itertools import combinations
from math import comb


def walsh(n):
    N = 1 << n
    sign = [1 - 2 * (i.bit_count() % 2) for i in range(N)]
    for table in range(1 << N):
        f = [1 - 2 * ((table >> x) & 1) for x in range(N)]
        mass = [sum(f[x] * sign[x & s] for x in range(N)) ** 2 for s in range(N)]
        assert sum(mass) == N * N
        for a in range(N):
            changed = sum(f[x] != f[x ^ a] for x in range(N))
            assert changed * N == sum(mass[s] for s in range(N) if sign[a & s] < 0)
    return (1 << N) * N


def graphs(n):
    # One source at 0. Enumerate every connected labelled graph and
    # every response parity, including empty, cyclic and branched subsets.
    edges = list(combinations(range(n), 2))
    count = tested = 0
    for graph in range(1 << len(edges)):
        E = [(i, j) for k, (i, j) in enumerate(edges) if (graph >> k) & 1]
        dist = [0] + [n] * (n - 1)
        for _ in range(n):
            for i, j in E:
                dist[i] = min(dist[i], dist[j] + 1)
                dist[j] = min(dist[j], dist[i] + 1)
        if n in dist:
            continue
        count += 1
        defects = [1]
        for i, j in E:
            defects += [x ^ (1 << i) ^ (1 << j) for x in defects]
        best = [n] * n
        tested += len(defects)
        for mask, bad in enumerate(defects):
            D = [i for i in range(n) if (bad >> i) & 1]
            assert D and min(dist[i] for i in D) <= mask.bit_count()
            if len(D) == 1:
                best[D[0]] = min(best[D[0]], mask.bit_count())
        assert best == dist
        for q in range(1, n + 1):
            R = sorted(dist)[q - 1]
            assert sum(sorted(best)[:q]) == q * R - sum(max(0, R - d) for d in dist)
    return count, tested


def ball(d, r):
    return sum(2**i * comb(d, i) * comb(r, i) for i in range(min(d, r) + 1))


if __name__ == "__main__":
    print("function/shift pairs", sum(walsh(n) for n in range(1, 5)))
    print("connected graphs, parity subsets by size", [graphs(n) for n in range(1, 6)])
    for d in range(1, 5):
        # Independently build lattice balls by convolution of |integer| counts.
        shell = [1] + [0] * 20
        for _ in range(d):
            shell = [shell[i] + 2 * sum(shell[:i]) for i in range(21)]
        assert all(sum(shell[:r + 1]) == ball(d, r) for r in range(21))
        print("dimension", d, "cost numerators for epsilon=1/16,1/32,1/64",
              [sum(max(0, q - ball(d, r)) for r in range(q)) for q in (16, 32, 64)])
