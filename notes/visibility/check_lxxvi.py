"""Exact finite checks for the Langlands study. Python 3.10+, standard library."""
from itertools import product, combinations
from collections import Counter
from math import prod, isqrt

def prime(p):
    return p >= 2 and all(p%i for i in range(2,isqrt(p)+1))

def tag(p):
    # Arithmetic Frobenius on the two quartic factors. Coordinates use 2.
    return tuple(next(a for a in range(4) if pow(p,(q-1)//4,q)==pow(2,a*((q-1)//4),q))
                 for q in (5,101))

assert all(prime(q) and pow(2,(q-1)//2,q)==q-1 for q in (5,101))
assert 101%5 == pow(5,25,101) == 1
assert tag(37)==(1,0) and tag(11)==(0,1)
print("Frobenius",[(p,tag(p)) for p in [2,3,11,37]],"ramified cross-actions trivial")

def T(x):
    return tuple(zip(*x))

def mul(x,y):
    return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in T(y)) for r in x)

def conj(x,y):
    return mul(mul(x,y),T(x))

def diag(v):
    return tuple(tuple(x if j==i else 0 for j in range(len(v))) for i,x in enumerate(v))

def reflect(b):
    return diag([-1 if j==2*b else 1 for j in range(6)])

def rho(g):
    a,b=g
    J=((0,1),(-1,0))
    blocks=[(diag([1,1]),J,diag([-1,-1]),T(J))[i%4] for i in (a,b,a+b)]
    return tuple(tuple(blocks[i//2][i%2][j%2] if i//2==j//2 else 0 for j in range(6)) for i in range(6))

def pf(M):
    if not M:return 1
    return sum((-1)**(i+1)*M[0][i]*pf(tuple(tuple(x for j,x in enumerate(r) if j not in (0,i))
             for k,r in enumerate(M) if k not in (0,i))) for i in range(1,len(M)))

def test(A,B):
    S=tuple(tuple(A[i][j]+B[i][j]-A[j][i]-B[j][i] for j in range(6)) for i in range(6))
    return pf(S)

G=list(product(range(4),repeat=2))
R=reflect(0)
for g in G:
    A=rho(g)
    assert mul(A,T(A))==diag([1]*6)
    i=next(i for i,e in enumerate((*g,sum(g))) if e%2==0)
    C=mul(R,reflect(i))
    assert conj(C,A)==conj(R,A)
    for h in G:assert mul(A,rho(h))==rho(tuple(x+y for x,y in zip(g,h)))
A,B=rho(tag(37)),rho(tag(11))
assert test(A,B)==16 and test(conj(R,A),conj(R,B))==-16
print('16 cyclic conjugators and 256 products checked. Pfaffians +16, -16.')

# Solve X A = A' X, X B = B' X over F3, then test the quadratic isometry constraint.
def basis():
    equations=[]
    for M in [A,B]:
        N=conj(R,M)
        for i,j in product(range(6),repeat=2):
            row=[0]*36
            for k in range(6):
                row[6*i+k]+=M[k][j]
                row[6*k+j]-=N[i][k]
            equations.append(row)
    pivots=[]
    for col in range(36):
        k=len(pivots)
        hit=next((i for i in range(k,len(equations)) if equations[i][col]%3),None)
        if hit is None:continue
        equations[k],equations[hit]=equations[hit],equations[k]
        row=equations[k]=[x*equations[k][col]%3 for x in equations[k]]
        for i,r in enumerate(equations):
            if i!=k:equations[i]=[(x-r[col]*y)%3 for x,y in zip(r,row)]
        pivots.append(col)
    for j in set(range(36))-set(pivots):
        v=[0]*36
        v[j]=1
        for i,c in enumerate(pivots):v[c]=-equations[i][j]%3
        yield v

def det(M):
    if not M:return 1
    return sum((-1)**j*x*det(tuple(r[:j]+r[j+1:] for r in M[1:])) for j,x in enumerate(M[0]) if x)
V=list(basis())
assert len(V)==6
counts=Counter()
for coeff in product(range(3),repeat=6):
    flat=[sum(a*b for a,b in zip(coeff,c))%3 for c in zip(*V)]
    X=tuple(tuple(flat[i:i+6]) for i in range(0,36,6))
    if all((x-y)%3==0 for r,s in zip(mul(X,T(X)),diag([1]*6)) for x,y in zip(r,s)):
        counts[det(X)%3]+=1
assert counts=={2:64}
print('F3 Hom dimension 6. Of 729 maps, 64 are isometries, all determinant -1.')

# A tuple of reductions separates iff no nonzero linear form kills every row.
for d in range(2,5):
    S=range(1,2**d)
    def witness(rows):
        return all(any((a&r).bit_count()%2 for r in rows) for a in S)
    for k in range(1,d+1):
        count=sum(witness(rs) for rs in combinations(S,k))
        assert (count>0)==(k==d)
    # Product of sums over nonempty subsets evaluated at the all-ones vector.
    print('d',d,'dimension',2*len(S),'unordered separating bases',count,'Pfaffian at ones',prod(2*a.bit_count() for a in S))


# Adjoint extension. On each plane encode J^m S^b by (m,b).
for d in range(2,5):
    labels=list(range(1,2**d))
    n=len(labels)
    weights={tuple((s*((a>>i)&1))%4 for i in range(d)) for s in (-1,1) for a in labels}
    assert len(weights)==2*n
    def trace(m):
        return sum((1,0,-1,0)[sum(x*y for x,y in zip(w,m))%4] for w in weights)
    traces={m:trace(m) for m in product(range(4),repeat=d)}
    qs=Counter()
    for b in product(range(2),repeat=d):
        twisted={tuple((x+2*y)%4 for x,y in zip(w,b)) for w in weights}
        q=len(weights & twisted)
        assert (q==2*n)==(not any(b))
        assert q*4**d==sum((-1)**sum(x*y for x,y in zip(b,m))*t*t for m,t in traces.items())
        qs[q]+=1
    print('Adjoint d',d,'character overlap frequencies',dict(qs))
    if d>2:continue
    identity=((0,0),)*n
    generators=[tuple(((a>>i)&1,0) for a in labels) for i in range(d)]
    generators += [tuple((0,int(a in pair)) for a in labels) for pair in combinations(labels,2)]
    def compose(x,y):
        return tuple(((a+(-1)**b*c)%4,(b+e)%2) for (a,b),(c,e) in zip(x,y))
    group={identity}
    todo=[identity]
    while todo:
        x=todo.pop()
        for g in generators:
            y=compose(x,g)
            if y not in group:
                group.add(y)
                todo.append(y)
    assert len(group)==128
    for x in group:
        assert sum(b for a,b in x)%2==0
        assert any(a%2==0 for a,b in x)
    print('d=2 extension size',len(group),'all cyclic restrictions checked')

# Evaluate the complete sign projection without presupposing a surviving term.
for d in range(2,5):
    vectors=list(product(range(4),repeat=d))
    rows=[a for a in product(range(2),repeat=d) if any(a)]
    n=len(rows)
    def char(m):
        return sum((2,0,-2,0)[sum(u*v for u,v in zip(m,a))%4] for a in rows)
    squares=[char(m)**2 for m in vectors]
    total=0
    for signs in product((1,-1),repeat=d):
        pairing=sum(s*prod(e**v for e,v in zip(signs,m)) for s,m in zip(squares,vectors))
        q,rem=divmod(pairing,len(vectors))
        assert rem==0
        f=prod(2*sum(e*x for e,x in zip(signs,a)) for a in rows)
        total+=(q-2)*f
    value,rem=divmod(total,2*n-2)
    assert rem==0 and value==prod(2*sum(a) for a in rows)
    print('d',d,'projected invariant and its reflection:',value,-value)
