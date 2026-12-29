"""Independent finite checks. Run with assertions enabled, Python 3.10+."""
from itertools import product
from math import gcd

assert __debug__
def commute(A, B, m):
    def entry(U,V,i,j):
        return sum(U[2*i+k]*V[2*k+j] for k in (0,1)) % m
    return all(entry(A,B,i,j)==entry(B,A,i,j) for i,j in product(range(2), repeat=2))

# Every pair of normalized rows, every matrix over each small residue ring.
for m in range(2,7):
    for u,v in product(range(m), repeat=2):
        probes=((1,u,0,0),(0,0,v,1))
        got={A for A in product(range(m), repeat=4) if all(commute(A,P,m) for P in probes)}
        expect={(a,0,0,b) for a,b in product(range(m),repeat=2)
                if (u*(a-b))%m==0 and (v*(a-b))%m==0}
        assert got==expect and len(got)==m*gcd(u,v,m)

# Triangle edges 01, 12, 20. Fix the first scalar to zero to quotient translations.
print('w01,w12,w20,treeGCD,modulus,extraChoices')
for a,b,c in [(2,3,5),(2,6,15),(4,8,12)]:
    g=gcd(a*b,b*c,c*a)
    for m in [2,3,4,5,8,9,16,25,30]:
        count=sum((a*x)%m==(b*(x-y))%m==(c*y)%m==0 for x,y in product(range(m),repeat=2))
        s=gcd(a,b,c)
        assert count==gcd(m,s)*gcd(m,g//s)
        assert (count==1)==(gcd(g,m)==1)
        print(a,b,c,g,m,count,sep=',')
