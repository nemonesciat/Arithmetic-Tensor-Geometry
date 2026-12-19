"""Finite certificates for two singular critical shapes. Python 3.13, standard library."""
import random
from itertools import product
from collections import Counter

def mul(f,g):
    out={}
    for i,x in f.items():
        for j,y in g.items():
            out[i+j]=out.get(i+j,0)+x*y
    return {i:x for i,x in out.items() if x}

def combine(row,forms):
    out={}
    for a,f in zip(row,forms):
        if a:
            for i,x in f.items():
                out[i]=out.get(i,0)+a*x
    return {i:x for i,x in out.items() if x}

def certificate(M,c,d):
    # Base 64 packs three exponents, each at most 16.
    f=[{4096:1},{64:1},{1:1}]
    content=0
    for k in range(1,5):
        x,y,z=f
        forms=[mul(x,x),combine([1,d],[mul(y,y),mul(x,z)]),
               combine([1,c],[mul(z,z),mul(x,y)])]
        f=[combine(row,forms) for row in M]
        content*=2
        while all(a%3==0 for h in f for a in h.values()):
            f=[{i:a//3 for i,a in h.items()} for h in f]
            content+=1
        red=[[(i//4096,i//64%64,i%64,a%3) for i,a in h.items() if a%3] for h in f]
        # Nonzero third iterate at one input certifies the block.
        for v in product(range(3),repeat=3):
            for _ in range(3):
                a,b,e=v
                v=tuple(sum(w*pow(a,i,3)*pow(b,j,3)*pow(e,l,3)
                            for i,j,l,w in h)%3 for h in red)
                if not any(v):
                    break
            else:
                return k,content
        if k==3 and not content:
            return 0,0  # F^3 nonzero as a polynomial even if rational points failed
    return None,content

def survives_block(F,seeds):
    G=F
    for _ in range(3):
        prods={i+j:mul(a,b) for i,a in zip((4096,64,1),G)
               for j,b in zip((4096,64,1),G)}
        G=[combine(row.values(),[prods[i] for i in row]) for row in F]
        while all(t%3==0 for row in G for t in row.values()):
            G=[{i:t//3 for i,t in row.items()} for row in G]
        red=[[(i//4096,i//64%64,i%64,a%3) for i,a in h.items() if a%3] for h in G]
        for v in seeds:
            seen=set()
            while any(x%3 for x in v):
                v=tuple(x%3 for x in v)
                if v in seen:
                    return True
                seen.add(v)
                a,b,e=v
                v=tuple(sum(w*pow(a,i,3)*pow(b,j,3)*pow(e,l,3)
                            for i,j,l,w in h)%3 for h in red)
    return False

def adapted(M,c,d):
    # Try successive lattices. Each step advances the seed by one iterate.
    X,Y,Z=[{i:1} for i in (4096,64,1)]
    forms=[mul(X,X),combine([1,d],[mul(Y,Y),mul(X,Z)]),
           combine([1,c],[mul(Z,Z),mul(X,Y)])]
    F=[combine(row,forms) for row in M]
    seeds=list(product(range(3),repeat=3))
    def evaluate(v):
        x,y,z=v
        return tuple(sum(t*x**(i//4096)*y**(i//64%64)*z**(i%64)
                         for i,t in row.items()) for row in F)
    for depth in range(9):
        while all(t%3==0 for row in F for t in row.values()):
            F=[{i:t//3 for i,t in row.items()} for row in F]
        # RREF the output rows modulo 3, retaining the unimodular change U
        # and inverse columns D. U makes the bottom rows divisible by 3.
        U=[[int(i==j) for i in range(3)] for j in range(3)]
        D=[r[:] for r in U]
        R=[r.copy() for r in F]
        rank=0
        for j in range(3):
            for l in range(j,3):
                pivot=next((i for i,t in R[l].items() if t%3),None)
                if pivot is not None:
                    break
            else:
                break
            rank+=1
            for rows in (R,U,D):
                rows[j],rows[l]=rows[l],rows[j]
            for l in range(j+1,3):
                q=(R[l].get(pivot,0)*R[j][pivot])%3
                R[l]=combine([1,-q],[R[l],R[j]])
                U[l]=[a-q*b for a,b in zip(U[l],U[j])]
                D[j]=[a+q*b for a,b in zip(D[j],D[l])]
        if rank==3:
            return False
        scales=[1 if j<rank else 3 for j in range(3)]
        seeds=[tuple(sum(a*b for a,b in zip(row,evaluate(v)))//s
                     for row,s in zip(U,scales)) for v in seeds]
        columns=[[s*a for a in col] for col,s in zip(D,scales)]
        lines=[combine(row,[X,Y,Z]) for row in zip(*columns)]
        prods={i+j:mul(a,b) for i,a in zip((4096,64,1),lines)
               for j,b in zip((4096,64,1),lines)}
        F=[combine([t//s for t in row.values()],[prods[i] for i in row])
           for row,s in zip(R,scales)]
        while all(t%3==0 for row in F for t in row.values()):
            F=[{i:t//3 for i,t in row.items()} for row in F]
        for v in seeds:
            seen=set()
            while any(x%3 for x in v):
                v=tuple(x%3 for x in v)
                if v in seen:
                    return True
                seen.add(v)
                v=evaluate(v)
        if not any(any(x%3 for x in v) for v in seeds):
            break
        if survives_block(F,seeds):
            return True
    return False

def trials():
    random.seed(5)
    entries=[0,1,-1,3,-3,9,4,-2,27]
    total=0
    while total<4000:
        M=[[random.choice(entries) for _ in range(3)] for _ in range(3)]
        (a,b,c),(d,e,f),(g,h,i)=M
        det=a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)
        if not det or det%3:
            continue
        t=random.choice([0,1,3])
        total+=1
        for j,(u,v) in enumerate([(t,0),(t or 1,1)]):
            yield total,j,M,u,v

def run():
    counts=[Counter(),Counter()]
    for _,j,M,u,v in trials():
        k,m=certificate(M,u,v)
        counts[j]['zero' if not m else k or ('adapted' if adapted(M,u,v) else 'unknown')]+=1
    print(counts)

if __name__=='__main__':
    run()
