"""Paper LXXIII. Python 3.10+, no packages. Bit j in row i is B(e_i,e_j)."""
from itertools import combinations, product
from functools import lru_cache

def rank(rows):
    basis={}
    for v in rows:
        while v:
            p=v.bit_length()-1
            if p not in basis:
                basis[p]=v
                break
            v^=basis[p]
    return len(basis)

def matrix(n,g):
    rows=[0]*n
    for k,(i,j) in enumerate(combinations(range(n),2)):
        if g>>k&1:
            rows[i]|=1<<j
            rows[j]|=1<<i
    return tuple(rows)

def price(B,s):
    r=[v for i,v in enumerate(B) if s>>i&1]
    return rank(r)-rank(x&s for x in r)//2

def menu(B,k,t):
    """Minimum number of k-gate responders covering every t-coordinate request."""
    n=len(B)
    requests=[s for s in range(1<<n) if s.bit_count()==t]
    covers={sum(1<<j for j,r in enumerate(requests) if r&s==r)
            for s in range(1<<n) if price(B,s)<=k}
    @lru_cache(None)
    def solve(mask):
        if not mask:return 0
        return 1+min((solve(mask&~c) for c in covers if c&(mask&-mask)),default=float('inf'))
    return solve((1<<len(requests))-1)

def completions():
    n=5
    mats=[matrix(n,g) for g in range(1<<10)]
    for s in range(1<<n):
        def key(b):return tuple(v for i,v in enumerate(b) if s>>i&1)
        best={}
        for b in mats:best[key(b)]=min(best.get(key(b),n),rank(b)//2)
        for b in mats:assert best[key(b)]==price(b,s)
    print('32768 partial-rank checks against all alternating completions')

def profiles():
    # All 4-variable Boolean functions realizable by at most one AND,
    # including arbitrary affine changes of both arguments and output.
    n=4
    linear=[sum(((a&x).bit_count()%2)<<x for x in range(16)) for a in range(16)]
    affine=linear+[x^65535 for x in linear]
    gate={x^(y&z) for x in affine for y in linear for z in linear}
    def profile(f,s):
        return tuple(sum((((f>>x)^(f>>(x^(1<<i))))&1)<<x for x in range(16))
                     for i in range(4) if s>>i&1)
    for s in range(16):
        pools=[{profile(f,s) for f in fs} for fs in (affine,gate)]
        for g in range(64):
            b=matrix(4,g)
            q=sum((sum((x>>i&1)*(x>>j&1)*(b[i]>>j&1)
                       for i,j in combinations(range(4),2))%2)<<x for x in range(16))
            for k,p in enumerate(pools):
                assert (profile(q,s) in p)==(price(b,s)<=k)
    print(len(gate),'truth tables of cost <=1; 2048 derivative feasibility checks')

def bundled():
    # Requests along e1,e2,e1+e2. Enumerate all rules, not just quadratics.
    n=3
    linear=[sum(((a&x).bit_count()%2)<<x for x in range(8)) for a in range(8)]
    affine=linear+[x^255 for x in linear]
    gate={x^(y&z) for x in affine for y in linear for z in linear}
    def signatures(f):
        return tuple(sum((((f>>x)^(f>>(x^i)))&1)<<x for x in range(8)) for i in (1,2,3))
    possible={signatures(f) for f in range(256)}
    cheap={signatures(f) for f in gate}
    free={signatures(f) for f in affine}
    counts=[0,0,0,0]
    for data in product(affine,repeat=3):
        # Integrate along paths in each component and check closed walks.
        labels={}
        ok=True
        for root in (0,4):
            labels[root]=0
            for i,table in enumerate(data,1):
                labels[root^i]=(table>>root)&1
        for x in range(8):
            for i,table in enumerate(data,1):
                if labels[x]^labels[x^i]!=((table>>x)&1):ok=False
        assert ok==(data in possible)
        if not ok:
            counts[3]+=1
            continue
        rows=[affine.index(t)%8 for t in data[:2]]
        k=rank(rows)-rank(r&3 for r in rows)//2
        assert (k==0)==(data in free) and (k<=1)==(data in cheap)
        counts[k]+=1
    print('4096 affine prescription lists [free, one, two, impossible]:',counts)

def check_worlds():
    # A separate signed cycle for each forbidden group. A world owns
    # two opposite edges per incidence, hence always a matching.
    edges=[i for i in range(16) if i.bit_count()>1]
    for h in range(1<<len(edges)):
        forbidden=[e for j,e in enumerate(edges) if h>>j&1]
        for worlds in range(16):
            ok=True
            for mask in forbidden:
                labels=[i for i in range(4) if mask>>i&1]*2
                # propagate each connected component, including across the seam
                adj=[[] for _ in labels]
                for a,i in enumerate(labels):
                    if worlds>>i&1:
                        b=(a+1)%len(labels)
                        adj[a].append((b,int(a==0)))
                        adj[b].append((a,int(a==0)))
                colors={}
                for a in range(len(adj)):
                    if a in colors:continue
                    colors[a]=0
                    todo=[a]
                    while todo:
                        u=todo.pop()
                        for v,d in adj[u]:
                            if v not in colors:
                                colors[v]=colors[u]^d
                                todo.append(v)
                            if colors[v]!=colors[u]^d:ok=False
            assert ok==all(worlds&e!=e for e in forbidden)
    print('2048 hypergraphs x 16 subfamilies verified')

if __name__=='__main__':
    completions()
    profiles()
    check_worlds()
    bundled()
    for name,B in [('matching',tuple(1<<(i^1) for i in range(8))),
                   ('complete',tuple(255^(1<<i) for i in range(8)))]:
        print(name,'8 inputs, one gate, requests of size 1 and 2:',menu(B,1,1),menu(B,1,2))
    # Paired products: request only the first bit of each pair.
    B=tuple(1<<(i+5) if i<5 else 1<<(i-5) for i in range(10))
    assert all(price(B,s)==s.bit_count() for s in range(32))
    print('independent one-sided directions verified')
