"""Finite checks for Paper LIX. Python 3.10+, no dependencies, assertions on.
Enumerate path arrays from their measured differences, then optimize over
all legal interventions. Separately solve the paid prediction game.
"""
from functools import lru_cache
from itertools import product


@lru_cache(None)
def states(left, right):
    n = left + right
    signal = 1 << (left-1) if left and right else 0
    return [x for x in range(1 << n)
            if (x ^ (x >> 1)) & ((1 << (n-1))-1) == signal]


def relax(costs, left, right):
    return {y: min(p + (x ^ y).bit_count() for x, p in costs.items())
            for y in states(left, right)}


def grow(costs, k, N):
    for i in range(k, N):
        left = {(x << 1) | (x & 1): c for x,c in costs.items()}
        costs = relax(left, i+1, i)
        right = {x | ((x >> (2*i)) << (2*i+1)): c for x,c in costs.items()}
        costs = relax(right, i+1, i+1)
    return costs


def finish(x, k, N, drop_left):
    costs = grow(relax({x: 0}, k, k), k, N)
    for i in reversed(range(N)):
        mapped = {}
        for a,c in costs.items():
            z = a >> 1 if drop_left else a & ((1 << (N+i))-1)
            mapped[z] = min(c, mapped.get(z, c))
        costs = relax(mapped, i if drop_left else N, N if drop_left else i)
    return costs[0]


def path(N, k):
    # No label is available while choosing the common prefix.
    prefix = grow(relax({0:0}, 1, 1), 1, k)
    table = [[c + finish(x, k, N, d) for d in (False,True)] for x,c in prefix.items()]
    assert min(map(max, table)) == 1 + min(2*k, N)
    assert max(map(min, zip(*table))) == 1


@lru_cache(None)
def game(words, penalty, fee):
    if not words[0]:
        return 0
    tails = {b: tuple(w[1:] for w in words if w[0]==b) for b in (0,1)}
    future = {b: game(t,penalty,fee) for b,t in tails.items() if t}
    decisions = [max(v + penalty*(b!=guess) for b,v in future.items())
                 for guess in (0,1)]
    return min(*decisions, fee+max(future.values()))


if __name__ == '__main__':
    for N in range(2,9):
        for k in range(1,N+1):
            path(N,k)
    for T,P,c in product(range(1,9),range(1,10),range(11)):
        assert game(((0,)*T,(1,)*T),P,c)==min(P,c)
        words = tuple(w for w in product((0,1),repeat=T) if sum(w)<=1)
        assert game(words,P,c)==min(P,T*c)
    print("35 path schedules and 1,584 prediction games passed.")
