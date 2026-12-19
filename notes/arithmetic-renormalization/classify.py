"""Paper IV, Theorem F. Exact phase limits for finite slab instructions.

Types 0..s-1 are active. Type s stops. children[i] lists its d bottom types.
cost[i](root, bottom_tuple) returns the minimum local valuation among
possible reports with that fixed interface. initial[i][spin] is the cost
of the remaining partial slab, for one specified height remainder u.
Supply a positive power-of-two d via children. Outputs are (q, offsets):
phase j modulo len(offsets) in the number of complete slabs has limit
q * lambda + offsets[j]. For small examples only: enumeration is exponential.
"""
from fractions import Fraction as Q
from itertools import product
from math import lcm


def eliminate(rows, n):
    rows = [list(map(Q, row)) for row in rows]
    pivots = []
    for j in range(n):
        h = len(pivots)
        i = next((i for i in range(h, len(rows)) if rows[i][j]), None)
        if i is None:
            continue
        rows[i], rows[h] = rows[h], rows[i]
        rows[h] = [x/rows[h][j] for x in rows[h]]
        for k, row in enumerate(rows):
            if h != k and row[j]:
                rows[k] = [x-row[j]*y for x, y in zip(row, rows[h])]
        pivots.append(j)
    return rows, pivots


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def phase_rows(P, start):
    """Compute the limiting phase rows as the projection onto fixed vectors."""
    n = len(P)
    m = lcm(*range(1, n+1))
    I = [[Q(i == j) for j in range(n)] for i in range(n)]
    B, a, k = I, P, m
    while k:
        if k % 2:
            B = multiply(B, a)
        k //= 2
        if k:
            a = multiply(a, a)
    M = [[x-y for x, y in zip(b, e)] for b, e in zip(B, I)]
    reduced, pivots = eliminate(M, n)
    # w M = 0 and w v = v[start] on ker(M).
    constraints = [list(col)+[0] for col in zip(*M)]
    for j in set(range(n))-set(pivots):
        v = [Q(i == j) for i in range(n)]
        for i, p in enumerate(pivots):
            v[p] = -reduced[i][j]
        constraints.append(v+[v[start]])
    reduced, pivots = eliminate(constraints, n)
    assert len(pivots) == n and not any(row[-1] for row in reduced[n:])
    w = [row[-1] for row in reduced[:n]]
    result = [w]
    while True:
        w = multiply([w], P)[0]
        if w == result[0]:
            return result
        assert len(result) < m
        result.append(w)


def classify(children, cost, initial, u=0, start=0):
    s, d, r = len(children), len(children[0]), len(initial[0])
    assert d >= 2 and not (d & (d-1)) and 1 <= 2**u < d
    assert all(len(row) == d and all(0 <= j <= s for j in row) for row in children)
    P = [[Q(row.count(j), d) for j in range(s+1)] for row in children+[[s]*d]]
    rows = phase_rows(P, start)
    q, m = rows[0][s], len(rows)
    # Only recurrent active types can have nonzero phase weight.
    active = [i for i in range(s) if any(row[i] for row in rows)]
    assert all(j in active for i in active for j in children[i])
    def average(row, f):
        return sum((row[i]*f[i] for i in active), Q(0))
    base = {i: min(initial[i]) for i in active}
    state = {i: tuple(v-base[i] for v in initial[i]) for i in active}
    offsets = [average(row, base)/2**u for row in rows]
    seen, terms = {}, []
    while (key := (len(terms) % m, tuple(state.values()))) not in seen:
        seen[key] = len(terms)
        nxt = {}
        for i in active:
            nxt[i] = tuple(min(cost[i](a, js) + sum(state[t][b] for t, b in zip(children[i], js))
                               for js in product(range(r), repeat=d)) for a in range(r))
        correction = {i: min(nxt[i]) for i in active}
        state = {i: tuple(x-correction[i] for x in nxt[i]) for i in active}
        l = len(terms)
        terms.append([average(rows[(j-1-l) % m], correction) / (2**u*d**(l+1))
                      for j in range(m)])
    cut = seen[key]
    ratio = Q(1, d**(len(terms)-cut))
    for k, term in enumerate(terms):
        for j in range(m):
            offsets[j] += term[j] if k < cut else term[j]/(1-ratio)
    return q, offsets


if __name__ == '__main__':
    zero = lambda i, js: 0
    # One repeat, one stop, two fully visible. Stop is implicit type 2.
    third = classify([[0,2,1,1],[1]*4], [zero,zero], [[0],[0]])
    assert third == (Q(1,3), [0])
    # Two-spin unit tensor: each hidden middle spin supplies one bit.
    # These alternate slabs reveal both middle spins or hide both.
    two = lambda i, js: 2
    unit = classify([[1]*4,[0]*4], [two,zero], [[0,0],[0,0]])
    assert unit == (0, [Q(2,15),Q(8,15)])
    # Synthetic cost arrays below test the arithmetic independently
    # of whether a particular tensor realizes them.
    phases = classify([[1,1],[0,0]], [lambda i, js: 3,zero], [[0],[0]])
    assert phases == (0, [1,2])
    # Transient leading to either stop or a two-cycle.
    mix = classify([[1,3],[2,2],[1,1]], [zero,lambda i, js: 3,zero], [[0],[0],[0]])
    assert mix == (Q(1,2), [1,Q(1,2)])
    # One spin-cost class represents the independently verified equal
    # row minima in Section 10, since initial costs are constant.
    for c in (15,93):
        rates = [classify([[0]*4], [lambda i, js: c], [[44*u]], u)[1][0] for u in range(2)]
        assert sum(rates)/2 == (Q(59,4) if c == 15 else Q(137,4))
    # A nonconstant vector of root costs. When the root is spin one,
    # cost one is unavoidable. Every bottom zero adds cost two.
    varied = classify([[0,0]], [lambda i, js: i+2*js.count(0)], [[0,0]])
    assert varied == (0,[1])
    print('one third',third,'unit tensor',unit,'two phases',phases,'mixture',mix,'varying root costs',varied)
