"""Chapter 52. Exhaustive small-field tests independent of the drawings."""
from itertools import product,combinations
from math import factorial

def pencil_rank_two(p):
    # Two independent slices span a plane. Search for two distinct
    # projective rank-one matrices contained in it, by outer products.
    rays=[(1,k) for k in range(p)]+[(0,1)]
    found=set()
    for (a,b),(c,d) in product(rays,repeat=2):
        u,v,w,z=[j%p for j in (a*c,a*d,b*c,b*d)]
        if u==z and (w+v)%p==0:
            found.add((u,v,w,z))
    return len(found)>=2

trials=0
for p in [2,3,5,7,11,13,17]:
    roots=[k for k in range(p) if (k*k+1)%p==0]
    assert len(roots)==(1 if p==2 else 2 if p%4==1 else 0)
    assert pencil_rank_two(p)==(p%4==1)
    if p%4==1:assert factorial((p-1)//2)%p in roots
    for x,y,a,b in product(range(p),repeat=4):
        s,t=(x*a-y*b)%p,(x*b+y*a)%p
        assert (x*a-y*b)%p==s and ((x+y)*(a+b)-x*a-y*b)%p==t
        if len(roots)==2:
            m=roots[0]
            P,R=(x+m*y)*(a+m*b),(x-m*y)*(a-m*b)
            assert (P+R)*pow(2,-1,p)%p==s
            assert (P-R)*pow(2*m,-1,p)%p==t
        trials+=1
    if p==2:continue
    squares={k*k%p for k in range(p)}
    for A,B,C in product(range(p),repeat=3):
        delta=(B*B-4*A*C)%p
        count=(C==0)+sum((A+B*m+C*m*m)%p==0 for m in range(p))
        expected=p+1 if not any((A,B,C)) else 1 if not delta else 2 if delta in squares else 0
        assert count==expected
assert factorial(8)%17==13 and factorial(6)%13==5
assert [(x,y) for x,y in [(1,t) for t in range(7)]+[(0,1)] if (x*x+3*x*y+4*y*y)%7==0]==[(1,4)]
print("Chapter 52 passed",trials,"input tests, projective rank tests and quadratic direction counts.")
