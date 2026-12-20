"""Independent small-model checks for Paper XXVIII. Python 3.10+, stdlib."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import prod

def depth(x,p,h):
    d=0
    while d<h and x%p==0:
        d+=1
        x//=p
    return d

def scales(h):
    for bits in product((0,1),repeat=h-1):
        yield (0,)+tuple(i for i in range(1,h) if bits[i-1])+(h,)

def gaps(s):
    return list(zip(s,s[1:]))

def quant(s,d):
    return max(i for i in s if i<=d)

def jump(s,t):
    return max(min(j for j in s if j>=i)-i for i in t)

def simulation(p,h):
    points=tuple(range(p**h))
    depths=[depth(x,p,h) for x in points]
    for s,t in product(scales(h),repeat=2):
        table=[[quant(s,depths[(x-y)%len(points)]) for x in points] for y in points]
        task=[quant(t,i) for i in depths]
        def done(cell):
            return len({task[x] for x in cell})<=1
        def parts(cell,col):
            return [tuple(x for x in cell if col[x]==v) for v in {col[x] for x in cell}]
        @lru_cache(None)
        def possible(cell,k):
            if done(cell):
                return True
            if k==0:
                return False
            for col in table:
                sub=parts(cell,col)
                if len(sub)>1 and all(possible(c,k-1) for c in sub):
                    return True
            return False
        def solves(cols):
            cells=[points]
            for col in cols:
                cells=[c for cell in cells for c in parts(cell,col)]
            return all(map(done,cells))
        adapt=p**jump(s,t)
        fixed=1+sum(p**(b-min(u))-1 for a,b in gaps(s) if (u:=[i for i in t if a<i<b]))
        assert possible(points,adapt) and not possible(points,adapt-1)
        assert any(solves(cols) for cols in combinations(table,fixed))
        assert not any(solves(cols) for cols in combinations(table,fixed-1))
    print("All scale pairs passed",p,h)

def visible(c,p,h):
    return (0,)+tuple(t for t in range(1,h) if c[t-1]!=c[t] and not
        (p==2 and all(v==c[t-1] for v in c[t+1:])))+(h,)

def hidden(p,h):
    # Compare all row permutations modulo arbitrary column permutations.
    n=p**h
    pts=tuple(range(n))
    d=[[depth(i-j,p,h) for j in pts] for i in pts]
    pairs=list(combinations(pts,2))
    levels=[i for i in range(1,h)]
    actions=[]
    for perm in permutations(pts):
        changed={t for t in levels if any((d[i][j]>=t)!=(d[perm[i]][perm[j]]>=t)
                                          for i,j in pairs)}
        fixed=sum(1<<i for i in pts if perm[i]==i)
        actions.append((perm,changed,fixed))
    for c in product(range(2),repeat=h+1):
        v=visible(c,p,h)
        cols=sorted(tuple(c[k] for k in row) for row in d)
        bad=set()
        for perm,changed,fixed in actions:
            feasible=sorted(tuple(col[i] for i in perm) for col in cols)==cols
            assert feasible==(not changed.intersection(v)),(p,h,c,perm)
            if feasible and changed:
                bad.add(fixed)
        g=[(a,b) for a,b in gaps(v) if b>a+1]
        needed=0
        if g:
            a,b=g[-1]
            needed=p**b-p**(a+1)
        minimum=min(m.bit_count() for m in range(1<<n) if all(m&f!=m for f in bad))
        assert needed==minimum
    print("All binary tables, row permutations and certificate minima passed",p,h)

def online(n,p):
    # All possible unknown assignments of n cells to named slots.
    perms=tuple(permutations(range(n)))
    def partition(q):
        return frozenset(frozenset(j for j,v in enumerate(q) if v//p==k)
                         for k in range(n//p))
    goals=list(map(partition,perms))
    # Exchangeability of unqueried rows permits taking the next row in order.
    def worst(ids,i):
        if all(goals[j]==goals[ids[0]] for j in ids):
            return i
        groups={}
        for j in ids:
            groups.setdefault(perms[j][i],[]).append(j)
        return max(worst(group,i+1) for group in groups.values())
    assert worst(range(len(perms)),0)==n-1
    print("Online cell game passed",n,p)

if __name__=="__main__":
    for p,h in [(2,3),(2,4),(3,2)]:
        simulation(p,h)
    for h in (2,3):
        hidden(2,h)
        online(2**h,2)
    for h in range(1,7):
        ss=list(scales(h))
        assert all(jump(s,u)<=jump(s,t)+jump(t,u) for s,t,u in product(ss,repeat=3))
    print("Directed triangle passed through height six")
