"""Small exact checks of CX. No numerical proxy for a spectral price."""
from itertools import product
from math import comb
from fractions import Fraction as Q

def check(m):
    n=2**m
    H=[[(-1)**((i&j).bit_count()) for j in range(n)] for i in range(n)]
    B=[r.copy() for r in H]
    for i in range(n):
        B[i]=[x+30*(i+1)*y for x,y in zip(B[i],B[(i+1)%n])]
    assert all((x-y)%30==0 for a,b in zip(H,B) for x,y in zip(a,b))
    for a in range(1, 4 if m<3 else 2):
        modulus=2**a
        def killed(M,v):
            return all(sum(x*y for x,y in zip(row,v))%modulus==0 for row in M)
        count=0
        for v in product(range(modulus),repeat=n):
            assert killed(H,v)==killed(B,v)
            count+=killed(B,v)
        assert count==2**sum(comb(m,j)*min(j,a) for j in range(m+1))
        print(n,modulus,count)
for m in (1,2,3):
    check(m)
for b in range(1,257):
    t_squared=Q(2*b+1,b*b)
    assert (1+Q(1,b))**2==1+t_squared
print('7 modular panels and 256 exact threshold identities passed')
