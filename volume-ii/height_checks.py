"""Independent arithmetic checks for the examples in Chapters 66–75."""
from itertools import combinations,product
from fractions import Fraction as Q
from math import gcd,log,comb,isclose,prod

def det(M):
    if not M:return 1
    return sum((-1)**i*a*det([row[:i]+row[i+1:] for row in M[1:]]) for i,a in enumerate(M[0]) if a)

def minors(M,k):
    for I in combinations(range(len(M)),k):
        for J in combinations(range(len(M[0])),k):
            yield det([[M[i][j] for j in J] for i in I])
def normal(M):
    return [(-1)**(len(M)-i)*a for i,a in enumerate(minors(M,len(M)))]
def gcds(M):
    return [gcd(*minors(M,k)) for k in range(1,min(len(M),len(M[0]))+1)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sq(a):return dot(a,a)
def gram(R):return [[dot(a,b) for b in R] for a in R]
def P(M):
    a,b,c,d=normal(M)
    return abs(a*d-b*c)

pts=[(0,0),(2,0),(0,2),(2,2),(1,0)]
for turn in (0,1):
    R=[[1,x,y,x*y] for x,y in ([(x-y,x+y) for x,y in pts] if turn else pts)]
    z=[(-1)**i*det(R[:i]+R[i+1:]) for i in range(5)]
    assert z==[[-8,-8,0,0,16],[8,-8,-8,8,0]][turn]
    assert gcds(R)==[1,1,2,8]
    assert sq(z)==[384,256][turn] and not any(dot(col,z) for col in zip(*R))
for R,h in [([[1,1,0],[1,7,12]],324),([[1,1,0],[1,7,12],[2,8,12]],972)]:
    assert sq(list(minors(R,2)))==h and gcd(*minors(R,2))==6

def K(p,q):return sum(x*log(x/y) for x,y in zip(p,q))
def H(p):return -sum(x*log(x) for x in p)
u=[.5,.5]
assert round(K(u,[.75,.25]),6)==.143841
assert round(K([.75,.25],u),6)==.130812
p=[3/8,1/8,1/4,1/4];q=[1/8,1/8,3/8,3/8];m=[1/4]*4
assert isclose(K(p,q),K(p,m)+K(m,q))
assert [round(z,6) for z in [K(p,m),K(m,q),K(p,q)]]==[.065406,.143841,.209247]
for t in (.01,.1,.2,.3,.45):
    assert isclose(K(u,[.5+t,.5-t]),-log(1-4*t*t)/2)
local=K(u,[2/3,1/3]);ordinary=K(u,[1/3,2/3])/2
assert isclose(local+log(2)/4+ordinary,log(3)/2-log(4/3))
for a,b in product(range(1,25),repeat=2):
    assert isclose(K(u,[a/(a+b),b/(a+b)]),log((a+b)/2)-log(a*b)/2,abs_tol=1e-12)
for t in (1,3):
    R=[[int(i==j) for i in range(8)] for j in range(1,7)]+[[t]+[0]*6+[-t]]
    assert sq(normal(R))==2*t*t and gcd(*normal(R))==t
    assert round(7*(2*t*t)**(1/7),3)=={1:7.729,3:10.578}[t]
for s in [-1,1]:
    R=[[int(i==j) for i in range(3)]+[s] for j in range(3)]
    assert P(R)==1+s and gcds(R)==[1,1,1] and det(gram(R))==4
    for groups in [[(0,1),(2,3)],[(0,2),(1,3)]]:
        A=[[r[i] for r in R for i in pair] for pair in groups]
        assert gcds(A)==[1,1] and gram(A)==[[2,s],[s,4]]
for a,b in product(range(1,13),repeat=2):
    R=[[a,0,0,1],[0,b,0,0],[0,0,1,0]]
    assert P(R)==a*b*b
    assert gcd(*normal(R))==b
    g=gcd(a,b)
    assert g**3*(b//g)**2*(a//g)==P(R)
    assert b**2*a==P(R)
for n in range(-80,81):
    assert (n//2)//3==n//6
    for r in range(1,10):
        k,b=divmod(n,r)
        assert sum([k]*(r-b)+[k+1]*b)==n
assert [6-1-2-2,1+2-2,-1+2,1-2+2]==[1]*4

def val(x,p):
    x=Q(x)
    assert x
    j=0
    while x.numerator%p==0:x/=p;j+=1
    while x.denominator%p==0:x*=p;j-=1
    return j
for p,B,C in [(2,1,1),(3,0,-2),(5,0,-2)]:
    for x,y in product(range(-9,10),repeat=2):
        if not (x or y):continue
        for d in (1,p):
            M=[[d*x+B*y,-Q(C*y,d)],[y,x]]
            z=det(M)
            assert z==d*x*x+B*x*y+Q(C*y*y,d)
            assert val(z,p)%2==int(d==p)
            assert B*B-4*d*Q(C,d)==B*B-4*C
for a,b,c in product(range(4),repeat=3):assert (b*b-4*a*c)%4 in (0,1)
for p in (2,3,5):
    for a,b in product(range(-9,10),repeat=2):
        k,r=divmod(2*(a+b),4)
        assert max(min(a+t,b-t) for t in range(-20,21))==k
        assert Q(p)**(a+b-2*k)==Q(p)**(r//2)
for n in range(4,241,4):
    h=n//4
    mass=Q(comb(n,h)*3**(n-h),4**n)
    assert Q(1,n+1)<=mass<=1
    assert isclose(log(comb(n,h))-n*H([.75,.25]),log(mass))
assert isclose(H([1/6,1/6,2/3]),log(3)-log(2)/3)
print('Part VIII checks passed for minors, entropy, cuts, valuation grids, pencils and repeated counts.')
