"""Independent verification of the short witnesses and the field examples."""
from pathlib import Path
from itertools import product
from collections import Counter
R=range(16)
def g(x):return (-1)**(x.bit_count()//2)
def s(a):return (-1)**a.bit_count()
# Independent direct formula for the face; encode local output bits at both settings.
table=[(b,b^x) for x in R for b in R if s(b)==-g(x)*s(x)]
for name in ['det','shared']:
    w=[int(x) for x in Path(name+'.txt').read_text().strip()]
    assert len(w)==128
    for x in R:
        C=Counter()
        for (b,c),v in zip(table,w):C[(b & (15^x)) | (c & x)]+=v
        assert all(C[a]==4+g(x)*s(a) for a in R)
    print(name,'all 256 cells checked')
# Verify the paired witness as an actual mixture of independent product responses.
pairs=[tuple(map(int,r.split())) for r in Path('pairs.txt').read_text().splitlines()]
assert sorted(i for pair in pairs for i in pair)==[i for i,x in enumerate(w) if x]
assert len(pairs)==24
for i,j in pairs:
    assert sum((a^b).bit_count() for a,b in zip(table[i],table[j]))==1
print('24 disjoint single-setting pairs')
D={1,3,4,5,9}
assert Counter((x-y)%11 for x in D for y in D if x!=y)=={i:2 for i in range(1,11)}
for p,l in [(2,3),(2,4),(3,3),(5,3)]:
    Z=list(product(range(p),repeat=l))
    V=[v for v in Z if next((i for i in v if i),0)==1]
    def dot(a,b):return sum(i*j for i,j in zip(a,b))%p
    assert 1+len(V)*(p-1)==p**l
    A=[[dot(v,z) for z in Z] for v in V]
    for i,f in enumerate(A):
        for h in A[:i]:
            assert set(Counter(zip(f,h)).values())=={p**(l-2)}
    print('pair model',p,l,len(V),'settings verified')
