"""Integer certificate for the characteristic-zero power traces in Liu v1, Thm 45.13."""
from itertools import combinations, product
from math import prod

# Twice the E8 roots in the usual orthonormal basis.
roots=[]
for i,j in combinations(range(8),2):
    for a,b in product((-2,2),repeat=2):
        v=[0]*8
        v[i],v[j]=a,b
        roots.append(tuple(v))
roots += [v for v in product((-1,1),repeat=8) if prod(v)==1]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
S=set(roots)
assert len(S)==240
for u,v in product(roots,repeat=2):
    c,r=divmod(dot(u,v),4)
    assert r==0 and tuple(y-c*x for x,y in zip(u,v)) in S
positive=[u for u in roots if next(x for x in u if x)>0]
assert len(positive)==120
degrees=(2,8,12,14,18,20,24,30)
assert sum(d-1 for d in degrees)==len(positive)
def jacobian(x):
    return [[sum(d*u[j]*dot(u,x)**(d-1) for u in roots) for j in range(8)] for d in degrees]
def determinant(rows):
    # Signed expansion grouped by the set of already chosen columns.
    partial={0:1}
    for row in rows:
        out={}
        for mask,z in partial.items():
            for j,a in enumerate(row):
                bit=1<<j
                if mask&bit:continue
                t=mask|bit
                sign=(-1)**((mask>>(j+1)).bit_count())
                out[t]=out.get(t,0)+sign*z*a
        partial=out
    return partial[255]
X=(1,2,4,8,16,32,64,128)
D=determinant(jacobian(X))
B=prod(dot(v,X) for v in positive)
assert D*B!=0
from fractions import Fraction
# Undo the dilation in the eight power sums and 120 positive roots.
K=Fraction(D,B*2**8)
print('degrees',degrees,'sum',sum(degrees))
print('determinant for doubled roots mod 1009:',D%1009)
print('undilated Jacobian / product of positive roots:',K)
for x in ((1,3,9,27,81,243,729,2187),tuple(range(8)),(0,1,2,3,5,8,13,34)):
    assert determinant(jacobian(x))==K*2**8*prod(dot(u,x) for u in positive)
print('identity also checked at three further points')
