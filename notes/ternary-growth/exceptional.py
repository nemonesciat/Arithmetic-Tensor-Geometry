"""Exact return certificates over Z localized at 3."""
from itertools import product
from functools import cache
from fractions import Fraction
import csv
from pathlib import Path
from returns import trials, certificate, adapted
from returns import combine, mul

def val(x):
    if not x: return 10000
    v=0
    while x%3==0:
        x//=3
        v+=1
    return v

def div(x,y):
    assert x%y==0
    return x//y

def basis(cols):
    if not cols or not cols[0]: return ()
    i=min(range(len(cols)), key=lambda i: val(cols[i][0]))
    v=cols[i]
    p=3**val(v[0])
    u=div(v[0],p)
    T=basis([tuple(u*x-div(w[0],p)*y for x,y in zip(w[1:],v[1:]))
             for j,w in enumerate(cols) if i!=j])
    m=1
    for j,t in enumerate(T): m*=t[j]
    a=[x*pow(u,-1,m)%m for x in v[1:]]
    for j,t in enumerate(T):
        q=a[j]//t[j]
        a=[x-q*y for x,y in zip(a,t)]
    return ((p,*a),)+tuple((0,*w) for w in T)

def coords(B,v):
    out=[]
    for j,t in enumerate(B):
        q=div(v[j],t[j])
        out.append(q)
        v=[x-q*y for x,y in zip(v,t)]
    return tuple(out)

I=((1,0,0),(0,1,0),(0,0,1))
def step(data,B,k,width):
    _,_,M,c,d=data
    f=[dict(zip((4096,64,1),r)) for r in zip(*B)]
    for _ in range(k):
        x,y,z=f
        forms=[mul(x,x),combine([1,d],[mul(y,y),mul(x,z)]),
               combine([1,c],[mul(z,z),mul(x,y)])]
        f=[combine(row,forms) for row in M]
    cols={i:tuple(h.get(i,0) for h in f) for i in sorted(set().union(*f))}
    a=min(val(t) for col in cols.values() for t in col)
    cols={i:tuple(div(x,3**a) for x in col) for i,col in cols.items()}
    C=basis(list(cols.values())+[tuple(t*3**width for t in v) for v in I])
    red=[(i//4096,i//64%64,i%64,tuple(t%3 for t in coords(C,col))) for i,col in cols.items()]
    return C,a,red

def solve(data,k,width,limit=55):
    B=I
    seen={}
    states=[]
    m=0
    for n in range(limit):
        if max(abs(t).bit_length() for v in B for t in v)>48: return
        if B in seen:
            i,a=seen[B]
            return states,i,Fraction(m-a,2**(k*n)-2**(k*i))
        seen[B]=(n,m)
        C,b,r=step(data,B,k,width)
        states.append((B,b,r))
        B=C
        m=(2**k)*m+b

@cache
def tables(p):
    def add(x,y):
        return (x+y)%3 + (3*add(x//3,y//3) if x+y>=3 else 0)
    def mult(x,y):
        z=0
        while y:
            for _ in range(y%3): z=add(z,x)
            y//=3
            h,x=divmod(3*x,p)
            for _ in range(h): x=add(x,{9:2,27:5,81:4,243:4}[p])
        return z
    A=[[add(i,j) for j in range(p)] for i in range(p)]
    T=[[mult(i,j) for j in range(p)] for i in range(p)]
    P=[[1] for x in range(p)]
    for x in range(p):
        for _ in range(32): P[x].append(T[P[x][-1]][x])
    assert all(len(set(row))==p for row in T[1:])
    return A,T,P

def witness(states,i,p):
    A,T,P=tables(p)
    def ev(n,v):
        x,y,z=v
        out=[0]*3
        for a,b,c,w in states[n][2]:
            q=T[T[P[x][a]][P[y][b]]][P[z][c]]
            for j in range(3): out[j]=A[out[j]][T[w[j]][q]]
        return tuple(out)
    for start in [(1,x,y) for x in range(min(p,4)) for y in range(min(p,60))]+[(0,1,x) for x in range(p)]+[(0,0,1)]:
        seen=set()
        v=start
        n=0
        while any(v):
            if (n,v) in seen: return start
            seen.add((n,v))
            v=ev(n,v)
            n=n+1 if n+1<len(states) else i

from itertools import product
SPECIAL=[[9,0,-2],[0,3,3],[27,-3,-3]]
def orbit(v):
    def mul(a,b):
        return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
    def combine(r,h):
        return tuple(sum(x*y for x,y in zip(r,l)) for l in zip(*h))
    v=[divmod(x,3)[::-1] for x in v]
    for d in (0,1,2,1,1,2,1,1,3):
        x,y,z=v
        forms=[mul(x,x),combine([1,1],[mul(y,y),mul(x,z)]),combine([1,1],[mul(z,z),mul(x,y)])]
        v=[combine(r,forms) for r in SPECIAL]
        assert all(a%3**d==0 for w in v for a in w)
        v=[tuple(a//3**d for a in w) for w in v]
    return tuple(a%3+3*(b%3) for a,b in v)

def special(data):
    # Integrality of the ninth step uses the conic identity of Appendix S.
    assert data[2:]==(SPECIAL,1,1)
    B=I
    m=0
    for j,a in enumerate((0,1,2,1,1,2,1,1,3)):
        B,b,red=step(data,B,1,6)
        assert a==b
        m=2*m+b
        # Check every reduced quadratic in Appendix S on the base field.
        # Individual degrees are at most two, so this proves polynomial equality.
        if 1 <= j <= 7:
            for x,y,z in product(range(3),repeat=3):
                s=y+z
                values=[sum(x**i*y**l*z**k*w[t] for i,l,k,w in red)
                        for t in range(3)]
                X,Y,Z=values
                expected=(x*y,-y*y,x*x) if j==1 else (
                    (x*(x+y),x*s,x*x),(x*y,x*s,x*x),
                    (x*y,x*s-y*y,x*x))[(j-2)%3]
                assert all((u-v)%3==0 for u,v in zip((X,Y,Y+Z),expected))
        if j==7:
            assert m==163
            assert B==((1,0,0),(0,9,0),(0,0,9))
            B=((1,18,0),(0,27,0),(0,0,9))
    v=(1,0,4)
    for _ in range(3):
        v=orbit(v)
    assert v==(7,5,1)
    return [9,'relation',0,1,9,'1 0 4',str(Fraction(m,511))]

def certify(data):
    if data[0]==133 and data[1]==1:
        return special(data)
    for p,widths,blocks in [(9,range(1,10),(1,2)),(27,[6],(1,)),(81,[6],(1,)),(243,[6],(1,))]:
        for width,k in product(widths,blocks):
            result=solve(data,k,width)
            if result:
                states,i,q=result
                w=witness(states,i,p)
                if w:
                    return [k,width,i,len(states)-i,p,' '.join(map(str,w)),str(q)]
    raise ValueError(data)

def main():
    if not __debug__:
        raise RuntimeError("Run without -O to retain certificate checks.")
    rows=[]
    for data in trials():
        n,j,M,c,d=data
        k,_=certificate(M,c,d)
        if k is not None or adapted(M,c,d):
            continue
        rows.append([n,'triangle' if j==0 else 'conic',*certify(data)])
    assert len(rows)==68
    path=Path(__file__).with_name('exceptional.csv')
    header=['trial','shape','block','width','preperiod','cycle','field_size','input','limit']
    with path.open(newline='') as f:
        assert list(csv.reader(f))==[header]+[list(map(str,row)) for row in rows]
    print("Reproduced all 68 rows. See Appendix S for the extra relation in trial 133.")

if __name__=='__main__':
    main()
