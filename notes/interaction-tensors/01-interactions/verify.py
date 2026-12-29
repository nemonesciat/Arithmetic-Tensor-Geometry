from train import train, words, widths, evaluate, transform
from itertools import product
from math import prod
from random import Random
from sympy import Matrix,ZZ,eye,zeros
from sympy.matrices.normalforms import smith_normal_form
rng=Random(173)
tests=0
def check(t,d):
    global tests
    model=train(t,d)
    for i,ds in enumerate(model[1],1):
        A=Matrix(prod(d[:i]),prod(d[i:]),t)
        S=smith_normal_form(A,domain=ZZ)
        assert ds==[abs(int(x)) for x in S.diagonal() if x]
    for m in [0,2,3,4,5,6,8,9,12,24]:
        for v,w in zip(t,words(d)):
            assert evaluate(model,w,m)==(v%m if m else v)
            tests+=1
    return model

d=(3,3,3)
t=[(2,3,12)[i] if i==j==k else 0 for i,j,k in words(d)]
model=check(t,d)
print("Integral Smith profiles",model[1])
for m in (0,2,3,4,6,8,9,12):
    print("modulus",m,"widths",widths(model[1],m))
for d in [(1,),(2,2),(2,3,2),(2,2,2,2),(2,1,3,2)]:
    check([0]*prod(d),d)
    for _ in range(12):
        t=[rng.choice([0,2,3,-6,12]) for w in words(d)]
        check(t,d)
print(tests,"entry checks, 66 trains, Smith diagonals independently computed from unfoldings")
# Check overlap and pointwise product on all Boolean function pairs in 3 bits
fs=[(f,transform(f)) for f in product(range(2),repeat=8)]
for f,a in fs:
    assert transform(a,True)==list(f)
    for g,b in fs:
        c=[0]*8
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                c[i|j]+=x*y
        assert c==transform([x*y for x,y in zip(f,g)])
print(len(fs)**2,"Boolean product pairs")
# Hidden block realization. T contracted at all inputs over {0,1}^3.
G=model[0]
vs=list(product(range(2),repeat=3))
for x,y,z in product(vs,repeat=3):
    A,B,C=[sum((v*h for v,h in zip(vec,core)),zeros(*core[0].shape))
           for vec,core in zip((x,y,z),G)]
    H=eye(3).row_join(-B).col_join(zeros(3).row_join(eye(3)))
    U=zeros(3,1).col_join(C)
    V=A.row_join(zeros(1,3))
    assert H.det()==1
    assert (V*H.inv()*U)[0]==sum(d*a*b*c for d,a,b,c in zip((2,3,12),x,y,z))
print(512,"unit block evaluations")
# t^2=u^2=0. d(a,b)=(a+t*b, u*a); b(0)=1. Solve all coefficients.
for m in [2,3,4]:
    sols=[]
    for mask in (1,2,3):
        count=0
        for a1,a2,a3,b1,b2,b3 in product(range(m),repeat=6):
            t=mask&1; u=(mask>>1)&1
            if all(v%m==0 for v in (a1+t,a2,a3+t*b2,u*a1)):
                count+=1
        sols.append(count)
    assert sols==[m**3,m**3,0]
    print("mod",m,"lifts along t, u and both",sols)
# Nine binary coordinates, three selected trilinear monomials.
coeff=[0]*512
for i,v in enumerate([2,3,12]):
    coeff[73<<i]=v
for p in [2,3,5]:
    sample=[sum(v*p**3 for i,v in enumerate([2,3,12])
                if Q&(73<<i)==73<<i) for Q in range(512)]
    assert transform(sample)==[p**3*v for v in coeff]
    for cut in [3,6]:
        S=smith_normal_form(Matrix(2**cut,2**(9-cut),sample),domain=ZZ)
        diag=[abs(int(x)) for x in S.diagonal() if x]
        assert diag==[p**3*s for s in (1,6,12)]
    print("sample widths at p",p,[sum(s%p**a!=0 for s in diag) for a in range(1,7)])
for xyz in product(range(6),repeat=6):
    a,b,c,d,e,f=xyz
    assert ((2*a+3*b)*(4*c+3*d)*(4*e+3*f)-2*a*c*e-3*b*d*f)%6==0
print("46656 evaluations of the single channel modulo six")
