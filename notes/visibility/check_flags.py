"""Exact small checks for LXI. No external packages, no prime sampling."""
from itertools import product, combinations
from fractions import Fraction as F

def dot(x,y,q):
    return sum(a*b for a,b in zip(x,y)) % q

def points(q):
    return [v for v in product(range(q),repeat=3) if next((x for x in v if x),0)==1]

def cycles(s):
    left=set(s)
    assert left==set(range(len(s)))
    lengths=[]
    while left:
        x=next(iter(left))
        k=0
        while x in left:
            left.remove(x)
            x=s[x]
            k+=1
        lengths.append(k)
    return sorted(lengths)

V=points(2)
count=0
for a in product(V,repeat=3):
    b=list(zip(*a))
    x=[tuple(dot(row,v,2) for row in a) for v in V]
    if len(set(x))!=7 or (0,0,0) in x:
        continue
    # transpose has the same cycles as its inverse
    assert cycles([V.index(v) for v in x])==cycles([V.index(tuple(dot(row,v,2) for row in b)) for v in V])
    count+=1
assert count==168
print(count,'Fano symmetries')

for q in [2,3,5,7]:
    V=points(q)
    flags=[(c,l) for c in V for l in V if not dot(c,l,q)]
    pencil={c:{x for x in V if not dot(x,c,q)} for c in V}
    m=len(flags)
    hit=0
    for c,l in flags:
        k=0
        for d,h in flags:
            gap=len(pencil[l]&pencil[h])-len(pencil[c]&pencil[d])
            assert gap==q*((l==h)-(c==d))
            k+=bool(gap)
        assert k==2*q
        hit+=k
    print(q,m,hit,F(hit,m*m))
    if q!=2:
        continue
    # Exhaust all ordered samples on four vertices for all 64 schedules.
    edges=list(combinations(range(4),2))
    hist=[0]*64
    for sample in product(flags,repeat=4):
        hist[sum(1<<i for i,(a,b) in enumerate(edges)
                 if sum(x==y for x,y in zip(sample[a],sample[b]))==1)]+=1
    p=F(2*q,m)
    for mask in range(64):
        J=[edges[i] for i in range(6) if mask>>i&1]
        miss=F(sum(n for s,n in enumerate(hist) if not s&mask),m**4)
        e=len(J)
        cost=0
        while J:
            deg=[sum(v in j for j in J) for v in range(4)]
            v=min((v for v in range(4) if deg[v]),key=deg.__getitem__)
            cost+=deg[v]-1
            J.remove(next(j for j in J if v in j))
        assert abs(miss-(1-p)**e)<=cost*p*p
        if mask==63:
            print('K4 miss',miss)
