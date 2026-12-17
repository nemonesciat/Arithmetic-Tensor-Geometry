"""Small independent checks of the examples and bounds in Chapters 58–65."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod, sqrt
from pathlib import Path
from measurement import rows

def det(a):
    if not a:
        return 1
    return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in a[1:]])
               for j,x in enumerate(a[0]) if x)

def table(x,n):
    return [[t**j for j in range(n)] for t in x]

def gaps(x):
    return prod(b-a for a,b in combinations(x,2))

def val(d,p):
    assert d
    k=0
    while d%p==0:
        d//=p
        k+=1
    return k

def ev(a,t):
    return sum(x*t**j for j,x in enumerate(a))

assert [ev((2,3,1),t) for t in (0,5,10)]==[2,42,132]
assert list(map(int,[r[-1] for r in rows('send58')[1:]]))==[2,42,132]
for m in range(2,14):
    for h in range(1,9):
        count=sum((b*h+c*h*h)%m==0 and (2*b*h+4*c*h*h)%m==0
                  for b,c in product(range(m),repeat=2))
        assert count==gcd(h,m)*gcd(2*h*h,m)
assert gaps([0,5,10])==250 and gaps([0,1,10])==90
assert Q(90,250)*Q(1,9)*25==1
assert [ev((2,2,-1,1),t) for t in (0,1,3,2)]==[2,4,26,10]
for x in permutations(range(5),4):
    assert det(table(x,4))==gaps(x)
    assert all((2*t*(t-1)*(t-2))%12==0 for t in range(4))
for x in combinations(range(-4,6),5):
    for n in range(2,5):
        gram=[[sum(t**(i+j) for t in x) for j in range(n)] for i in range(n)]
        assert det(gram)==sum(gaps(u)**2 for u in combinations(x,n))
for x,d in [([0,1,3],36),([1,2,-3],400),([1,1,2],0)]:
    assert gaps(x)**2==d
assert sum(gaps(z)**2 for z in combinations(range(4),3))==80
assert sum(gaps(z)**2 for z in combinations([1,2,4,7],2))==84
def volume(s):
    return gaps([-1,-s,s,1])
assert volume(Q(1,3))==Q(256,243) and volume(Q(1,2))==Q(9,8)
assert abs(volume(1/sqrt(5))-64/(25*sqrt(5)))<1e-12
assert Q(6,14)==Q(3,7)
def weights(x):
    return [Q(1,prod(t-a for a in x if t!=a)) for t in x]
for u,v in combinations(range(-19,20),2):
    x=[-1,Q(u,20),Q(v,20),1]
    w=weights(x)
    assert gaps(x)**2<=Q(4096,3125)
    assert sum(map(abs,w))>=4
    assert [sum(t**j*b for t,b in zip(x,w)) for j in range(4)]==[0,0,0,1]
    assert sum((4*t**3-3*t)*b for t,b in zip(x,w))==4
for s in (Q(1,3),Q(1,2),Q(3,4)):
    w=weights([-1,-s,s,1])
    assert sum(map(abs,w))==1/(s*(1-s))
    assert sum(a*a for a in w)==(1+s*s)/(2*s*s*(1-s*s)**2)
assert [round(float(64/(25*sqrt(5))),4),round(5/(sqrt(5)-1),4)]==[1.1449,4.0451]
def costs(x,p):
    return [sum(val(t-a,p) for a in x if t!=a) for t in x]
trials=0
for n in range(2,8):
    for x in combinations(range(12),n):
        v=gaps(x)
        assert v%prod(factorial(i) for i in range(n))==0
        for p in [2,3,5,7]:
            c=costs(x,p)
            assert max(c)>=val(factorial(n-1),p)
            assert sum(c)==2*val(v,p)
            if x==tuple(range(n)):
                assert max(c)==val(factorial(n-1),p)
            trials+=1
assert costs(range(5),2)==[3,1,2,1,3]
assert costs((0,2,4,1,9),2)==[3,2,3,3,3]
assert val(gaps(range(11)),3)==17
# Opposite corners with scores 1 and p^j. The invariant gives a lower
# bound, rounded up to an even valuation of the squared maximum.
for p in [2,3,5,7]:
    for j in range(8):
        upper=min(max(Q(p)**(-i),Q(p)**(i-j))**2 for i in range(j+1))
        assert upper==Q(p)**(-2*(j//2)) and upper*p**j==p**(j%2)
def confluent(x):
    a=[]
    for i,t in enumerate(x):
        k=x[:i].count(t)
        a.append([comb(j,k)*t**(j-k) if j>=k else 0 for j in range(len(x))])
    return a
for x in product(range(3),repeat=5):
    assert det(confluent(x))==prod(b-a for a,b in combinations(x,2) if a!=b)
assert [ev((2,3,-1,5),t) for t in [0,1]]==[2,9]
assert [ev((3,-2,15),t) for t in [0,1]]==[3,16]
for p in [3,5,7]:
    assert det(confluent([0,0,p,p]))==p**4
    assert ev([0,0,-3*p,2],p)==-p**3
    assert ev([0,-6*p,6],p)==0
def board(points):
    return [[1,x,y,x*y] for x,y in points]
for u,v in product(range(-5,6),repeat=2):
    assert det(board([(0,0),(1,1),(2,2),(u,v)]))==-2*(v-u)
    assert det(board([(0,0),(u,0),(0,v),(u,v)]))==u*u*v*v
assert 2**4*12**3==27648
for a,b in [(1,0),(1,1),(3,4),(5,12)]:
    assert det(board([(0,0),(a,b),(-b,a),(a-b,a+b)]))==(a*a+b*b)*(a*a-b*b)
source=Path(__file__).parent/'chapters'
for n in range(58,66):
    s=next(source.glob(str(n)+'-*.md')).read_text('utf8')
    assert s.count('\n## ')==13 and 'Result '+str(n)+'.1' in s
    for i in range(1,9):
        assert s.count('### '+str(i)+'    ')==(2 if i<=6 else 1)
print('Part VII passed, including',trials,'integer placement and prime comparisons.')
