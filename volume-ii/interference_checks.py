"""Independent finite-arithmetic checks for the closing workshop and Part X."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isclose, log, cos, sin, sqrt, pi

def filing(x):
    y=Counter()
    for j,u in x.items():
        for k,v in x.items():
            y[j*k]+=u*v
    return y

def energy(x):
    return sum(abs(v)**2 for v in x.values())

for a,b,c,d in product(range(-5,6),repeat=4):
    A,B,C=a*c,a*d+b*c,b*d
    E=(a*a+b*b)*(c*c+d*d)
    F=A*A+B*B+C*C
    assert B*B-4*A*C==(a*d-b*c)**2
    assert E==B*B+(A-C)**2 and E<=2*F<=3*E
for r in range(1,25):
    for s in range(r,31):
        counts=Counter(i+j for i in range(r) for j in range(s))
        assert energy(counts)==(s-r+1)*r*r+2*sum(i*i for i in range(r))
board={1:1,2:2,4:1,3:1,6:0,12:-1}
b=filing(board)
assert energy(board)==8 and b[6]==4 and b[12]==0
assert [[b[3**i*2**j] for j in range(5)] for i in range(3)]==[[1,4,6,4,1],[2,4,0,-4,-2],[1,0,-2,0,1]]
assert energy(b)==116 and sum(b.values())==16
phi=[sum(gcd(i,j)==1 for i in range(1,j+1)) for j in range(101)]
for n in range(1,101):
    y=filing(dict.fromkeys(range(1,n+1),1))
    rays=n*n+2*sum(phi[j]*(n//j)**2 for j in range(2,n+1))
    assert energy(y)==rays<=n*n*(1+2*log(n))
    assert rays>=n*n*(n.bit_length()-1)/72
    if n in (3,4,6):assert rays=={3:15,4:32,6:86}[n]
assert energy(filing(dict.fromkeys((1,2,4,8),1)))==44
for j in range(100):
    assert (j+3)*(j+2)*(j+1)//6-(j+1)*j*(j-1)//6==(j+1)**2
assert (1+Q(1,4))/(1-Q(1,4))**3==Q(80,27)
for u in [Q(1,9),Q(4),Q(9),Q(1)]:
    assert 4*u/(1+u)**2+((1-u)/(1+u))**2==1
for j in range(360):
    t=j*pi/180
    q=complex(cos(t),sin(t))
    v=energy(filing({1:1,2:1,3:1,6:q}))
    w=3+abs(q+1j)**2
    assert isclose(v,28+8*cos(t)) and isclose(v+4*abs(1-q)**2,36)
    assert isclose(((v-28)/8)**2+((w-5)/2)**2,1)
for a,n in [(Q(0),4),(Q(1,2),2)]:
    assert sum((i+a*j)**2+j*j==1 for i,j in product(range(-3,4),repeat=2))==n
print('Part X passed: 14641 two-hand products, shelves through 100, divisor counts and 360 hinge angles.')
