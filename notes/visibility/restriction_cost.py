"""Exact determinant products for the three-line diagonal pencils of Paper LXXI."""
from itertools import permutations, product
from math import gcd, prod

def primes(n):
    p=2
    while p*p<=n:
        if n%p==0:
            yield p
            while n%p==0: n//=p
        p+=1
    if n>1: yield n

def val(n,p):
    r=0
    while n%p==0:
        n//=p
        r+=1
    return r

def compute(source,target):
    for x in (source,target):
        if type(x)!=list or len(x)!=3 or any(type(v)!=int or not 1<=v<=1000000 for v in x):
            raise ValueError("Expected three positive weights at most 1000000 on each side")
    orders=list(permutations(range(3)))
    rows=[]
    for s in orders:
        ratios=[divmod(target[j],source[i]) for i,j in enumerate(s)]
        if any(r for q,r in ratios): continue
        nums=[q for q,r in ratios]
        k=gcd(*nums)
        rows.append(dict(destinations=s,k=k,index=prod(nums)//k,
                         multipliers=[q//k for q in nums]))
    local={}
    for p in sorted({p for x in source+target for p in primes(x)}):
        ds=[[val(target[j],p)-val(source[i],p) for i,j in enumerate(s)] for s in orders]
        best=max(map(min,ds))
        local[p]=dict(index_exponent=sum(ds[0])-best if best>=0 else None,
                      scale_exponent=best if best>=0 else None,
                      destinations=[s for s,d in zip(orders,ds) if min(d)==best and best>=0])
    d=min((r['index'] for r in rows),default=None)
    l=None if any(v['index_exponent'] is None for v in local.values()) else prod(
        p**v['index_exponent'] for p,v in local.items())
    if d is not None: assert l and d%l==0
    return dict(scope='Only three-line diagonal pencils. Zero-based destinations. Take logs for costs. Null means infeasible.',global_index=d,local_product=l,
                ratio=d//l if d else None,branches=rows,local=local)

def schema(tool):
    triple=dict(type='array',minItems=3,maxItems=3,items=dict(type='integer',minimum=1,maximum=1000000))
    return tool('atg_restriction_cost','Compare global and primewise determinant minima for diagonal pencils on (1,0),(0,1),(1,1). Try [2,3,1] to [6,6,36].',dict(source=triple,target=triple),['source','target'])

if __name__=='__main__':
    # Independent check of the witnesses by actually transforming each summand.
    V=((1,0),(0,1),(1,1))
    def check(a,b):
        out=compute(a,b)
        for r in out['branches']:
            s,k=r['destinations'],r['k']
            x,y,z=[V[j] for j in s]
            def add(a,b): return tuple(i+j for i,j in zip(a,b))
            def times(n,a): return tuple(n*i for i in a)
            i,j=next((i,j) for i,j in product((-1,1),repeat=2) if add(times(i,x),times(j,y))==z)
            c,d=times(k*i,x),times(k*j,y)
            coeff=[v*w for v,w in zip(r['multipliers'],(i,j,1))]
            assert abs((c[0]*d[1]-c[1]*d[0])*prod(coeff))==r['index']
            for t,(l,h) in enumerate(V):
                assert times(a[t]*coeff[t],add(times(l,c),times(h,d)))==times(b[s[t]],V[s[t]])
        return out
    count=0
    for a in product(range(1,6),repeat=3):
        for b in product(range(1,6),repeat=3):
            check(list(a),list(b))
            count+=1
    for u,v in ((2,3),(3,5),(8,9),(30,31)):
        m=u*v
        r=check([u,v,1],[m,m,m*m])
        assert (r['global_index'],r['local_product'])==(m*m*min(u,v),m*m)
        print(u,v,r['global_index'],r['local_product'],r['ratio'])
    assert compute([2,3,1],[6,1,1])['global_index'] is None
    assert compute([2,3,1],[6,1,1])['local_product']==1
    print(count,'small pairs checked, plus finite and infeasible examples')
