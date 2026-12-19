"""Integer tests of block contraction and the finite-state slope certificate."""
from itertools import product
from fractions import Fraction
from math import inf

def v(x,p):
    if not x:
        return inf
    k=0
    while x%p==0:
        x//=p
        k+=1
    return k

def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

I=(1,0,0,1)

def cost(A,p):
    return min(v(x,p) for x in A)

def cycle(A,p):
    a,b,c,d=A
    t=a+d
    det=a*d-b*c
    if not t and not det:
        assert not any(mul(A,A))
        return
    s=min(v(t,p),Fraction(v(det,p),2) if det else inf)
    H=int(s)
    M=p**(H+1)
    f=lambda n:int(n*s)
    def scaled(x,e):
        if e<0:
            assert x%p**(-e)==0
            return x//p**(-e)
        return x*p**e
    prev=tuple(scaled(x,H) % M for x in I)
    cur=tuple(x%M for x in A)
    seen={}
    X=A
    n=1
    while True:
        k=cost(X,p)
        assert f(n)-H<=k<=f(n)
        assert k==f(n)-H+cost(cur,p)
        state=(n%Fraction(s).denominator,prev,cur)
        if state in seen:
            return seen[state],n-seen[state]
        seen[state]=n
        u=scaled(t,f(n)-f(n+1))
        w=scaled(det,f(n-1)-f(n+1))
        prev,cur=cur,tuple((u*x-w*y)%M for x,y in zip(cur,prev))
        X=mul(A,X)
        n+=1

def wiring(A,B,t,u):
    # Contract all three shared labels separately, including off-diagonal zeros.
    for i,k in product(range(2),repeat=2):
        value=sum((A[2*i+a]*t if a==b==c else 0)*
                  (B[2*a+k]*u if a==b==c else 0)
                  for a,b,c in product(range(2),repeat=3))
        assert value==mul(A,B)[2*i+k]*t*u

def check_three(A,p):
    a,b,c,d,e,f,g,h,i=A
    coeffs=(-(a+e+i),a*e+a*i+e*i-b*d-c*g-f*h,
            -a*(e*i-f*h)+b*(d*i-f*g)-c*(d*h-e*g))
    s=min((Fraction(v(x,p),j) for j,x in enumerate(coeffs,1) if x),default=None)
    X=(1,0,0,0,1,0,0,0,1)
    for n in range(1,25):
        X=tuple(sum(X[3*r+k]*A[3*k+t] for k in range(3))
                for r,t in product(range(3),repeat=2))
        if s is None:
            if n==3:
                assert not any(X)
                return
        else:
            assert int(n*s)-int(2*s)<=cost(X,p)<=int(n*s)

def mix(p,right):
    """Expand the genuine rank-two sum, then compare with its rank-one model."""
    indices=list(product(range(3),repeat=2))
    def weight(s,i,j):
        return p**(s[j]-int(i!=j)) if (i-j)%3 in (0,1) else 0
    def run(changed):
        F={i:{(i,):1} for i in indices}
        levels=[]
        for _ in range(2):
            G={i:{} for i in indices}
            for i in indices:
                for j in indices:
                    x=weight((1,3,31),i[0],j[0])
                    y=weight((31,1,3),i[0],j[0])
                    w=weight(right,i[1],j[1])*(x+y*(1+p*int(changed and i[1]==j[1]==0)))
                    if not w:
                        continue
                    for a,r in F[i].items():
                        for b,s in F[j].items():
                            key=tuple(sorted(a+b))
                            G[i][key]=G[i].get(key,0)+w*r*s
            F=G
            level={}
            for i,f in F.items():
                h=cost(f.values(),p)
                level[i]=(h,{k:(x//p**h)%p for k,x in f.items()})
            levels.append(level)
        return levels
    assert run(True)==run(False)

if __name__=='__main__':
    for p in (2,3,5):
        for right in ((1,1,3),(1,3,30)):
            mix(p,right)
        for n in range(1,33):
            B=(1,1,p**n-1,p**n-1)
            A=(1,1,1,1)
            wiring(A,B,p**3,p**31)
            assert cost(A,p)==cost(B,p)==0 and cost(mul(A,B),p)==n
        cycles=[cycle(A,p) for A in product(range(-2,3),repeat=4)]
        finite=[c for c in cycles if c]
        print(p,len(finite),'non-nilpotent,',len(cycles)-len(finite),
              'nilpotent, maximum state period',max(c[1] for c in finite))
        assert cycle((0,p,1,0),p)[1]%2==0
        for A in product((0,1),repeat=9):
            check_three(A,p)
        for k in range(1,13):
            check_three((0,1,0,0,0,1,p**k,0,0),p)
    print('1572 three-channel cases checked up to length 24 or nilpotence')
    print('96 full-support contractions checked')
    print('6 mixed sums matched initial forms through depth two')
