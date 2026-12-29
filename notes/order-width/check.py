from itertools import product, permutations, accumulate, combinations
from collections import Counter
from math import comb
import json

def drop(x,y):
    return max(a-b for a,b in zip(x,y))

def codes(r,span):
    for gaps in product(range(3),repeat=r-1):
        if sum(gaps)>span: continue
        x=tuple(accumulate(gaps,initial=0))
        w=[x]+sorted(t for t in set(permutations(x)) if t!=x and
                     max(map(lambda a,b:abs(a-b),x,t))<=2)
        n=len(w)
        adj=[[0]*4 for _ in w]
        for i,u in enumerate(w):
            for j in range(i+1,n):
                v=w[j]
                a,b=drop(u,v),drop(v,u)
                if max(a,b)<=2:
                    adj[i][2*(a-1)+b-1]|=1<<j
                    adj[j][2*(b-1)+a-1]|=1<<i
        for a,b,c,d,e,f in product(range(4),repeat=6):
            ys=adj[0][a]
            zs=adj[0][b]
            ts=adj[0][c]
            if not (ys and zs and ts):continue
            while ys:
                i=(ys&-ys).bit_length()-1
                ys&=ys-1
                vv=ts & adj[i][e]
                zz=zs & adj[i][d]
                if not vv:continue
                while zz:
                    j=(zz&-zz).bit_length()-1
                    zz&=zz-1
                    if vv & adj[j][f]:
                        yield (a,b,c,d,e,f)
                        break
                else:continue
                break

def census(span):
    found={}
    for r in range(3,7):
        for k in codes(r,span):
            found.setdefault(k,r)
        if len(found)==4096:break
    # XCVIII supplies seven positions at span two for all remaining tables.
    return {k:found.get(k,7) for k in product(range(4),repeat=6)}

def ordered(n,D):
    N=n-1
    u=N//2
    v=N-u
    # cut i separates i and i+1; points 1 to n
    h=[1,u+1]+[N]*(D-2)+[v,1]
    rows=[]
    for t in range(1,n+1):
        row=[]
        for i in range(1,u+1):
            row.append(1 if t<i else 0 if t==i else D if t<=n-i else D-1)
        for i in range(u+1,n):
            row.append((1 if t>=n-i else 2) if t<=i else D+1 if t==i+1 else D)
        c=Counter(row)
        assert all(c[i]<=h[i] for i in c),(n,D,t,h,row)
        row.extend(i for i,m in enumerate(h) for _ in range(m-c[i]))
        rows.append(row)
    return rows
def bounded(n,D):
    N=n-1
    s=next(i for i in range(2,n+2) if comb(i,i//2)>=n)
    a,b=s//2,s-s//2
    cuts=[]
    def split(L,R,p,q):
        if L==R:return
        assert p*q>0 and R-L+1<=comb(p+q,p)
        m=L+min(R-L,comb(p+q-1,p-1))-1
        cuts.append((L,m,R))
        split(L,m,p-1,q)
        split(m+1,R,p,q-1)
    split(1,n,a,b)
    h=[a]+[N]*(D-1)+[b]
    rows=[]
    for t in range(1,n+1):
        x=[1 if t<L else 0 if t<=m else D if t<=R else D-1 for L,m,R in cuts]
        c=Counter(x)
        x.extend(i for i,m in enumerate(h) for _ in range(m-c[i]))
        rows.append(x)
    return rows,s

def complete(core,dist,B):
    """Minimum common histogram for fixed columns and directed upper bounds.
    core[x] is a word of equal length at each point, over 0..B.
    Assumes a positive integral distance off the diagonal.
    """
    n=len(core)
    if not core or len({len(w) for w in core})!=1:
        raise ValueError("Expected nonempty family of equal-length words")
    if any(not 0<=v<=B for w in core for v in w):
        raise ValueError("Outside exponent range")
    C=[Counter(w) for w in core]
    P=[list(accumulate((c[k] for k in range(B+1)),initial=0)) for c in C]
    req=[[] for _ in range(B+2)]
    for k in range(B+1):
        req[k+1].append((k,max(c[k] for c in C)))
    for x,y in permutations(range(n),2):
        d=dist[x][y]
        if d<=0 or any(a>b+d for a,b in zip(core[x],core[y])):
            raise ValueError("Check the supplied distance bounds")
        for k in range(B+1-d):
            req[k+d+1].append((k+1,P[x][k+d+1]-P[y][k+1]))
    S=[0]
    for incoming in req[1:]:
        S.append(max(S[j]+v for j,v in incoming))
    h=[y-x for x,y in zip(S,S[1:])]
    out=[list(w)+[i for i,v in enumerate(h) for _ in range(v-c[i])] for w,c in zip(core,C)]
    return out,h

def test(n,D):
    w=ordered(n,D)
    y,s=bounded(n,D)
    for words,extra,span in ((w,3,D+1),(y,s,D)):
        assert len(words[0])==(n-1)*(D-1)+extra
        assert max(words[0])-min(words[0])==span
        assert all(sorted(row)==sorted(words[0]) for row in words)
        ds=[[1 if i<j else D if i>j else 0 for j in range(n)] for i in range(n)]
        replay,h=complete([x[:n-1] for x in words],ds,span)
        assert len(replay[0])==len(words[0])
        for i,j in product(range(n),repeat=2):
            assert drop(replay[i],replay[j])==ds[i][j]
            assert drop(words[i],words[j])==(1 if i<j else D if i>j else 0)

def rigidity():
    # Fix the first word sorted. Remove remaining simultaneous column permutations.
    def extend(xs):
        if len(xs)==4:
            yield tuple(sorted(zip(*xs)))
            return
        for y in words:
            if all(drop(y,x)==2 and drop(x,y)==1 for x in xs):
                yield from extend(xs+[y])
    out=set()
    for gaps in product(range(3),repeat=5):
        if sum(gaps)!=3:continue
        x=tuple(accumulate(gaps,initial=0))
        words=set(permutations(x))
        out.update(extend([x]))
    return sorted(out)

if __name__=='__main__':
    stats={}
    for span in (2,3,10):
        d=census(span)
        if span==2:
            orders={tuple(1 if i<j else 2 for i,j in combinations(t,2))
                    for t in permutations(range(4))}
            assert {k for k,v in d.items() if v==7}==orders
        assert d[(1,)*6]==(7 if span==2 else 6)
        stats[span]=dict(sorted(Counter(d.values()).items()))
    for n in range(3,40):
        for D in range(2,10):
            test(n,D)
    reps=rigidity()
    print(json.dumps(dict(census_by_span=stats,ordered_constructions=592,
          four_point_minimum_span_orbits=len(reps),sample=reps[:2]),indent=2))
