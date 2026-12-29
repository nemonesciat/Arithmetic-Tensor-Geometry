"""Independent small checks of relative obstructions, exact weights and stopping."""
from itertools import product,combinations
from math import comb


def faces(x):
    return {tuple(v if b else -1 for b,v in zip(bits,x)) for bits in product((0,1),repeat=len(x))}
def rank(columns):
    pivots={}
    for x in columns:
        while x:
            j=x.bit_length()
            if j not in pivots:
                pivots[j]=x
                break
            x^=pivots[j]
    return len(pivots)
def top(K,x):
    # Reduced coboundary over F2 in degree k-2; include the empty ridge for k=2.
    k=len(x)
    bit=[j for j in range(k) if x[j]>=0]
    k=len(bit)
    if k==1:return int(x not in K)
    def present(excluded):
        return tuple(-1 if j in excluded else a for j,a in enumerate(x)) in K
    fac=[j for j in bit if present({j})]
    incoming=rank([sum(1<<j for j in fac if j in pair)
                   for pair in combinations(bit,2) if present(pair)])
    return len(fac)-incoming-int(x in K)
def weights(d,q):
    w=[0]*(d+1)
    for k in range(d,0,-1):
        w[k]=1 if k==d else 1+(d-k)*(q-1)*w[k+1]
    return w
def run(d,q):
    words=list(product(range(q),repeat=d))
    fs=[faces(x) for x in words]
    universe=set.union(*fs)-{(-1,)*d}
    size=lambda x:sum(v>=0 for v in x)
    parent={x:{x[:j]+(-1,)+x[j+1:] for j in range(d) if x[j]>=0} for x in universe}
    w=weights(d,q)
    value={};holes={};edges=0;raw=0
    for mask in range(1,1<<len(words)):
        K=set().union(*(s for j,s in enumerate(fs) if mask>>j&1))
        missing={x for x in universe if x not in K and parent[x]<=K}
        assert missing=={x for x in universe if top(K,x)}
        value[mask]=sum(w[size(x)] for x in missing)
        holes[mask]=len(missing)
        for j in range(len(words)):
            before=mask^(1<<j)
            if before and before<mask:
                assert value[before]>value[mask]
                edges+=1;raw+=holes[before]<holes[mask]
    for k in range(1,d+1):
        m=sum(1<<j for j,x in enumerate(words) if any(x[:k]))
        assert value[m]-value[m|1]==1
        assert holes[m]==1 and holes[m|1]==(d-k)*(q-1)
    print(d,q,len(value),len(value)*len(universe),edges,raw,w[1:])
if __name__=='__main__':
    assert __debug__
    print('sensors alphabet relations local_ranks insertions raw_increases weights')
    for d,q in [(2,2),(2,3),(3,2),(4,2)]:run(d,q)
