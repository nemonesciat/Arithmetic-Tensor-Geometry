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
src=(root/'chapters/01-ruler.md').read_text('utf8')
figs=set(re.findall(r'\]\(figures/([^)]+)\)',src))
assert len(figs)==11 and figs=={p.name for p in (root/'chapters/figures').glob('*.svg')}
for name in figs:assert ET.parse(root/'chapters/figures'/name).getroot().tag.endswith('svg')
r=PdfReader(root/'Volume-II.pdf')
assert len(r.pages)==23
idx={p.indirect_reference.idnum:n for n,p in enumerate(r.pages,1)}
internal=external=0
for n,page in enumerate(r.pages,1):
    text=page.extract_text()
    assert not re.search(r'\^|\\n|\ufffd|\x00',text),(n,text)
    if 3<=n<13:assert '-adic' not in text.lower()
    if n>=3:assert src.split('\n## ')[n-2].splitlines()[0] in text
    dest=[];boxes=[]
    for a in page.get('/Annots',[]):
        obj=a.get_object()
        boxes.append(obj['/Rect'])
        if '/Dest' in obj:
            dest.append(idx[obj['/Dest'][0].idnum]);internal+=1
        else:
            external+=1
            assert obj['/A']['/URI'].startswith('https://')
    for a,b in combinations(boxes,2):
        assert min(a[2],b[2])<=max(a[0],b[0]) or min(a[3],b[3])<=max(a[1],b[1]),(n,a,b)
    if n==2:assert set(range(3,24))<=set(dest)
    if n>=3:assert {1,2,19,23}<=set(dest)
assert external==3
print('Passed',4*len(vals)**2,'rational pair tests and all chapter checks.',internal,'internal links and',external,'source links.')
