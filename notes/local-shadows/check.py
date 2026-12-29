"""Exact integer audit for Paper XCII. Python 3.10+ with assertions enabled."""
from itertools import product, combinations, permutations
from math import prod

def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)

def block(n,s):
    return ((n,)+s,)+tuple((1,)+tuple(si*(i==j) for i,si in enumerate(s)) for j in range(n-1))

def det(m):
    n=len(m)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
               *prod(m[i][j] for i,j in enumerate(p)) for p in permutations(range(n)))
def shadows(a):
    n=len(a)
    return tuple(abs(det([[a[i][j] for j in cols] for i in rows]))
                 for k in range(1,n+1) for rows in combinations(range(n),k)
                 for cols in combinations(range(n),k))
def decode(c,d):
    recovered=[]
    for _ in range(d):
        h=c[0]-sum(c[1:])
        assert h>0 and all(z>0 and z!=h for z in c[1:])
        recovered.append(tuple(1 if z>h else -1 for z in c[1:]))
        c=(h,)+tuple(abs(z-h) for z in c[1:])
    assert c==(len(c),)+(1,)*(len(c)-1)
    return tuple(reversed(recovered))

print('n,interfaces,localPatterns,histories,globalColumns,mod2,mod3,mod5,mod7,mod11,minDyadicBits,maxEntry')
for n,d in [(2,1),(2,4),(2,8),(2,12),(3,3),(3,6),(4,4),(5,3)]:
    words=list(product((-1,1),repeat=n-1))
    mats={s:block(n,s) for s in words}
    base=mats[words[-1]]
    patterns={shadows(a) for a in mats.values()}
    assert len(patterns)==1 and all(abs(det(a))==1 for a in mats.values())
    cols=set()
    for w in product(words,repeat=d):
        a=base
        for s in w:a=mul(mats[s],a)
        c=tuple(abs(row[0]) for row in a)
        assert decode(c,d)==w
        cols.add(c)
    count=1<<((n-1)*d)
    assert len(cols)==count
    def distinguish(q):return len({tuple(x%q for x in c) for c in cols})
    assert distinguish(2)==1
    maximum=max(max(c) for c in cols)
    k=next(k for k in range(1,maximum.bit_length()+1) if distinguish(2**k)==count)
    assert n*k>=(n-1)*d
    print(n,d,len(patterns),count,len(cols),*(distinguish(q) for q in [2,3,5,7,11]),k,maximum,sep=',')
