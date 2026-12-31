"""Exact adaptive recovery and adversary checks. Python 3.10+, no dependencies."""
from itertools import combinations, product
from fractions import Fraction
from math import comb

def recover(n, oracle):
    rows = {0: oracle(0)}
    if rows[0] == 0:
        return {}
    for i in range(n):
        keys = list(rows)
        r = len(keys)
        pivots = {}
        # Use only moments of degree at most floor(log2 r) in the old coordinates.
        for k in range(r.bit_length()):
            for subset in combinations(range(i), k):
                d = sum(1 << j for j in subset)
                v = [Fraction((x & d) == d) for x in keys]
                rhs = Fraction(0)
                for j, (w, b) in pivots.items():
                    a = v[j]
                    rhs -= a*b
                    v = [x-a*y for x,y in zip(v,w)]
                if not any(v):
                    continue
                rhs += oracle(d | (1 << i))
                j = next(j for j,x in enumerate(v) if x)
                pivots[j] = ([x/v[j] for x in v], rhs/v[j])
                if len(pivots) == r:
                    break
            if len(pivots) == r:
                break
        assert len(pivots) == r
        z = [Fraction(0)]*r
        for j, (w,b) in reversed(pivots.items()):
            z[j] = b-sum(x*y for x,y in zip(w,z))
        new = {}
        for x,b in zip(keys,z):
            assert 0 <= b <= rows[x]
            if b:
                new[x | (1 << i)] = b
            if rows[x] > b:
                new[x] = rows[x]-b
        rows = new
    return rows

def trial(n, weights):
    calls = []
    def oracle(d):
        calls.append(d)
        return sum(w for m,w in weights.items() if m & d == d)
    assert recover(n,oracle) == weights
    s = max(1,len(weights))
    assert max(d.bit_count() for d in calls) <= s.bit_length()
    assert len(calls) <= 1+sum(min(s,2**i) for i in range(n))
    return len(calls)

def adversary(n,s):
    # Canonical colourings up to colour names, with at most s colours.
    live = [(0,)]
    for _ in range(1,n):
        live = [x+(c,) for x in live for c in range(min(s,max(x)+2))]
    paid = 0
    for k in range(n,1,-1):
        for d in combinations(range(n),k):
            for i,j in combinations(d,2):
                keep = [x for x in live if x[i]!=x[j]]
                if keep:
                    if len(keep)<len(live):
                        paid += 1
                    live = keep
                    break
    assert len(live)==1 and paid >= (s-1)*n-comb(s,2)

if __name__ == '__main__':
    count=0
    for n in range(1,5):
        for s in range(0, min(4,2**n)+1):
            for masks in combinations(range(2**n),s):
                for weights in product((1,2),repeat=s):
                    trial(n,dict(zip(masks,weights)))
                    count+=1
    print('Exact recoveries',count)
    for n in range(2,9):
        for s in range(2,n+1):
            adversary(n,s)
    print('Adversary panels',28)
    print('10 labels, 4 masks, observed calls',trial(10,{0:2,1:4,2:6,3:8}))
    for d in range(1,10):
        w={x:(-1)**x.bit_count() for x in range(2**d)}
        for mask in w:
            m=sum(y for x,y in w.items() if mask & x == mask)
            assert abs(m)==int(mask==2**d-1)
        for k in range(1,d+1):
            blocks=[sum(1<<j for j in range(i,min(i+k,d))) for i in range(0,d,k)]
            def encode(x):
                for b in blocks:
                    if (x&b).bit_count()%2 != (x & (b&-b) != 0):
                        x ^= b&-b
                return x
            assert all(encode(encode(x))==x for x in w)
            probe=sum(b&-b for b in blocks)
            assert abs(sum(y for x,y in w.items() if encode(x)&probe==probe))==2**(d-len(blocks))
    print('Sharp block-parity cases',45)
