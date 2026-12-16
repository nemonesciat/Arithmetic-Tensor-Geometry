"""Finite regression checks for the course examples."""
from itertools import product
from pathlib import Path
import re
import xml.etree.ElementTree as ET

def measures(a,b,c,d):
    return a*a+b*b+c*c+d*d, a*d-b*c, a*c+b*d

assert measures(1,2,2,1)==(10,-3,4)
assert measures(1,2,-2,1)==(10,5,0)
assert measures(-1,2,2,1)==(10,-5,0)
assert measures(2,3,-3,2)==(26,13,0)
assert measures(1,0,5,0)==(26,0,5)
assert (3*2-4*(-2),4*2+3*(-2))==(14,2)
for x,y in product(range(-10,11),repeat=2):
    assert (x+y)**2+(x-y)**2==2*(x*x+y*y)
    assert (3*x-4*y)**2+(4*x+3*y)**2==25*(x*x+y*y)
for a,b,c,d in product(range(-5,6),repeat=4):
    s,det,p=measures(a,b,c,d)
    diff=a*a+b*b-c*c-d*d
    assert s*s==4*(det*det+p*p)+diff*diff
    assert (2*abs(det)==s)==(p==diff==0)
    if det and s<=26:
        assert det%15!=0
    for q in (2,3,5):
        collapse=(a%q==b%q==0) or any((a*k-c)%q==(b*k-d)%q==0 for k in range(q))
        assert collapse==(det%q==0)
root=Path(__file__).resolve().parents[1]
chapter=root/'chapters/01-invariants.md'
links=re.findall(r'!\[.+?\]\((.+?)\)',''.join(p.read_text(encoding='utf8') for p in chapter.parent.glob('*.md')))
links+=re.findall(r'!\[.+?\]\(chapters/(.+?)\)',(root/'workshop.md').read_text(encoding='utf8'))
assert set(links)=={p.relative_to(chapter.parent).as_posix() for p in (chapter.parent/'figures').glob('*.svg')}
assert len(set(links))==476
for link in links:
    assert ET.parse(chapter.parent/link).getroot().tag.endswith('svg')
assert (root/'First-Course.pdf').read_bytes().startswith(b'%PDF')
print('Passed: 14,641 matrices, 441 rotations, chapter examples and 476 SVGs.')
assert measures(11,3,-3,11)==(260,130,0)
assert 2*5*13==130<2*3*5*7
a,b=(1,2,2,1),(1,-2,2,1)
assert [sum((x+t*y)**2 for x,y in zip(a,b)) for t in (1,-1)]==[24,16]
assert sum(x*x+y*y==1 for x,y in product(range(-1,2),repeat=2))==4
print('Passed: prime ceiling, channel totals and lattice points.')

# Recompute Chapter 3 examples independently in exact arithmetic.
from fractions import Fraction as R
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
def shift(x,y,k=1):
    return tuple(a+k*b for a,b in zip(x,y))
def q(x):
    return dot(x,x)
for x,y in [((25,15),(25,-15)),((34,12),(16,-12))]:
    assert (q(shift(x,y)),q(shift(x,y,-1)),dot(x,y))==(2500,900,400)
for a,b,c,d in product(range(-4,5), repeat=4):
    x,y=(a,b),(c,d)
    plus,minus=q(shift(x,y)),q(shift(x,y,-1))
    assert plus+minus==2*(q(x)+q(y))
    assert plus-minus==4*dot(x,y)
    assert dot(x,y)**2<=q(x)*q(y)
    if q(x):
        assert dot(x,shift(y,x,-R(dot(x,y),q(x))))==0
    Q=lambda z:4*z[0]**2+z[1]**2
    assert Q(shift(x,y))+Q(shift(x,y,-1))==2*(Q(x)+Q(y))
street=lambda z:sum(map(abs,z))**2
e,f=(1,0),(0,1)
assert [street(shift(x,e))-street(shift(x,e,-1)) for x in (e,f,shift(e,f))]==[4,0,8]
signal=(5,1,-1,3)
c,s=(1,0,-1,0),(0,1,0,-1)
assert dot(signal,c)==6 and dot(signal,s)==-2
remainder=shift(shift(signal,c,-3),s)
assert remainder==(2,)*4 and q(signal)==36
for modulus in (2,3,4,5,6):
    triples=[(a,b,(a+b)%modulus) for a,b in product(range(modulus),repeat=2)]
    for i,j in [(0,1),(1,2),(0,2)]:
        assert len({(t[i],t[j]) for t in triples})==modulus**2
for n in range(1,13):
    ones=(1,)*(2**n)
    assert (sum(ones),q(ones),max(ones))==(2**n,2**n,1)
print('Chapter 3 passed: 6,561 vector pairs, projections, norms, Fourier and modular examples.')

# Chapter 4. Exact elimination over the rationals, independent of the block formula.
def rank(rows):
    basis={}
    for row in rows:
        v=list(map(R,row))
        for i in sorted(basis):
            v=[a-v[i]*b for a,b in zip(v,basis[i])]
        if any(v):
            i=next(k for k,b in enumerate(v) if b)
            basis[i]=[b/v[i] for b in v]
    return len(basis)

def flatten(support,site):
    return [
            [int((bc[:site]+(a,)+bc[site:]) in support) for bc in product(range(4),repeat=2)]
            for a in range(4)]

triangle={(2*i+j,2*k+i,2*k+j) for i,j,k in product(range(2),repeat=3)}
target={(i,i,i) for i in range(4)}
for t in [triangle,target]:
    assert [rank(flatten(t,j)) for j in range(3)]==[4,4,4]
def contract(t,weights):
    out=[[0]*4 for _ in range(4)]
    for i,j,k in t:
        out[j][k]+=weights[i]
    return out
assert rank(contract(target,(1,0,0,0)))==1
for w in product(range(-2,3),repeat=4):
    assert rank(contract(triangle,w))==2*rank([w[:2],w[2:]])
assert [rank(contract(triangle,(1,2,2,d))) for d in [4,5]]==[2,4]
for size in (2,4):
    kept=[(i,i,j) for i,j in product(range(size),repeat=2) if i==j]
    assert kept==[(i,i,i) for i in range(size)]
for n in range(1,7):
    feasible=[(x,y,z) for x,y,z in product(range(n+1),repeat=3) if min(x+y,x+z,y+z)>=n]
    assert min(sum(t) for t in feasible)==(3*n+1)//2
    assert all(4*x+3*y+5*z>=6*n for x,y,z in feasible)
    if n==1:assert min(4*x+3*y+5*z for x,y,z in feasible)==7
print('Chapter 4 passed: 3 cuts, 625 contractions, exact filters and triangle inequalities.')

# Columns as tuples, with dot products and exact ranks.
u,v=(1,0,1),(0,1,1)
def mix(a,b):
    return tuple(a*x+b*y for x,y in zip(u,v))
switches=[mix(i,j) for j in (0,1) for i in (0,1)]
assert switches==[(0,0,0),u,v,(1,1,2)] and rank(switches)==2
assert rank([mix(k,k) for k in (1,2,-1,0)])==1
def gram(cols):
    return [[dot(x,y) for y in cols] for x in cols]
assert gram([u,v])==[[2,1],[1,2]]
assert gram([u,u])==[[2,2],[2,2]]
assert rank(gram(switches))==2
assert sum(q(x) for x in switches)==10
for a,b in product(product(range(-2,3),repeat=3),repeat=2):
    g=gram([a,b])
    assert rank(g)==rank([a,b])
    assert 0<=g[0][0]*g[1][1]-g[1][0]**2<=q(a)*q(b)
assert q((1,2))%5==0 and q((1,1,1))%3==0
print('Passed: column recipes and 15,625 real Gram examples with integer entries.')

# Chapter 6. Reconstruct each local lookup independently from a list.
def views(i,j,h):
    return ((i,j),(i,h),(j,h))

def accepted(rows):
    maps=[{}, {}, {}]
    for name,triple in rows.items():
        for mapping,pair in zip(maps,views(*triple)):
            assert pair not in mapping
            mapping[pair]=name
    # All triples outside this box have at least one rejected pair.
    sizes=[range(max(t[z] for t in rows.values())+1) for z in range(3)]
    result={}
    for triple in product(*sizes):
        outputs=tuple(m.get(p) for m,p in zip(maps,views(*triple)))
        if None not in outputs:
            result[triple]=outputs
    return result

def table(starts,steps):
    return {(s,d):(s,s+d,s+2*d) for s,d in product(starts,steps)}

bad={'red':(0,0,1),'blue':(0,1,0),'gold':(1,0,0)}
assert accepted(bad)[0,0,0]==('red','blue','gold')
assert accepted(table(range(3),range(3)))[2,2,4]==((2,0),(2,1),(0,2))
for steps in [[0,1],[0,1,3,4],[5,40,51,60]]:
    rows=table(range(4),steps)
    assert accepted(rows)=={triple:(name,)*3 for name,triple in rows.items()}
def encode(v,base):
    a=0
    for digit in v:
        a=a*base+digit
    return a
carry=[(0,2,1),(1,0,2),(1,2,0)]
assert {q(v) for v in carry}=={5}
assert [encode(v,3) for v in carry]==[7,11,15]
assert [encode(v,6) for v in carry]==[13,38,48]
for m,t in [(6,2),(3,3),(4,4)]:
    groups={}
    for v in product(range(m),repeat=t):
        groups.setdefault(q(v),set()).add(encode(v,2*m))
    assert max(map(len,groups.values()))*t*m*m>=m**t
    for g in groups.values():
        assert all(2*b-a not in g for a,b in product(g,repeat=2) if a!=b)
for x,y,z in product(range(8),repeat=3):
    for n in range(1,min(x+y,x+z,y+z)+1):
        a,b,c=x+y-n,x+z-n,y+z-n
        assert 4*x+3*y+5*z==6*n+a+3*b+2*c
        assert (a+3*b+2*c==0)==(2*x==2*y==2*z==n)
for t in range(3,65):
    L=t*(t+1)
    k=L+1
    n=2*t*t-2*t
    assert L+t*t-3*t==n
    assert t*(2**t)**2<=2**(3*t)
    assert (2**L-1)+2*(2**(L-1)-1)<2**k
    assert 12*k-6*n==24*t+12
    assert (7*n>12*k)==(t>=14)
    if t==14:assert (n,12*k,7*n-12*k)==(364,2532,16)
    if t==16:assert (n,12*k,7*n-12*k)==(480,3276,84)
print('Chapter 6 passed: local pair tests, false triples, no-carry encodings and cost identities.')

# Chapter 7. Exhaust the 16 pairs of input basis matrices. Each expression
# is bilinear, so this checks every coefficient of all four outputs.
def strassen(left,right):
    a,b,c,d=left
    e,f,g,h=right
    p1,p2,p3=(a+d)*(e+h),(c+d)*e,a*(f-h)
    p4,p5,p6,p7=d*(g-e),(a+b)*h,(c-a)*(e+f),(b-d)*(g+h)
    return (p1+p4-p5+p7,p3+p5,p2+p4,p1-p2+p3+p6)

basis4=[tuple(int(i==j) for i in range(4)) for j in range(4)]
for x,y in product(basis4,repeat=2):
    a,b,c,d=x
    e,f,g,h=y
    assert strassen(x,y)==(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def support(n):
    return {(i*n+j,j*n+k,i*n+k) for i,j,k in product(range(n),repeat=3)}
for m,n in [(2,2),(2,3),(3,2)]:
    def pairindex(u,v):
        return (u//m*n+v//n)*m*n+(u%m)*n+v%n
    assert {tuple(pairindex(a,b) for a,b in zip(x,y))
            for x,y in product(support(m),support(n))}==support(m*n)
def booklet(n):
    return 6*(n//2)+5*(n%2)
for m,n in product(range(101),repeat=2):
    assert booklet(m+n)<=booklet(m)+booklet(n)
assert 2*3276+41*7==6839 and 1001*7-6839==168
assert 22**4<4**9<24**4 and 16**9==512**4
assert 4**4<2**9<5**4
print('Chapter 7 passed: all 64 Strassen coefficients, paired addresses, subadditivity and exponent tests.')

from itertools import combinations
for sign in [1,-1]:
    rows=[(x,y,z) for x,y,z in product([-1,1],repeat=3) if x*y*z==sign]
    for i,j in combinations(range(3),2):
        assert sum(t[i]*t[j] for t in rows)==0
for x in range(-12,13):
    full=[a*b*c for a,b,c in product([1,x],repeat=3)]
    assert sum(t*t for t in full)==(1+x*x)**3
    assert -6+5*x-4*x+x*x==(x+3)*(x-2)
assert (1+2**2)**3==125 and sum(4**k for k in range(4))==85
hits=[]
for a,b,c in combinations(range(11),3):
    det=b*c*c-c*b*b-a*(c*c-b*b)+a*a*(c-b)
    assert det==(b-a)*(c-a)*(c-b) and 0<4*det<=(c-a)**3
    for p in [2,3,5,7,11]:
        assert (det%p==0)==(len({a%p,b%p,c%p})<3)
    if det%210==0:hits.append((a,b,c))
assert hits==[(0,3,10),(0,7,10)]
print('Passed: both lamp distributions, tensor cubes and 165 Vandermonde determinants.')

from fractions import Fraction as F
from math import factorial
for base in (2,10):
    cuts=[sum(F(1,base**factorial(j)) for j in range(1,n+1)) for n in range(1,7)]
    for n,r in enumerate(cuts[:-1],1):
        q=base**factorial(n)
        assert (q*r).denominator==1
        assert cuts[n]-r==F(1,q**(n+1))
        assert 0<cuts[-1]-r< F(2,q**(n+1))
for q in range(1,13):
    for p in range(q+1):
        x=F(p,q)
        for k in range(1,7):
            assert x**k*q**k==p**k
            for j in range(q+1):
                y=F(j,q)
                assert abs(x**k-y**k)<=k*abs(x-y)
        for coeff in [(-1,0,2),(7,0,-4,5),(-2,0,3)]:
            reading=sum(w*x**i for i,w in enumerate(coeff))
            assert (reading*q**(len(coeff)-1)).denominator==1
assert 3*F(4,5)**2-2==-F(2,25)
assert 10**factorial(4)<2*10**30<10**factorial(5)
print('Chapter 9 passed: exact finite decimal and binary cuts, slot bounds and integer readings.')

# Split the same factorial digits in several ways. Work with exact fractions.
for pattern in [(0,1),(0,0,1),(0,1,2)]:
    hands=[F(0)]*(1+max(pattern))
    total=F(0)
    for n in range(1,7):
        q=10**factorial(n)
        step=F(1,q)
        prev=hands.copy()
        hands[pattern[(n-1)%len(pattern)]]+=step
        total+=step
        assert sum(hands)==total and sum(a!=b for a,b in zip(prev,hands))==1
        assert all((h*q).denominator==1 for h in hands)
        a,b=hands[:2]
        assert ((3*a*a*b-5*b*b+7)*q**3).denominator==1
        assert (a+b+a-b)/2==a and ((a+b)-(a-b))/2==b
        assert (a-b)**2-2==a*a-2*a*b+b*b-2
grid=[F(j,4) for j in range(5)]
for u,w,v in product(grid,repeat=3):
    for k in range(1,7):
        H=sum(w**(k-1-j)*u**j for j in range(k))*v**2
        assert (w-u)*H==(w**k-u**k)*v**2
        if w==u:assert H==k*u**(k-1)*v**2
    assert w**3-2*w*v-(u**3-2*u*v)==(w-u)*(w*w+w*u+u*u-2*v)
for a,b,x,y in product(grid,repeat=4):
    assert abs(3*a*a*b-5*b*b-3*x*x*y+5*y*y)<=19*max(abs(a-x),abs(b-y))
print('Chapter 10 passed: digit schedules, common denominators, mixed bounds and divided differences.')

def evaluate_six(points):
    return [[1,x,y,x*x,x*y,y*y] for x,y in points]

def exact_elimination(rows,prime=None):
    M=[[F(t) if prime is None else t%prime for t in row] for row in rows]
    rank=0
    det=1
    for j in range(len(M[0])):
        k=next((i for i in range(rank,len(M)) if M[i][j]),None)
        if k is None:continue
        if k!=rank:
            M[k],M[rank]=M[rank],M[k]
            det=-det
        pivot=M[rank][j]
        det*=pivot
        for i in range(rank+1,len(M)):
            c=M[i][j]/pivot if prime is None else M[i][j]*pow(pivot,-1,prime)
            M[i]=[a-c*b if prime is None else (a-c*b)%prime for a,b in zip(M[i],M[rank])]
        rank+=1
    return rank,det if rank==len(M)==len(M[0]) else 0

five=[(x,x*x) for x in range(-2,3)]
assert exact_elimination(evaluate_six(five))[0]==5
for s,t in product(range(-5,6),range(-1,12)):
    r,D=exact_elimination(evaluate_six(five+[(s,t)]))
    assert D==288*(s*s-t) and r==(5 if t==s*s else 6)
six=five+[(3,8)]
for p,r in [(2,3),(3,4),(5,6),(7,6)]:
    assert exact_elimination(evaluate_six(six),p)[0]==r
assert exact_elimination(evaluate_six([(s,t-s*s) for s,t in six]))[0]==4
assert exact_elimination(evaluate_six([(s,t-6*s) for s,t in six]))[0]==6
for h in (F(1,10),F(1,20),F(-1,10)):
    assert exact_elimination(evaluate_six(five+[(3+h,9+6*h)]))[1]==288*h*h
    assert exact_elimination(evaluate_six(five+[(3+h,9+6*h+h*h)]))[0]==5
print('Chapter 11 passed: 143 exact determinants and ranks, four prime fields, shears and tangent steps.')

cubic=[row+[x**3,x*x*y,x*y*y,y**3] for row,(x,y) in zip(evaluate_six(six),six)]
assert exact_elimination(cubic)[0]==6 and len(cubic[0])-6==4
assert all((x*x-y)*(x-3)==0 for x,y in six)
assert (0**2-1)*(0-3)!=0
print('Passed: cubic product and four independent relations.')

# Chapter 12: compare a complete search with solving for the first six weights.
from math import prod
widths=[sum(map(abs,row)) for row in cubic]
assert widths==[155,10,1,10,155,912]
assert 216**10>221*10**21>218*10**21>prod(215*s+1 for s in widths)
def vanishes(w):
    return all(sum(a*b for a,b in zip(row,w))==0 for row in cubic)
small=(0,0,2,-2,2,-1,-2,1,0,0)
assert vanishes(small) and max(map(abs,small))==2
assert [w for w in product((-1,0,1),repeat=10) if vanishes(w)]==[(0,)*10]
# Reduce [quadratic block | cubic block] once, using exact rational arithmetic.
reduced=[list(map(F,row)) for row in cubic]
for j in range(6):
    k=next(k for k in range(j,6) if reduced[k][j])
    reduced[k],reduced[j]=reduced[j],reduced[k]
    reduced[j]=[a/reduced[j][j] for a in reduced[j]]
    for k in range(6):
        if k!=j:reduced[k]=[a-reduced[k][j]*b for a,b in zip(reduced[k],reduced[j])]
def bounded_solutions(bound):
    for free in product(range(-bound,bound+1),repeat=4):
        head=tuple(-sum(a*b for a,b in zip(row[6:],free)) for row in reduced)
        if all(abs(a)<=bound and a.denominator==1 for a in head):
            assert vanishes(head+free)
            yield head+free
assert list(bounded_solutions(1))==[(0,)*10]
assert small in set(bounded_solutions(2))
assert 3*0-2*2+4*1==0
assert [w for w in product((-1,0,1),repeat=3) if 3*w[0]-2*w[1]+4*w[2]==0]==[(0,0,0)]
assert all((x*x-y)*(y-x-1)==0 for x,y in five+[(3,4)])
assert sum((36,18,12,9,6,4))==85
assert 24+2*6-36==0
print('Chapter 12 passed: 59,049 lists, 81 free assignments, exact height 2, row bounds and exercises.')

from math import floor
for x,y in product(range(-30,31),repeat=2):
    if (x+2*y)%5==0:
        z=(x+2*y)//5
        m,n=2*z-y,z
        assert (5*z-2*y,y)==(x,y)==(2*m+n,-m+2*n)
        assert x*x+y*y==5*(m*m+n*n)
        assert x*x+y*y+z*z==5*m*m+6*n*n
        if (x,y)!=(0,0):assert max(abs(x),abs(y),abs(z))>=2
    s,t=F(x,5),F(y,5)
    p,q=s-floor(s),t-floor(t)
    assert 0<=p<1 and 0<=q<1
    assert 5*s-2*t-(5*p-2*q)==5*floor(s)-2*floor(t)
assert (F(5,2)-F(1,2),F(1,2)-F(3,2))==(2,-1)
assert F(5,2)**2>5 and F(8,3)**2>7
assert 1+3*2==7 and (-3+2*4)==5
assert (2*2+1)*(1+2**2+1)==30
print('Chapter 13 passed: addresses, boundary remainders, projected and lifted norms, and box bounds.')

from math import isqrt
# Chapter 14. Exact rational grid inside the half diamond.
halfdiamond=[(F(x,2),F(y,2)) for x,y in product(range(-6,7),repeat=2) if abs(x)+abs(y)<=6]
for (x,y),(a,b) in product(halfdiamond,repeat=2):
    assert abs(x-a)+abs(y-b)<=6
assert sum((x+2*y)%5==0 for x,y in product(range(-2,3),repeat=2))==5
assert F(198,100)**2>F(39,10)
octagon=[(4,2),(2,4),(-2,4),(-4,2),(-4,-2),(-2,-4),(2,-4),(4,-2)]
assert sum(x*b-y*a for (x,y),(a,b) in zip(octagon,octagon[1:]+octagon[:1]))==112
assert all(x*x+y*y==20 for x,y in octagon)
assert 56>4*13 and 20<2*13
assert all(a*b%13==1 for a,b in zip([2,3,4,5,6],[7,9,10,8,11]))
assert factorial(6)%13==5 and (-3-5*2)%13==0 and (3-5*2)%13!=0
primes14=[p for p in range(2,1001) if all(p%d for d in range(2,isqrt(p)+1))]
for p in primes14:
    pairs=[(x,isqrt(p-x*x)) for x in range(-isqrt(p),isqrt(p)+1) if isqrt(p-x*x)**2==p-x*x]
    assert bool(pairs)==(p==2 or p%4==1)
    if p%4==1:
        r=factorial((p-1)//2)%p
        assert (r*r+1)%p==0
        # Membership in the scaled octagon: two axis bounds and the diagonal bound.
        assert any((x-r*y)%p==0 and 13*max(x*x,y*y)<=16*p and 13*(abs(x)+abs(y))**2<=36*p for x,y in pairs)
        for x,y in pairs:
            if (x-r*y)%p==0:assert (-y-r*x)%p==0
print('Chapter 14 passed: midpoint grid, octagon, inverse pairs and all',len(primes14),'primes through 1000.')

# Chapter 15: basis changes, projections and the two signs of a root.
def turn15(w):
    a,b=w
    return (-b,a)
def multiply15(z,w):
    a,b=z
    x,y=w
    return (a*x-b*y,b*x+a*y)
def norm15(z):
    a,b=z
    return a*a+b*b
assert multiply15((2,3),(2,-3))==(13,0)
assert multiply15((2,3),(1,-1))==(5,1)
assert multiply15((2,3),(2,-1))==(7,4)
assert multiply15((2,3),(-1,2))==(-8,1)
assert multiply15((1,2),(2,3))==(-4,7)
assert multiply15((1,2),(2,-3))==(8,1)
assert multiply15((1,2),(4,1))==(2,9)
assert multiply15((1,2),(4,-1))==(6,7)
assert (-52)*60%65==0 and -52%65 and 60%65
for a,b,c,d in product(range(-4,5),repeat=4):
    assert norm15(multiply15((a,b),(c,d)))==norm15((a,b))*norm15((c,d))
split15=[p for p in primes14 if p%4==1]
for p in split15:
    r=factorial((p-1)//2)%p
    points={(x,t*isqrt(p-x*x)) for x in range(-isqrt(p),isqrt(p)+1)
            for t in [-1,1] if isqrt(p-x*x)**2==p-x*x}
    assert len(points)==8
    for root in [r,-r]:
        group={w for w in points if (w[0]-root*w[1])%p==0}
        assert len(group)==4 and set(map(turn15,group))==group
        for x,y in group:
            U=((x-root*y)//p,(-y-root*x)//p)
            assert U[0]*x-U[1]*y==1
            for k,Y in product(range(-2,3),repeat=2):
                X=p*k+root*Y
                m,rm=divmod(x*X+y*Y,p)
                n,rn=divmod(-y*X+x*Y,p)
                assert rm==rn==0 and multiply15((x,y),(m,n))==(X,Y)
print('Chapter 15 passed: both roots for',len(split15),'primes, exact projections, matrix products and exercises.')

# Chapter 16: use pairs and exact rational coordinates throughout.
def subtract16(a,b):return (a[0]-b[0],a[1]-b[1])
def nearest16(t):
    h=floor(t)
    return [k for k in (h,h+1) if abs(k-t)<=F(1,2)]
def divisions16(a,b):
    s,t=multiply15(a,(b[0],-b[1]))
    n=norm15(b)
    for q in product(nearest16(F(s,n)),nearest16(F(t,n))):
        r=subtract16(a,multiply15(q,b))
        assert 2*norm15(r)<=n
        yield q,r
def gcd16(a,b):
    while norm15(b):
        q,r=next(divisions16(a,b))
        a,b=b,r
    return a
def exact16(a,b):return any(r==(0,0) for q,r in divisions16(a,b))
for x,y,s,t in product(range(-4,5),repeat=4):
    if s==t==0:continue
    A,B=(x,y),(s,t)
    G=gcd16(A,B)
    assert exact16(A,G) and exact16(B,G)
    for q,r in divisions16(A,B):
        assert norm15(gcd16(B,r))==norm15(G)
for A,B,Q,R in [((17,0),(3,2),(4,-3),(-1,1)),((3,2),(-1,1),(0,-2),(1,0)),((13,0),(5,1),(2,0),(3,-2)),((13,0),(5,1),(3,0),(-2,-3)),((8,1),(2,1),(3,-1),(1,0)),((29,0),(12,1),(2,0),(5,-2))]:
    assert (Q,R) in divisions16(A,B)
assert len(list(divisions16((1,0),(1,1))))==4
assert multiply15((-5,-8),(3,2))==(1,-34)
assert multiply15((-2,-3),(-1,1))==(5,1)
assert multiply15((5,-2),(2,1))==(12,1)
for p in [2]+split15:
    r=1 if p==2 else factorial((p-1)//2)%p
    for root in {r,p-r}:
        g=gcd16((p,0),(root,1))
        assert norm15(g)==p and (g[0]-root*g[1])%p==0
print('Chapter 16 passed: 6,480 Gaussian input pairs including ties, exercise divisions and prime gcds.')

# Chapter 17: compare a grid enumeration, prime counts and divisor votes.
limit17=10000
counts17=[0]*(limit17+1)
votes17=[0]*(limit17+1)
for a,b in product(range(-isqrt(limit17),isqrt(limit17)+1),repeat=2):
    n=a*a+b*b
    if n<=limit17:counts17[n]+=1
for d in range(1,limit17+1,2):
    for n in range(d,limit17+1,d):
        votes17[n]+=1 if d%4==1 else -1
def prime_count17(n):
    total=4
    p=2
    while p*p<=n:
        k=0
        while n%p==0:
            k+=1
            n//=p
        if p%4==3 and k%2:return 0
        if p%4==1:total*=k+1
        p+=1
    if n%4==3:return 0
    return 2*total if n>1 and n%4==1 else total
for n in range(1,limit17+1):
    assert counts17[n]==4*votes17[n]==prime_count17(n)
    if 2*n<=limit17:assert counts17[n]==counts17[2*n]
assert votes17[1:11]==[1,1,0,1,2,0,0,1,1,2]
assert [counts17[n] for n in (15,21,25,27,45,50,63,98,325,1170)]==[0,0,12,0,8,12,0,4,24,16]
assert counts17.index(20)==625
assert [multiply15(x,y) for x in ((3,-4),(5,0),(3,4)) for y in ((2,3),(2,-3))]==[(18,1),(-6,-17),(10,15),(10,-15),(-6,17),(18,-1)]
assert multiply15((3,3),(-4,7))==(-33,9) and multiply15((3,3),(8,1))==(21,27)
assert [(x,y) for x,y in product(range(-2,5),repeat=2) if 0<=2*x+y<5 and 0<=2*y-x<5]==[(0,0),(0,1),(0,2),(1,1),(1,2)]
assert all(sum(max(abs(x),abs(y))==k for x,y in product(range(-k,k+1),repeat=2))==8*k for k in range(1,20))
print('Chapter 17 passed: lattice enumeration, prime factors and divisor sums agree for 1 through 10,000.')

# Study guide, pages 290–293. Pairings use numerators with denominator 5.
def check_dual_pairing(a,b,u,v):
    def dot(x,y):
        return sum(i*j for i,j in zip(x,y))
    assert [dot(x,y) for x in (a,b) for y in (u,v)]==[5,0,0,5]
    def det(x,y):
        return x[0]*y[1]-x[1]*y[0]
    assert abs(det(a,b)*det(u,v))==25
check_dual_pairing((2,1),(-1,2),(2,1),(-1,2))
check_dual_pairing((2,1),(1,3),(3,-1),(-1,2))
check_dual_pairing((5,0),(-2,1),(1,2),(0,5))
assert [(a,b,c) for a,b,c in product(range(-3,4),repeat=3)
        if a+b+c==a+2*b+4*c==0]==[(-2,3,-1),(0,0,0),(2,-3,1)]
print('Study guide passed for the two polynomial tests and three dual bases.')

# Chapter 18. Use exact rational readings, including orientation reversal.
from fractions import Fraction as F18
def dot18(x,y):
    return sum(a*b for a,b in zip(x,y))
def det18(a,b):
    return a[0]*b[1]-a[1]*b[0]
def dual18(a,b):
    d=det18(a,b)
    return ((F18(b[1],d),F18(-b[0],d)),(F18(-a[1],d),F18(a[0],d)))
for a,b,c,d in product(range(-3,4),repeat=4):
    A,B=(a,b),(c,d)
    if not det18(A,B):continue
    U,V=dual18(A,B)
    assert [dot18(i,j) for i in (A,B) for j in (U,V)]==[1,0,0,1]
    assert det18(A,B)*det18(U,V)==1 and dual18(U,V)==(A,B)
    assert dual18((3*a,b),(3*c,d))==tuple((x/3,y) for x,y in (U,V))
    assert dual18((-b,a),(-d,c))==tuple((-y,x) for x,y in (U,V))
assert dual18((2,0),(5,3))==((F18(1,2),F18(-5,6)),(0,F18(1,3)))
assert dual18((2,0),(1,3))==((F18(1,2),F18(-1,6)),(0,F18(1,3)))
U,V=dual18((5,0),(-2,1))
for x,y in product(range(-20,21),repeat=2):
    m,n=dot18(U,(x,y)),dot18(V,(x,y))
    assert (5*m-2*n,n)==(x,y) and (m.denominator==1)==((x+2*y)%5==0)
assert [dot18((F18(1,10),F18(1,5)),p) for p in [(5,0),(-2,1)]]==[F18(1,2),0]
print('Chapter 18 passed for duality, cell volumes, rotation, stretch and addresses.')

# Chapter 19. Test finite phase cycles by exact residues, then compare numerical sums.
from cmath import exp as exp19
from math import tau as tau19, gcd as gcd19
from collections import Counter as Count19
def wave19(t):
    return exp19(1j*tau19*float(t%1))
for n in range(-20,21):
    assert (F18(5*n,4)-F18(n,4))%1==0
    assert (F18(3*2*n,4)-F18(2*n,4))%1==0
assert (F18(5,8)-F18(1,8))%1==F18(1,2)
for q in range(1,65):
    for n in range(-2*q,2*q+1):
        counts=Count19(j*n%q for j in range(q))
        g=gcd19(q,n)
        assert counts=={a:g for a in range(0,q,g)}
        assert abs(sum(c*wave19(a/q) for a,c in counts.items())-(q if n%q==0 else 0))<1e-10
patch19=list(product(range(10),repeat=2))
def phases19(x,y):
    return [wave19(j*(x+2*y)/5) for j in range(5)]
for x,y in patch19:
    assert abs(sum(phases19(x,y))/5-int((x+2*y)%5==0))<1e-10
assert sum((x+2*y)%5==0 for x,y in patch19)==20
assert all(abs(sum(phases19(x,y)[j] for x,y in patch19)-(100 if j==0 else 0))<1e-10 for j in range(5))
assert sum(phases19(.5,0)).imag>0
print('Chapter 19 passed for aliasing, repeated cycles, finite filters, half-step and patch totals.')

# Interlude I and Chapter 20. Finite checks using rational arithmetic.
from fractions import Fraction as Q20
for m in range(-12,13):
    a,b=Q20(1-m*m,1+m*m),Q20(2*m,1+m*m)
    assert (a-1)**2+b*b==2-2*a
    for x,y in [(1,0),(2,-5),(0,0)]:
        assert ((a-1)*x-b*y)**2+(b*x+(a-1)*y)**2==(2-2*a)*(x*x+y*y)
def reciprocal20(start,end,s):
    return sum(Q20(1,n**s) for n in range(start,end+1))
assert reciprocal20(1,4,1)==Q20(25,12) and reciprocal20(1,4,2)==Q20(205,144)
assert Q20(15497677,10**7)<reciprocal20(1,10,2)<Q20(15497678,10**7)
for m in range(1,101):
    assert reciprocal20(m,2*m-1,1)>Q20(1,2)
    assert reciprocal20(m,2*m-1,2)<=Q20(1,m)
    assert reciprocal20(m+1,2*m,2)<Q20(1,m)-Q20(1,2*m)
def border20(k):
    return [x*x+y*y for x in range(-k,k+1) for y in range(-k,k+1) if max(abs(x),abs(y))==k]
for k in range(1,53):
    ns=border20(k)
    assert len(ns)==8*k and min(ns)==k*k and max(ns)==2*k*k
    assert sum(Q20(1,4*n) for n in ns)>=Q20(1,k)
    assert sum(Q20(1,4*n*n) for n in ns)<=Q20(2,k**3)
assert sum(Q20(1,4*n*n) for n in border20(1)+border20(2))==Q20(2253,1600)
assert sum(border20(k).count(25) for k in range(1,6))==12
assert [next(m for m in range(1,100) if Q20(8,3*m*m)<Q20(1,t)) for t in [100,1000]]==[17,52]
print('Interlude I and Chapter 20 passed for rotations, partial sums, borders and tail cutoffs.')

# Chapter 21. Exact finite checks, using independent enumerations.
from fractions import Fraction as Q21
from math import prod as prod21
def box21(A,B,C):
    return [2**i*3**j*5**k for i,j,k in product(range(A),range(B),range(C))]
b21=box21(3,2,2)
assert len(set(b21))==12 and sum(Q21(1,n*n) for n in b21)==Q21(91,60)
assert len(set(box21(3,3,3)))==27 and max(box21(3,3,3))==900
assert sorted(n for n in box21(5,4,1) if n<=20)==[1,2,3,4,6,8,9,12,16,18]
p21=[2,3,5,7,11]
for j,t in enumerate([Q21(4,3),Q21(3,2),Q21(25,16),Q21(1225,768),Q21(29645,18432)],1):
    assert prod21(Q21(p*p,p*p-1) for p in p21[:j])==t
def chi21(d):return (0,1,0,-1)[d%4]
def c21(n):
    t=1
    for p in range(2,n+1):
        k=0
        while n%p==0:n//=p;k+=1
        if p%4==3 and k%2:return 0
        if p%4==1:t*=k+1
        if n==1:break
    return t
for n in range(1,257):
    assert c21(n)==sum(chi21(d) for d in range(1,n+1) if n%d==0)==counts17[n]//4
for K in (1,4,10,25,64,100):
    a=sum(Q21(1,m*m) for m in range(1,K+1))
    b=sum(Q21(chi21(d),d*d) for d in range(1,K+1))
    inside=sum(Q21(c21(n),n*n) for n in range(1,K+1))
    outside=sum(Q21(chi21(d),(d*m)**2) for m,d in product(range(1,K+1),repeat=2) if m*d>K)
    assert a*b-inside==outside and abs(outside)<=Q21(4,int(K**.5))
for p in p21:
    r=Q21(1,p*p)
    local=1/(1-r) if p==2 else 1/(1-r*r) if p%4==3 else 1/(1-r)**2
    assert local*(1-r)==1/(1-chi21(p)*r)
print('Chapter 21 passed for exponent boxes, prime products, Gaussian counts and signed sums.')

# Chapter 22. Work with exact rational weights and finite windows.
from fractions import Fraction as Q22
from collections import Counter as Counter22
def theta22(q,N):
    return sum(q**(x*x) for x in range(-N,N+1))
for q in (Q22(1,2),Q22(1,3),Q22(9,10)):
    for N in range(1,9):
        xs=range(-N,N+1)
        a=theta22(q,N)
        assert a*a==sum(q**(x*x+y*y) for x,y in product(xs,repeat=2))
        signed=sum((1 if x%2==0 else -1)*q**(x*x) for x in xs)
        assert a+signed==2*theta22(q**4,N//2)
        assert sum(q**(x*x) for x in xs if x%3==0)==theta22(q**9,N//3)
        err=2*q**((N+1)**2)/(1-q)
        larger=theta22(q,N+6)
        assert 0<=larger-a<=err and larger**2-a*a<=err*(2*a+err)
        assert all(max(abs(i+j),abs(j),abs(i-j))<=2*N for i,j in product(xs,repeat=2))
for a,b,c,d in product(range(-3,4),repeat=4):
    if a*d-b*c==0:continue
    A=a*a+b*b
    B=c*c+d*d
    C=a*c+b*d
    q=Q22(1,2)
    assert (q**((a+c)**2+(b+d)**2)==q**A*q**B)==(C==0)
counts22=Counter22(x*x+y*y for x,y in product(range(-16,17),repeat=2))
assert [counts22[n] for n in [0,1,2,3,4,5,25,45,65]]==[1,4,4,0,4,8,12,8,16]
assert all(counts22[n]==4*c21(n) for n in range(1,257))
a22=theta22(Q22(1,2),3)
assert a22==Q22(545,256)
e22=Q22(1,16384)
assert e22*(2*a22+e22)<Q22(26,100000)
assert next(m for m in range(1,9) if Q22(4,2**(m*m))<Q22(1,10**6))==5
assert theta22(Q22(1,2),1)*theta22(Q22(1,16),1)==Q22(9,4)
print('Chapter 22 passed for theta windows, separation, tails, two filters and 256 circle counts.')

# Chapter 23. Positive forward turns, negative inverse turns, inverse scale 1/N.
from cmath import exp as exp23
from math import tau as tau23
def fourier23(x,undo=False):
    N=len(x)
    direction=-1 if undo else 1
    return [sum(z*exp23(direction*1j*tau23*j*k/N) for j,z in enumerate(x))/(N if undo else 1) for k in range(N)]
def same23(a,b):
    return len(a)==len(b) and max(abs(u-v) for u,v in zip(a,b))<1e-9
lamps23=[4,1,3,0,2]
read23=fourier23(lamps23)
printed23=[10,2.5+.812j,2.5-3.441j,2.5+3.441j,2.5-.812j]
assert [complex(round(z.real,3),round(z.imag,3)) for z in read23]==printed23
recovered23=fourier23(printed23,True)
assert [round(z.real,6) for z in recovered23]==[4,.999876,2.999947,.000053,2.000124]
assert max(abs(u-v) for u,v in zip(recovered23,lamps23))<.001
assert abs(sum(abs(z)**2 for z in read23)-150)<1e-10
assert same23(fourier23([3,3,1,1]),[8,2+2j,0,2-2j])
assert same23(fourier23([3,1,3,1]),[8,0,4,0])
for N in range(1,33):
    x=[(j*j+2)%7+1j*((5*j+3)%4) for j in range(N)]
    f=fourier23(x)
    assert same23(fourier23(f,True),x)
    assert abs(sum(abs(z)**2 for z in f)-N*sum(abs(z)**2 for z in x))<1e-8
    assert same23(fourier23(x[-1:]+x[:-1]),[z*exp23(1j*tau23*k/N) for k,z in enumerate(f)])
    for j in range(N):
        basis=[int(i==j) for i in range(N)]
        assert same23(fourier23(fourier23(basis),True),basis)
rows23=[[1,2,3],[4,2,0]]
sums23,diffs23=[fourier23([a+t*b for a,b in zip(*rows23)]) for t in [1,-1]]
for t,row in zip([1,-1],rows23):
    assert same23(fourier23([(s+t*d)/2 for s,d in zip(sums23,diffs23)],True),row)
print('Chapter 23 passed for the five measurements, rounding, inversion, shifts, lengths and rectangular recovery.')

# Interlude II. Compare finite sums, list lengths and endpoint averages.
from collections import Counter as Count26
assert same23(fourier23([3]*4),[12,0,0,0])
assert same23(fourier23([0,1,0,0]),[1,1j,-1,-1j])
for n in range(1,11):
    rows=list(product((-1,1),repeat=n))
    assert len(rows)==2**n
    assert all(sum(r[i]*r[j] for r in rows)==(2**n if i==j else 0) for i,j in product(range(n),repeat=2))
    endpoints=list(map(sum,rows))
    assert sum(endpoints)==0 and sum(s*s for s in endpoints)==n*2**n
    if n==4:
        assert Count26(endpoints)=={-4:1,-2:4,0:6,2:4,4:1}
        assert sum(map(abs,endpoints))==24
for n in (4,16,32):
    strip=[0]*(n//2)+[4]*(n//2)
    assert sum(strip)==2*n and sum(x*x for x in strip)==8*n
print('Interlude II passed for the lamp readings, sign lists through ten steps and sample weights.')

# Workshop I. Test every entry and the size of the independent output block.
from math import gcd as gcd27
from cmath import exp as exp27
for N,r,s,t in [(3,1,1,3),(6,2,1,6),(6,2,2,3),(12,4,6,6)]:
    g=gcd27(N,r,s)
    assert N//g==t
    assert {(r*a+s*b)%N for a,b in product(range(N),repeat=2)}==set(range(0,N,g))
    for a,b,c in product(range(N),repeat=3):
        total=0 if c%g else sum(exp27(1j*tau23*j*(r*a+s*b-c)/N)/t for j in range(t))
        assert abs(total-int((r*a+s*b-c)%N==0))<1e-10
print('Workshop I passed for three dial rules and the twelve-setting project.')

# Chapter 24. Area bounds and Fourier measurements.
from fractions import Fraction as Q24
lights24=[4,1,3,0,2,4]
assert sum(Q24(a+b,10) for a,b in zip(lights24,lights24[1:]))==2
assert 2+Q24(1,5)/2==Q24(21,10)
cuts24=[Q24(x,4) for x in (0,1,3,4)]
assert [sum((b-a)*(a,b)[i] for a,b in zip(cuts24,cuts24[1:])) for i in (0,1)]==[Q24(5,16),Q24(11,16)]
for N in range(1,61):
    L=sum(Q24(j,N*N) for j in range(N))
    assert L+Q24(1,2*N)==Q24(1,2)
    assert sum(Q24(3*j*j+3*j+1,N**3) for j in range(N))==1
    for k in range(-12,13):
        assert abs(sum(exp27(1j*tau23*k*j/N) for j in range(N))/N-int(k%N==0))<1e-10
for coeffs24 in [{0:2,1:1,-1:1},{0:3,2:1,-2:1},{-2:1j,-1:3,0:1,1:-2j,2:4}]:
    samples24=[sum(a*exp27(1j*tau23*k*j/5) for k,a in coeffs24.items()) for j in range(5)]
    for m in range(-2,3):
        assert abs(sum(b*exp27(1j*tau23*j*((-m)%5)/5) for j,b in enumerate(samples24))/5-coeffs24.get(m,0))<1e-10
    assert abs(sum(abs(b)**2 for b in samples24)/5-sum(abs(a)**2 for a in coeffs24.values()))<1e-10
print('Chapter 24 passed for area bounds, aliasing, reconstruction and mean squares.')

# Chapter 25. Tail estimates, product boxes and the Gaussian integral.
from math import exp as exp25, pi as pi25, sqrt as sqrt25, log as log25
assert 2*Q24(1,512)/(1-Q24(1,128))==Q24(1,254)
assert 2*Q24(1,16)/(1-Q24(1,32))==Q24(4,31)
assert Q24(1,200)+Q24(1,254)<Q24(1,100)
assert sum(x*y for x in (1,2,1) for y in (1,2,1))==16
for a in (log25(2),1,pi25,2*pi25):
    h=1/2000
    approx=2*h*sum(exp25(-a*((i+.5)*h)**2) for i in range(18000))
    assert abs(approx-sqrt25(pi25/a))<1e-10
    for R in (1,2,3):
        area=2*h*sum(exp25(-a*((i+.5)*h)**2) for i in range(2000*R))
        assert pi25*(1-exp25(-a*R*R))/a-1e-6<=area**2<=pi25*(1-exp25(-2*a*R*R))/a+1e-6
print('Chapter 25 passed for tail budgets, product boxes and disk bounds.')

# Interlude III. Subdivision, normalized mixing, residuals and minors.
for p,total in [(1,Q24(7,2)),(2,13),(4,196)]:
    assert (2**p+3*4**p)*Q24(1,4)==total
    assert (abs(2*(1/sqrt25(2))**p-1)<1e-12)==(p==2)
for a in range(-10,11):
    for b in range(-10,11):
        assert (a+b)**2+(a-b)**2==2*(a*a+b*b)
    c=Q24(a,7)
    assert Q24(1,3)-c+c*c==Q24(1,12)+(Q24(1,2)-c)**2
    assert abs(sum(abs(2+(1-c)*exp27(1j*tau23*j/5)+exp27(-1j*tau23*j/5))**2 for j in range(5))/5-(5+(1-c)**2))<1e-10
assert Q24(1,3)-Q24(1,2)**2==Q24(1,12)
assert Q24(1,4)*Q24(1,8)==Q24(1,32) and Q24(1,4)**16!=Q24(1,8)**9
print('Interlude III passed for widths, mixing, least squares and profile tests.')

# Chapter 26. Exact checks for signed steps and resolution.
for n in range(2,101):
    x=Q24(1,2)
    for h in (Q24(1,n),-Q24(1,n)):
        assert ((x+h)**2-x**2)/(2*h)==x+h/2
        assert ((2+h)*(3+h)-6)/h==5+h
        assert abs(h)/h==(1 if h>0 else -1)
    assert 1-n*Q24(1,4*n)==Q24(3,4)
    assert 1-n*Q24(1,2*n)==Q24(1,2)
for denom,profile,rounding in [(25,20,5),(50,10,10),(100,5,20)]:
    h=Q24(1,denom)
    assert h/2==Q24(profile,1000) and 2*Q24(1,10000)/h==Q24(rounding,1000)
assert (Q24(145,1000)-Q24(120,1000))/Q24(5,100)==Q24(1,2)
print('Chapter 26 passed for signed steps, shrinking spikes, rounding and rectangle changes.')

# Chapter 27. Secants, recovery of the erased coefficient and the tangent matrix.
for x in range(-6,7):
    for n in range(1,24):
        for h in (Q24(1,n),-Q24(1,n)):
            assert ((x+h)**3-x**3)/h==3*x*x+3*x*h+h*h
            assert ((x+h)**2-x**2)/h==2*x+h
            assert (x+h)**2-x*x-h*(2*x)==h*h
assert Q24(2,100)*60==Q24(6,5)
assert Q24(8,3)-Q24(1,3)==Q24(7,3)
assert Q24(14,3)+Q24(1,3)==5
for a,b,c in product(range(-4,5),repeat=3):
    initial,linear,twice=a,b,2*c
    assert (initial,linear,twice//2)==(a,b,c)
    assert a+b+c-linear-twice//2==a
for t in range(-10,11):
    assert 1*t**2-t*t==0
    assert 0*(2*t)-1*1==-1
print('Chapter 27 passed for secants, rate bounds, reconstruction and tangent rank.')

# Chapter 28. Dual numbers, product velocities, slice determinants and errors.
def dual28(u,v,mod=None):
    a,b=u
    c,d=v
    w=(a*c,a*d+b*c)
    return w if mod is None else tuple(x%mod for x in w)
for a,b,c,d in product(range(2),repeat=4):
    assert dual28((a,b),(a,b),2)==(a,0)
    assert dual28((a,b),(c,d),2)==dual28((c,d),(a,b),2)
    assert ((a*d+b*c)%2)==((a*d-b*c)%2)
    assert (0-b*b)%2==b
    assert all((b+2*c*x+3*d*x*x)%2==0 for x in (0,1))==(b==d==0)
assert dual28((2,4),(2,4))==(4,16)
assert dual28((2,3),(Q24(1,2),-Q24(3,4)))==(1,0)
assert dual28(dual28((3,1),(3,1)),(3,1))==(27,27)
for r,s,t in product(range(-3,4),repeat=3):
    h=Q24(1,10)
    assert (1+h*r)*h*h*t*s-(h*s+h*h*r*s)*h*t==0
    assert (1+h*r)*0-h*s*h*t==-s*t*h*h
for n in (1,2,10,100,1000,40000):
    h=Q24(1,n)
    err=sum(((h**sum(idx)-int(sum(idx)==0))/h-int(sum(idx)==1))**2 for idx in product(range(2),repeat=3))
    assert err==3*h*h+h**4 and err<=4*h*h
    if n==100:assert err==Q24(30001,100000000)
# Exhaust the binary simple tensors to verify the rank-three lower bound independently.
pairs28=list(product(range(2),repeat=2))
simple28={tuple(u[i]*v[j]*w[k] for i,j,k in product(range(2),repeat=3)) for u,v,w in product(pairs28,repeat=3)}
target28=tuple(int(sum(idx)==1) for idx in product(range(2),repeat=3))
assert len(simple28)==28 and all(tuple(a^b for a,b in zip(target28,q)) not in simple28 for q in simple28)
print('Chapter 28 passed for dual products, binary rank, tangent paths and error bounds.')

# Chapter 29. Rational arcs, two passes, the octagon and tensor blocks.
def mixer29(a,b):
    return a+b,a-b
def rival29(a,b):
    u,v=mixer29(a,b)
    return abs(a)+abs(b)+(abs(u)+abs(v))/sqrt25(2)
for a,b in product(range(-8,9),repeat=2):
    u,v=mixer29(a,b)
    assert mixer29(u,v)==(2*a,2*b)
    assert u*u+v*v==2*(a*a+b*b)
    assert abs(rival29(u,v)-sqrt25(2)*rival29(a,b))<1e-12
    if b:
        s=Q24(a,b)
        x,y=(1-s*s)/(1+s*s),2*s/(1+s*s)
        assert x*x+y*y==1 and x*(-y)+y*x==0
        if x!=-1:assert y/(1+x)==s
assert abs(rival29(1,0)-rival29(.6,.8))>.1
from collections import Counter as Counter29
from math import prod as prod29
for z in [(1,2),(-2,0,3),(1,2,3,4)]:
    for n in range(1,7):
        freq=Counter29(prod29(v) for v in product(z,repeat=n))
        assert len(freq)<=(n+1)**len(z)
        prices=[a*a*k for a,k in freq.items()]
        assert sum(prices)==sum(a*a for a in z)**n
        assert max(prices)<=sum(prices)<=len(freq)*max(prices)
assert Counter29(prod29(v) for v in product((1,2),repeat=4))[4]==6
print('Chapter 29 passed for rational motion, mixer gain, the rival norm and tensor counts.')

from math import sqrt as sqrt30
from cmath import exp as exp30
def priceIV(v):
    c=sqrt30(2)-1
    return sum(w*x for w,x in zip((1,c,c,c*c), sorted(map(abs,v),reverse=True)))
for a,b,c,d in product(range(-4,5), repeat=4):
    assert abs(priceIV([a*c,a*d,b*c,b*d])-priceIV([a,b])*priceIV([c,d]))<1e-12
def tripleIV(u,v,w): return tuple(a*b*c for a,b,c in product(u,v,w))
aIV,bIV=(1,0),(1,1)
selectedIV=[tripleIV(*t) for t in ((bIV,aIV,aIV),(aIV,bIV,aIV),(aIV,aIV,bIV))]
vIV=(1,1,1,0,1,0,0,0)
assert tuple(map(sum,zip(*selectedIV)))==tuple(2*(i==0)+x for i,x in enumerate(vIV))
assert sorted(vIV)==sorted(tripleIV(bIV,bIV,aIV))
assert 5*sqrt30(5)<11+2*sqrt30(2)<(1+sqrt30(2))**3
assert (1+.5j)**4==complex(-7/16,1.5)
for t in (-3,-1,.5,1,2,4):
    for n in (40,100,300):
        u=t/n
        z=(1+1j*u)**n
        assert abs(z-exp30(1j*t))<=2*sqrt30(2)*t*t/n
        assert t*t/n-1e-12<=abs(z)**2-1<=(t*t/n)/(1-t*t/n)+1e-12
        assert (1-t*t/n)*exp30(t).real<=(1+u)**n<=exp30(t).real+1e-12
print('Interlude IV and Chapter 30 passed for product prices, regrouping, drift, rotation and growth.')

from math import pi as pi31, exp as real31
def bell31(x):
    return real31(-pi31*x*x)
def sample31(a,m):
    # Integrate on a finite grid by midpoints. No transform identity in the sum.
    dx=1/(512*a)
    return dx*sum(bell31(a*x)*exp30(-2j*pi31*m*x)
                  for j in range(-2048,2048) for x in [(j+.5)*dx])
for a in (.5,1,2,3):
    for m in (-1.25,0,.5,1,2,3):
        assert abs(sample31(a,m)-bell31(m/a)/a)<1e-12
for m in (-1,.25,1.5):
    for h in (-1e-6,1e-6):
        q=(sample31(1,m+h)-sample31(1,m))/h
        assert abs(q+2*pi31*m*bell31(m))<=4*bell31(2)+32*pi31**2*abs(h)<.000330
assert 4*bell31(2)<.000014 and bell31(2)<.000004
assert abs(bell31(.5)-.456)<.0005
print('Chapter 31 passed for the Gaussian, scaling, signed frequencies and derivative estimates.')

from math import sqrt as root32
def stack32(t,a,x,N):
    return sum(real31(-pi31*t*(x+a*j)**2) for j in range(-N,N+1))
for t in (.5,1,2,4):
    q=real31(-pi31*t)
    for x in (0,.25,.5,.75,1):
        true=stack32(t,1,x,20)
        assert abs(true-stack32(t,1,x+1,20))<1e-13
        for N in (1,2,3,4):
            assert abs(true-stack32(t,1,x,N))<=2*q**N/(1-q)+1e-13
    for a in (.5,1,2):
        samples=[stack32(t,a,a*j/512,20) for j in range(512)]
        for k in range(-4,5):
            observed=sum(v*exp30(-2j*pi31*j*k/512) for j,v in enumerate(samples))/512
            expected=real31(-pi31*(k/a)**2/t)/(a*root32(t))
            assert abs(observed-expected)<1e-12
assert abs(exp30(3j*pi31)+1)<1e-12
print('Chapter 32 passed for seams, tails, a half-turn and 108 coefficient comparisons.')

from math import ceil as ceil33, sqrt as sqrt33
def wave33(u):
    return exp30(2j*pi31*u)
def kernel33(n,u):
    return abs(sum(wave33(j*u) for j in range(n)))**2/n
for n in (1,2,3,4,8,12,16,32):
    samples=[kernel33(n,j/256) for j in range(256)]
    assert samples[0]==n and abs(sum(samples)/256-1)<1e-12
    for k in range(-n-1,n+2):
        c=sum(w*wave33(-k*j/256) for j,w in enumerate(samples))/256
        assert abs(c-max(0,1-abs(k)/n))<1e-12
    for j in range(1,129):
        assert samples[j]<=4/(n*abs(1-wave33(j/256))**2)+1e-12
    assert abs(sum(kernel33(n,(j+.5)/256) for j in range(128))/256-.5)<1e-12
assert ceil33(400/(2-sqrt33(3)))==1493
bound33=2*real31(-4*pi31)/(1-real31(-5*pi31))
assert bound33<.000007
for j in range(257):
    x=j/256
    assert abs(stack32(1,1,x,12)-1-2*real31(-pi31)*wave33(x).real)<=bound33+1e-14
print('Chapter 33 passed for Fejér weights, area, concentration, jumps and Gaussian reconstruction.')

# Chapter 34. Compute directly on both grids with oversized finite boxes.
from math import pi as pi34, exp as exp34, fsum as fsum34
def g34(x):
    return exp34(-pi34*x*x)
for a in (.25,.5,1,2,3):
    for x in (0,a/2,a/3,-.7*a):
        total=fsum34(g34(x+a*n) for n in range(-40,41))
        dual=sum(g34(k/a)*wave33(k*x/a) for k in range(-40,41))/a
        assert abs(total-dual)<1e-12
def plane34(a,b,s):
    return fsum34(g34(a*n+s*m)*g34(b*m)
                  for n,m in product(range(-48,49),repeat=2))
for a,b in ((1,1),(2,.5),(2,3),(.75,1.25)):
    for s in (0,.25,-.5,1):
        total=plane34(a,b,s)
        dual=fsum34(g34(k/a)*g34((j-s*k/a)/b)
                    for k,j in product(range(-48,49),repeat=2))/(a*b)
        assert abs(total-dual)<1e-12
        assert abs(total-plane34(a,b,s+a))<1e-12
assert plane34(2,.5,0)>1.9 and plane34(1,1,0)<1.19
assert g34(2.5)<4e-9 and (4/3)**9>10
assert 20*g34(10)/(1-g34(10))<21e-100
assert 8*g34(4)/(1-g34(4))<9e-16
print('Chapter 34 passed for 20 line sums, 16 planar grids, basis changes and tail estimates.')

from math import exp as exp35, pi as pi35, sqrt as sqrt35, fsum as sum35
def positive35(t):
    return sum35(exp35(-pi35*t*n*n) for n in range(1,161))
def theta35(t):
    return 1+2*positive35(t)
for t in (1/100,1/16,1/9,1/4,.7,1,2,4,9,16,100):
    assert abs(theta35(t)-theta35(1/t)/sqrt35(t))<1e-13
    assert abs(positive35(t)-positive35(1/t)/sqrt35(t)-(1/sqrt35(t)-1)/2)<1e-13
    if t>=1:
        assert 2*positive35(t)<3*exp35(-pi35*t)
    else:
        assert positive35(t)<2/sqrt35(t)
for u in (-2,-1,0,.75,2):
    for s in (-1,.25,.5,1,2):
        assert abs(exp35(-s*u/2)*theta35(exp35(-u))-exp35((1-s)*u/2)*theta35(exp35(u)))<1e-12
assert round(theta35(.25),9)==2.000013949 and round(theta35(4),9)==1.000006975
assert 2*exp35(-16*pi35)/(1-exp35(-20*pi35))<4e-22
assert 3*positive35(9)<5e-9
# Compare a finite integral with the finite area plus its exact exponential tail.
for n in (1,2,3,6):
    step=1/(2048*n*n)
    area=sum35(exp35(-pi35*n*n*(j+.5)*step) for j in range(20480))*step
    assert abs(area+exp35(-10*pi35)/(pi35*n*n)-1/(pi35*n*n))<4e-8
print('Chapter 35 passed for theta reciprocity, the central term, reflected weights, tail bounds and lamp areas.')

from math import gamma as gamma36, exp as exp36, pi as pi36, fsum as fsum36
def history36(p,a):
    # Logarithmic midpoint quadrature, independent of the Gamma implementation.
    return fsum36(exp36(p*u-a*exp36(u)) for u in ((j+.5)/32 for j in range(-5120,256)))/32
for p in (.25,.5,1,1.5,2,3.5,5):
    assert abs(history36(p,1)-gamma36(p))<1e-11
    for n in (1,2,3,9):
        actual=history36(p,pi36*n*n)
        predicted=pi36**(-p)*gamma36(p)*n**(-2*p)
        assert abs(actual-predicted)<1e-12
assert abs(gamma36(.5)**2-pi36)<1e-14
for s in (2,3,4):
    def scale36(u):
        t=exp36(u)
        if t>=1:r=positive35(t)
        else:r=(positive35(1/t)+.5)/sqrt35(t)-.5
        return r*exp36(s*u/2)
    measured=fsum36(scale36((j+.5)/24) for j in range(-1920,144))/24
    partial=fsum36(n**(-s) for n in range(1,10001))
    recovered=measured*pi36**(s/2)/gamma36(s/2)
    assert partial+10001**(1-s)/(s-1)-1e-12 <= recovered <= partial+10000**(1-s)/(s-1)+1e-12
print('Chapter 36 passed for Gamma, 28 weighted lamps and completed zeta at 2, 3 and 4.')

# Simpson integration after t = exp(u). This samples only the upper tail.
def upper37(s):
    h=1/256
    terms=[]
    for j in range(4*256+1):
        u=j*h
        r=sum35(exp35(-pi35*n*n*exp35(u)) for n in range(1,9))
        weight=1 if j in (0,1024) else 4 if j%2 else 2
        terms.append(weight*r*exp35(s*u/2))
    return sum35(terms)*h/3
def xi37(s):
    return .5+.5*s*(s-1)*(upper37(s)+upper37(1-s))
for s in (-3,-1,0,.125,.25,.5,.75,1,2,3,4):
    assert abs(xi37(s)-xi37(1-s))<1e-14 and xi37(s)>39/80
assert xi37(0)==xi37(1)==.5 and xi37(.5)<.5
for d,part in [(1/4,1/8),(1/16,9/32),(1/64,49/128)]:
    assert .5-sqrt35(d)+d/2==part
for s in (2,3,4):
    inferred=2*xi37(s)/(s*(s-1))*pi35**(s/2)/gamma36(s/2)
    partial=sum35(n**(-s) for n in range(1,10001))
    assert partial+10001**(1-s)/(s-1)-1e-9 <= inferred <= partial+10000**(1-s)/(s-1)+1e-9
q37=exp35(-pi35)
assert pi35/2+q37 < xi37(2)*pi35 < pi35/2+2*q37/(1-q37)
for z37,size in [(.25+3j,4),(.5+3j,2)]:
    assert len({z37,z37.conjugate(),1-z37,1-z37.conjugate()})==size
print('Chapter 37 passed for the central term, reflected integrals, real bounds and point orbits.')

# Chapter 38. Compare directional quotients with the predictions of the proofs.
from cmath import exp as cexp38
for a,b,c,d in product(range(-3,4),repeat=4):
    # Matrix rows (a,b),(c,d). Check LJ=JL against the multiplier test.
    assert ((b,-a,d,-c)==(-c,-d,a,b)) == (b==-c and d==a)
for x in (.1,.001,-.02):
    for c in (-2,-1,.5,0,1,2):
        y=c*x*x
        assert abs(x*x*y/(x**4+y*y)-c/(1+c*c))<1e-13
def A38(s,derivative=False):
    # Midpoints in log t. The common grid lets us compare the two integrals.
    total=0j
    for j in range(768):
        u=(j+.5)/192
        R=sum35(exp35(-pi35*n*n*exp35(u)) for n in range(1,7))
        total+=R*cexp38(s*u/2)*(u/2 if derivative else 1)
    return total/192
def xi38(s):
    return .5+s*(s-1)*(A38(s)+A38(1-s))/2
for z in (.5+2j,1-3j,-1+.3j,2+.5j):
    assert abs(xi38(z)-xi38(1-z))<1e-12
    assert abs(xi38(z).conjugate()-xi38(z.conjugate()))<1e-12
    assert abs(xi38(.5+1j*z.imag).imag)<1e-13
    base=A38(z)
    D=A38(z,True)
    bound=A38(z.real+5).real/2
    for k in range(12):
        h=.01*cexp38(1j*k*pi35/6)
        assert abs(abs(h)-.01)<1e-14
        assert abs((A38(z+h)-base)/h-D)<=abs(h)*bound+1e-12
        assert abs(cexp38(h)-1-h)<=abs(h)**2*exp35(abs(h))/2+1e-15
        assert abs(((z+h)**3-z**3)/h-3*z*z)<=(3*abs(z)+1)*abs(h)+1e-11
print('Chapter 38 passed for quarter turns, curved paths, complex derivative estimates and xi symmetries.')

from cmath import exp as exp39
from math import pi as pi39
def E39(u):return exp39(2j*pi39*u)
assert .5**20<1e-6 and 2**20>1e6 and 2**30>1e9
coef39=[2-1j,0,1j,-3+.5j,1]
for r in (.25,.5,1,1.5):
    vals=[sum(a*(r*E39(j/64))**k for k,a in enumerate(coef39)) for j in range(64)]
    for k in range(-6,7):
        reading=sum(v*E39(-k*j/64) for j,v in enumerate(vals))/64
        expected=coef39[k]*r**k if 0<=k<len(coef39) else 0
        assert abs(reading-expected)<1e-12
        pole=sum((r*E39(j/64))**(-2)*E39(-k*j/64) for j in range(64))/64
        assert abs(pole-(r**(-2) if k==-2 else 0))<1e-12
def edge39(a,b):
    return (b-a)*(a.conjugate()+b.conjugate())/2
def triangle39(a,b,c):
    return edge39(a,b)+edge39(b,c)+edge39(c,a)
a,b,c=1-2j,2+.25j,-.5+1j
u,v,w=(a+b)/2,(b+c)/2,(c+a)/2
assert abs(triangle39(a,b,c))>1
for child in [(a,u,w),(u,b,v),(w,v,c),(u,v,w)]:
    assert abs(4*triangle39(*child)-triangle39(a,b,c))<1e-12
assert 12*(.5**6)/(1-.5)==3/8
print('Chapter 39 passed for circular readings, the missing center, triangular cancellation and tail estimates.')

# Volume I closing chapters. Numerical illustrations, separate from the proofs.
from math import log as ln52, cos as cos52, pi as pi52, sqrt as sqrt52
from cmath import exp as e52
for j in range(201):
    u=j*pi52/100
    assert abs(3+4*cos52(u)+cos52(2*u)-2*(1+cos52(u))**2)<1e-12
for y in (0,1,pi52/(2*ln52(2)),13.2):
    z,w=2**(-1j*y),3**(-1j*y)
    assert abs(1+2*z+z*z+w-z*z*w-sum(a*n**(-1j*y) for n,a in [(1,1),(2,2),(4,1),(3,1),(12,-1)]))<1e-12
    def product52(s):
        ans=1
        for p in (2,3,5,7,11,13,17,19,23):ans/=1-p**(-s)
        return abs(ans)
    for x in (1.001,1.2,2,3):
        assert product52(x)**3*product52(x+1j*y)**4*product52(x+2j*y)>=1-1e-12
roots=[e52(2j*pi52*k/11) for k in range(11)]
assert abs(sum(abs((1+z)**2+w*(1-z*z))**2 for z in roots for w in roots)/121-8)<1e-12
def lean52(t):
    return sum(e52(-pi52*t*(25*(m*m+n*n)+30*m*n)/20).real for m in range(-24,25) for n in range(-24,25))
for t in (.15,.25,.5,1,2.3,5):
    assert abs(lean52(t)-lean52(1/t)/t)<1e-12
assert 625-(31/2)**2==(9**2*19)/4 and 578*ln52(2)>400
print('Volume I closing examples passed for three heights, torus averages and reciprocal leaning frames.')
