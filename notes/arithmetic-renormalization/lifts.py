"""Necessary mod-four tests for the primitive nilpotent cases of Paper IV."""
from collections import Counter
from itertools import product

def step(rows, x):
    a,b,c=x
    y=[]; jac=[]
    for A,B,C,D,E,F in rows:
        y.append((A*a*a+B*b*b+C*c*c+D*a*b+E*a*c+F*b*c)%4)
        jac.append(((2*A*a+D*b+E*c)%4,(2*B*b+D*a+F*c)%4,(2*C*c+E*a+F*b)%4))
    return y,jac

def signature(rows, x, period):
    base=[x>>i & 1 for i in range(3)]
    pivot=base.index(1)
    def norm(y):
        assert y[pivot]%2
        return [a*y[pivot]%4 for a in y]
    v=base
    for _ in range(2*period):
        v=step(rows,v)[0]
    v=norm(v)
    z=v
    sums=[]
    for i in range(period):
        sums.append(sum(z)%4)
        z,j=step(rows,z)
        if i==0:
            mat=j
        else:
            mat=[[sum(a*b for a,b in zip(row,col))%4 for col in zip(*mat)] for row in j]
    assert norm(z)==v
    radial=(2**period)*z[pivot]
    tr=sum(mat[i][i] for i in range(3))-radial
    det=sum(mat[i][i]*mat[k][k]-mat[i][k]*mat[k][i] for i,k in ((0,1),(0,2),(1,2)))-radial*tr
    bits=sums+[tr,det]
    assert all(t%2==0 for t in bits)
    return sum((t//2%2)<<i for i,t in enumerate(bits))

def lift(mask,x,r):
    def f(m):
        return signature([[a>>i & 1 for i in range(6)] for a in m],x,r)
    b=f(mask)
    basis={0}
    for a in range(3):
        for i in range(6):
            rows=[[t>>j & 1 for j in range(6)] for t in mask]
            rows[a][i]+=2
            u=b^signature(rows,x,r)
            basis |= {v^u for v in basis}
    return 2**18//len(basis) if b in basis else 0

def run():
    counts=Counter()
    for mask in product(range(64), repeat=3):
        def f(x):
            m=x | ((x&1)*(x&2)<<2) | ((x&1)*(x&4)<<2) | ((x&2)*(x&4)<<2)
            return sum(((a&m).bit_count()%2)<<i for i,a in enumerate(mask))
        path=[]; x=7
        while x not in path:
            path.append(x); x=f(x)
        cycle=path[path.index(x):]
        if not x or len(cycle)>2 or any(y.bit_count()%2 for y in cycle):
            continue
        def twice(z):
            for y in cycle*2:
                z=f(y^z)^f(y)^f(z)
            return z
        if all(twice(z) in (0,x) for z in (1,2,4)):
            counts[len(cycle),lift(mask,x,len(cycle))]+=1
    assert sum(counts.values())==8154
    print(counts, sum(n*c for (r,n),c in counts.items()))

if __name__=='__main__':
    run()
