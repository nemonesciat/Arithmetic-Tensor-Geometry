"""Independent integer searches for the final workshops."""
from itertools import product
from fractions import Fraction
from math import isqrt, cos, pi
from collections import Counter
for u,v in product(range(-5,6),repeat=2):
    for w,z in product(range(-5,6),repeat=2):
        a=u*u+v*v
        b=u*w+v*z
        c=w*w+z*z
        if c:
            t=Fraction(-b,c)
            assert (u+t*w)**2+(v+t*z)**2==a-Fraction(b*b,c)
            assert (u+t*w)*w+(v+t*z)*z==0
assert 19**4+12**4==151057 and 21**4+8**4==198577
assert 1-10/1024>100/101
for n in range(2,501):
    assert cos(pi/(2*n))**n>=1-pi*pi/(8*n)
def bills(N):
    marks={i*i+j*j:(i,j) for i,j in product(range(N+2),repeat=2)}
    for r in sorted(marks):
        if 4*N+r not in marks:continue
        x,y=marks[r];u,v=marks[4*N+r]
        if (u-x)%2:u,v=v,u
        assert (u-x)%2==(v-y)%2==0
        a,b,c,d=(u+x)//2,(v+y)//2,(y-v)//2,(u-x)//2
        assert a*d-b*c==N and a*a+b*b+c*c+d*d==2*N+r
        return 2*N+r
assert [bills(n) for n in (4,7,14,23,105)]==[8,15,30,51,211]
def vectors(k,budget):
    if not k:
        yield ()
        return
    for i in range(-isqrt(budget),isqrt(budget)+1):
        for tail in vectors(k-1,budget-i*i):
            yield (i,)+tail
winners={}
for a,b,c,d in vectors(4,211):
    det=abs(a*d-b*c)
    S=a*a+b*b+c*c+d*d
    winners[det]=min(S,winners.get(det,212))
for N in range(1,106):
    assert winners.get(N,212)==min(212,bills(N))
print('Chapters 49 and 50 passed. Checked all integer boards through cost 211.')
# Evaluate the determinant at three pencil settings, independently of
# the face bounds, parity cases and coefficient expansion in the text.
def det(a,b,c,d):return a*d-b*c
slices=[(v,sum(x*x for x in v),det(*v)) for v in vectors(4,22)]
by_budget={k:[t for t in slices if t[1]<=k] for k in range(23)}
hist=Counter()
boxes=set()
count=0
for (a,b,c,d),m,A in slices:
    for (e,f,g,h),n,C in by_budget[22-m]:
        count+=1
        B=det(a+e,b+f,c+g,d+h)-A-C
        D=B*B-4*A*C
        S=m+n
        assert 4*abs(D)<=S*S
        if D and D%105==0:
            hist[105,S]+=1
            boxes.add((a,b,c,d,e,f,g,h))
        if D and D%3==0:hist[3,S]+=1
assert min(s for p,s in hist if p==3)==5
assert min(s for p,s in hist if p==105)==22
assert count==1025649
# Reconstruct the orbit using setting exchanges and slice signs.
# In this row-major slice order the switch masks are 2, 1 and 4.
base=(3,0,0,2,0,2,2,1)
images=set()
for swap,flip,overall in product(range(8),range(8),(-1,1)):
    images.add(tuple(overall*base[j^swap]*(-1)**bin(j&flip).count('1') for j in range(8)))
assert boxes==images and len(images)==128
assert [t for t in range(35) if (96+9*t*t)%105==0]==[1,6,29,34]
assert 22+4*Fraction(-2,9)+9*Fraction(-2,9)**2==22-Fraction(4,9)
print('Chapter 51 checked',count,'signed integer arrays through cost 22. Winners for 105:',hist[105,22])
