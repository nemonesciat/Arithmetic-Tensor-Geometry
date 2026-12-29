"""Python 3.10+, standard library. Test actual integer divisibility, including cross-block edges."""
from itertools import product, permutations
from math import prod, gcd
from random import Random
import json

PRIMES = (2, 3, 5, 7, 11)
def le(x,y):
    return all(a <= b for a,b in zip(x,y,strict=True))

def box(h):
    return list(product(*(range(x+1) for x in h)))

def number(x):
    return prod(p**v for p,v in zip(PRIMES,x))

def frame(h, clauses):
    # entries of each clause are thresholds, h+1 disables a literal
    assert 2 <= len(h) <= len(PRIMES)
    if not clauses:
        return [1]*3, [number(h)]*3
    a,b=[],[]
    for k,t in enumerate(clauses):
        base = k*(2*max(h)+2)
        for j in range(len(h)):
            a.append(number([base+(v if j==0 else 0) for v in t]))
            b.append(number([base+x+(0 if p==j else t[p]) for p,x in enumerate(h)]))
    if len(a)==2:
        a,b=a*2,b*2
    return a,b

def val(n,p):
    e=0
    while n%p==0:
        e+=1
        n//=p
    return e

def heights(a,b,d):
    return tuple(min(y-x for x,y in zip(sorted(val(i,p) for i in a),
        sorted(val(j,p) for j in b))) for p in PRIMES[:d])

def match(a,b,k):
    edges=[[j for j,y in enumerate(b) if y%(k*x)==0] for x in a]
    owner={}
    def insert(i,seen):
        for j in edges[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in owner or insert(owner[j],seen):
                owner[j]=i
                return True
        return False
    return all(insert(i,set()) for i in range(len(a)))

def verify(h,clauses,allowed):
    a,b=frame(h,clauses)
    assert heights(a,b,len(h))==h
    H=number(h)
    for e in box(h):
        assert match(a,b,H//number(e))==allowed(e), (h,clauses,e)
    return len(a)

def corners(h):
    pts=box(h)[:-1] # top always accepted
    def enum(xs):
        yield ()
        for i,x in enumerate(xs):
            for tail in enum([y for y in xs[i+1:] if not le(x,y) and not le(y,x)]):
                yield (x,)+tail
    return enum(pts)

def test():
    results={}
    for h in [(2,2),(1,1,1),(1,1,1,1)]:
        n=mx=0
        for F in corners(h):
            t=[tuple(x+1 for x in f) for f in F]
            mx=max(mx,verify(h,t,lambda e: not any(le(e,f) for f in F)))
            n+=1
        results[str(h)]=dict(upsets=n,points=n*len(box(h)),max_terms=mx)
    rng=Random(71)
    for _ in range(250):
        h=tuple(rng.randrange(1,4) for _ in range(rng.randrange(2,6)))
        F=rng.choices(box(h)[:-1],k=rng.randrange(1,6))
        verify(h,[tuple(x+1 for x in f) for f in F],lambda e: not any(le(e,f) for f in F))
    results["random_clause_instances"]=250
    n=0
    for _ in range(600):
        r=rng.randrange(3,7)
        a=[number([rng.randrange(3) for _ in range(3)]) for _ in range(r)]
        b=[x*number([rng.randrange(3) for _ in range(3)]) for x in a]
        rng.shuffle(b)
        h=heights(a,b,3)
        g=max(gcd(*(y//x for x,y in zip(a,s))) for s in permutations(b)
              if all(y%x==0 for x,y in zip(a,s)))
        assert number(h)//g==min(number(e) for e in box(h) if match(a,b,number(h)//number(e)))
        n+=1
    results["permutation_comparisons"]=n
    for a,b,expected in [([2,3,1],[6,6,36],2),([2,3,1],[6,1,1],None)]:
        h=heights(a,b,2)
        assert min((number(e) for e in box(h) if match(a,b,number(h)//number(e))),default=None)==expected
    return results

if __name__=="__main__":
    print(json.dumps(test(),indent=2))
