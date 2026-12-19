"""Exact one-height histogram test, Paper IV Theorem G."""
from collections import Counter, defaultdict
from itertools import product
from math import comb, prod


def profiles(height, spins, question):
    """Small trees only. Number vertices in breadth-first order."""
    parents = 2**height-1
    types = [(i,j,k) for i,j,k in product(range(spins), repeat=3) if j <= k]
    index = {key: i for i,key in enumerate(types)}
    mixed = [i for i,(_,j,k) in enumerate(types) if j < k]
    profiles = defaultdict(Counter)
    for x in product(range(spins), repeat=2*parents+1):
        m = [0]*len(types)
        left = [0]*len(types)
        for k in range(parents):
            i,j,l = x[k],x[2*k+1],x[2*k+2]
            t = index[i,min(j,l),max(j,l)]
            m[t] += 1
            left[t] += j < l
        profiles[question(x),tuple(m)][tuple(left[i] for i in mixed)] += 1
    return types,mixed,profiles


def witness(height, spins, question):
    """None iff every answer is order-insensitive for all common diagonal maps."""
    types,mixed,data = profiles(height,spins,question)
    for (answer,m),counts in data.items():
        base = counts[(0,)*len(mixed)]
        for ell in product(*(range(m[j]+1) for j in mixed)):
            target = base*prod(comb(m[j],k) for j,k in zip(mixed,ell))
            if counts[ell] != target:
                return dict(answer=answer, histogram={t:n for t,n in zip(types,m) if n},
                            orientation={types[j]:k for j,k in zip(mixed,ell) if k},
                            actual=counts[ell], required=target)
    return None


if __name__ == '__main__':
    for h in (1,2):
        for q in (lambda x: x[0], lambda x: all(i==1 for i in x),
                  lambda x: tuple(sorted(x[-2**h:]))):
            assert witness(h,3,q) is None
        for q in (lambda x: x[1], lambda x: (x[1],x[2])):
            assert witness(h,3,q) is not None
    print('height 2, three spins, first child:', witness(2,3,lambda x:x[1]))
