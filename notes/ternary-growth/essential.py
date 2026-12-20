"""Independent checks of the essential-cycle construction and switching probes."""
from itertools import product
from ports import v

def factor(p,i,j,B=30):
    # Old output 1 goes to i and old predecessor 0 to j.
    perm=[j,i,3-i-j]
    s=[1,3,B]
    return {(perm[r],perm[(r-a)%3]):p**(5*(s[(r-a)%3]-a))
            for r,a in product(range(3),range(2))}

def rule(p,signs):
    W=[[0]*9 for _ in range(9)]
    for r,c in product(range(3),repeat=2):
        A=factor(p,r,(r+signs[c])%3)
        B=factor(p,c,(c-1)%3)
        for (i,j),x in A.items():
            for (k,l),y in B.items():
                W[3*i+k][3*j+l]+=p**int(c==2)*x*y
    return W

def expand(W,p):
    F=[{(j,):1} for j in range(9)]
    for _ in range(2):
        nxt=[]
        for i,row in enumerate(W):
            g={}
            for j,w in enumerate(row):
                if not w:
                    continue
                for a,x in F[i].items():
                    for b,y in F[j].items():
                        k=tuple(sorted(a+b))
                        g[k]=g.get(k,0)+w*x*y
            nxt.append(g)
        F=nxt
        yield [min(v(x,p) for x in f.values()) for f in F]

def costs(W,p):
    return [[v(x,p) for x in row] for row in W]

def step(V,u,unique=False):
    out={}
    for i,x in u.items():
        z=sorted(V[i][j]+y for j,y in u.items())
        if unique:
            assert len(z)==1 or z[0]<z[1]
        out[i]=x+z[0]
    return out

def phase(u):
    return [u[i]+u[i-1]+int(i==2) for i in range(3)]

def restrictions(Vs):
    # Without uniqueness these are lower bounds only.
    w=[0]*3
    for _ in range(8*len(Vs)):
        w=phase(w)
    survivors=[]
    for mask in range(1,511):
        u={i:0 for i in range(9) if mask>>i&1}
        for V in Vs*8:
            u=step(V,u)
        if min(y-w[i%3] for i,y in u.items())==0:
            survivors.append(mask)
    return survivors

def switched(p):
    A,B=[rule(p,(s,)*3) for s in (1,-1)]
    Vs=[costs([[x+p*y for x,y in zip(a,b)] for a,b in zip(X,Y)],p)
        for X,Y in ((A,B),(B,A))]
    assert not restrictions(Vs)
    for bits in product(range(2),repeat=8):
        full=dict.fromkeys(range(9),0)
        probe=dict.fromkeys((0,7,5),0) # row + column is zero modulo three
        opposite=dict.fromkeys((0,4,8),0)
        d=0
        w=[0]*3
        for length,bit in enumerate(bits,1):
            w=phase(w)
            d=2*d+bit
            full=step(Vs[bit],full,True)
            probe=step(Vs[bit],probe,True)
            opposite=step(Vs[bit],opposite,True)
            assert all(y==w[i%3] for i,y in full.items())
            assert all(y==w[i%3]+d for i,y in probe.items())
            assert all(y==w[i%3]+(1<<length)-1-d for i,y in opposite.items())
    for m in range(1,6):
        for bits in product(range(2),repeat=m):
            # One autonomous clock, starting with independent inputs in every block.
            full=[dict.fromkeys(range(9),0) for _ in bits]
            probe=[dict.fromkeys((0,7,5),0) for _ in bits]
            w=[0]*3
            for _ in range(2*m):
                for blocks in (full,probe):
                    new=[step(Vs[b],x,True) for b,x in zip(bits,blocks)]
                    blocks[:]=new[-1:]+new[:-1]
                w=phase(w)
            least=min(bits[j:]+bits[:j] for j in range(m))
            code=int(''.join(map(str,least)),2)
            assert min(min(x.values()) for x in full)==min(w)
            assert min(min(x.values()) for x in probe)==min(w)+code*((1<<m)+1)

if __name__=='__main__':
    for p in (2,3,5):
        for signs in product((1,-1),repeat=3):
            W=rule(p,signs)
            V=costs(W,p)
            n=len(restrictions([V]))
            assert n==(168 if len(set(signs))==1 else 0)
            w=[0]*3
            u=dict.fromkeys(range(9),0)
            actual=expand(W,p)
            for k in range(1,25):
                u=step(V,u,True)
                w=phase(w)
                assert max(w)-min(w)<=2
                assert all(y==w[i%3] for i,y in u.items())
                if k<=2:
                    assert next(actual)==list(u.values())
                if k%6==0:
                    assert all(3*x+1==2**k for x in w)
        switched(p)
        print(p,'8 wirings, 510 masks each, alternating masks, 256 schedules and 62 lifts passed')
