"""Finite regression checks for the examples in Chapter 1."""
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
assert set(links)=={p.relative_to(chapter.parent).as_posix() for p in (chapter.parent/'figures').glob('*.svg')}
assert len(set(links))==29
for link in links:
    assert ET.parse(chapter.parent/link).getroot().tag.endswith('svg')
assert (root/'First-Course.pdf').read_bytes().startswith(b'%PDF')
print('Passed: 14,641 matrices, 441 rotations, chapter examples and 29 SVGs.')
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
