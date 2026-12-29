from itertools import permutations,combinations_with_replacement as multis
from collections import Counter
import json
R=range(16)
def q(x):return (-1)**(x.bit_count()//2)
def sign(x):return (-1)**x.bit_count()
def orbits(E):
 f=[[sum(((x>>j)&1)<<p[j] for j in range(4))for x in R]for p in permutations(range(4))]
 while E:
    e=next(iter(E))
    F={tuple(e[y^a]for y in b)for a in R for b in f}
    E-=F
    yield min(F)

from itertools import product
def candidates(e,t,N):
 # observed losing Fourier = (A(u)-g(x)B(v))/2. A and B are the unscaled moments.
 U=[u for u in R if u&t==u];V=[v for v in R if v&t==0]
 def solve(us):
    vals=[]
    for v in V:
        p=[q(u|v)*a for u,a in zip(U,us)]
        h=[2*e[u|v] for u in U[:len(us)]]
        l=max(x-y for x,y in zip(p,h));r=min(x+y for x,y in zip(p,h))
        if r<l or any((l-x-y)%4 for x,y in zip(p,h)):return
        vals.append(range(l,r+1,4))
    if len(us)==len(U):
        for vs in product(*vals):
            z=[0]*16
            for u,a in zip(U,us):
                for v,b in zip(V,vs):z[u|v]=(a-q(u|v)*b)//2
            h=[0]*16
            for u,a in zip(U,us):
                for v,b in zip(V,vs):h[u|v]=(a+q(u|v)*b)//2
            yield tuple(z),tuple(h)
    else:
        u=U[len(us)]
        l=max(a[0]*q(u|v)-2*e[u|v] if q(u|v)>0 else -a[-1]-2*e[u|v] for v,a in zip(V,vals))
        r=min(a[-1]+2*e[u|v] if q(u|v)>0 else -a[0]+2*e[u|v] for v,a in zip(V,vals))
        for i in range(l,r+1,4):
            yield from solve(us+(i,))
 # use T with at most 2 bits. A bounded by N
 for i in range(-N,N+1,2):yield from solve((i,))
def data(e,N):
 return [list(candidates(e,t,N)) if t!=7 else [(tuple(-q(x)*a[x] for x in R),tuple(q(x)*b[x] for x in R))for a,b in candidates(e,8,N)] for t in range(1,8)]

from collections import defaultdict
def gen(e,N):
 D=data(e,N)
 const=e+tuple(N-16-x for x in e)
 # C_t = combined low and high transform except low constant 16 omitted. bits 0..2 determine parity fibre.
 # At each x, sign functions on offsets 0..7 use first three bits
 def key(z):return sum(((a-b)%4//2)<<i for i,(a,b) in enumerate(zip(const,z)))
 W=[None]+[defaultdict(list) for _ in D]
 for j,J in enumerate(D):
    for a,b in J:W[j+1][key(a+b)].append(a+b)
 for a,b in product(W[3],W[5]):
    c=a^b
    if c not in W[6]:continue
    for d in W[1]:
        sig=[0,d,d^a,a,b^d,b,c,c^d]
        if not all(sig[j] in W[j] for j in (2,4,7)):continue
        T=[[]]+[W[j][sig[j]] for j in range(1,8)]
        ix=next((x for x in R if e[x]==1),None)
        if ix!=None:
            for j in range(1,8):T[j]=[z for z in T[j] if z[ix]==1]
        # indexed pair sums for four singletons
        for y,z,k in product(T[3],T[5],T[6]):
            sums=[[const[i]+a*y[i]+b*z[i]+a*b*k[i] for i in range(32)]for a,b in product((1,-1),repeat=2)]
            if any(min(s)<0 for s in sums):continue
            for v,w in product(T[1],T[2]):
                if any(abs(v[i]+w[i])>(sums[0][i]+sums[1][i])//2 or abs(v[i]-w[i])>(sums[2][i]+sums[3][i])//2 for i in R):continue
                for u,l in product(T[4],T[7]):
                    X=[const,v,w,y,u,z,k,l]
                    if not all((sum(t[i] for t in X)%8==0) for i in range(32)):continue
                    def vals():
                        for i in range(32):
                            for a in range(8):
                                yield sum(sign(a&b)*X[b][i] for b in range(8))//8
                    h=list(vals())
                    if min(h[:128])>=0 and min(h[128:])>=2:yield h


def get(h):return tuple(h[(x if sign(a)!=q(x) else 16+x)*8+(a%8)]+(2 if sign(a)!=q(x) else 0)for x in R for a in R)
def reduce(Y):
 # settings permuted, shifted, affine outcome flips
 f=[[sum(((x>>j)&1)<<p[j] for j in range(4))for x in R]for p in permutations(range(4))]
 Z=[]
 while Y:
    y=min(Y);Z.append(y)
    for u in R:
        for b in R:
            if sign(b)!=q(u):continue
            for p in f:
                v=15^u if sign(u)<0 else u
                z=tuple(y[16*(p[x]^u)+(p[a]^b^(p[x]&v))]for x in R for a in R)
                Y.discard(z)
 return Z
def write(Z):
 from faces import P
 with open('targets.txt','w') as f:
    print(len(Z),file=f)
    for x in R:
        for a in R:print(sum(1<<i for i,(s,b) in enumerate(P) if b^(s&x)==a),4+q(x)*sign(a),file=f)
    for y in Z:
        print(*y,file=f)
