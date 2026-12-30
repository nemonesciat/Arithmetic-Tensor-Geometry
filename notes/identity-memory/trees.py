"""Count signed records, fibres, and separating sets of operator positions."""
from functools import cache
from itertools import combinations
from math import comb
from collections import defaultdict

@cache
def forms(lo,hi):
    if lo==hi:return [((1,),())]
    return [(a+tuple(-v for v in b),u+(hi,)+v)
            for i in range(lo,hi)
            for a,u in forms(lo,i) for b,v in forms(i+1,hi)]

def test(n):
    groups=defaultdict(set)
    data=forms(1,n)
    for s,r in data:
        assert all(s[j]==(-1)**sum(i+1<=j<end for i,end in enumerate(r)) for j in range(n))
        groups[s].add(r)
    assert len(groups)==2**(n-2)
    assert sum(map(len,groups.values()))==len(data)==comb(2*n-2,n-1)//n
    def separates(ix):
        for g in groups.values():
            if len({tuple(r[i] for i in ix) for r in g})!=len(g):return False
        return True
    k=max(0,n-3)
    assert all(separates(ix) for ix in combinations(range(n-2),k))
    if k: assert not any(separates(ix) for ix in combinations(range(n-2),k-1))
    return n,len(data),len(groups),max(map(len,groups.values())),k

if __name__=='__main__':
    print('leaves trees sign-words largest-fibre min-fixed-probes')
    for n in range(2,13):print(*test(n))
