"""Paper C. Independent three-label minima and deterministic construction checks."""
from collections import Counter
from itertools import combinations_with_replacement as multisets, permutations, product
from math import comb,prod
from random import Random
import json

pairs=list(permutations(range(3),2))
def mask(rows):
    return sum(1<<j for j,(x,y) in enumerate(pairs)
               if max(a-b for a,b in zip(rows[x],rows[y]))==2)

def direct(B):
    best={}
    for r in range(3,6):
        for a in multisets(range(B+1),r):
            W=set(permutations(a))
            for b,c in permutations(W-{a},2):
                if any(max(v)-min(v)>2 for v in zip(a,b,c)):continue
                best.setdefault(mask((a,b,c)),r)
    assert len(best)==64
    return best

def via_load(B):
    cols=[v for v in product(range(B+1),repeat=3) if max(v)-min(v)==2]
    best={}
    for m in range(6):
        for family in multisets(cols,m):
            rows=[tuple(v[x] for v in family) for x in range(3)]
            graph=mask(rows) if m else 0
            if best.get(graph,6)<=max(m,3):continue
            f=[[sum(a>=h for a in row) for row in rows] for h in range(1,B+1)]
            sizes=Counter(rows)
            need=[max(row)-min(row) for row in f]
            # Each inactive column crosses one threshold or is constant.
            for t in product(*(range(a,6-m) for a in need)):
                r=max(3,m+sum(t))
                if r>=best.get(graph,6):continue
                for U in product(*(range(max(row),min(row)+s+1) for row,s in zip(f,t))):
                    if all(prod(comb(s,u-row[x]) for row,s,u in zip(f,t,U))>=sizes[rows[x]]
                           for x in range(3)):
                        best[graph]=r
                        break
    return best

def construction(n):
    rng=Random(7100+n)
    adj=[{j for j in range(n) if i!=j and rng.randrange(7)<2} for i in range(n)]
    deg=[sum(j in A for A in adj) for j in range(n)]
    # At span two, high count is one. Add zeros and ones to a common inventory.
    core=[[2 if i==j else int(j not in adj[i]) for i in range(n)] for j in range(n)]
    stats=dict(n=n,min_in=min(deg),max_in=max(deg))
    for anchor in (False,True):
        w=[row[:] for row in core]
        if anchor:w.append([1]*n)
        counts=list(map(Counter,w))
        h=Counter({j:max(c[j] for c in counts) for j in range(3)})
        for row,c in zip(w,counts):
            row.extend(sorted((h-c).elements()))
            assert Counter(row)==h
        for i,j in permutations(range(len(w)),2):
            assert max(a-b for a,b in zip(w[i],w[j]))==1+int(i<n and j in adj[i])
        stats['anchor' if anchor else 'original']=sum(h.values())
    assert stats['anchor']-stats['original']==min(deg)+1
    return stats

if __name__=='__main__':
    result={}
    for B in (2,3):
        exact=direct(B)
        assert exact==via_load(B)
        result[B]=dict(Counter(exact.values()))
    print(json.dumps(dict(three_labels=result,construction_lengths=[construction(n) for n in (35,70,140,280)]),indent=2))
