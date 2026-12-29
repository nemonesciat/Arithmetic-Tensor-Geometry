"""Exact small cases for Admissible contraction, CPython >=3.10, standard library."""
from itertools import combinations, product, permutations
from collections import Counter
from math import gcd,lcm
from fractions import Fraction as F
def sign(a):return (-1)**a.bit_count()
def walsh(g):
    a=list(g)
    k=1
    while k<len(g):
        for j in range(len(g)):
            if j&k:
                u,v=a[j^k],a[j]
                a[j^k],a[j]=u+v,u-v
        k*=2
    return a
def slopes(g):
    h=walsh(g); norm=sum(map(abs,h))
    return {s:(1 if v>0 else -1,F(abs(v),norm)) for s,v in enumerate(h) if v}
def atoms(n,S):
    return {(s,b):w/2**(n-1) for s,(e,w) in S.items() for b in range(1<<n) if sign(b)==e}
def matching(nodes,neighbours,parity):
    mates={}
    def add(i,seen):
        for j in neighbours(i):
            if j in nodes and j not in seen:
                seen.add(j)
                if j not in mates or add(mates[j],seen):
                    mates[j]=i;return True
        return False
    for i in nodes:
        if parity(i)==1:add(i,set())
    return len(mates)
def kernel(n,S,t):
    full=(1<<n)-1
    edges={}
    for s,(e,_) in S.items():
        a=(0,s&t);b=(1,s&(full^t))
        edges.setdefault(a,[]).append((b,e))
        edges.setdefault(b,[]).append((a,e))
    label={};bal=0
    for v in edges:
        if v in label:continue
        todo=[v];label[v]=1;ok=True
        while todo:
            a=todo.pop()
            for b,e in edges[a]:
                if b not in label:label[b]=label[a]*e;todo.append(b)
                elif label[b]!=label[a]*e:ok=False
        bal+=int(ok)
    return len(S)-len(edges)+bal
def dimension(n,S):
    return sum(kernel(n,S,t) for t in range(1,1<<(n-1)))
def rational_rank(rows):
    # Fraction-free elimination over Q, with row content removed.
    piv={}
    for r in rows:
        while r:
            i=min(r)
            if i not in piv:piv[i]=r;break
            v=piv[i];a,b=v[i],r[i]
            d={j:a*r.get(j,0)-b*v.get(j,0) for j in r.keys()|v.keys()}
            g=gcd(*d.values())
            r={j:x//g for j,x in d.items() if x}
    return len(piv)
def inspect(n,g,check=False):
    S=slopes(g);D=dimension(n,S)
    if not D:
        nu=matching(S,lambda s:(s^(1<<j) for j in range(n)),sign)
        costs=(len(S)*2**(n-1), (len(S)-nu)*2**(n-1), 2**(n-1)*lcm(*(w.denominator for e,w in S.values())))
    else:costs=None
    if check:
        A=atoms(n,S)
        rows=[{x*(1<<n)+(b^(x&s)):1 for x in range(1<<n)} for s,b in A]
        assert len(A)-rational_rank(rows)==D
        if costs:
            def adj(p):
                s,b=p
                for j in range(n):
                    for k in (0,1):yield s^(1<<j),b^(k<<j)
            assert len(A)-matching(A,adj,lambda p:sign(p[0]))==costs[1]
        t=F(len(g),sum(map(abs,walsh(g))))
        for x in range(len(g)):
            w=Counter()
            for (s,b),v in A.items():w[b^(x&s)]+=v
            assert all(w[a]==(1+t*g[x]*sign(a))/len(g) for a in range(len(g)))
    return D,costs
for n in (2,3,4):
    idx=[x for x in range(1<<n) if x.bit_count()>=2];c=Counter()
    for k in range(1<<len(idx)):
        g=[1]*(1<<n)
        for j,x in enumerate(idx):
            if k>>j&1:g[x]=-1
        d,costs=inspect(n,g,n<=3 or k%137==0)
        c[costs]+=1
    print("n",n,"affine classes",sum(c.values()),"rigid (D,K,U) or None:",dict(c))
for n in range(3,8):
    g=[(-1)**((x&1)*((x>>1).bit_count())) for x in range(1<<n)]
    assert inspect(n,g,n==4)==(0,(2**(n+1),2**n,2**(n+1)))
    if n>=4:
        h=[sign(x&3) if sign(x>>2)==-1 else 1 for x in range(1<<n)]
        assert inspect(n,h,n==4)==(0,(2**(n+1),)*3)
print("star and two-block costs through seven sites")
g=[(-1)**(x.bit_count()*(x.bit_count()-1)//2) for x in range(16)]
print("clique facet fibre dimension",inspect(4,g,True)[0])
# Six-edge overlap graph for the four-variable pair model. Enumerate all two-row packings.
def pairs(n):return list(combinations(range(n),2))
def table(rows,n):
    return [Counter((a>>i&1,a>>j&1) for a in rows) for i,j in pairs(n)]
def feasible(rows):return all(max(c.values())<=1 for c in table(rows,4))
assert any(feasible(r) for r in combinations(range(16),2))
assert not any(feasible(r) for r in combinations(range(16),3))
eight=[a for a in range(16) if sign(a)==1]
twelve=[a for a in range(16) if a.bit_count() in (1,2)]+[15,15]
for rows in (eight,twelve):
    assert all(len(c)==4 and set(c.values())=={len(rows)//4} for c in table(rows,4))
print("K4 pair model: packing 2/4, exact lifts at 8 and 12")
# All admissible overlap bijections for a triangle of binary contexts at denominator 4.
def holonomy_triangle(parity):
    L=[[(a,a^e) for a in (0,1) for _ in (0,1)] for e in parity]
    P=[[p for p in permutations(range(4)) if all(L[i][a][1]==L[(i+1)%3][p[a]][0] for a in range(4))] for i in range(3)]
    return max(sum(h[g[f[i]]]==i for i in range(4)) for f,g,h in product(*P))
for p in product(range(2),repeat=3):
    assert holonomy_triangle(p)==(4 if sum(p)%2==0 else 0)
print("8 triangle parity systems: all compatible permutations")
# Four-party clique: normalized full-correlation functional <=1/4 locally, algebraic <=1.
# At t=1/2 and sample size 192, pack 128 local rows, leaving 64 rows at t=1.
base=atoms(4,slopes(g))
assert len(base)==128 and set(base.values())=={F(1,128)}
assert max(sum(g[x]*sign(s&x)*sign(b) for x in range(16)) for b,s in product(range(16),repeat=2))==4
for x in range(16):
    freq=Counter(b^(x&s) for s,b in base)
    for a in range(16):
        assert 6*(2+sign(a)*g[x])-freq[a]==4*(1+sign(a)*g[x])
print("clique: 128 fixed rows at N=192 attain the Bell upper bound")
from clique import rows
opt=list(rows(4))
for x in range(16):
    freq=Counter(b^(x&s) for s,b in opt)
    for a in range(16):
        assert 3*(2+sign(a)*g[x])-freq[a]==2*(1+sign(a)*g[x])
print("clique: 64 fixed rows at N=96 attain the Bell upper bound")
print("all checks passed")
