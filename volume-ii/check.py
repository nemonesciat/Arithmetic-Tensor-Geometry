"""Check examples using exact arithmetic and audit the reader PDF."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product,combinations
from pypdf import PdfReader
import re
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
def count(n,p):
    assert n
    k=0
    while n%p==0:
        n//=p;k+=1
    return k
def R(x,p=2):
    if not x:return F(0)
    return F(p)**(count(x.denominator,p)-count(x.numerator,p))
vals={F(n,d) for n in range(-15,16) for d in range(1,8)}
for p in (2,3,5,7):
    for x,y in product(vals,repeat=2):
        a,b=R(x,p),R(y,p)
        assert R(x*y,p)==a*b
        assert R(x+y,p)<=max(a,b)
        if a!=b:assert R(x+y,p)==max(a,b)
    assert R(p,p)==F(1,p)
assert [R(F(45,28),p) for p in [2,3,5,7]]==[4,F(1,9),F(1,5),7]
assert [R(x) for x in (12,48,49,24+40,24+56,4+60)]==[F(1,4),F(1,16),1,F(1,64),F(1,16),F(1,64)]
assert R(2*3,6)!=R(2,6)*R(3,6)
assert sorted([13,21,37],key=lambda v:R(v-5))==[37,21,13]
for k in range(1,41):
    assert R(sum(2**j for j in range(k))+1)==F(1,2**k)
    assert R(sum(4**j for j in range(k))+F(1,3))==F(1,4**k)
    for n in range(-128,129):
        assert (R(n-5)<=F(1,2**k))==((n-5)%2**k==0)
for n,expected in [(8,F(1,2)),(10,F(1,4))]:
    assert F(8,2**(n//2))==expected
for a in (1,16,256):
    assert F(a,16)*R(a)==F(1,16)
for a,b,c in combinations(range(32),3):
    x,y,z=sorted([R(a-b),R(a-c),R(b-c)])
    assert x<y==z
v=[7,1,3,5,2,2,0,8]
def project(v,k):
    return [sum(v[i//k*k:i//k*k+k])/F(k) for i in range(len(v))]
w=project(v,2)
assert project(w,2)==w and project(w,4)==project(v,4)==project(project(v,4),2)
assert [sum(a*a for a in row) for row in (v,w,[a-b for a,b in zip(v,w)])]==[156,104,52]
assert [(2*pow(5,-1,2**k))%2**k for k in range(1,7)]==[0,2,2,10,26,26]
x=1
for k in range(3,81):
    m=2**(k+1)
    if (x*x-17)%m:x+=2**(k-1)
    assert (x*x-17)%m==0 and x%4==1
    if k==7:assert x==105
for n in range(15):
    a=sum(2**(j*j) for j in range(n+1))
    assert a*4**n<2**((n+1)**2)
for a,b in product(range(16),repeat=2):
    x,y=F(2*b-a,3),F(2*a-b,3)
    assert x+2*y==a and 2*x+y==b
    assert max(R(x),R(y))==max(R(a),R(b))
def board_image(matrix,m):
    a,b,c,d=matrix
    return {((a*x+b*y)%m,(c*x+d*y)%m) for x,y in product(range(m),repeat=2)}
boards=0
for matrix in product(range(4),repeat=4):
    a,b,c,d=matrix
    D=a*d-b*c
    if not D:continue
    for prime in (2,3,5):
        r=min(count(t,prime) for t in matrix if t)
        s=count(D,prime)-r
        for k in range(1,4 if prime==2 else 3):
            m=prime**k
            fraction=F(len(board_image(matrix,m)),m*m)
            assert fraction==F(1,prime**(min(k,r)+min(k,s)))
            if k>=s:assert fraction==R(D,prime)
            boards+=1
for matrix,expected in [((6,2,2,6),[1,2,4]),((1,1,1,3),[2,8,32]),((1,0,0,4),[2,4,16]),((2,0,0,2),[1,4,16])]:
    assert [len(board_image(matrix,m)) for m in (2,4,8)]==expected
assert {(x,y) for x,y in product(range(16),repeat=2) if ((x+y)%16,(x+3*y)%16)==(7,3)}=={(1,6),(9,14)}
for q in (F(-12,5),F(15,2),F(72),F(-3),F(-10),F(4096)):
    assert abs(q)*R(q,2)*R(q,3)*R(q,5)==1
assert [sum(min(k,sum(t)) for t in product(range(2),repeat=3)) for k in (1,2,3)]==[7,11,12]
print(boards,'finite board counts verified.')
from math import gcd,lcm,prod
def height(X):
    d=lcm(*(x.denominator for x in X))
    nums=[abs(int(x*d)) for x in X]
    return max(nums)//gcd(*nums)
def local(X,p):
    return max(R(a,p) if p else abs(a) for a in X)
places=[0,2,3,5,7,11,13,17,19,23,29,31]
directions=[(a,b) for a,b in product(range(-4,5),range(5)) if gcd(a,b)==1 and (b or a>0)]
assert [sum(height(X)<=k for X in directions) for k in (1,2,3)]==[4,8,16]
for X in directions+[(F(-6,5),F(9,10)),(F(5,6),F(-7,9))]:
    for q in (1,F(-10,3),F(7,8)):
        Z=tuple(q*x for x in X)
        assert height(X)==height(Z)==prod(local(Z,p) for p in places)
pairs=0
for X,Y in combinations(directions,2):
    det=X[0]*Y[1]-X[1]*Y[0]
    assert 0<abs(det)<=32
    H=height(X)*height(Y)
    assert height([a*b for a in X for b in Y])==H
    assert prod(F(local([det],p),local(X,p)*local(Y,p)) for p in places)==F(1,H)
    pairs+=1
assert [(-pow(5,-1,m))%m for m in (2,4,8,16,32)]==[1,3,3,3,19]
assert [height(X) for X in [(3,5),(3,-5),(6,0),(9,-5)]]==[5,5,1,9]
def minors(u,v):
    return [u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(3),2)]
assert minors([1,0,2],[0,1,3])==[1,3,-2]
assert minors([1,1,5],[1,-1,-1])==[-2,-6,4]
print(pairs,'pairs of directions checked for separation and tensor height.')
def areas(u,v):
    return tuple(u[i]*v[j]-u[j]*v[i] for i,j in combinations(range(len(u)),2))
def relation(p):
    a,b,c,d,e,f=p
    return a*f-b*e+c*d
def rebuild(p,i,j):
    # Read oriented minors in either column order, then restore the pivot scale.
    a=dict(zip(combinations(range(4),2),p))
    def entry(r,s):
        if r==s:return 0
        return a[r,s] if r<s else -a[s,r]
    return ([entry(k,j) for k in range(4)],
            [F(entry(i,k),entry(i,j)) for k in range(4)])
assert areas((1,0,2,1),(0,1,3,-1))==(1,3,-1,-2,-1,-5)
assert areas((2,3,0,-1),(0,0,1,2))==(0,2,4,3,6,1)
assert areas((2,0,6,-2),(0,1,2,-1))==(2,4,-2,-6,2,-2)
assert areas((1,2,0,3),(0,0,1,2))==(0,1,2,2,4,-3)
assert relation((1,0,0,0,0,1))==1
assert [relation((1,3,-1,-2,-1,t)) for t in [-5,-4,-3]]==[0,1,2]
count_frames=0
for u,v in product(product(range(-1,2),repeat=4),repeat=2):
    p=areas(u,v)
    assert relation(p)==0
    assert sum(a*a for a in p)==sum(a*a for a in u)*sum(b*b for b in v)-sum(a*b for a,b in zip(u,v))**2
    r=areas([a+b for a,b in zip(u,v)],[a-b for a,b in zip(u,v)])
    assert r==tuple(-2*x for x in p)
    if any(p):assert height(r)==height(p)
    count_frames+=1
hits=[0]*6
for p in product(range(-2,3),repeat=6):
    if not any(p) or relation(p):continue
    for idx,(i,j) in enumerate(combinations(range(4),2)):
        if p[idx]:
            assert areas(*rebuild(p,i,j))==p
            hits[idx]+=1
assert min(hits)>0
print(count_frames,'frames tested. Reconstructions by pivot:',hits)
def inner(a,b):
    return sum(x*y for x,y in zip(a,b))
def lengths(a,b):
    return inner(a,a),inner(b,b)
def area_sq(a,b):
    return sum(x*x for x in areas(a,b))
def short_pair(a,b):
    while True:
        if inner(a,a)>inner(b,b):a,b=b,a
        t=F(inner(a,b),inner(a,a))
        if abs(t)<=F(1,2):return a,b
        old=inner(b,b)
        b=tuple(y-round(t)*x for x,y in zip(a,b))
        assert inner(b,b)<old
U,V,W=(1,0,2),(0,1,3),(100,1,203)
assert lengths(*short_pair(U,W))==(3,5)
assert [inner(U,U)*inner(v,v) for v in (W,V,(-1,1,1))]==[256050,50,15]
assert [inner(z,z) for z in [(1,1,5),V,(-1,1,1)]]==[27,10,3]
for u,v,expected in [(U,V,(3,5)),((1,0,0,0),(0,3,4,0),(1,25)),
                     ((1,0,2,0),(0,1,0,2),(5,5)),((1,-1,0),(1,0,-1),(2,2)),
                     ((1,1,-1),(3,-2,0),(3,13)),((2,1,0),(7,4,1),(2,3))]:
    assert gcd(*areas(u,v))==1
    assert lengths(*short_pair(u,v))==expected
assert areas((2,1,0),(1,3,5))==(5,10,5)
assert areas((2,1,0),(-1,0,1))==(1,2,1)
assert areas((1,0,2),(1,3,11))==(3,9,-6)
basis_checks=0
for u,v in combinations(product(range(-2,3),repeat=3),2):
    if gcd(*areas(u,v))!=1:continue
    a,b=short_pair(u,v)
    x,y=lengths(a,b);D=area_sq(u,v)
    assert D==area_sq(a,b) and D<=x*y and 3*x*y<=4*D
    assert x<=y and 2*abs(inner(a,b))<=x
    for m,n in product(range(-4,5),repeat=2):
        if m or n:assert m*m*x+2*m*n*inner(a,b)+n*n*y>=(y if n else x)
    basis_checks+=1
print(basis_checks,'primitive frames checked for reduction, area and length bounds.')
# Chapter 8. Test complementary views with rectangular blocks of both shapes.
def minor8(rows, cols):
    if not rows:
        return 1
    return sum((-1)**i * rows[0][j] * minor8(rows[1:],cols[:i]+cols[i+1:])
               for i,j in enumerate(cols))

def check_views8(A,B):
    k,n=len(A),len(A[0])
    assert all(sum(x*y for x,y in zip(a,b))==0 for a in A for b in B)
    signed=[]
    for I in combinations(range(n),k):
        J=tuple(j for j in range(n) if j not in I)
        sign=(-1)**sum(i>j for i in I for j in J)
        p,q=minor8(A,I),minor8(B,J)
        assert q==sign*p
        signed.append(p)
    return signed

from itertools import product as cartesian8
cases8=0
for k,r in [(1,3),(2,2),(2,3),(3,2),(3,1)]:
    for entries in cartesian8((-1,0,1),repeat=k*r):
        A=[[int(i==j) for j in range(k)]+list(entries[i*r:(i+1)*r]) for i in range(k)]
        B=[[-entries[i*r+j] for i in range(k)]+[int(t==j) for t in range(r)] for j in range(r)]
        check_views8(A,B)
        cases8+=1
A=[[1,0,2,1],[0,1,-1,3]]
B=[[-2,1,1,0],[-1,-3,0,1]]
assert check_views8(A,B)==[1,-1,3,-2,-1,7]
assert check_views8(B,A)==[7,1,-2,3,1,1]
assert [[-s,t,x,-y] for x,y,s,t in A]==[B[0],[-v for v in B[1]]]
print(cases8,'pairs of complementary spaces verified.')

# Chapter 9. Exhaust short solutions, then check the primitive volumes and
# the distinction between independent vectors and a lattice basis.
from itertools import combinations as choose9
def dot9(a,b):
    return sum(x*y for x,y in zip(a,b))

for m in range(1,6):
    rows=[[1,-1,0,0],[0,1,-1,0],[-m,-m,-m,1]]
    coeff=[1,1,1,3*m]
    assert all(dot9(v,coeff)==0 for v in rows)
    gram=[[dot9(a,b) for b in rows] for a in rows]
    shadows=[minor8(rows,I) for I in choose9(range(4),3)]
    assert shadows==[-3*m,1,-1,1]
    assert minor8(gram,(0,1,2))==sum(t*t for t in shadows)==3+9*m*m
    bound=3*m*m+1
    candidates=[]
    side=range(-int(bound**.5),int(bound**.5)+1)
    for x,y,w in cartesian8(side,repeat=3):
        v=(x,y,-x-y-3*m*w,w)
        norm=dot9(v,v)
        if 0<norm<=bound:
            candidates.append((norm,w))
    assert min(candidates)[0]==2
    assert candidates.count((2,0))==6
    assert min(n for n,w in candidates if w)==bound
for r in (4,5):
    steps=[[2*int(i==j) for j in range(r)] for i in range(r)]
    assert minor8(steps,tuple(range(r)))==2**r
    assert minor8(steps[:-1]+[[1]*r],tuple(range(r)))==2**(r-1)
    odd=[v for v in cartesian8(range(-2,3),repeat=r) if all(a%2 for a in v)]
    assert min(dot9(v,v) for v in odd)==r
print('Chapter 9 lattice layers, Gram volumes and parity examples verified.')

# Chapter 10. Check the worked examples, signs and strict inequalities.
def outer10(x,y):
    return tuple(a*b for a in x for b in y)

for h in range(-12,13):
    left=outer10((1,0),(1,-h))
    right=outer10((h,1),(0,1))
    assert tuple(x+y for x,y in zip(left,right))==(1,0,0,1)
    assert dot9(left,left)==dot9(right,right)==1+h*h
    assert dot9(left,right)==-h*h
u,v=(1,-1,0,0),(0,1,-1,0)
for sign,expected in [(-1,6),(1,10)]:
    z=tuple(a+sign*b for a,b in zip(outer10(u,u),outer10(v,v)))
    assert dot9(z,z)==expected
z=outer10((8,3),(3,-2,0))
assert dot9(z,z)==949
for p,slope in [(3,1),(5,2)]:
    residues=list(cartesian8(range(p),repeat=2))
    original={(t,t*slope%p) for t in range(p)}
    perp={v for v in residues if all(dot9(u,v)%p==0 for u in original)}
    assert perp==({(0,0),(1,2),(2,1)} if p==3 else original)

# Exact counts by squared length. Convolve the one-coordinate series by
# repeated squaring, discarding only degrees above the cutoff.
def ball10(n,limit):
    if n==1:
        counts=[0]*(limit+1)
        counts[0]=1
        j=1
        while j*j<=limit:
            counts[j*j]=2
            j+=1
        return counts
    assert n>1 and n%2==0
    half=ball10(n//2,limit)
    active=[(i,v) for i,v in enumerate(half) if v]
    counts=[0]*(limit+1)
    for i,a in active:
        for j,b in active:
            if i+j>limit or j>i:break
            counts[i+j]+=a*b*(1 if i==j else 2)
    return counts
assert ball10(2,4)==[1,4,4,0,4]
assert ball10(4,4)==[1,8,24,32,24]
assert 47*32==1504<39**2<47**2
assert 8*13**2<38*6**2 and 2*38**4<47**4
assert 1400*1700>1504**2==2262016
# The full high-dimensional audit is optional to keep the usual PDF check fast.
import os
if os.environ.get('CHECK_TENSOR_COUNT')=='1':
    count=sum(ball10(1024,1504))-1
    assert count*6**1024<=2**1504*13**1024
    assert count<38**512 and 2*count<47**512+1
    print('Exact 1024-dimensional count verified,',len(str(count)),'digits.')
print('Chapter 10 tensor examples, dual tests and counting estimates verified.')

# Chapter 11. Compare the pair bound using exact integers.
assert 47**2*1024==1504**2
assert 2*1504**1042>1505**1042 and 2*1504**1043<1505**1043
assert 2*1504**1504<1505**1504
def order11(n):
    return 3**(n//2)*2**(n%2)
assert order11(2)**3 < order11(3)**2
assert all(order11(m+n)<=order11(m)*order11(n) for m in range(40) for n in range(40))
print('Chapter 11 pair savings and block orders verified.')

# Chapter 12. Test all addresses and the deceptive five-term device.
from itertools import product as tuples12
from fractions import Fraction as Q12
for i,j,k in tuples12(range(5),repeat=3):
    score=sum((i==t)*(j==t)*(k==t) for t in range(5))
    assert score==int(i==j==k)
    altered=score+int((i,j,k)==(0,1,0))
    if j==k:assert altered==int(i==j)
for n in (1,2,3):
    words=list(tuples12(range(5),repeat=n))
    assert len(words)==5**n and sum(2 not in word for word in words)==4**n
for prime in (2,3,5,7):
    for x,y in tuples12(range(prime),repeat=2):
        assert ((y*0-x*x)%prime==0)==(x==0)
        assert ((y*y-x*x)%prime==0)==(y in (x,(-x)%prime))
for t in (Q12(1,100),Q12(1,10000),Q12(-1,7)):
    for i,j,k in tuples12(range(2),repeat=3):
        m=i+j+k
        assert (t**m-int(m==0))/t==(0,1,t,t*t)[m]
assert sum([Q12(4,5)]+[Q12(-1,5)]*4)==0
print('Chapter 12 lamp probes, grouped addresses, slice determinants and errors verified.')

# Chapter 13. Compute every reading from the two pure terms.
from fractions import Fraction as F13
from itertools import product as product13
from math import prod as multiply13
def sample13(t,bits):
    return multiply13(t if b else 1 for b in bits)
def centered13(t,bits):
    return (sample13(t,bits)-sample13(-t,bits))/(2*t)
for t in map(F13,('1/100','-1/10','1','2','3','2/3')):
    errors=[]
    for bits in product13((0,1),repeat=3):
        target=int(sum(bits)==1)
        errors.append((sample13(t,bits)-sample13(F13(0),bits))/t-target)
        assert centered13(t,bits)==target+t*t*int(sum(bits)==3)
    assert sum(e*e for e in errors)==3*t*t+t**4
for n in range(1,10):
    nodes=[F13(i*i) for i in range(1,n+2)]
    weights=[multiply13(v/(v-s) for v in nodes if v!=s) for s in nodes]
    for k in range(n+1):
        assert sum(w*s**k for w,s in zip(weights,nodes))==int(k==0)
    if n==2:
        assert weights==[F13(15,10),F13(-6,10),F13(1,10)]
        assert sum(w*y for w,y in zip(weights,(6,33,158)))==5
    if n<=4:
        # Test every address of the grouped product over the rationals.
        trials=[[centered13(F13(i),b) for b in product13((0,1),repeat=3)] for i in range(1,n+2)]
        for address in product13(range(8),repeat=n):
            exact=sum(w*multiply13(row[j] for j in address) for row,w in zip(trials,weights))
            assert exact==int(all(j in (1,2,4) for j in address))
    assert ((n+1)*2**n < 3**n)==(n>=4)
    assert F13(4,9)**n*F13(1,4)**n*9**n==1
print('Chapter 13 errors, interpolation, all addresses through four rounds and product formula verified.')

# Chapter 14. Verify the local-to-global formula and the grid thresholds.
from fractions import Fraction as F14
from math import gcd, lcm, prod
def local14(x,p):
    if not x:return F14(0)
    a,b=abs(x.numerator),x.denominator
    v=F14(1)
    while a%p==0:
        v/=p
        a//=p
    while b%p==0:
        v*=p
        b//=p
    return v
def grid14(E):
    D=lcm(*(x.denominator for x in E))
    A=[int(D*x) for x in E]
    g=gcd(*A)
    B=[a//g for a in A]
    primes=(2,3,5,7,11,13,17)
    readings=[max(local14(x,p) for x in E) for p in primes]
    assert prod(x for x in readings if x>1)==D
    assert prod(x for x in readings if x<1)==F14(1,g)
    assert sum(x*x for x in E)*prod(readings)**2==sum(b*b for b in B)
    assert sum(b*b for b in B)>=sum(b!=0 for b in B)
    return D,g,max(map(abs,B)),sum(b*b for b in B)
for a in range(-8,9):
    for b in range(1,12):
        for c in range(1,11):
            grid14([F14(a,b),F14(c,12),F14(0)])
assert grid14([F14(2,15),F14(3,10)])==(30,1,9,97)
assert grid14([F14(3,14),F14(5,21)])==(42,1,10,181)
u=F14(4,9)
assert grid14([u]*6+[u*u])==(81,4,9,502)
for tolerance,first,square in [(50,201,225),(100,401,441)]:
    assert next(d for d in range(1,500,2) if 4*tolerance<=d)==first
    assert next(b*b for b in range(1,30,2) if 4*tolerance<=b*b)==square
for D,p,q,step in [(30,2,2,8),(60,3,2,27)]:
    assert all((local14(F14(a,D),p)<=F14(1,p**q))==(a%step==0) for a in range(-200,201))
print('Chapter 14 prime readings, grid spacings, support bounds and error denominators verified.')

# Chapters 15 and 16. Check nearest centers, small binary rank costs,
# and the independent product counts by explicit enumeration.
from itertools import product as cartesian
from math import comb
def step15(e,m):
    return min(e%m,(-e)%m)
for m in range(2,13):
    for e in range(-32,33):
        assert step15(e,m)==min(abs(e-m*k) for k in range(-33,34))
        for f in range(-12,13):
            assert step15(e+f,m)<=step15(e,m)+step15(f,m)
assert sum(step15(e,4)**2 for e in [3,6,-5,2])==10
assert sum(step15(e,8)**2 for e in [-13,-12,-11])==34
assert sum(step15(e,12)**2 for e in [11,14,-6])==41
for size in range(1,4):
    target=sum(1<<(j*size+j) for j in range(size))
    pieces={sum(((a>>i)&(b>>j)&1)<<(i*size+j) for i,j in cartesian(range(size),repeat=2))
            for a,b in cartesian(range(2**size),repeat=2)}
    boards={0}
    for r in range(size+1):
        assert min((target^v).bit_count() for v in boards)==size-r
        boards={v^p for v in boards for p in pieces}
for q in (1,2,3,4):
    assert sum(x**q for x in (3,4,6,8))==(1+2**q)*(3**q+4**q)
for n in range(1,8):
    ks=[w.count(2) for w in cartesian(range(3),repeat=n) if 2 in w]
    for m,a in cartesian((4,8),range(1,6)):
        total=sum(step15(a**k,m)**2 for k in ks)
        assert total==sum(comb(n,k)*2**(n-k)*step15(a**k,m)**2 for k in range(1,n+1))
        if m==4 and a%2:assert total==3**n-2**n
        if m==4 and a==2:assert total==4*n*2**(n-1)
        if m==8 and a==2:assert total==2*n*n*2**n
assert 4**2-3**2==7>16//4
print('Split costs, binary boards, norm products and repeated errors through seven rounds verified.')

# Chapter 17. Use all basis inputs to test each of the 64 coefficients.
from itertools import product as tuples17
from seven import products17
def rows17(a,b,c,d,e,f,g,h):
    return [(a+d)*(e+h),(c+d)*e,a*(f-h),d*(g-e),(a+b)*h,(c-a)*(e+f),(b-d)*(g+h)]
for i,j in tuples17(range(4),repeat=2):
    x=[int(t==i) for t in range(4)]
    y=[int(t==j) for t in range(4)]
    z=dict.fromkeys('PQRS',0)
    for (_,_,destinations),v in zip(products17,rows17(*x,*y)):
        for dest in destinations.split(', '):
            z[dest[-1]]+=-v if dest.startswith('-') else v
    assert list(z.values())==[int(i%2==j//2 and k==2*(i//2)+j%2) for k in range(4)]
for a,b,e,g in tuples17(range(-2,3),repeat=4):
    assert rows17(a,b,0,0,e,-e,g,0)==[a*e,0,-a*e,0,0,0,b*g]
    for L,M,N in [(0,0,1),(3,-2,4),(-1,4,0)]:
        c,d,f,h=1,-2,g,-e
        P,Q,R,S=a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h
        assert a*(e+L*f)+b*(g+L*h)-L*Q==P
        assert c*(e+L*f)+d*(g+L*h)-M*Q-L*(S-N*Q)==R-(M-L*N)*Q
for n in range(2,6):
    probes=[{((i,k),(k,j)) for i,j in tuples17(range(n),repeat=2)} for k in range(n)]
    assert len(set.union(*probes))==n**3
print('Chapter 17 basis tests, signed outputs, substitutions and disjoint probes verified.')

# Test all switch addresses, all two-board mixtures over small prime fields,
# and all multiples of p through three digits.
for p in (2,3,5,7,11):
    rows=[]
    for bits in tuples17((0,1),repeat=3):
        k=sum(bits)
        q=(p**k-int(k==0))//p
        assert q%p==int(k==1)
        rows.append(q)
    assert rows[0]*rows[5]-rows[1]*rows[4]==-1
    for x,y in tuples17(range(p),repeat=2):
        board=(y,x,x,0)
        assert ((board[0]*board[3]-board[1]*board[2])%p==0)==(x==0)
    for n in range(-p**3,p**3,p):
        assert (n//p)%p==(n%(p*p))//p
print('Reduction, slices and quotient digits verified.')
# Chapter 19. Start with unnormalized factors and recover all eight entries.
from math import gcd
for m in (4,8,9):
    units=[i for i in range(m) if gcd(i,m)==1]
    for x,y,z in tuples17(units,repeat=3):
        inv=pow(x*y*z,-1,m)
        for i,j,k in tuples17(range(m),repeat=3):
            original=list(tuples17((x,i),(y,j),(z,k)))
            t=[a*b*c%m for a,b,c in original]
            recovered=tuples17((t[0],t[4]),(1,t[2]*inv),(1,t[1]*inv))
            assert [a*b*c%m for a,b,c in recovered]==t
assert [(a*b*c-1)//3%3 for a,b,c in tuples17((1,4),(1,7),(1,4))]==[0,1,2,0,1,2,0,1]
for p in (2,3,5):
    for depth in (1,2,4):
        m=p**depth
        for a,b,c,u,v,w in tuples17(range(-2,3),repeat=6):
            delta=(a+m*u)*(b+m*v)*(c+m*w)-a*b*c
            assert (delta-m*(u*b*c+a*v*c+a*b*w))%(m*p)==0
assert [x*y*z%9 for x,y,z in tuples17((2,4),(1,3),(1,4))]==[2,8,6,6,4,7,3,3]
print('Chapter 19 pivot reconstruction and first changes verified.')
# Chapter 20: test root constraints independently of the constructions.
from fractions import Fraction as F20
def divisible20(x,m):
    return gcd(x.denominator,m)==1 and x.numerator%m==0
for p in (2,3,5,7):
    for k in range(1,9):
        m=p**k
        h=(k+1)//2
        cost=h+int(p==2 and k>1)
        if m<=10000:
            for r in range(m):
                s=(-r)%m
                if (r*s)%m==0:assert (r-s)%p**cost==0
        t=p**h
        r,s=(2,0) if p==2 and k==1 else (t,-t)
        for j in range(4):
            a,b=F20(r**j,r-s),F20(-s**j,r-s)
            assert divisible20(a+b-int(j==1),m)
            for x in (a,b):
                assert (x*p**cost).denominator%p
                if not j:assert (x*p**(cost-1)).denominator%p==0
for r,s in ((3,6),(4,-4),(2,0),(F20(4,17),F20(-4,17))):
    readings=[F20(r**j-s**j,r-s) for j in range(4)]
    assert readings==[0,1,r+s,r*r+r*s+s*s]
    for z in range(-4,5):
        a,b,c,d=readings
        assert (b-z*a)*(d-z*c)-(c-z*b)**2==-(z-r)*(z-s)
print('Chapter 20 root bounds, clearing costs and board determinants verified.')
# Chapter 21. Recover heights from primitive integer coordinates.
from math import lcm
def height21(xs):
    den=lcm(*(v.denominator for v in xs))
    ints=[abs(int(den*v)) for v in xs]
    return max(ints)//gcd(*ints)
def pieces21(r,s):
    return [[F20(t**sum(j),gap) for j in tuples17(range(2),repeat=3)]
            for t,gap in [(r,r-s),(s,s-r)]]
def test21(r,s,N,E):
    X,Y=pieces21(r,s)
    total=[a+b for a,b in zip(X,Y)]
    errors=[v-int(sum(j)==1) for v,j in zip(total,tuples17(range(2),repeat=3))]
    assert max(map(abs,errors))<=E and all(divisible20(v,N) for v in errors)
    assert height21(X)*height21(Y)>=(N/(4*E))**3
    return height21(X),height21(Y),height21(total)
for a,b,N,E in [(4,17,16,F20(1,16)),(4,101,16,F20(1,16)),(12,61,72,F20(1,25))]:
    assert test21(F20(a,b),F20(-a,b),N,E)==(b**3,b**3,b*b)
assert test21(F20(16,257),0,16,F20(1,16))[:2]==(16974593,1)
for n in range(4,65):
    t=F20(n,n*n+1)
    u=F20(n*n,n**4+1)
    assert test21(t,-t,n*n,F20(1,n*n))[:2]==((n*n+1)**3,)*2
    assert test21(u,0,n*n,F20(1,n*n))[:2]==((n**4+1)**3,1)
for signs in tuples17((-1,1),repeat=8):
    a,b,c,d,e,f,g,h=[t+F20(s,16) for t,s in zip((0,1,1,0,1,0,0,0),signs)]
    det=a*d-b*c
    assert abs(det)>=F20(7,8)
    assert abs((e*h-f*g)/det)<=F20(2,16)
    assert abs((-e*d-a*h+f*c+b*g)/det)<=F20(4,16)
print('Chapter 21 primitive heights, joint accuracy tests and coefficient estimates verified.')
# Chapter 22. Leibniz expansion with integer arithmetic, including singular inputs.
from itertools import permutations
def det22(M):
    n=len(M)
    total=0
    for perm in permutations(range(n)):
        term=1
        for i,j in enumerate(perm):
            term*=M[i][j]*(-1)**sum(k>j for k in perm[:i])
        total+=term
    return total
def left22(a,b,c,d,m):
    return [[((a,b),(c,d))[i%2][j%2] if i//2==j//2 else 0
             for j in range(2*m)] for i in range(2*m)]
for a,b,c,d in tuples17(range(-2,3),repeat=4):
    assert det22(left22(a,b,c,d,2))==(a*d-b*c)**2
    if a*d!=b*c:
        weights=(a+d,c+d,a,d,a+b,c-a,b-d)
        assert sum(x!=0 for x in weights)>=4
        for p in (2,3,5):
            if (a*d-b*c)%p:assert sum(x%p!=0 for x in weights)>=4
assert det22(left22(0,2,1,0,3))==-8
for m in (3,9):
    for a,d,count in ((1,9,9 if m==3 else 81),(3,3,1 if m==3 else 81)):
        outputs=[(a*e%m,d*g%m,a*f%m,d*h%m) for e,g,f,h in tuples17(range(m),repeat=4)]
        assert len(set(outputs))==count and outputs.count((0,0,0,0))==m**4//count
for e,f,g,h in tuples17(range(-2,3),repeat=4):
    v=rows17(1,-1,1,0,e,f,g,h)
    assert v==[e+h,e,f-h,0,0,0,-g-h]
    assert (v[0]+v[6],v[2],v[1],v[0]-v[1]+v[2])==(e-g,f-h,e,f)
print('Chapter 22 block determinants, modular images and active products verified.')
# Chapter 23: compare the actual routed products, minor expansion and dial polynomial.
from dial import read23,out23,groups23
from math import prod
minor23={}
for subset in combinations(range(7),4):
    minor23[subset]=det22([out23[i] for i in subset])*det22([read23[i] for i in subset])
weights23=[2,1,1,1,1,-1,-1]
assert {''.join(str(i+1) for i in S):v*prod(weights23[i] for i in S)
        for S,v in minor23.items() if v}=={s:k for k,L in groups23.items() for s in L}
for a,b,c,d in tuples17(range(-2,3),repeat=4):
    m=[a+d,c+d,a,d,a+b,c-a,b-d]
    assert sum(v*prod(m[i] for i in S) for S,v in minor23.items())==(a*d-b*c)**2
    for j in range(4):
        e,g,f,h=[int(k==j) for k in range(4)]
        assert rows17(a,b,c,d,e,f,g,h)==[m[i]*read23[i][j] for i in range(7)]
for t,u in tuples17((0,F20(1,2),F20(3,4),1,2,4),repeat=2):
    m=[2*t,1,1,1,1,-1,-u]
    B=[[sum(out23[i][r]*m[i]*read23[i][j] for i in range(7)) for j in range(4)] for r in range(4)]
    assert det22(B)==2*t*u+2*t-2*u-1
    if u==1:
        assert all(B[r][j]==int(r==j)+2*(t-1)*int(r in (0,3) and j in (0,3))
                   for r,j in tuples17(range(4),repeat=2))
for p,roots in [(2,[]),(3,[0]),(5,[2]),(7,[6]),(13,[4])]:
    assert [t for t in range(p) if (4*t-3)%p==0]==roots
print('Chapter 23: all 35 groups, 625 left inputs, two dials and five primes verified.')
# Chapter 24. Compare the signed area maps before and after composition.
from areas import compound, swap
from math import gcd
def multiply24(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def divisors24(a):
    return [gcd(*(det22([[a[i][j] for j in J] for i in I])
                 for I in combinations(range(4),k) for J in combinations(range(4),k)))
            for k in range(1,5)]
def diag24(v):
    return [[x*int(i==j) for j in range(len(v))] for i,x in enumerate(v)]
assert det22(swap)==1 and compound(swap)[5][0]==1 and compound(swap)[3][2]==-1
assert multiply24(compound(swap),compound(swap))==diag24([1]*6)
for v in tuples17(range(-2,3),repeat=4):
    A=left22(*v,2)
    C=compound(A)
    assert C==compound([[-x for x in row] for row in A])
    assert compound(multiply24(A,swap))==multiply24(C,compound(swap))
    assert compound(multiply24(swap,A))==multiply24(compound(swap),C)
    assert (compound(diag24(v))==diag24([1]*6))==(v in ((1,)*4,(-1,)*4))
for d in [4,6,10]:
    A=left22(1,2,2,d,2)
    assert divisors24(A)==[1,1,d-4,(d-4)**2]
    assert [r[1] for r in compound(A)]==[0,1,2,2,4,0]
C=compound(left22(1,2,2,6,2))
assert [r[4] for r in C]==[0,4,12,12,36,0]
assert C[2][0]-C[2][3]==-4
assert [[v%2 for v in r] for r in C]==diag24([0,1,0,0,0,0])
assert compound(diag24([1,1,0,0]))==compound(diag24([2,F20(1,2),0,0]))
assert det22(compound(diag24([1,1,1,4*F20(5,8)-3])))==F20(-1,8)
assert divisors24(diag24([1,1,1,4]))==[1,1,1,4]
print('Chapter 24: signed minors, 625 composition cases, dial and determinantal divisors verified.')
# Chapter 25. Use the minors independently of the row reductions.
from math import prod as product25
def smith25(a):
    values=[1]
    for k in range(1,min(len(a),len(a[0]))+1):
        g=gcd(*(det22([[a[i][j] for j in J] for i in I])
                for I in combinations(range(len(a)),k)
                for J in combinations(range(len(a[0])),k)))
        if g==0:break
        assert g%values[-1]==0
        values.append(g)
    result=[v//u for u,v in zip(values,values[1:])]
    assert all(v%u==0 for u,v in zip(result,result[1:]))
    return result
for a,b,c,d in tuples17(range(-3,4),repeat=4):
    t=smith25([[a,b],[c,d]])
    assert t==smith25([[c-2*a,d-2*b],[-a,-b]])
    assert t==smith25([[a+b,b],[c+d,d]])
    assert not t or t[0]==gcd(a,b,c,d)
    if len(t)==2:assert product25(t)==abs(a*d-b*c)
assert smith25([[1,2],[2,6]])==[1,2]
assert smith25([[2,4,6],[0,6,12]])==[2,6]
assert smith25(left22(1,2,2,6,2))==[1,1,2,2]
for a,b in [([4,6],[2,12]),([6,10],[2,30]),([6,10,15],[1,30,30]),
            ([1,3,2,6],[1,1,6,6]),([1,6,4,24],[1,2,12,24])]:
    assert smith25(diag24(a))==b
for x,y in [(-3,4),(5,8)]:
    v=y//2-x;u=x-2*v
    assert (u+2*v,2*u+6*v)==(x,y)
for t in range(-10,11):
    assert multiply24([[2,4,6],[0,6,12]],[[2+t],[1-2*t],[t]])==[[8],[6]]
def kernel25(a,m):
    return sum(all(sum(v*w for v,w in zip(row,x))%m==0 for row in a)
               for x in tuples17(range(m),repeat=len(a[0])))
assert [kernel25(diag24(x),4) for x in [[1,2,8],[1,4,4]]]==[8,16]
sample25=[[1,2,0],[1,8,6],[0,6,30]]
assert smith25(sample25)==[1,6,24]
assert [kernel25(sample25,m) for m in (1,2,4,8,16,3,9)]==[1,4,8,16,16,9,9]
assert [kernel25([[8]],m) for m in (2,4,8,16,32)]==[2,4,8,8,8]
print('Chapter 25: 2,401 integer matrices, tensor steps and direct modular counts verified.')
# Chapter 26. Verify the digit rule against exhaustive lifting, including singular roots.
def children26(f,a,m,p):
    return [a+m*t for t in range(p) if f(a+m*t)%(m*p)==0]
for p in (2,3,5,7):
    for k in (1,2,3):
        m=p**k
        for b in (1,2,3):
            for a in range(m):
                if (a*a-b)%m:continue
                q=(a*a-b)//m
                assert children26(lambda x:x*x-b,a,m,p)==[a+m*t for t in range(p) if (q+2*a*t)%p==0]
for m in [8,16,32,64,128,256]:
    roots=[a for a in range(m) if (a*a-1)%m==0]
    assert roots==[1,m//2-1,m//2+1,m-1]
    assert [len(children26(lambda x:x*x-1,a,m,2)) for a in roots]==[2,0,0,2]
for a,m,c in [(3,7,10),(10,49,108),(108,343,2166),(4,7,39),(39,49,235)]:
    assert children26(lambda x:x*x-2,a,m,7)==[c]
def pairs26(a,b,m,S,P):
    return [(x,y) for x in range(a,5*m,m) for y in range(b,5*m,m)
            if (x+y-S)%(5*m)==0 and (x*y-P)%(5*m)==0]
assert pairs26(1,2,5,8,17)==[(11,22)]
assert pairs26(11,22,25,8,17)==[(61,72)]
assert not pairs26(1,1,5,2,6)
assert [len(pairs26(a,b,25,2,1)) for a,b in pairs26(1,1,5,2,1)]==[5,0,0,0,0]
assert sum((x+y*z-2)%9==0 for x,y,z in tuples17((1,4,7),repeat=3))==9
from collections import Counter
changes26=Counter()
for i,j,k,l in tuples17(range(5),repeat=4):
    u=(i,j);v=(k,l)
    delta=tuple(((a+5*s)*(b+5*t)-a*b)//5%5 for a,s in zip((1,2),u) for b,t in zip((1,3),v))
    A,B,C,D=delta
    assert (2*B+3*C-6*A-D)%5==0
    changes26[delta]+=1
    assert (delta==(1,0,0,4))==((j,k,l)==((3+2*i)%5,(1-i)%5,(-3*i)%5))
assert len(changes26)==125 and set(changes26.values())=={5}
assert (0,0,0,1) not in changes26
print('Chapter 26: lifting trees, Jacobian corrections and 625 tensor digit choices verified.')

# Chapter 27: reconstruct all derivative columns from the actual integer map.
from recipe import terms, coords, labels, cols, trace27, growth27
def evaluate27(data):
    return [sum(x[i]*y[j]*z[k] for x,y,z in data) for i,j,k in coords]
base27=evaluate27(terms)
assert {labels[i]:x for i,x in enumerate(base27) if x}==dict.fromkeys(
    'aeP bgP ceR dgR afQ bhQ cfS dhS'.split(),1)
for n,c in enumerate(cols):
    data=[[list(v) for v in z] for z in terms]
    data[n//12][n%12//4][n%4]+=2
    assert [(x-y)%4 for x,y in zip(evaluate27(data),base27)]==[2*((c>>i)&1) for i in range(64)]
    assert c.bit_count() in (2,4)
    assert not any(c>>labels.index(t)&1 for t in ['bfR','cgQ'])
assert trace27()[0]==[10,20,30,40,49,57,61]
home27=1<<labels.index('aeR')
known27=home27
assert list(map(len,growth27()))==[1,3,5,7,5,8,10,12,10]
for level in growth27():
    new27=0
    for move,t in level:
        bit=1<<labels.index(t)
        assert cols[move-1]&~known27==bit and not new27&bit
        new27|=bit
    known27|=new27
assert known27.bit_count()==62
def moves27(*nums):
    v=0
    for n in nums:v^=cols[n-1]
    return {s for i,s in enumerate(labels) if v>>i&1}
unsigned27=evaluate27([[[abs(t) for t in v] for v in z] for z in terms])
errors27={labels[i] for i,x in enumerate(unsigned27) if x==2}
assert len(errors27)==12 and errors27==moves27(24,32,41,57,61,76)
assert moves27(10)=={'aeR','ahR','deR','dhR'}
assert moves27(61,65)=={'afS','ceS'}
assert moves27(12,13,24,36,61,65)=={'aeR','dhS'}
assert moves27(13,29)=={'aeR','aeQ'} and not moves27(1,4,5,8)
assert (home27|(1<<labels.index('aeQ'))) not in cols
print('Chapter 27: all 84 columns, 61 growth steps, twelve sign errors and workshop moves verified.')

# Chapter 28. Build the changed readings by evaluating them on unit inputs.
from recipe import insert27
def mm28(X,Y):
    a,b,c,d=X
    e,f,g,h=Y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def sandwich28(a,b,c):
    return mm28(mm28(a,b),c)
def inverse28(A,n):
    a,b,c,d=A
    k=pow(a*d-b*c,-1,n)
    return tuple(k*v%n for v in (d,-b,-c,a))
def flip28(A):
    a,b,c,d=A
    return a,c,b,d
def transform28(data,m,bits,n):
    # Matrices in ordinary row order. The right reading and output use column order.
    A,B,C=[(1+m*bits[j],m*bits[j+1],m*bits[j+2],1) for j in (14,17,20)]
    ai,bi,ci=[inverse28(x,n) for x in (A,B,C)]
    def read(v,x,y):
        return [sum(z*t for z,t in zip(v,sandwich28(x,E,y))) for E in diag24([1]*4)]
    result=[]
    for j,(x,y,w) in enumerate(data):
        s,t=1+m*bits[2*j],1+m*bits[2*j+1]
        X=read(x,ai,B)
        Y=flip28(read(flip28(y),bi,C))
        W=flip28(sandwich28(A,flip28(w),ci))
        result.append([[a*b%n for a in row] for row,b in [(X,s),(Y,t),(W,pow(s*t,-1,n))]])
    return result
def mask28(old,new,m):
    values=[(b-a)%(2*m) for T,U in zip(old,new) for V,W in zip(T,U) for a,b in zip(V,W)]
    assert len(values)==84 and set(values)<={0,m}
    return sum((v//m)<<j for j,v in enumerate(values))
def correct28(data,n):
    return all((x-y)%n==0 for x,y in zip(evaluate27(data),base27))
basis28={}
motions28=[]
for b28 in diag24([1]*23):
    data28=transform28(terms,2,b28,64)
    assert correct28(data28,64)
    motion28=mask28(terms,data28,2)
    assert not moves27(*(i+1 for i in range(84) if motion28>>i&1))
    motions28.append(motion28)
    insert27(motion28,basis28)
assert len(basis28)==23
from functools import reduce as reduce28
from operator import xor as xor28
def linear28(bits):
    return reduce28(xor28,(v for v,b in zip(motions28,bits) if b),0)
for flags28 in tuples17((0,1),repeat=9):
    bits28=(0,)*14+flags28
    d28=transform28(terms,2,bits28,64)
    assert correct28(d28,64) and mask28(terms,d28,2)==linear28(bits28)
d28=terms
for j28 in range(1,9):
    bits28=tuple(((j28+2)*i+i//3+j28//2)%2 for i in range(23))
    new28=transform28(d28,2**j28,bits28,4096)
    assert correct28(new28,4096) and mask28(d28,new28,2**j28)==linear28(bits28)
    d28=new28
assert [pow(3,-1,n) for n in (4,8,16)]==[3,3,11]
assert 19*27%32==1 and 2**46==70368744177664
print('Chapter 28: 23 independent kernel motions, 512 basis choices and eight successive lifts verified.')

# Chapter 29. Enumerate the action directly and compare to the orbit proof.
import orbits as orb
def collection29(rows):
    return tuple(sorted(rows))
def reconstruct29(rows):
    for i,j,k in coords:
        a=sum(D[(0,2,1,3)[i]]*E[j]*W[(0,2,1,3)[k]] for D,E,W in rows)%2
        assert a==base27[16*i+4*j+k]
assert len(orb.GL)==6
assert [tuple(map(orb.tag,r)) for r in orb.base[1:]]==[
    ('wu','uv','vw'),('uv','vw','wu'),('vu','uw','wv'),
    ('wv','vu','uw'),('uw','wv','vu'),('vw','wu','uv')]
assert orb.cost(orb.base)==(5,5,8)
assert orb.cost(orb.act((orb.I,orb.T,orb.I)))==(7,7,8)
assert orb.act(((1,1,1,0),)*3)[1]==orb.base[6]
ordered29=set()
orbits29=Counter()
for g29 in tuples17(orb.GL,repeat=3):
    r29=orb.act(g29)
    reconstruct29(r29)
    ordered29.add(r29)
    q29=collection29(r29)
    orbits29[q29]+=1
    assert (q29==collection29(orb.base))==(len(set(g29))==1)
    D,E,W=r29[0]
    assert orb.mul(W,orb.mul(E,D))==orb.I
    assert collection29(orb.act((orb.I,D,orb.mul(E,D))))==q29
    heavy29=[next(i for i,(x,y) in enumerate([(1,0),(0,1),(1,1)]) if
                (a*x+b*y)%2==(c*x+d*y)%2==1) for a,b,c,d in g29]
    assert sum(orb.cost(r29))==18+2*sum(t!=heavy29[i-1] for i,t in enumerate(heavy29))
assert len(ordered29)==216 and len(orbits29)==36 and set(orbits29.values())=={6}
assert Counter(sum(orb.cost(q)) for q in orbits29)=={18:4,22:24,24:8}
assert 216*2**23==1811939328 and 36*5040==181440
print('Chapter 29: 216 transformed recipes, 36 collections, normalization and all direct costs verified.')

from fractions import Fraction as Qgeo
for n in range(1,101):
    t=Qgeo(1,n)
    for x,y in ((1,0),(0,1),(2,1)):
        assert (t*(x/t+y),y)==(x+t*y,y)
        assert (t*y,0)==(x+t*y-x,y-y)
assert Qgeo(9,8)*8*Qgeo(1,9)==12*Qgeo(1,4)*Qgeo(1,3)==1
print("Interlude: 100 rational conjugations and both product formulas checked.")
from boundary import recipe30, winning
from itertools import product as triples30
for i,j,k in triples30(range(4),repeat=3):
    expected=int((i&1)+(j&1)+(k&1)==1 and (i>>1)+(j>>1)+(k>>1)==1)
    assert sum(w*v[i]*v[j]*v[k] for v,w in recipe30)==expected
    assert expected==int(('abcd'[i]+'abcd'[j]+'abcd'[k]) in {winning(s,t) for s,t in triples30(range(3),repeat=2)})
assert [v[0]-v[1]-v[3] for v,w in recipe30]==[0,-2,-1,0,0,2,2]
for n30 in range(1,101):
    t30=Qgeo(1,n30)
    for bits30 in triples30(range(2),repeat=3):
        k30=sum(bits30)
        assert (t30**k30-(-t30)**k30)/(2*t30)==int(k30==1)+t30**2*int(k30==3)
    for x30,y30 in triples30(range(-2,3),repeat=2):
        assert y30*t30**2*y30-x30*x30==-x30**2+t30**2*y30**2
assert [3**16,7**8,17*2**16]==[43046721,5764801,1114112]
print('Chapter 30: 100 degeneration settings, 64 coefficients and the four surviving readings checked.')
# Chapter 31. Exponentiate the two bounds and clear roots exactly.
from math import gcd as gcd31
def local31(s,p):
    size=1
    while s%p==0:
        s//=p
        size*=p
    return Qgeo(1,size)
def losses31(a,b):
    answer=Qgeo(1)
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        answer*=2/(local31(a,p)+local31(b,p))
    return answer
assert losses31(1,3)==Qgeo(3,2) and losses31(1,9)==Qgeo(9,5)
assert losses31(6,6)==6
count31=0
for a,b,c,d in triples30(range(-4,5),repeat=4):
    delta31=abs(a*d-b*c)
    if not delta31:continue
    s=gcd31(a,b,c,d)
    assert 1<=losses31(s,delta31//s)**2<=delta31<=Qgeo(a*a+b*b+c*c+d*d,2)
    count31+=1
print('Chapter 31: exact Smith loss and norm inequalities for',count31,'full-rank matrices.')
# Chapter 32. Two consecutive four-entry boards, each in row order.
def det32(u):
    return u[0]*u[3]-u[1]*u[2]
def mix32(a,u,b,v):
    return tuple(a*s+b*t for s,t in zip(u,v))
def quadratic32(t):
    u,v=t[:4],t[4:]
    a,c=det32(u),det32(v)
    return a,det32(mix32(1,u,1,v))-a-c,c
def delta32(t):
    a,b,c=quadratic32(t)
    return b*b-4*a*c
def move32(t,A,B,C):
    def board(u):
        a,b,c,d=u
        return tuple(i*(a*k+b*l)+j*(c*k+d*l)
                     for i,j in (A[:2],A[2:]) for k,l in (B[:2],B[2:]))
    u,v=board(t[:4]),board(t[4:])
    return mix32(C[0],u,C[1],v)+mix32(C[2],u,C[3],v)
I32=(1,0,0,1)
R32=(0,-1,1,0)
S32=(Qgeo(1,2),0,0,2)
D32=(1,0,0,0,0,0,0,1)
W32=(0,1,1,0,1,0,0,0)
assert delta32(D32)==1 and delta32(W32)==0
assert move32(W32,S32,S32,S32)==tuple(Qgeo(x,2) for x in W32)
assert move32((0,1,1,0,0,0,0,1),R32,R32,I32)==(0,-1,-1,0,1,0,0,0)
def prepare32(t):
    # The same singular direction as the proof. Complete it by a rational
    # determinant-one row instead of normalizing with a square root.
    a,b,c=quadratic32(t)
    C=(0,-1,1,0) if not a else (1,0,Qgeo(-b,2*a),1)
    assert det32(C)==1
    t=move32(t,I32,I32,C)
    if not any(t[4:]):return t
    if not any(t[4:6]):t=move32(t,R32,I32,I32)
    if not t[4]:t=move32(t,I32,R32,I32)
    h,j,k,l=t[4:]
    t=move32(t,(1,0,-Qgeo(k,h),1),(1,0,-Qgeo(j,h),1),I32)
    assert not any(t[i] for i in (3,5,6,7))
    return t
count32=0
for t32 in triples30((-1,0,1),repeat=8):
    val32=delta32(t32)
    assert 4*abs(val32)<=sum(i*i for i in t32)**2
    for g32 in [((1,2,0,1),R32,(1,0,-1,1)),((2,1,1,2),(1,2,3,4),(0,1,2,-1))]:
        assert delta32(move32(t32,*g32))==val32*(det32(g32[0])*det32(g32[1])*det32(g32[2]))**2
    if val32==0:
        prepared32=prepare32(t32)
        scaled32=move32(prepared32,S32,S32,S32) if any(prepared32[4:]) else move32(prepared32,I32,I32,S32)
        assert sum(i*i for i in scaled32)*4<=sum(i*i for i in prepared32)
        count32+=1
for n32 in (1,2,4,9):
    h32=Qgeo(1,n32)
    B32=(1,1,h32,-h32)
    A32=(1/(2*h32),-1/(2*h32),Qgeo(1,2),Qgeo(1,2))
    assert move32(D32,A32,B32,B32)==W32[:-1]+(h32**2,)
    if n32==2:
        corrected32=(1,-1,h32,h32)
        assert det32(corrected32)==det32(A32)==1
        assert move32(D32,A32,corrected32,corrected32)==W32[:-1]+(h32**2,)
print('Chapter 32: 6561 arrays checked,',count32,'null-cone constructions and four exact paths verified.')
# Chapter 33. Hold each switch fixed in turn. The stored index is k,i,j.
def gram33(t,bit):
    u=[x for i,x in enumerate(t) if not i&bit]
    v=[x for i,x in enumerate(t) if i&bit]
    return sum(x*x for x in u),sum(x*y for x,y in zip(u,v)),sum(y*y for y in v)
def balanced33(t):
    return all(a==c and b==0 for a,b,c in [gram33(t,q) for q in (2,1,4)])
def normsq33(t):
    return sum(x*x for x in t)
def shorten33(t):
    for slot,q in enumerate((2,1,4)):
        a,b,c=gram33(t,q)
        if a==c and b==0:continue
        moves=[I32]*3
        if b:
            # Subtract the projection from the first slice using an SL shear.
            moves[slot]=(1,-Qgeo(b,c),0,1)
        else:
            # For entries in {-1,0,1}, a,c are integers from 0 through 4.
            r=Qgeo(16,17) if a>c else Qgeo(17,16)
            moves[slot]=(r,0,0,1/r)
        assert det32(moves[slot])==1
        return move32(t,*moves)
    raise ValueError('No improving direction')
turn33=(3,-4,4,3)  # five times a rational rotation
balanced_count33=0
for t33 in triples30((-1,0,1),repeat=8):
    for bit33 in (2,1,4):
        a33,b33,c33=gram33(t33,bit33)
        assert a33+c33==normsq33(t33) and a33*c33>=b33*b33
    if not balanced33(t33):
        assert normsq33(shorten33(t33))<normsq33(t33)
        continue
    balanced_count33+=1
    z33=move32(t33,turn33,turn33,turn33)
    assert balanced33(z33) and normsq33(z33)==5**6*normsq33(t33)
    for a33,b33,c33 in triples30((1,2,3),repeat=3):
        g33=[(m,0,0,Qgeo(1,m)) for m in (a33,b33,c33)]
        y33=move32(z33,*g33)
        assert normsq33(y33)>=normsq33(z33)
        if normsq33(y33)==normsq33(z33):assert y33==z33
assert balanced33(D32) and not balanced33(W32)
four33=(4,0,0,1,0,1,1,0)
assert normsq33(four33)==19 and delta32(four33)==16
# Multiply each slot's squeeze by sqrt(2) to stay in integer coordinates.
fixed33=move32(four33,*[(1,0,0,2)]*3)
assert balanced33(fixed33) and normsq33(fixed33)==8*2**3
assert 3*Qgeo(3,2)+7*Qgeo(2,3)==Qgeo(55,6)==Qgeo(25,6)+5
print('Chapter 33: 6561 arrays,',balanced_count33,'balanced including zero. Strict reductions checked on all others.')
# Chapter 34. Track actual squared weights squared again to avoid radicals.
from scaling import history34
actual34 = [F(1)]*3
fib34 = [1,1]
for step34,(w34,q34) in enumerate(history34(120)):
    assert q34 == w34[0]*w34[1]*w34[2]
    assert actual34 == [F(x*x,q34) for x in w34]
    if step34:
        assert w34[(step34-1)%3] == fib34[-1]
        assert sum(w34)==2*fib34[-1]
        assert F(sum(w34)**2,q34) <= F(8,9)*previous34
    if step34==7:assert F(sum(w34)**2,q34)==F(136,273)
    previous34 = F(sum(w34)**2,q34)
    j34=step34%3
    u234=F(w34[j34],sum(w34)-w34[j34])
    assert u234<=F(1,2)
    actual34=[x/u234 if j==j34 else x*u234 for j,x in enumerate(actual34)]
    fib34.append(sum(fib34[-2:]))
print('Chapter 34: checked 120 cyclic squeezes, Fibonacci weights, scale and contraction.')
# Infinitesimal action. Check both derivatives by centered differences of quadratics.
for x,y,z,w in product(range(-2,3),repeat=4):
    a,b,c=x*x+y*y,x*z+y*w,z*z+w*w
    assert (a-c)**2+4*b*b==(a+c)**2-4*(a*c-b*b)
    for r,s,q,h in product(range(-1,2),repeat=4):
        dx,dy,dz,dw=r*x+s*z,r*y+s*w,q*x+h*z,q*y+h*w
        def read_motion(t):
            X,Y,Z,W=x+t*dx,y+t*dy,z+t*dz,w+t*dw
            return X*W-Y*Z,X*X+Y*Y+Z*Z+W*W
        plus,minus=read_motion(1),read_motion(-1)
        assert plus[0]-minus[0]==2*(r+h)*(x*w-y*z)
        if r+h==0:
            assert plus[1]-minus[1]==4*(r*(a-c)+(s+q)*b)
print('Interlude: 50,625 area derivatives and 16,875 traceless Gram slopes checked.')
# Chapter 35. Gram gaps, exact equality and the opening calculation.
def grams35(t):
    return [gram33(t,bit) for bit in (2,1,4)]
# Page 756. fixed33 is the balanced array multiplied by sqrt(8).
assert grams35(four33)==[(17,0,2)]*3
assert grams35(fixed33)==[(32,0,32)]*3
assert delta32(fixed33)==8**2*delta32(four33)==32**2
assert delta32(tuple(2*x for x in four33))==16*delta32(four33)
opening35=(1,1,1,2,-1,2,-1,1)
assert grams35(opening35)==[(7,6,7),(4,0,10),(7,2,7)]
assert quadratic32(opening35)==(1,-2,1)
# The two signs of sqrt(13) give the same Gram data. Check by substitution
# at a formal variable z and remove its odd part, using z^2 = 13.
def second35(z):
    return grams35((2,3,0,z,-2,3,0,-z))
def reduce35(x,y,c):
    assert x==y
    return c+13*(x-c)
assert [tuple(reduce35(*v) for v in zip(*g)) for g in zip(second35(1),second35(-1),second35(0))]==[(26,0,26),(8,0,44),(26,-8,26)]
assert delta32((1,0,0,1,0,-1,1,0))==-4
for t35 in triples30((-1,0,1),repeat=8):
    total35=normsq33(t35)
    assert (total35**2==4*abs(delta32(t35)))==balanced33(t35)
    for a35,b35,c35 in grams35(t35):
        gap35=(a35-c35)**2+4*b35*b35
        left35=4*(a35*c35-b35*b35)
        assert gap35+left35==total35**2
        assert 4*abs(delta32(t35))<=left35
        assert (2*total35**2-gap35)**2>=4*total35**2*left35
print('Chapter 35: 19,683 switch checks and 6,561 discriminant equality tests.')
# Chapter 36. Columns are boards, in the order 11,12,21,22.
def normal36(boards):
    def minor(i):
        (a,b,c),(d,e,f),(g,h,k)=[v[:i]+v[i+1:] for v in boards]
        return a*(e*k-f*h)-b*(d*k-f*g)+c*(d*h-e*g)
    return tuple((-1)**(i+1)*minor(i) for i in range(4))
def model36(h):
    return ((1,0,0,h),(0,1,0,0),(0,0,1,0))
for h36 in [0,1,-1,2,F(1,54)]:
    assert normal36(model36(h36))==(-h36,0,0,1)
    assert det32(normal36(model36(h36)))==-h36
assert normal36(((2,0,0,3),*model36(0)[1:]))==(-3,0,0,2)
for entries36 in product((0,1),repeat=12):
    boards36=tuple(entries36[i:i+4] for i in (0,4,8))
    n36=normal36(boards36)
    p36=det32(n36)
    assert all(sum(x*y for x,y in zip(n36,v))==0 for v in boards36)
    assert 54*abs(p36)<=27*sum(x*x for x in n36)<=sum(x*x for x in entries36)**3
    u36,v36,w36=boards36
    assert normal36((tuple(x-3*y for x,y in zip(u36,w36)),v36,w36))==n36
    row36=tuple((a+2*c,b+2*d,c,d) for a,b,c,d in boards36)
    col36=tuple((a-3*b,b,c-3*d,d) for a,b,c,d in boards36)
    a36,b36,c36,d36=n36
    assert normal36(row36)==(a36,b36,c36-2*a36,d36-2*b36)
    assert normal36(col36)==(a36,b36+3*a36,c36,d36+3*c36)
    assert det32(normal36(row36))==det32(normal36(col36))==p36
print('Chapter 36: signed normals, three slot actions and volume bound on 4,096 binary tensors.')
# Chapter 37. Four binary slots, last digit varying fastest.
from certificates import example37
def readings37(t):
    d=det22([t[k:k+4] for k in range(0,16,4)])
    h=sum((-1)**i.bit_count()*t[i]*t[15-i] for i in range(8))
    return d,h,sum(x*x for x in t)
def shear37(t,bit,k):
    return tuple(x+k*t[i-bit] if i&bit else x for i,x in enumerate(t))
start37=sum(example37,())
assert readings37(start37)==(2,3,8)
assert readings37(start37[:-1]+(-2,))==(-2,-1,8)
assert readings37((1,)+(0,)*14+(1,))==(0,1,2)
assert readings37(tuple(int(i%5==0) for i in range(15))+(-1,))==(-1,0,4)
assert readings37(tuple(F(x,3) for x in start37))==(F(2,81),F(1,3),F(8,9))
# Row multipliers commute with the fourth-slot shear. Use their squares
# for the norm and their pair products (all one) for H and the determinant.
post37=shear37(start37,1,F(-2,3))
assert readings37(post37)[:2]==(2,3)
sq37=(2,1,1,F(1,2))
assert all(sq37[i]*sq37[3-i]==1 for i in range(4))
assert sum(x*x*sq37[i//4] for i,x in enumerate(post37))==F(20,3)
for t37 in product((0,1),repeat=16):
    d37,h37,s37=readings37(t37)
    assert s37*s37>=16*abs(d37) and s37>=2*abs(h37)
    if s37<=3 or s37>=13:
        for bit37 in (1,2,4,8):
            assert readings37(shear37(t37,bit37,-2))[:2]==(d37,h37)
print('Chapter 37: both bounds on 65,536 binary arrays, four-slot shear tests and exact 20/3 witness.')
# Chapter 38. Collect monomials by sorted tuple of entry indices.
from collections import Counter
from math import prod
from pairings import MATCH38
def polynomial38(word):
    out=Counter()
    for bits in product((0,1),repeat=8):
        rows=[0]*4
        for slot,code in enumerate(word):
            for k,(i,j) in enumerate(MATCH38[code]):
                v=bits[2*slot+k]
                rows[i]=2*rows[i]+v
                rows[j]=2*rows[j]+1-v
        out[tuple(sorted(rows))]+=(-1)**sum(bits)
    return out
for bits38 in product((0,1),repeat=4):
    a38,b38,c38=[prod(bits38[j]-bits38[i] for i,j in pairs) for pairs in MATCH38.values()]
    assert c38==b38-a38
x38,y38=polynomial38('ABAB'),polynomial38('ABBA')
diff38=x38.copy()
diff38.subtract(y38)
expected38=Counter()
for perm38 in permutations(range(4)):
    inv38=sum(a>b for i,a in enumerate(perm38) for b in perm38[i+1:])
    expected38[tuple(4*i+j for i,j in enumerate(perm38))]=12*(-1)**inv38
assert {k:v for k,v in diff38.items() if v}==dict(expected38)
for word38 in product('ABC',repeat=4):
    p38=polynomial38(word38)
    assert all(1 not in indices or not all(start37[i] for i in indices) for indices in p38)
    if ''.join(word38) in ('AAAA','ABAB','ABBA'):
        assert sum(v*prod(start37[i] for i in indices) for indices,v in p38.items())=={'AAAA':36,'ABAB':34,'ABBA':10}[''.join(word38)]
for s38 in (F(1),F(1,2),F(1,4),F(1,8)):
    factors38=(s38,1/s38)
    assert sum(v*v*sq37[i//4]*(factors38[(i>>2)&1]/factors38[i&1])**2 for i,v in enumerate(start37))==6+2*s38**4
print('Chapter 38: all 81 four-copy wirings and the 12D identity checked coefficient by coefficient.')
# Chapter 39. Exact shares, supporting directions and whole-copy constraints.
def vector39(addr):
    return tuple(1 if digit=='1' else -1 for digit in addr)
def balanced39(support,masses):
    return all(sum(x*m for x,m in zip(col,masses))==0 for col in zip(*map(vector39,support)))
def exponents39(support,u):
    return [sum(x*y for x,y in zip(vector39(a),u)) for a in support]
assert exponents39(('211','121','112'),(F(1,3),)*3)==[F(1,3)]*3
assert exponents39(('211','111','112'),(2,-1,3))==[0,4,-2]
pyramid39=('1111','1212','2121','2222','1112')
assert exponents39(pyramid39,(0,1,0,-1))==[0,0,0,0,2]
assert balanced39(pyramid39,(2,1,1,2,0))
assert balanced39(('111','122','212','221'),(1,1,1,1))
six39=('1111','1222','2122','2212','2221')
assert balanced39(six39,(2,1,1,1,1))
for m39 in product(range(6),repeat=5):
    if 0<sum(m39)<6:assert not balanced39(six39,m39)
assert exponents39(('11','12','22'),(1,-1))==[0,2,0]
print('Chapter 39: exact separating directions, balancing shares and six-copy minimum checked.')

# Chapter 40. Rational comparisons of rates before unit normalization.
w40=('211','121','112')
assert exponents39(w40,(2,2,1))==[1,1,3]
assert exponents39(w40+('111',),(1,1,1))==[1,1,1,3]
assert exponents39(('111','122','212'),(1,1,-1))==[1,1,1]
assert exponents39(('11','12','22'),(2,1))==[3,1,-3]
for tick40,a40,b40 in [(6,25,16),(7,25,32)]:
    assert F(100,4**tick40)/F(1,2**tick40)==F(a40,b40)
for k40 in product(range(-8,9),repeat=3):
    m40=min(exponents39(w40,k40))
    if m40>0:
        q40=sum(t*t for t in k40)
        assert 3*m40*m40<=q40
        assert (3*m40*m40==q40)==(len(set(k40))==1)
print('Chapter 40: switch budgets, crossing times and 4,913 integer directions checked.')
for a,b,c,d,u in product(range(-3,4),repeat=5):
    D=a*d-b*c
    S=a*a+b*b+c*c+d*d
    assert S+2*D==(a+d)**2+(b-c)**2
    assert S-2*D==(a-d)**2+(b+c)**2
    assert a*(d+u*b)-b*(c+u*a)==D
    if u:
        x=a+u*b
        y=b-F(x,u)
        assert (x+u*y,y)==(u*b,-F(a,u))
print('Chapter 41: both square identities, shear and paired moves checked.')
from math import prod
for m42,N42 in enumerate((1,2,5,14),1):
    legal42=[w for w in product((1,2),repeat=2*m42) if w.count(1)==m42 and all(w[:j].count(1)*2>=j for j in range(1,len(w)+1))]
    assert len(legal42)==N42
    for v in legal42:
        stack=[];pairs=[]
        for j,b in enumerate(v):
            if b==1:stack.append(j)
            else:pairs.append((stack.pop(),j))
        assert all(prod(w[b]-w[a] for a,b in pairs)==int(v==w) for w in legal42 if w<=v)
for x in product((-1,0,1),repeat=8):
    def entry42(i,j):
        return sum((-1)**(a+b)*x[4*a+2*b+i]*x[6-4*a-2*b+j] for a,b in product(range(2),repeat=2))
    a,b,c=entry42(0,0),entry42(0,1),entry42(1,1)
    w42=sum(entry42(i,j)*entry42(1-j,1-i)*(-1)**(i+j) for i,j in product(range(2),repeat=2))
    assert w42==2*(a*c-b*b) and 2*abs(w42)<=sum(t*t for t in x)**2
    if x==(1,0,0,0,0,0,0,1):assert w42==-2
print('Chapter 42: first words through eight seats and 6561 three-switch boards checked.')
lamps43=((1,1,1,1),(1,2,2,2),(2,1,2,2),(2,2,1,2),(2,2,2,1))
def ring43(v):
    return prod(lamps43[v[b]][k]-lamps43[v[a]][k] for k in range(4)
        for a,b in (((0,1),(2,3),(4,5)) if k<2 else ((0,5),(1,2),(3,4))))
live43={v:ring43(v) for v in product(range(5),repeat=6) if ring43(v)}
assert len(live43)==12 and set(live43.values())=={1}
assert all(sorted(v)==[0,0,1,2,3,4] for v in live43)
assert sum(z*prod((2,-1,3,1,1)[j] for j in v) for v,z in live43.items())==-144
for d43 in range(1,13):
    from itertools import combinations_with_replacement
    b43=[v for v in combinations_with_replacement(range(5),d43)
         if all(2*sum(lamps43[j][k]==1 for j in v)==d43 for k in range(4))]
    assert len(b43)==int(d43%6==0)
for n43 in range(3,21):
    weights43=[n43-2]+[1]*n43
    support43=[(1,)*n43]+[tuple(1 if i==j else 2 for i in range(n43)) for j in range(n43)]
    assert all(sum(x!=y for x,y in zip(v,w))>=2 for v,w in combinations(support43,2))
    assert all(sum(w for w,v in zip(weights43,support43) if v[i]==1)==n43-1 for i in range(n43))
print('Chapter 43: all 15625 ring assignments, counts through 12 and balance through 20 switches checked.')
for a,b,c,d in product(range(-4,5),repeat=4):
    assert (a*d-b*c)**2+(a*c+b*d)**2==(a*a+b*b)*(c*c+d*d)
    assert a**3-a*b+b*b-a*(a*a-b)==b*b
    assert a**3+a*a-a*b-b==(a+1)*(a*a-b)
tips44=[(4,0),(2,2),(1,4),(0,5)]
assert sum(all(x<a or y<b for a,b in tips44) for x in range(5) for y in range(6))==13
# Orient the six edges of K4 by copy order. An assignment determines
# a signed product and fixes the complementary digits on each head.
edges44=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]
terms44=[]
for bits44 in product((0,1),repeat=6):
    idx44=[0]*4
    for (u,v),z in zip(edges44,bits44):
        idx44[u]=2*idx44[u]+z
        idx44[v]=2*idx44[v]+1-z
    terms44.append(((-1)**sum(bits44),*idx44))
for t44 in product((-1,0,1),repeat=8):
    w44=sum(s*t44[a]*t44[b]*t44[c]*t44[d] for s,a,b,c,d in terms44)
    assert abs(w44)<=sum(t*t for t in t44)**2
print('Chapter 44: 6561 plane identities, staircase and 6561 K4 readings checked.')
from collections import Counter
from math import gcd, log2, comb
# Enumerate the free digit pairs of the six double edges. Opposite
# ends are forced by bit complement and reversing two wires preserves sign.
poly45=Counter()
for edge45 in product(range(4),repeat=6):
    ringidx=[]
    for k45 in range(6):
        left,right=3-edge45[k45-1],edge45[k45]
        ringidx.append(4*left+right if k45%2 else 4*right+left)
    poly45[tuple(sorted(ringidx))]+=prod((1,-1,-1,1)[x] for x in edge45)
assert gcd(*poly45.values())==2
assert poly45[0,0,7,11,13,14]==12 and poly45[0,0,0,15,15,15]==2
for d46 in range(2,501):
    assert (d46**3>27*(d46-1)**2)==(d46>=25)
for n47,v47 in [(10,781),(20,2735),(40,5762)]:
    t47=log2(1+3*2**(-n47/2))
    assert int(100*(1.5*n47-(3*n47*t47+1.5*log2(3))/(1-t47)))==v47
for a48,b48 in product(range(-8,9),repeat=2):
    assert (a48+b48)**2+(a48-b48)**2==2*(a48*a48+b48*b48)
    for r48 in range(1,9):
        group48=[comb(r48,j)*a48**(2*j)*b48**(2*(r48-j)) for j in range(r48+1)]
        assert sum(group48)==(a48*a48+b48*b48)**r48
        assert max(group48)<=sum(group48)<=(r48+1)*max(group48)
print('Part V: ring content, price threshold, two-error bounds, mixer and grouped powers checked.')
a48=[2,-3]
for i48 in range(64):
    a48.append(-3*a48[-1]-4*a48[-2])
assert a48[:6]==[2,-3,1,9,-31,57] and all(q%2 for q in a48[1:])
def spread48(x):
    for mask in [1,2,4]:
        x=[x[j^mask]-x[j] if j&mask else x[j]+x[j^mask] for j in range(8)]
    return x
assert spread48([1]+[0]*7)==[1]*8
for v48 in product((-1,0,1),repeat=8):
    x48=spread48(v48)
    x48[0]*=-1
    assert spread48(x48)==[8*q-2*sum(v48) for q in v48]
    assert sum(abs(q) for q in v48[1:])**2>=sum(q*q for q in v48[1:])
print('Chapter 48: checked mirror and sign choice on 6561 lists and parity through 65 turns.')
# Check both reading formats. The PDF uses the SVG data and numbered links.
# In Markdown the same tables and chapter destinations must remain available.
sources = {p.name:p.read_text('utf8') for p in sorted((root/'chapters').glob('*.md'))}
src = ''.join(sources.values())
assert '{pic(' not in src
for filename, chapter in sources.items():
    if not re.match(r'^\d\d-', filename):
        continue
    numbers = re.findall(r'^### Result (\d+[.]\d+) +(.+)$', chapter, re.M)
    numbers = [(num, title) for num, title in numbers if not title.startswith('continued    ')]
    assert numbers, filename
    for i, (number, title) in enumerate(numbers, 1):
        assert number == f'{int(filename[:2])}.{i}', (filename, number)
        assert title.strip() not in {'Derived here', 'Quoted', 'Worked example'}, title
before = dict(zip('ABCDE', (1, 1, 0, 0, -2)))
after = dict(zip('ABCDE', (1, -1, -1, 1, 0)))
for drawers in ('A B E', 'A B C', 'A B C E'):
    kept = sum(before[x]**2 for x in drawers.split())
    turned = sum(after[x]**2 for x in drawers.split())
    assert f'| {drawers} | {kept} of 6 | {turned} of 4 |' in src
assert 'figures/rows85change.svg' in sources['85-rate.md']
destinations = [name for name, body in sources.items() for _ in range(body.count('\n## '))]
chapter_links = re.findall(r'\[[Pp]ages? (\d+)(?:[–-]\d+)? \((?:interlude after )?Chapter (\d+)\)\]\(([^)]+\.md)\)',src)
for page, chapter_number, target_file in chapter_links:
    assert destinations[int(page)-5] == target_file and int(target_file[:2]) == int(chapter_number), (page,target_file)
table_names = set()
for figure, block in re.findall(r'\]\(figures/(\w+)\.svg\)\n\n((?:\| .+ \|\n)+)',src):
    rows = [[v.strip() for v in line.strip('|').split('|')] for line in block.splitlines()]
    assert all(len(row)==len(rows[0]) for row in rows) and set(rows[1])=={'---'}, figure
    cells = [v for row in rows[:1]+rows[2:] for v in row]
    vector = ET.parse(root/'chapters/figures'/(figure+'.svg'))
    assert cells == [' '.join(''.join(t.itertext()).split()) for t in vector.iter() if t.tag.endswith('text')], figure
    table_names.add(figure)
assert set('start27 middle27 end27 signs38 agree38 alternate38 order38 count38 split51 lists51 bill54 marks55 time55'.split()) <= table_names
print('Checked',len(table_names),'text tables and',len(chapter_links),'chapter links.')
import closing_checks
import field_checks
import trip_checks
import measurement_checks
import height_checks
import compression_checks
import interference_checks
import comparison_checks
import audit_checks
figs=set(re.findall(r'\]\(figures/([^)]+)\)',src))
assert len(figs)==1044 and figs=={p.name for p in (root/'chapters/figures').glob('*.svg')}
for name in figs:assert ET.parse(root/'chapters/figures'/name).getroot().tag.endswith('svg')
r=PdfReader(root/'Volume-II.pdf')
assert len(r.pages)==1683
idx={p.indirect_reference.idnum:n for n,p in enumerate(r.pages,1)}
internal=external=0
for n,page in enumerate(r.pages,1):
    assert (page.mediabox.width,page.mediabox.height)==(500,780),n
    text=page.extract_text()
    if n in [25, 42, 62, 83, 105, 135, 161, 184, 206, 230, 252, 273, 296, 316, 331, 336, 351, 374, 389, 405, 422, 440, 458, 478, 496, 518, 540, 564, 585, 610, 647, 674, 695, 717, 734, 747, 766, 786, 806, 826, 847, 867, 887, 908, 929, 952, 966, 982, 998, 1018, 1036, 1053, 1075, 1097, 1113, 1129, 1145, 1161, 1177, 1190, 1203, 1216, 1229, 1242, 1255, 1259, 1272, 1285, 1299, 1312, 1327, 1330, 1343, 1356, 1369, 1382, 1395, 1408, 1422, 1434, 1446, 1458, 1470, 1482, 1494, 1502, 1514, 1526, 1538, 1554, 1565, 1575, 1585, 1595, 1605, 1617, 1627, 1638, 1648, 1658, 1669, 1682]:assert "Notes and sources" in text,n
    assert not re.search(r'\^|\\n|\ufffd|\x00',text),(n,text)
    if 5<=n<15:assert '-adic' not in text.lower()
    if 5<=n<=1682:assert src.split('\n## ')[n-4].splitlines()[0] in text
    dest=[];boxes=[]
    for a in page.get('/Annots',[]):
        obj=a.get_object()
        boxes.append(obj['/Rect'])
        x,y,u,v=boxes[-1]
        assert 0<=x<u<=page.mediabox.width and 0<=y<v<=page.mediabox.height,(n,boxes[-1])
        if '/Dest' in obj:
            dest.append(idx[obj['/Dest'][0].idnum]);internal+=1
        else:
            external+=1
            assert obj['/A']['/URI'].startswith('https://')
    for a,b in combinations(boxes,2):
        assert min(a[2],b[2])<=max(a[0],b[0]) or min(a[3],b[3])<=max(a[1],b[1]),(n,a,b)
    # Volume I convention. No part-only leaves or local tables of contents.
    starts=[5,231,352,648,953,1076,1178,1286,1423,1555]
    chapter_starts=[i+5 for i,f in enumerate(destinations) if (i==0 or destinations[i-1]!=f) and f[2]=='-']
    if n==1:
        assert dest==starts+[2,2,3,4,1683]
        assert len(chapter_starts)==97
        assert [chapter_starts[i-1] for i in (1,11,17,31,45,52,58,66,76,86)]==starts
    if n in starts:
        assert 'CHAPTER '+str(chapter_starts.index(n)+1)+' ' in text and 'A WAY IN' not in text
    if n<=4:
        assert all('Chapters '+span in text for span in ('1–30','31–65','66–97'))
    if n in (2,3,4):
        assert 'Contents' in text and 'PAGE' in text and dest[-4:]==[1,2,3,4]
        lo,hi={2:(5,648),3:(648,1286),4:(1286,1683)}[n]
        rows=starts+[i+5 for i,f in enumerate(destinations) if i==0 or destinations[i-1]!=f]
        assert dest[:-4]==sorted(p for p in rows if lo<=p<hi)
    if n==20:assert 62 not in dest
    if n==1683:
        assert dest==[2] and "Acknowledgements and rights" in text
        assert all(word in text for word in ("Claude", "ChatGPT", "Codex", "CC BY 4.0", "MIT License"))
    if 5<=n<=1682:
        workshop,notes=next((w,a) for first,w,a in reversed([
            (5, 21, 25),
            (26, 38, 42),
            (43, 58, 62),
            (63, 79, 83),
            (84, 101, 105),
            (106, 131, 135),
            (136, 157, 161),
            (162, 180, 184),
            (185, 202, 206),
            (207, 226, 230),
            (231, 248, 252),
            (253, 269, 273),
            (274, 292, 296),
            (297, 312, 316),
            (317, 327, 331),
            (332, 327, 336),
            (337, 347, 351),
            (352, 370, 374),
            (375, 385, 389),
            (390, 401, 405),
            (406, 418, 422),
            (423, 436, 440),
            (441, 454, 458),
            (459, 474, 478),
            (479, 492, 496),
            (497, 512, 518),
            (519, 536, 540),
            (541, 558, 564),
            (565, 581, 585),
            (586, 606, 610),
            (611, 622, 623),
            (625, 643, 647),
            (648, 670, 674),
            (675, 691, 695),
            (696, 713, 717),
            (718, 730, 734),
            (735, 745, 747),
            (748, 761, 766),
            (767, 782, 786),
            (787, 802, 806),
            (807, 822, 826),
            (827, 843, 847),
            (848, 863, 867),
            (868, 883, 887),
            (888, 904, 908),
            (909, 925, 929),
            (930, 948, 952),
            (953, 962, 966),
            (967, 978, 982),
            (983, 994, 998),
            (999, 1014, 1018),
            (1019, 1032, 1036),
            (1037, 1049, 1053),
            (1054, 1068, 1075),
            (1076, 1093, 1097),
            (1098, 1109, 1113),
            (1114, 1125, 1129),
            (1130, 1141, 1145),
            (1146, 1157, 1161),
            (1162, 1173, 1177),
            (1178, 1186, 1190),
            (1191, 1199, 1203),
            (1204, 1212, 1216),
            (1217, 1225, 1229),
            (1230, 1238, 1242),
            (1243, 1251, 1255),
            (1256, 1251, 1259),
            (1260, 1268, 1272),
            (1273, 1281, 1285),
            (1286, 1294, 1299),
            (1300, 1308, 1312),
            (1313, 1323, 1327),
            (1328, 1323, 1330),
            (1331, 1339, 1343),
            (1344, 1352, 1356),
            (1357, 1365, 1369),
            (1370, 1378, 1382),
            (1383, 1391, 1395),
            (1396, 1404, 1408),
            (1409, 1417, 1422),
            (1423, 1430, 1434),
            (1435, 1441, 1446),
            (1447, 1454, 1458),
            (1459, 1466, 1470),
            (1471, 1478, 1482),
            (1483, 1490, 1494),
            (1495, 1502, 1502),
            (1503, 1510, 1514),
            (1515, 1522, 1526),
            (1527, 1534, 1538),
            (1539, 1550, 1554),
            (1555, 1561, 1565),
            (1566, 1571, 1575),
            (1576, 1581, 1585),
            (1586, 1591, 1595),
            (1596, 1601, 1605),
            (1606, 1611, 1617),
            (1618, 1623, 1627),
            (1628, 1634, 1638),
            (1639, 1644, 1648),
            (1649, 1654, 1658),
            (1659, 1665, 1669),
            (1670, 1678, 1682),
        ]) if first<=n)
        assert {1,2 if n<648 else 3 if n<1286 else 4,workshop,notes}<=set(dest),(n,dest)
assert external==77
print('Passed',4*len(vals)**2,'rational pair tests and all chapter checks.',internal,'internal links and',external,'source links.')
