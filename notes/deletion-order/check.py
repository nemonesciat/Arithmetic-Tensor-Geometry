"""Reproduce the deletion identities. Python 3.10+, no external packages."""
from itertools import product, combinations
from collections import Counter
from functools import cache

def collision(f, D):
    return sum(v*v for v in Counter(y for i,y in enumerate(f) if i not in D).values())

count=0
for n in range(1,9):
    for f in product(range(3), repeat=n):
        c=collision(f,())
        a=[collision(f,(i,)) for i in range(n)]
        for i,v in enumerate(f):
            assert c-a[i]+1==2*f.count(v)
            for j in range(i):
                assert c-a[i]-a[j]+collision(f,(i,j))==2*(v==f[j])
        count+=1
print('ternary tables, lengths 1..8:',count)
for f in ('000111','000012','010101'):
    print(f,collision(f,()),[collision(f,(i,)) for i in range(6)],collision(f,(0,1)))
for n in range(1,9):
    for d in range(1<<n):
        rows={m:(-1)**m.bit_count() for m in range(1<<n) if m&d==m}
        for e in range(1<<n):
            assert sum(v for m,v in rows.items() if e&m==e)==rows[d]*(d==e)
print('spikes through 8 labels passed')
for n,s in [(3,1),(3,2),(3,4),(4,2)]:
    masks=range(1<<n)
    menu=[d for d in masks if 2**d.bit_count()<=2*s]
    seen=set()
    for k in range(s+1):
        for support in combinations(masks,k):
            for weights in product((1,2),repeat=k):
                sig=tuple(sum(w for m,w in zip(support,weights) if d&m==d) for d in menu)
                assert sig not in seen
                seen.add(sig)
    print('labels, sparsity, probes, distinct signatures:',n,s,len(menu),len(seen))

def matchings(V):
    if not V:
        yield frozenset()
        return
    for j in V[1:]:
        for p in matchings(tuple(x for x in V[1:] if x!=j)):
            yield p|{(V[0],j)}
@cache
def depth(pool):
    if len(pool)==1:return 0
    cuts=[frozenset(p for p in pool if e in p) for e in set().union(*pool)]
    return 1+min(max(depth(c),depth(pool-c)) for c in cuts if c!=pool)
for m in range(1,4):
    v=depth(frozenset(matchings(tuple(range(2*m)))))
    assert v==m*(m-1)
    print('pairs, minimax depth:',m,v)
