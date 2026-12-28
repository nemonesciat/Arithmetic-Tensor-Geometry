"""Paper LX. Python 3.10+, assertions enabled. No external packages.
Enumerate tree shapes by adding a leaf, deduplicating via the minimum
rooted parenthesis word. Check the algebraic mask condition only, not
the continuous construction. No model training or sampling.
"""
from collections import deque


def code(g):
    def visit(v, p):
        return '(' + ''.join(sorted(visit(w,v) for w in g[v] if w != p)) + ')'
    return min(visit(v,-1) for v in range(len(g)))


def grow(trees):
    ans = {}
    for g in trees:
        n = len(g)
        for v in range(n):
            h = [row[:] for row in g]+[[v]]
            h[v].append(n)
            ans[code(h)] = h
    return list(ans.values())


def check(g):
    n = len(g)
    full = (1 << n) - 1
    bits = [1 << i for i in range(n)]
    edges = [(1 << i) | (1 << j) for i in range(n) for j in g[i] if i<j]
    boundary = [sum((s & e).bit_count()==1 for e in edges) for s in range(full+1)]
    dp = [0]
    for s in range(1, full+1):
        dp.append(max(boundary[s],min(dp[s^b] for b in bits if b&s)))

    def reachable(limit):
        seen, queue = {0}, deque([0])
        while queue:
            s = queue.popleft()
            for b in bits:
                v = s^b
                if v not in seen and boundary[v]<=limit:
                    seen.add(v)
                    queue.append(v)
        return full in seen
    w = dp[-1]
    assert reachable(w) and not reachable(w-1)
    assert max(map(len,g)) <= 2*w
    dist = []
    for root in range(n):
        row = {root:0}
        q = deque([root])
        while q:
            v = q.popleft()
            for u in g[v]:
                if u not in row:
                    row[u] = row[v]+1
                    q.append(u)
        dist.append(row)
    diameter = max(max(row.values()) for row in dist)
    for R in range(n):
        balls = [sum(1<<u for u,d in row.items() if d<=R) for row in dist]
        count = sum(s.bit_count()%2 and all(s&ball==s for ball in balls)
                    for s in range(1,full+1))
        c = sum(max(row.values())<=R for row in dist)
        assert count == (2**(c-1) if c else 0)
        assert (count == 2**(n-1)) == (R>=diameter)
        if R>=diameter:
            assert n <= 2*sum((2*w)**j for j in range(R//2+1))
    return w


if __name__ == '__main__':
    trees = [[[]]]
    for n,expected in enumerate([1,1,2,3,6,11,23,47],2):
        trees = grow(trees)
        assert len(trees)==expected
        ws = [check(g) for g in trees]
        assert min(ws)==1 and max(ws)>=n//2
        print(n,len(trees),min(ws),max(ws))
