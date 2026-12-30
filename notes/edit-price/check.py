"""Python 3.10+. Independent column check using the standard CD basis."""
from itertools import product
from functools import cache

@cache
def mul(d, i, j):
    if d == 1:
        return 1
    h = d // 2
    # (a,b)(c,d) = (ac-conj(d)b, da+b conj(c))
    if i < h:
        return mul(h,i,j) if j < h else mul(h,j-h,i)
    if j < h:
        return mul(h,i-h,j) * (-1 if j else 1)
    return mul(h,j-h,i-h) * (1 if j == h else -1)

def trees(a,b):
    if b-a == 1:
        yield a
    for k in range(a+1,b):
        for l in trees(a,k):
            for r in trees(k,b):
                yield (l,r)

def edits(t, rotations):
    if isinstance(t,int):
        return
    l,r=t
    if not rotations:
        yield (r,l)
    if rotations and isinstance(l,tuple):
        yield (l[0],(l[1],r))
    if rotations and isinstance(r,tuple):
        yield ((l,r[0]),r[1])
    for a in edits(l,rotations):
        yield (a,r)
    for b in edits(r,rotations):
        yield (l,b)

def ev(t,x,d):
    if isinstance(t,int):
        return x[t],1
    i,a=ev(t[0],x,d)
    j,b=ev(t[1],x,d)
    return i^j,a*b*mul(d,i,j)

def check(d,n,t):
    menu=list(edits(t,False))+list(edits(t,True))
    assert len(menu)==2*n-3
    piv=[{} for _ in range(d)]
    for x in product(range(d),repeat=n):
        k,s=ev(t,x,d)
        if k==0:
            continue
        v=0
        for i,u in enumerate(menu):
            j,a=ev(u,x,d)
            assert j==k and abs(a-s) in (0,2)
            if a!=s:
                assert d>=4 and (d>=8 or i<n-1)
                v |= 1<<i
        # Divide differences by two, then reduce modulo two.
        while v:
            b=v.bit_length()
            if b not in piv[k]:
                piv[k][b]=v
                break
            v ^= piv[k][b]
    want=0 if d<4 else n-1 if d==4 else 2*n-3
    assert all(len(p)==want for p in piv[1:])
    return d**n

if __name__=='__main__':
    count=cols=0
    for d,m in [(2,5),(4,5),(8,5),(16,4),(32,3)]:
        for n in range(2,m+1):
            for t in trees(0,n):
                cols+=check(d,n,t)
                count+=1
    print(count,'tree/dimension pairs,',cols,'basis inputs')
