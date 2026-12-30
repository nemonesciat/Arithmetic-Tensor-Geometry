"""Exhaustive depth recovery from all allowed interventions at small n."""
from itertools import combinations
from trees import forms

def check(n,b):
    profiles=[]
    for _,v in forms(1,n):
        profiles.append([sum(1<<i for i,r in enumerate(v) if i<j<r) for j in range(n)])
    limit=1<<b
    h=1 if b==1 else 2 if b==2 else 1<<(b-2)
    unit={tuple(pow(3,m.bit_count(),limit) for m in p) for p in profiles}
    assert (len(unit)==len(profiles))==(h>=n-1)
    signatures=[[] for _ in profiles]
    w=max(0,n-1-b)
    for s in range(w+1):
        masks=[sum(1<<i for i in ix) for ix in combinations(range(n-1),s)]
        for sig,p in zip(signatures,profiles):
            sig.extend((1<<((v&~mask).bit_count()))%limit for mask in masks for v in p)
        assert (len({tuple(x) for x in signatures})==len(profiles))==(s==w)
    return len(profiles)
if __name__=='__main__':
    print(sum(check(n,b) for n in range(2,10) for b in range(1,n+1)),'tree/precision pairs')
