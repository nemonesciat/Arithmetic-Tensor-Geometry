"""Small exact checks for Paper XXX. Python 3, standard library only."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from math import log, gcd

def check_graph(A,r,c,B,pi,depth):
    # Construct a deterministic tensor with B equally likely inputs per copy.
    V=range(len(A))
    S=[(i,k) for i in V for k in range(r[i])]
    tensor={}
    for i in V:
        assert B%c[i]==0
        items=[((i,j,e),(j,l)) for j in V for e in range(A[i][j])
               for l in range(r[j]) for _ in range(B//c[i])]
        assert len(items)==B*r[i]
        for k in range(r[i]):
            tensor[i,k]=items[B*k:B*(k+1)]
    start={(i,k):pi[i]/r[i] for i,k in S}
    assert sum(start.values())==1
    assert all(sum(start[s]*tensor[s].count((e,t))/B for s in S
                   for e in set(u for u,_ in tensor[s]))==start[t] for t in S)
    # Hidden process and the corresponding synchronized two-copy tensor.
    dist={(s,()):v for s,v in start.items()}
    pairs={(s,t):start[s]*start[t] for s,t in product(S,repeat=2)}
    paths=[]
    for n in range(1,depth+1):
        nxt=defaultdict(F)
        for (s,w),p in dist.items():
            for e,t in tensor[s]:
                nxt[t,w+(e,)]+=p/B
        dist=nxt
        mass=defaultdict(F)
        for (s,w),p in dist.items():
            mass[w]+=p
        if n==1:
            paths=[((i,j,e),) for i in V for j in V for e in range(A[i][j])]
        else:
            paths=[w+((i,j,e),) for w in paths for i in [w[-1][1]] for j in V for e in range(A[i][j])]
        assert len(paths)==len(mass)
        for w in paths:
            q=pi[w[0][0]]
            for i,j,e in w:
                q*=F(r[j],c[i]*r[i])
            assert q==mass[w]
        sync=defaultdict(F)
        for (s,t),p in pairs.items():
            for e,u in tensor[s]:
                for f,v in tensor[t]:
                    if e==f:
                        sync[u,v]+=p/(B*B)
        pairs=sync
        assert sum(pairs.values())==sum(v*v for v in mass.values())
    print("B",B,"copies",len(S),"paths at depth",depth,len(paths),"collision",sum(pairs.values()))

def block_test():
    for n in [1,2,3,4,6,10,20]:
        m=3**n
        q,r=divmod(4**n,m)
        C=F(r*(q+1)**2+(m-r)*q*q,16**n)
        assert C==F(1,m)*(1+F(r*(m-r),16**n))
        print("4 to 3 block",n,"collision dimension (base 3)",round(-log(C)/(n*log(3)),10))
    for k in range(1,300):
        assert any((k*4**n)%3**n for n in range(1,8))

def common_test():
    # Enumerate prime-power candidates by divisibility, then compare the
    # predicted lattice for both equal and coprime periods.
    for periods in [(2,4,6),(2,3,5),(1,1,1)]:
        for budgets in [(8,27,125),(4,18,25),(8,8,8)]:
            sets=[]
            caps=[]
            for p,g,B in zip((2,3,5),periods,budgets):
                L=1
                values=set()
                while B**g%L==0:
                    values.add(F(len(values),g))
                    L*=p
                sets.append(values)
                e=0
                while B%p==0:
                    B//=p
                    e+=1
                caps.append(e)
            G=gcd(*periods)
            assert set.intersection(*sets)=={F(i,G) for i in range(1+G*min(caps))}

def period_test():
    for g in (1,2,3,4):
        for B in range(2,11):
            divisors=lambda k: {i for i in range(1,k+1) if k%i==0}
            vals={1}
            for _ in range(g):
                vals={a*b for a in vals for b in divisors(B)}
            assert vals==divisors(B**g)
    # Unwrapped rotation: verify signs from exact integer iteration.
    x,y=1,0
    runs=[]
    for n in range(1,6001):
        if not runs or (x>0)!=runs[-1][0]:
            runs.append([x>0,0])
        runs[-1][1]+=1
        x,y=n*x-y,n*y+x
    assert [r[1] for r in runs]==[3,79,1823,4095]

if __name__=="__main__":
    for B in [2,4]:
        check_graph([[1,2],[1,0]],[2,1],[2,2],B,[F(2,3),F(1,3)],7)
    check_graph([[0,1],[6,0]],[1,2],[2,3],6,[F(1,2),F(1,2)],6)
    period_test()
    common_test()
    block_test()
    print("All finite checks passed.")
