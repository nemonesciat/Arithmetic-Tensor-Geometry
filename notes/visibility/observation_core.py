"""Finite checks for Paper XXVII. No external dependencies."""
from itertools import combinations
from functools import lru_cache

def test(p,h,exhaust=False):
    n=p**h
    def depth(x):
        k=0
        while k<h and x%p==0:
            x//=p
            k+=1
        return k
    target=list(map(depth,range(n)))
    probes=([0,2**(h-1)]+[2**k for k in range(1,h-2)]
            if p==2 and h>=3 else [0]+[p**k for k in range(1,h)])
    for x,d in enumerate(target):
        parity=depth(x)%2
        poss=list(range(parity,h+1,2))
        cost=1
        while len(poss)>1:
            cut=poss[len(poss)//2]-1
            small=depth(x-p**cut)%2==parity
            poss=[j for j in poss if (j<cut)==small]
            cost+=1
        assert poss==[d] and cost<=h.bit_length()
    cells={}
    for x,d in enumerate(target):
        f=tuple(depth(x-y)%2 for y in probes)
        assert cells.setdefault(f,d)==d
    if not exhaust:
        return
    full=(1<<n)-1
    masks=[sum(1<<x for x in range(n) if depth(x-y)%2) for y in range(n)]
    groups=[sum(1<<x for x in range(n) if target[x]==d) for d in range(h+1)]
    def done(c):
        return any(c&g==c for g in groups)
    @lru_cache(None)
    def possible(c,q):
        if done(c):
            return True
        if q==0 or sum(bool(c&g) for g in groups)>2**q:
            return False
        return any(possible(b,q-1) and possible(c^b,q-1)
                   for a in masks if (b:=a&c) and b!=c)
    adaptive=next(q for q in range(h+1) if possible(full,q))
    def resolves(seq):
        cells=[full]
        for a in seq:
            cells=[b for c in cells for b in (c&a,c&~a) if b]
        return all(map(done,cells))
    fixed=next(q for q in range(h+1) if any(resolves(seq)
               for seq in combinations(masks,q)))
    print(p,h,adaptive,fixed)
    assert adaptive==h.bit_length()
    if p>2:
        assert fixed==h
    assert fixed==len(probes)
    # Reconstruct the congruence tree from the two edge colors.
    def split(xs,k):
        if len(xs)==1:
            return
        pending=set(xs)
        while pending:
            part={pending.pop()}
            todo=list(part)
            while todo:
                v=todo.pop()
                found={u for u in pending if depth(u-v)%2!=k%2}
                pending-=found
                part|=found
                todo.extend(found)
            assert part=={u for u in xs if (u-v)%p**(k+1)==0}
            split(part,k+1)
    split(list(range(n)),0)

if __name__=="__main__":
    print("prime height adaptive fixed")
    for p,top,brute in [(2,12,5),(3,8,3),(5,5,2),(7,4,2)]:
        for h in range(1,top+1):
            test(p,h,h<=brute)
