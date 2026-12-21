"""Exact checks for Paper XLIII. Run under Python 3.10+ with assertions on."""
from fractions import Fraction as Q
from itertools import combinations, product
from collections import Counter
from math import prod
import json


def component(n, edges, root):
    reach = {root}
    while True:
        old = len(reach)
        for a,b in edges:
            if a in reach or b in reach:
                reach.update((a,b))
        if len(reach) == old:
            return reach


def support(n):
    pairs = list(combinations(range(n),2))
    full = frozenset(pairs)
    counts = Counter()
    for mask in range(1 << len(pairs)):
        e = frozenset(p for i,p in enumerate(pairs) if mask >> i & 1)
        if len(component(n,e,0)) < n:
            continue
        star = len(e)==n-1 and any(all(i in p for p in e) for i in range(n))
        path4 = n==4 and len(e)==3 and not star
        seen = set()
        for k in range(5):
            if e==full:
                assert not star and not path4 and k<=3
                counts['complete_at_'+str(k)] += 1
                break
            if len(component(n,e,0)) < n:
                assert star
                counts['disconnected'] += 1
                break
            if e in seen:
                assert path4 and len(seen)==2
                counts['two_cycle'] += 1
                break
            seen.add(e)
            e = frozenset(p for p in pairs if p[1] in component(n,e-{p},p[0]))
        else:
            raise AssertionError(mask)
    return dict(sorted(counts.items()))


def tree_masks(n,pairs):
    return [s for s in combinations(range(len(pairs)),n-1)
            if len(component(n,[pairs[i] for i in s],0))==n]


def calibration(w, trees, odds):
    masses = [prod(w[i] for i in s) for s in trees]
    total = sum(masses)
    used = [sum(a for a,s in zip(masses,trees) if i in s) for i in range(len(w))]
    return [o*x*(total-y)/y for x,y,o in zip(w,used,odds)]


def exact_k4():
    trees = tree_masks(4,list(combinations(range(4),2)))
    histogram = Counter()
    for start in product(range(1,4),repeat=6):
        w = list(start)
        steps = 0
        while min(w)!=max(w):
            new = calibration(w,trees,[Q(1)]*6)
            assert sum(new)<sum(w)
            assert sum(1/z for z in new) <= sum(Q(1,z) for z in w)
            w = [int(x) for x in new]
            steps += 1
            assert steps<=2*(max(start)-min(start))
        histogram[steps] += 1
    return dict(sorted(histogram.items()))


def diamond():
    # Two triangles share edge 01. At unit weights its marginal is 1/2,
    # the other marginals are 5/8. Use odds to recover this fixed ray.
    trees = tree_masks(4,[(0,1),(0,2),(0,3),(1,2),(1,3)])
    odds = [Q(1)]+[Q(5,3)]*4
    assert calibration([1]*5,trees,odds)==[1]*5
    w = list(map(Q,[1,2,5,3,4]))
    mass = [p/(1+p)**2 for p in odds]
    def price(x):
        return sum(a*b for a,b in zip(mass,x))/sum(mass)
    rows=[]
    for k in range(6):
        hi,lo=price(w),1/price([1/x for x in w])
        rows.append(dict(step=k,lower=float(lo),upper=float(hi),spread=float(max(w)-min(w))))
        nxt=calibration(w,trees,odds)
        assert price(nxt)<=hi and 1/price([1/x for x in nxt])>=lo
        w=nxt
    return rows


def loop(n=7):
    r = list(map(Q,range(1,n+1)))
    y = [1]+[0]*(n-1)
    rows=[]
    for k in range(7):
        rows.append(dict(step=k,spread=str(max(r)-min(r)),residual=sum(y)))
        assert sum(y)==(1-n)**k
        assert max(r)-min(r)==Q(n-1,(n-1)**k)
        r = [(sum(r)-x)/(n-1) for x in r]
        y = [x-sum(y) for x in y]
    return rows


if __name__ == '__main__':
    print(json.dumps(dict(supports={n:support(n) for n in range(3,7)},
                          rounded_k4=exact_k4(),diamond=diamond(),cycle=loop()),indent=2))
