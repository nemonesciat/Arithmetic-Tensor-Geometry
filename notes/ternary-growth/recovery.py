"""Exact finite tests for cyclic self-recovery and packed operations. Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import prod

def descend(d,c):
    for j in reversed(range(d)):
        c += min(c,j)
    return c

def prefix(m,d,c,bits):
    """Floor of rate times 2**bits from direct valuation iteration."""
    w=[m,m+d,m+c]
    for _ in range(bits):
        w=[x+min(x,w[i-1]-1) for i,x in enumerate(w)]
    # A later shortfall always occurs; future discounted deficit is in (0,1).
    return min(w)-1

def decode(a,bits):
    """Only the given rate prefix and its length are inputs."""
    m=(a>>bits)+1
    complement=(m<<bits)-a-1
    if complement.bit_count()<2:
        raise ValueError("need another nonzero digit")
    first=bits-complement.bit_length()+1
    complement ^= 1<<(bits-first)
    second=bits-complement.bit_length()+1
    d=first-1
    c=second-first-1
    for j in range(d):
        if c>=2*j:
            c-=j
        else:
            if c%2:
                raise ValueError("impossible gap")
            c//=2
    if m<1 or c<1 or prefix(m,d,c,bits)!=a:
        raise ValueError("inconsistent prefix")
    return m,d,c

def clock(B,k):
    """Floor at k bits for the original s=(1,3,B)."""
    a=1<<k
    n=3
    while n<=k:
        a-=1<<(k-n)
        n+=B+1
        if n<=k:
            B=descend(B,1)
    return a-1

def recover_product(oracle,alphabet,rmax):
    # Finite catalogue demo. The general tail-box version is on the wiki.
    from itertools import combinations_with_replacement
    cand=[t for r in range(1,rmax+1) for t in combinations_with_replacement(alphabet,r)]
    k=4
    while len(cand)>1:
        lo,hi=oracle(k)
        out=[]
        for t in cand:
            l=sum(clock(b,k) for b in t)
            if l<hi and lo<l+len(t):
                out.append(t)
        cand=out
        k*=2
    return cand[0]

def multiply(A,B):
    m,k,n=len(A),len(B),len(B[0])
    assert k>0 and all(len(r)==k for r in A)
    radix=2*k-1
    left={radix*i+t:x for i,row in enumerate(A) for t,x in enumerate(row)}
    right={radix*m*j+k-1-u:x for u,row in enumerate(B) for j,x in enumerate(row)}
    P=[0]*(radix*m*n)
    for i,x in left.items():
        for j,y in right.items():
            P[i+j]+=x*y
    return P,[[P[radix*(i+m*j)+k-1] for j in range(n)] for i in range(m)]

def approximate(P,B,bits):
    # Evaluate at a finite truncation and round to the requested precision.
    v=Q(clock(B,bits+30)+1,1<<(bits+30))
    y=sum(c*v**i for i,c in enumerate(P))
    return Q(round(y*2**bits),1<<bits)

def unpack(y,D,H,a,q,delta,eps):
    """Given |tau-a/q| <= delta and |y-P(tau)| <= eps."""
    assert q>2*H and (eps+delta*H*D*(D+1)/2)*q**D<Q(1,2)
    R=round(y*q**D)
    P=[]
    for i in reversed(range(D+1)):
        c=R*pow(a,-i,q)%q
        if c>H:
            c-=q
        assert abs(c)<=H
        P.append(c)
        R,z=divmod(R-c*a**i,q)
        assert not z
    assert R==0
    return P[::-1]

def actual_product(p,bs):
    """Expand the Kronecker tensor at depth two, without using the clock."""
    s=[(1,3,b) for b in bs]
    idx=list(product(range(3),repeat=len(bs)))
    def row(i):
        for choices in product(range(2),repeat=len(bs)):
            j=tuple((a-t)%3 for a,t in zip(i,choices))
            yield j,prod(p**(r[b]-t) for r,b,t in zip(s,j,choices))
    F={i:{(i,):1} for i in idx}
    for _ in range(2):
        G={i:{} for i in idx}
        for i in idx:
            for j,w in row(i):
                for a,x in F[i].items():
                    for b,y in F[j].items():
                        m=tuple(sorted(a+b))
                        G[i][m]=G[i].get(m,0)+w*x*y
        F=G
    def val(x):
        n=0
        while x%p==0:
            n+=1
            x//=p
        return n
    return {i:min(map(val,f.values())) for i,f in F.items()}

if __name__=='__main__':
    tested=0
    for m,d,c in product(range(1,5),range(15),range(1,45)):
        k=d+2+descend(d,c)
        assert decode(prefix(m,d,c,k),k)==(m,d,c)
        tested+=1
    print(tested,"cyclic triples decoded")
    for p in (2,3,5):
        u=actual_product(p,[30])
        v=actual_product(p,[31])
        assert all(x==u[i,]+v[j,] for (i,j),x in actual_product(p,[30,31]).items())
    key=(30,31,31)
    def oracle(k):
        lo=sum(clock(b,k) for b in key)
        return lo,lo+len(key)
    assert recover_product(oracle,range(30,35),4)==key
    print("Kronecker coordinate minima checked at depth two; recovered",key)
    A=[[1,2],[-1,1]]
    B=[[1,1],[0,1]]
    P,C=multiply(A,B)
    assert C==[[1,3],[-1,0]]
    print(P,C)
    assert max(map(abs,P))<=3
    # L_50 differs from 7/8 by less than 2^-53. The 80-bit truncation
    # contributes less than 198*2^-80, then rounding costs at most 2^-51.
    y=approximate(P,50,50)
    assert unpack(y,11,3,7,8,Q(1,2**53),Q(1,2**50))==P
    print("scalar reconstruction passed",y)
    for m,k,n in product(range(1,5),repeat=3):
        U=[[i-j for j in range(k)] for i in range(m)]
        V=[[3*i+j-4 for j in range(n)] for i in range(k)]
        assert multiply(U,V)[1]==[[sum(U[i][t]*V[t][j] for t in range(k))
                                  for j in range(n)] for i in range(m)]
    print("64 matrix shapes checked")
