"""Construct prime discriminants by sieving. Check both menus without training."""
from math import isqrt,prod,log
def prime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def bit(q,p):
    if p==2:return int(q%8==5)
    assert p!=q
    return int(pow(q,(p-1)//2,p)!=1)
def demo(n):
    ps=[p for p in range(2,50) if prime(p)][:n+1]
    basis=[]
    for j in range(n):
        q=1
        while True:
            q+=4
            if q>ps[-1] and all(bit(q,p)==int(i in (j,n)) for i,p in enumerate(ps)) and prime(q):
                basis.append(q)
                break
    N=2**n
    tests=[(p,sum(bit(q,p)<<i for i,q in enumerate(basis))) for p in ps]
    assert [r for p,r in tests]==[1<<i for i in range(n)]+[N-1]
    def answer(r,x):return (r&x).bit_count()%2
    def costs(menu):
        # Every nonzero input difference describes a class of pairs.
        pair=[min(p for p,r in menu if answer(r,d)) for d in range(1,N)]
        best=[None,None]
        # The zero path supplies a lower bound. A linear target factors
        # through a linear observation iff it vanishes on its kernel.
        for mask in range(2**len(menu)):
            chosen=[t for i,t in enumerate(menu) if mask>>i&1]
            price=prod(p for p,r in chosen)
            kernel=[d for d in range(1,N) if not any(answer(r,d) for p,r in chosen)]
            for i,ok in enumerate([not kernel,not any(answer(N-1,d) for d in kernel)]):
                if ok and (best[i] is None or best[i]>price):best[i]=price
        return pair,best
    a,(u,v)=costs(tests[:-1])
    b,(x,y)=costs(tests)
    assert a==b and u==x==v==prod(ps[:-1]) and y==ps[-1]
    print(n,' '.join(map(str,basis)),u,v,y,round(log(v)/log(y),4),sep=',')
print('dimension,discriminants,identify,parityWithout,parityWith,logRatio')
for n in range(2,9):demo(n)
