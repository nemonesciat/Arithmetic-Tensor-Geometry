"""Finite checks for Adjacency, interaction and locality. Python 3.10+, no dependencies."""
from itertools import product, combinations
from fractions import Fraction as F
from math import gcd
from functools import reduce

def par(x):return x.bit_count()%2
def trans(f,walsh=True):
    a=list(f)
    k=1
    while k<len(a):
        for i in range(len(a)):
            if i&k:
                u,v=a[i^k],a[i]
                a[i^k],a[i]=(u+v,u-v) if walsh else (u,v-u)
        k*=2
    return a
def phase(n,clique,flip=False):
    return [(-1)**((x.bit_count()*(x.bit_count()-1)//2 if clique
                  else (x&1)*par(x>>1))+int(flip and x==0)) for x in range(1<<n)]
def norm(g):return F(sum(map(abs,trans(g))),len(g))
def rank(rows):
    basis={}
    for v in rows:
        while v:
            j=v.bit_length()
            if j not in basis:
                basis[j]=v;break
            v^=basis[j]
    return len(basis)
def minors(M,k):
    def det(A):
        if len(A)==1:return A[0][0]
        return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in A[1:]]) for j,v in enumerate(A[0]))
    def sets():return combinations(range(len(M)),k)
    return reduce(gcd,(det([[M[i][j] for j in J] for i in I]) for I in sets() for J in sets()))
def smith(M):
    ds=[1]+[minors(M,k) for k in range(1,len(M)+1)]
    return [d//ds[i] for i,d in enumerate(ds[1:]) if d]
def degree(g):
    return max([0]+[i.bit_count() for i,c in enumerate(trans(g,False)) if c%4])
total=0
for n in (2,3,4):
    for g in product((1,-1),repeat=2**n):
        d=degree(g)
        coeff=trans(g,False)
        if d>=2:
            assert norm(g)>=3-F(4,2**d)
            if d==n:
                assert (norm(g)==3-F(4,2**d))==(max(map(abs,trans(g)))==2**n-2)
        else:assert norm(g)==1
        if d>0:
            assert all(c%(2**((i.bit_count()+d-1)//d))==0 for i,c in enumerate(coeff))
        total+=1
print(total,"Boolean phases through four parties (n>=2): order bound, extremizers, binary precision")
total=0
for n in range(2,7):
    pairs=list(combinations(range(n),2))
    for mask in range(1<<len(pairs)):
        rows=[0]*n
        for i,(a,b) in enumerate(pairs):
            if mask>>i&1:rows[a]|=1<<b;rows[b]|=1<<a
        g=[(-1)**sum(par(x&rows[j]&((1<<j)-1)) for j in range(n) if x>>j&1) for x in range(1<<n)]
        assert norm(g)==2**(rank(rows)//2)
        total+=1
print(total,"labelled simple graphs through six vertices (n>=2): Walsh norm")
# For each bipartition, find an actual relabelling of both grouped inputs
# together with one outcome flip per side. Check the entire sign tensor.
def mapping(n,mask):
    vals=[x for x in range(1<<n) if x&mask==x]
    pivot=1 if mask&1 else 0

    return {x:x^((x&~1).bit_count()%2 if pivot else 0) for x in vals}
cuts=entries=0
for n in range(4,10):
    N=1<<n
    for flip in (0,1):
        s,c=[phase(n,k,flip) for k in (0,1)]
        for L,g in [(2,s),(1<<(n//2),c)]:
            assert norm(g)==(L+2-F(2*(L+L*L),N) if flip else L)
            assert degree(g)==(n if flip else 2)
        for A in range(1,N-1,2):
            B=N-1-A
            ma,mb=mapping(n,A),mapping(n,B)
            for m in (ma,mb):
                assert set(m)==set(m.values())
            for x in range(N):
                u,v=x&A,x&B
                y,z=ma[u],mb[v]
                # Undo two internal quadratic phases. Both carry the same flip at zero.
                assert s[x]==c[y|z]*s[u]*c[y]*s[v]*c[z]
                entries+=1
            cuts+=1
        if n in (4,5,6):
            print("n",n,"corner flip",flip,"norms",norm(s),norm(c))
print(cuts,"cut relabellings,",entries,"setting comparisons, both outcome parities follow by multiplication")
M=[[3,3,1,1],[3,1,1,3],[1,1,3,3],[1,3,3,1]]
assert smith(M)==[1,2,8]
print("count Smith factors",smith(M))
# Exhaust deterministic vertices and construct star simulation (32 equally likely assignments).
s,c=phase(4,0),phase(4,1)
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
w=[0]*256
vals=[]
for b,m in product(range(16),repeat=2):
    g=[(-1)**(par(b)^par(x&m)) for x in range(16)]
    vals.append(dot(c,g))
    if dot(s,g)==8:
        for x in range(16):w[16*x+(b^(x&m))]+=1
assert set(vals)=={-4,4}
assert all(v==2+s[x]*(-1)**par(a) for (x,a),v in zip(product(range(16),repeat=2),w))
print("256 deterministic vertices, clique inequality, 32-atom star model reproduced")
# Signed integral extension by multidimensional inclusion-exclusion on 8 measurement labels.
def marginal(Fs):
    return [sum(weight for j,weight in enumerate(Fs) if (j&sel)==out)
            for sel in selectors for out in range(256) if out&sel==out]
selectors=[sum(1<<(2*i+((x>>i)&1)) for i in range(4)) for x in range(16)]
mom=[0]*256
for S in range(256):
    for x,sel in enumerate(selectors):
        if S&sel==S:
            mom[S]=sum(2+c[x]*(-1)**par(a) for a in range(256) if a&sel==a and a&S==S)
            break
weights=[sum((-1)**(par(T)^par(S))*mom[T] for T in range(256) if S&T==S) for S in range(256)]
assert marginal(weights)==[2+c[x]*(-1)**par(a) for x,sel in enumerate(selectors) for a in range(256) if a&sel==a]
print("signed integral clique extension: mass",sum(weights),"minimum entry",min(weights))


def partitions(n):
    if n==1:
        yield (1,)
    else:
        bit=1<<(n-1)
        for blocks in partitions(n-1):
            yield blocks+(bit,)
            for j in range(len(blocks)):
                yield blocks[:j]+(blocks[j]|bit,)+blocks[j+1:]
count=0
for n in range(2,9):
    c=phase(n,1)
    for blocks in partitions(n):
        k=len(blocks)
        red=phase(k,1)
        assert norm(red)==1<<(k//2)
        if n>=4 and n%2==0:
            assert (norm(red) > 1<<(n//2-1))==(n==k)
        for x in range(1<<n):
            internal=1; z=0
            for i,b in enumerate(blocks):
                internal*=c[x&b]; z|=par(x&b)<<i
            assert c[x]==internal*red[z]
        count+=1
print(count,"partitions, exact clique compression (2 through 8 sites)")
print("all checks passed")
