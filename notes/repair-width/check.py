"""XCVI checks. Run python -I check.py with Python 3.10+. No external packages."""
from itertools import product, combinations
from math import prod, isqrt
from random import Random
import json

def primes(n):
    return [p for p in range(2,n+1) if all(p%q for q in range(2,isqrt(p)+1))]

def match(a,b,k):
    nbr=[[j for j,y in enumerate(b) if y%(x*k)==0] for x in a]
    owner={}
    def push(i,seen):
        for j in nbr[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in owner or push(owner[j],seen):
                owner[j]=i
                return True
        return False
    return all(push(i,set()) for i in range(len(a)))

def val(x,p):
    n=0
    while not x%p:
        x//=p
        n+=1
    return n

def height(a,b,p):
    return min(y-x for x,y in zip(sorted(val(i,p) for i in a),sorted(val(j,p) for j in b)))

def one_step(P):
    d=len(P)
    r=3
    while (r+1)**2<4*d:
        r+=1
    s=(r+1)//2
    labels=[[p] for p in P[:s]]
    for j,p in enumerate(P[s:]):
        labels[j%s].append(p)
    a=[prod(row) for row in labels]+[1]*(r-s)
    H=prod(P)
    b=[H*H]*(s-1)+[H*H//prod(row[j%len(row)] for row in labels) for j in range(r+1-s)]
    assert len(a)==len(b)==r and all(height(a,b,p)==1 for p in P)
    assert not match(a,b,H)
    assert all(match(a,b,H//p) for p in P)
    return r

def staircase(n):
    h=n*n-1
    # sum of (in, n(n-1)-in) and (j,n-1-j)
    a=[6**(n-1)*2**(i*n)*3**((n-1-i)*n) for i in range(n)]+[1]*(n-1)
    b=[2**(h+n-1-j)*3**(h+j) for j in range(n)]+[6**(2*h)]*(n-1)
    assert [height(a,b,p) for p in (2,3)]==[h,h]
    for x,y in product(range(h+1),repeat=2):
        assert match(a,b,2**(h-x)*3**(h-y))==(x+y>=h)
    return (h+1)**2

def sparse():
    # m=4, height 12. Compare the whole observed law with the distinguished row.
    h=12
    X=[0,1,2,12]
    a=[6**h,1,1,1]
    b=[2**(2*h-x)*3**(h+x) for x in X]
    assert [height(a,b,p) for p in (2,3)]==[h,h]
    for x,y in product(range(h+1),repeat=2):
        assert match(a,b,2**(h-x)*3**(h-y))==any(i<=x and h-i<=y for i in X)
    return (h+1)**2

def shared_cost():
    # XCV blocks with fixed spacing. Neutral blocks have all thresholds zero.
    costs=[]
    for subset in [(0,1),(1,2),(1,),(0,1,2)]:
        a,b=[],[]
        for i,(t,u) in enumerate([(1,2),(1,1),(2,1)]):
            if i not in subset:
                t,u=0,0
            g=6**(4*i)
            a.extend([g*2**t*3**u,g])
            b.extend([g*6*3**u,g*6*2**t])
        assert [height(a,b,p) for p in (2,3)]==[1,1]
        costs.append(min(d for d in (1,2,3,6) if match(a,b,6//d)))
    assert costs==[2,3,2,6] and costs[0]*costs[1]<costs[2]*costs[3]
    return costs

def close(n):
    m=64
    while True:
        pp=primes(m)
        for i in range(len(pp)-n+1):
            a,b=pp[i],pp[i+n-1]
            if b**n < a**(n+1):
                return pp[i:i+n]
        m*=2

def cover(n):
    P=close(n)
    H=prod(P)
    pairs=list(combinations(range(n),2))
    guards=[p for p in primes(150) if p not in P]
    tests=0
    for mask in product(range(2),repeat=len(pairs)):
        E=[e for e,m in zip(pairs,mask) if m]
        if not E:
            continue
        a,b=[],[]
        for t,(i,j) in enumerate(E if len(E)>1 else E*2):
            p,q,g=P[i],P[j],guards[t]
            a.extend([p*q*g,g])
            b.extend([H*q*g,H*p*g])
        assert all(height(a,b,p)==1 for p in P)
        assert all(height(a,b,g)==0 for g in guards[:len(a)//2])
        L,rem=divmod(prod(b),prod(a)*H)
        assert not rem
        best=tau=None
        for s in product(range(2),repeat=n):
            ratio=prod(p for p,v in zip(P,s) if v)
            m=match(a,b,H//ratio)
            is_cover=all(s[i] or s[j] for i,j in E)
            assert m==is_cover
            if m:
                best=min(best or ratio,ratio)
                tau=sum(s) if tau is None else min(tau,sum(s))
        for k in range(n+1):
            assert (L*best<=L*P[-1]**k)==(tau<=k)
            tests+=1
    return tests

def normalize():
    rng=Random(96)
    tests=0
    for _ in range(500):
        r=rng.randrange(3,10)
        a=[rng.randrange(250) for _ in range(r)]
        h=rng.randrange(1,12)
        b=[i+h+rng.randrange(70) for i in a]
        b[a.index(min(a))]=min(a)+h
        rng.shuffle(b)
        vals=sorted(set(a+[j-h for j in b]))
        code={vals[0]:0}
        for x,y in zip(vals,vals[1:]):
            code[y]=code[x]+min(y-x,h+1)
        assert max(code.values())<2*r*(h+1)
        for i,j in product(a,b):
            for e in range(-1,h+1):
                assert (i+h<=j+e)==(code[i]<=code[j-h]+e)
                tests+=1
    return tests

if __name__=='__main__':
    pp=primes(400)
    print(json.dumps(dict(one_step_widths={d:one_step(pp[:d]) for d in range(2,65)},
        staircase_points=sum(staircase(n) for n in range(2,8)),
        sparse_points=sparse(),shared_cost_ratios=shared_cost(),
        graph_budgets=sum(cover(n) for n in range(2,6)),
        normalization_comparisons=normalize()),indent=2))
