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
assert len(links)==16
for link in links:
    assert ET.parse(chapter.parent/link).getroot().tag.endswith('svg')
assert (root/'First-Course.pdf').read_bytes().startswith(b'%PDF')
print('Passed: 14,641 matrices, 441 rotations, chapter examples and 16 SVGs.')
assert measures(11,3,-3,11)==(260,130,0)
assert 2*5*13==130<2*3*5*7
a,b=(1,2,2,1),(1,-2,2,1)
assert [sum((x+t*y)**2 for x,y in zip(a,b)) for t in (1,-1)]==[24,16]
assert sum(x*x+y*y==1 for x,y in product(range(-1,2),repeat=2))==4
print('Passed: prime ceiling, channel totals and lattice points.')
