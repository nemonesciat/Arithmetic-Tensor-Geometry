"""Exact finite controls for LXXXI. Standard library, Python 3.10+."""
from functools import cache
from itertools import combinations, product


def graphs(n):
    edges = tuple(combinations(range(n), 2))
    for signs in product((-1, 1), repeat=len(edges)):
        K = [[0]*n for _ in range(n)]
        for (i, j), s in zip(edges, signs):
            K[i][j] = K[j][i] = s

        def tree(S):
            if len(S) < 2:
                return True
            for k in range(1, len(S)):
                for tail in combinations(S[1:], k-1):
                    A = S[:1] + tail
                    B = tuple(i for i in S if i not in A)
                    if len({K[i][j] for i in A for j in B}) == 1 and tree(A) and tree(B):
                        return True
            return False

        if tree(tuple(range(n))):
            yield K


def residual():
    for n in range(2, 6):
        count = tight = 0
        for K in graphs(n):
            count += 1
            for w in product(range(1, 4), repeat=n):
                r = max(abs(sum(a*b for a, b in zip(row, w))) for row in K)
                assert n*r >= sum(w)
                tight += n*r == sum(w)
        print(n, "hierarchies", count, "mass tests", count*3**n, "tight", tight)
    # The signed pentagon has a non-axis singular point.
    assert all(sum(1 if (i-j) % 5 in (1, 4) else -1
                   for j in range(5) if i != j) == 0 for i in range(5))


def queries(n, m):
    rows = [((1 << m)-1) << (i*m) for i in range(n)]
    possible = tuple(a for a in range(1 << (n*m)) if any(a & t == t for t in rows))

    @cache
    def solve(family):
        if any(all(a & t == t for a in family) for t in rows):
            return 0
        best = n*m
        for i in range(n*m):
            yes = tuple(a for a in family if a >> i & 1)
            if 0 < len(yes) < len(family):
                no = tuple(a for a in family if not (a >> i & 1))
                best = min(best, 1 + max(solve(yes), solve(no)))
        return best

    cost = solve(possible)
    assert cost == (n-1)*m
    print(n, "by", m, "queries", cost)


if __name__ == "__main__":
    residual()
    for dims in [(2, 3), (3, 2), (3, 3), (4, 2)]:
        queries(*dims)
