"""Executable checks for Part VI, Chapters 53 to 57. Run with assertions enabled."""
from borrow import P,Q,M,PLANS,borrowed,direct,lane,stitch,sample
from itertools import product
from fractions import Fraction as F
from math import isqrt
from return_trip import data

def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
for p in (17,97,P,Q):
    assert prime(p)
for p,m,j,k in [(17,4,9,15),(97,22,49,86)]:
    assert (m*m+1)%p==0 and 2*j%p==2*m*k%p==1
for x in range(-824,825):
    a,b=x%17,x%97
    z=a+17*((b-a)*40%97)
    assert (z-1649 if z>824 else z)==x
assert (19*(-16)-18*17,19*17-18*16)==(-610,35)
assert 2*(2+4+2+2+2)+8+2*7==46
assert (40*17)%97==1 and 100*32+4*99+14==3610

def read(v,w,p):
    return [sum(a*pow(w,i*j,p) for i,a in enumerate(v))%p for j in range(len(v))]
def tab(name):
    return [row.split('|') for row in data[name].split(';')]
a=[1,2,0,0,0,0,0,-1]
b=[2,-1,1,0,0,0,0,0]
c=[3,2,-1,2,0,0,0,-2]
assert direct(a,b)==c
from pathlib import Path
wheel_text = (Path(__file__).parent / 'chapters/54-wheel.md').read_text('utf8')
products = list(map(int, tab('bill54')[-1][1:]))
assert products == [x*y % 17 for x,y in zip(read(a,2,17),read(b,2,17))]
total = sum(products)
assert f'The products add to {total}.' in wheel_text
inverse = pow(len(products), -1, 17)
q, remainder = divmod(total * inverse, 17)
assert remainder == c[0]
assert f'{total} × {inverse} = {total*inverse} = {q} × 17 + {remainder}.' in wheel_text
assert [[int(t) for t in r[1:]] for r in tab('bill54')[1:]]==[read(v,2,17) for v in [a,b,c]]
for p,w in [(17,2),(97,33)]:
    assert pow(w,4,p)==p-1
    for v in product((-1,0,1),repeat=8):
        r=read(v,w,p)
        assert (sum(r[i]*r[-i] for i in range(8))-8*sum(t*t for t in v))%p==0
    assert lane(a,b,p,w,pow(8,-1,p))==[z%p for z in c]
    for i,j in product(range(8),repeat=2):
        x=[int(k==i) for k in range(8)]
        y=[int(k==j) for k in range(8)]
        assert lane(x,y,p,w,pow(8,-1,p))==direct(x,y)
assert M==503369729 and P*5853==Q*1756+1
assert stitch(813,9085)==1401759 and stitch(9184,25497)==-1244294
for j in (-M//2+1,-163840000,-1,0,1,163840000,M//2):
    assert stitch(j%P,j%Q)==j
for n,plans in PLANS.items():
    for p,w,inv in plans:
        assert pow(w,n//2,p)==p-1 and n*inv%p==1
    x,y=sample(n)
    # Third formulation: scatter each pair into a cyclic bucket.
    expected=[0]*n
    for i,a0 in enumerate(x):
        for j,b0 in enumerate(y):
            expected[(i+j)%n]+=a0*b0
    assert expected==direct(x,y)==borrowed(x,y)
    for s in [400,-400]:
        assert borrowed([s]*n,[400]*n)==[400*s*n]*n
    if n in [512,1024]:
        assert expected[0]=={512:-1244294,1024:1401759}[n]
for r in tab('marks55')[1:]:
    n,u,v=[int(x.replace(',','')) for x in r]
    assert n*(2*n-1)==u and 9*n*(n.bit_length()-1)+17*n-4==v
for row in tab('listen56')[1:]:
    h,l,r,g=map(F,row)
    assert (2+h)*(3+4*h)==l and (2-h)*(3-4*h)==r and l-r==g==22*h
assert 96**3+96000==980736 and 97**3+97000==1009673
for a,b,x,y in product(range(-3,4),repeat=4):
    for h in [F(1,10),F(1,100),F(5)]:
        plus=(x+h*y)*(a+h*b)
        minus=(x-h*y)*(a-h*b)
        assert (plus-minus)/(2*h)==x*b+y*a
        assert (plus+minus)/2==x*a+h*h*y*b
for a,b,x,y in product(range(25),repeat=4):
    plus=(x+5*y)*(a+5*b)%125
    minus=(x-5*y)*(a-5*b)%125
    assert (plus+minus)*13%25==x*a%25
    assert (((plus-minus)%125)//5)*13%25==(x*b+y*a)%25
for p in (3,5,7,11):
    for c in range(p*p):
        roots=[j for j in range(p) if (j*j-c)%p==0]
        for m in roots:
            children=[j for j in range(p) if ((m+j*p)**2-c)%(p*p)==0]
            assert children==[j for j in range(p) if ((m*m-c)//p+2*m*j)%p==0]
            if m:assert len(children)==1
assert [j for j in range(125) if (j*j+1)%125==0]==[57,68]
assert [j for j in range(125) if (j*j-25)%125==0]==[5,20,30,45,55,70,80,95,105,120]
print("Chapters 53-57 passed: CRT, Fourier pairing, three cyclic products, collision and lifting.")
