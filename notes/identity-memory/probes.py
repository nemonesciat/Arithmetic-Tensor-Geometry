"""Independent probes of ordered product trees. h is the multiplicative order."""
from collections import defaultdict
from itertools import combinations
from functools import cache
from math import comb
from trees import forms

def budget(records,n):
    @cache
    def possible(g,k):
        if len(g)<2:return True
        if not k:return False
        for i in range(n-2):
            child=defaultdict(list)
            for v in g:child[v[i]].append(v)
            if len(child)>1 and all(possible(tuple(t),k-1) for t in child.values()): return True
        return False
    return next(k for k in range(n-1) if all(possible(tuple(g),k) for g in records))

def run(n):
    profiles=[(tuple(sum(i+1<=j<end for i,end in enumerate(v)) for j in range(n)),v)
              for _,v in forms(1,n)]
    for h in range(1,n+1):
        groups=defaultdict(list)
        for depths,v in profiles:groups[tuple(t%h for t in depths)].append(v)
        price=max(0,n-h-1)
        def separates(ix):
            return all(len({tuple(v[i] for i in ix) for v in g})==len(g) for g in groups.values())
        assert all(separates(ix) for ix in combinations(range(n-2),price))
        if price: assert not any(separates(ix) for ix in combinations(range(n-2),price-1))
        m=n-1
        assert m*max(map(len,groups.values()))==sum((m-j*h)*comb(m+j-1,j) for j in range(1+m//h))
        best=(n-2)//h
        for labels,records in groups.items():
            options=[[i for i in range(n-2) if labels[i+1]==k] for k in range(h)]
            query=min(options,key=len)
            assert len(query)<=best
            assert len({tuple(v[i] for i in query) for v in records})==len(records)
        if n<=8 or h==2:
            assert budget(groups.values(),n)==best
        if h==2:print(n,h,price,best)
if __name__=='__main__':
    print('n order fixed adaptive')
    for n in range(2,11):run(n)
