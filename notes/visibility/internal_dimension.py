"""Small independent checks for Paper XXIX. Standard library only."""
from itertools import product, combinations
from math import comb, gcd, prod

def divisors(h):
    return [d for d in range(1,h+1) if h%d==0]

def profile_test(n,edges,f):
    # x <= y means that y requires x. Ideals are encoded by bit masks.
    ideals=[m for m in range(1<<n) if all(not (m>>y&1) or m>>x&1 for x,y in edges)]
    def hist(w):
        return tuple(min(f+1,sum(1-(m>>i&1) for m in w)) for i in range(n))
    def valid(w,d):
        return (sum(m&d!=d for m in w)<=f and
                all((d>>i&1) or sum(1-(m>>i&1) for m in w)>f for i in range(n)))
    states={hist(w):w for w in product(ideals,repeat=f+1)}
    predicted={c for c in product(range(f+2),repeat=n) if all(c[x]<=c[y] for x,y in edges)}
    assert set(states)==predicted
    signatures=set()
    for c in states:
        chain=tuple(sum(1<<i for i in range(n) if c[i]<=j) for j in range(f,-1,-1))
        assert hist(chain)==c and all(m in ideals for m in chain)
        outputs=[]
        for k in range(f+1):
            w=chain+(0,)*(f-k)
            answers=[d for d in ideals if valid(w,d)]
            assert len(answers)==1
            outputs.append(answers[0])
        signatures.add(tuple(outputs))
    assert len(signatures)==len(states)
    # All partial increments are injective on the common nonterminal domain.
    domain={c for c in states if max(c)<=f}
    for m in ideals:
        image={tuple(c[i]+1-(m>>i&1) for i in range(n)) for c in domain}
        assert image<=predicted and len(image)==len(domain)
    # Independent count of descending words of horizon f+1.
    assert sum(all(a&b==b for a,b in zip(w,w[1:]))
               for w in product(ideals,repeat=f+1))==len(states)
    # Reversible learner with errors: try every horizon-N multichain
    # encoded by its counts, every fault budget below N, and every prefix.
    N=f+1
    for c in states:
        cuts=[sum(1<<i for i in range(n) if c[i]<=j) for j in range(N)]
        for faults in range(N):
            order=cuts[:faults]+cuts[faults:][::-1]
            assert hist(order)==c
            for k in range(1,N+1):
                blanks=max(0,faults+1-k)
                padded=order[:k]+[0]*blanks+[(1<<n)-1]*(N-k-blanks)
                target=order[k-1]
                assert sum(m&target!=target for m in padded)<=faults
                assert all((target>>i&1) or sum(1-(m>>i&1) for m in padded)>faults
                           for i in range(n))
    for w in product(ideals,repeat=f+2):
        d=sum(1<<i for i,x in enumerate(hist(w)) if x<=f)
        assert all(m==d for m in ideals if valid(w,m))
    return len(states)

def dimension_test(H,f):
    ds=divisors(H)
    ps=[q for q in ds if len(divisors(q))==2]
    sizes=[sum(q**i in ds for i in range(1,H+1)) for q in ps]
    edges=[]
    offset=0
    for a in sizes:
        edges.extend((offset+i,offset+i+1) for i in range(a-1))
        offset+=a
    count=profile_test(offset,edges,f)
    assert count==prod(comb(a+f+1,a) for a in sizes)
    print("H, faults, states",H,f,count)

def shift_test():
    for p in (2,3):
        for H in range(1,7):
            for m in range(H+1):
                size=len({x*p**m%p**H for x in range(p**H)})
                assert size==p**(H-m)
                for d in divisors(H):
                    if m%d:
                        continue
                    # Reshape low digits into d parallel streams.
                    def split(x):
                        return tuple(sum((x//p**(i*d+j)%p)*p**i for i in range(H//d))
                                     for j in range(d))
                    for x in range(p**H):
                        assert split(x*p**m%p**H)==tuple(z*p**(m//d)%p**(H//d) for z in split(x))
            for ms in product(range(H+1),repeat=3):
                assert divisors(gcd(H,*ms))==[d for d in divisors(H) if all(m%d==0 for m in ms)]

def channel_test():
    # Binary schedules with an absent feature omitted at least w times.
    for n in range(1,7):
        words=list(product((0,1),repeat=n))
        for w in range(1,n+1):
            for e in range(n+1):
                for f in range(3):
                    # Erasure positions first by symmetry. Count substitutions
                    # to the two nearest admissible clean words directly.
                    good=[q[e:] for q in words if q.count(0)>=w]
                    collision=any(r.count(0)<=f and any(sum(a!=b for a,b in zip(r,q))<=f
                                  for q in good) for r in product((0,1),repeat=n-e))
                    assert collision==(w<=e+2*f)

if __name__=="__main__":
    shift_test()
    channel_test()
    for H in (6,12,30):
        for f in range(3):
            dimension_test(H,f)
    for f in range(3):
        print("diamond, faults, states",f,profile_test(4,[(0,1),(0,2),(1,3),(2,3)],f))
    print("All checks passed.")
