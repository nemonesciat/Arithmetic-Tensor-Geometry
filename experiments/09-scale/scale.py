"""Finite exact search. Python 3.10+, standard library only."""
from itertools import combinations, combinations_with_replacement
from math import comb
from functools import cache
import json


@cache
def witness(d, f, m, n):
    if m <= f or comb(m-f+n-1, n) < d:
        return None
    if n == 1:
        return tuple(x for x in range(d) for _ in range(f+1)) if m == d*(1+f) else None
    # Subtracting a common weight shifts all sums by a constant.
    for rest in combinations_with_replacement(range(d), m-1):
        a = (0,) + rest
        if any(a.count(x) > f+1 for x in set(a)):
            continue
        for live in combinations(a, m-f):
            s = {0}
            for _ in range(n):
                s = {(x+y) % d for x in s for y in live}
                if len(s) == d:
                    break
            if len(s) != d:
                break
        else:
            return a
    return None


def solve(d, f):
    # Retain only coordinatewise minimal feasible pairs.
    front = []
    limit = d
    for m in range(2+f, d*(1+f)+1):
        for n in range(1, limit):
            a = witness(d, f, m, n)
            if a:
                front.append((m, n, a))
                limit = n
                break
        if limit == 1:
            break
    assert limit == 1
    pointers = [(p, next(q for q in range(1, d) if comb(p+q-1, q) >= d))
                for p in range(2, d+1)]
    solo = min((m*n, a, n) for m, n, a in front)
    pair = min(((m+p)*(n+q), a, n, p, q) for m, n, a in front for p, q in pointers)
    return dict(labels=d, faults=f, front=front, solo=solo, with_pointer=pair)


if __name__ == '__main__':
    rows = [solve(d,f) for f in (0,1) for d in range(2,10 if f else 16)]
    print(json.dumps(rows, indent=2))
