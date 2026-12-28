"""Paper LXXII. Python 3.10+. Exact uniform costs in units of errors over 4**n inputs.
Masks encode parities of disjoint products x_i y_i. Repeated masks charge multiplicity.
"""
from itertools import combinations, product
from math import comb

def optimize(n, masks, k):
    """Return total wrong coordinates, omitted mask. Exponential in n."""
    if not 0 <= k <= n or any(not 0 <= a < 1 << n for a in masks):
        raise ValueError('invalid budget or row')
    def cost(s):
        return sum(((1 << n) - (1 << (n-(s&a).bit_count()))) << (n-1)
                   for a in masks) if n else 0
    return min((cost(s),s) for q in combinations(range(n),n-k)
               for s in [sum(1 << i for i in q)])

def tables(n):
    """Truth tables as bitsets. Quotient affine offsets and linear terms exactly."""
    N=4**n
    x=[sum(((t>>i)&1)<<t for t in range(N)) for i in range(2*n)]
    def xorall(xs):
        y=0
        for u in xs:y^=u
        return y
    linear=[xorall(u for i,u in enumerate(x) if a>>i&1) for a in range(N)]
    affine=linear+[v^((1<<N)-1) for v in linear]
    targets=[xorall(x[2*i]&x[2*i+1] for i in range(n) if a>>i&1)
             for a in range(1,1<<n)]
    # Negating an AND operand changes its output by an affine term only.
    gates={min((a&b)^c for c in affine) for a,b in combinations(linear,2)}
    return targets,affine,gates

def exhaustive():
    n=3
    ts,aff,gates=tables(n)
    distances=[[min((t^c^h).bit_count() for c in aff for h in (0,g)) for t in ts]
               for g in gates]
    # Affine fit on every hyperplane, and on the whole cube.
    flat=[[2*min(((t^c)&mask).bit_count() for c in aff) for t in ts]
          for mask in aff if mask.bit_count()==32]
    flat.append([min((t^c).bit_count() for c in aff) for t in ts])
    assert len(flat)==127
    for sel in range(1,128):
        ix=[i for i in range(7) if sel>>i&1]
        value=min(sum(ds[i] for i in ix) for ds in distances)
        assert value==min(sum(ds[i] for i in ix) for ds in flat)
        assert value==optimize(3,[i+1 for i in ix],1)[0]
    print('one gate, six inputs:',len(gates),'product classes including zero, 127 row sets x 127 affine sections')
    ts,aff,gates=tables(2)
    # Direct joint-word mismatch over all pairs of distinct nonzero target rows.
    for a,b in combinations(ts,2):
        best=min(((a^u)|(b^v)).bit_count() for g in gates
                 for span in [aff+[c^g for c in aff]] for u in span for v in span)
        assert best==4
    print('one gate, four inputs: all 3 independent row pairs, word error 4/16')

def graphs():
    n=5
    pairs=list(combinations(range(n),2))
    for G in range(1<<len(pairs)):
        edges=[(1<<i)|(1<<j) for t,(i,j) in enumerate(pairs) if G>>t&1]
        rows=edges+[1<<i for i in range(n)
                    for _ in range(n-1-sum(e>>i&1 for e in edges))]
        for r in range(n+1):
            score,mask=optimize(n,rows,n-r)
            emax=max(sum(e&s==e for e in edges) for s in range(1<<n) if s.bit_count()==r)
            assert 8*score==4**n*(2*(n-1)*r-emax)
    print('1024 graphs x 6 budgets verified')

if __name__=='__main__':
    exhaustive()
    graphs()
    # Two overlapping cycle reports, a common middle product.
    for k in range(4):
        print('rows 011,110; k =',k,'minimum errors /64 and omitted mask:',optimize(3,[3,6],k))
    # Outside the hypothesis: xy+xz needs just x(y+z).
    assert all(((x&y)^(x&z))==(x&(y^z)) for x,y,z in product(range(2),repeat=3))
    print('shared-input counterexample verified')
