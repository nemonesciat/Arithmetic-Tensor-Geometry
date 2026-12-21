"""Exact finite examples for Paper XXXI. Python 3, standard library."""
from fractions import Fraction as F
from itertools import product
from math import prod, lcm, ceil
from collections import defaultdict

# Edge IDs are positions in the list. All vertices use positive transitions.
def returns(E,n):
    ans={():F(1)}
    def visit(i,w,m):
        if len(w)==2*n:
            return
        for a,(u,v,p) in enumerate(E):
            if i==u:
                if v==0:
                    ans[w+(a,)]=m*p
                visit(v,w+(a,),m*p)
    visit(0,(),F(1))
    return ans

def reconstruct(L):
    tags=set(e for w in L for e in w)
    pairs=set((e,f) for w in L for e,f in zip(w,w[1:]))
    src={e:frozenset(t for t,f in pairs if f==e) for e in tags}
    dst={e:next(src[f] for t,f in pairs if t==e) for e in tags}
    root=src[next(w[0] for w in L if w)]
    V=[root]+list(set(src.values())-{root})
    def path(i,j):
        todo=[(i,())]
        seen=set()
        for v,w in todo:
            if v==j:
                return w
            if v not in seen:
                todo.extend((dst[e],w+(e,)) for e in tags if src[e]==v)
                seen.add(v)
        raise ValueError("not connected")
    U={i:path(root,i) for i in V}
    R={i:path(i,root) for i in V}
    C={e:L[U[src[e]]+(e,)+R[dst[e]]]/L[U[dst[e]]+R[dst[e]]] for e in tags}
    # Solve Cx=x with x_root=1 by rational elimination.
    mat=[[F(i==j)-sum((C[e] for e in tags if src[e]==i and dst[e]==j),F(0))
          for j in V]+[F(0)] for i in V]
    mat[0]=[F(1)]+[F(0)]*(len(V)-1)+[F(1)]
    for k in range(len(V)):
        t=next(i for i in range(k,len(V)) if mat[i][k])
        mat[k],mat[t]=mat[t],mat[k]
        mat[k]=[z/mat[k][k] for z in mat[k]]
        for i in range(len(V)):
            if i!=k:
                mat[i]=[a-mat[i][k]*b for a,b in zip(mat[i],mat[k])]
    x={i:row[-1] for i,row in zip(V,mat)}
    return [(src[e],dst[e],C[e]*x[dst[e]]/x[src[e]]) for e in range(len(tags))]

def check(E,n):
    L=returns(E,n)
    restored=reconstruct(L)
    assert [p for i,j,p in restored]==[p for i,j,p in E]
    assert all((E[i][1]==E[j][0])==(restored[i][1]==restored[j][0])
               for i,j in product(range(len(E)),repeat=2))
    print(n,"vertices:",len(L)-1,"nonempty returns; weights recovered")

def split(E,r,B):
    bins={}
    for i,size in enumerate(r):
        items=[]
        for e,(u,j,p) in enumerate(E):
            if i!=u:
                continue
            k=B*size*p/r[j]
            assert k.denominator==1
            items.extend((e,j,t) for t in range(r[j]) for _ in range(int(k)))
        assert len(items)==B*size
        for t in range(size):
            bins[i,t]=items[t*B:t*B+B]
    # Begin at the one-copy vertex. Check conditional laws on every path.
    current={((),2,0):F(1)}
    for length in range(1,13):
        nxt=defaultdict(F)
        for (w,i,t),mass in current.items():
            for e,j,v in bins[i,t]:
                nxt[w+(e,),j,v]+=mass/B
        for (w,j,v),mass in nxt.items():
            assert mass==prod(E[e][2] for e in w)/r[j]
        assert sum(nxt.values())==1
        current=nxt
    print("Fair-bit construction verified through depth 12")

def budgets():
    # Compute the least B by testing all cycle denominators, independently
    # of the prime-valuation formula. The three graphs have, respectively,
    # alternating phases, the fair-bit example, and four parallel loops.
    cases=[([(2,F(1,2))],lambda t:2**ceil(t/2)),
           ([(1,F(1,2)),(2,F(1,4)),(2,F(1,4)),(3,F(1,8))],lambda t:2**t),
           ([(1,F(1,i)) for i in (2,3,10,15)],lambda t:30**t)]
    for cycles,prediction in cases:
        for t in range(1,4):
            def legal(B):
                return all((B**length*q**t).denominator==1 for length,q in cycles)
            assert next(B for B in range(1,prediction(t)+1) if legal(B))==prediction(t)
    for m in range(1,200):
        p=F(m,2*m+1)
        assert lcm(p.denominator,(1-p).denominator)==2*m+1
    print("Power budgets and converging binary examples passed")

if __name__=="__main__":
    budgets()
    E=[(0,0,F(1,2)),(0,1,F(1,3)),(0,2,F(1,6)),
       (1,0,F(3,4)),(1,2,F(1,4)),(2,1,F(1))]
    check(E,3)
    split(E,[3,2,1],2)
    check([(0,1,F(1)),(1,0,F(1,2)),(1,0,F(1,2))],2)
    for a,b,c in product(range(1,5),repeat=3):
        e=[(i,j,F(k if i==j else 5-k,5)) for i,k in enumerate((a,b,c))
           for j in (i,(i+1)%3)]
        rec=reconstruct(returns(e,3))
        assert [p for _,_,p in rec]==[p for _,_,p in e]
    # Nonnegative simple-cycle valuations versus integer potentials.
    # Three vertices, one directed triangle with all reverse edges.
    arcs=[(0,1),(1,2),(2,0),(1,0),(2,1),(0,2)]
    for w in product(range(-1,2),repeat=6):
        good=(sum(w[:3])>=0 and sum(w[3:])>=0 and
              all(w[i]+w[i+3]>=0 for i in range(3)))
        feasible=any(all(d[v]<=d[u]+cost for (u,v),cost in zip(arcs,w))
                     for d in product(range(3),repeat=3))
        assert good==feasible
    for h in range(1,10):
        q=F(1,3)
        seed=[q**j*(1-q) for j in range(h-1)]+[q**(h-1)]
        assert all(sum(seed[k:])==q**k for k in range(h))
        assert q**h>=F(1,12)**h
    print("64 more reconstructions, 729 potential tests and 9 countdowns passed")
