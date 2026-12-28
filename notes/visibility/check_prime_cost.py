"""LXIV. Exact products for the twelve cyclic degree-nine subfields.
No packages required. Run with Python 3.10+ (assertions enabled).
"""
from itertools import product, combinations
from math import isqrt, prod, log
from functools import cache

def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))

def val(t):
    return 2 if t%9==0 else 1 if t%3==0 else 0

# Rows up to unit. Their kernels are the candidate fields' stabilizers.
rows=[(1,b) for b in range(9)]+[(b,1) for b in range(0,9,3)]
def partition(x,y):
    return tuple(val(a*x+b*y) for a,b in rows)

# Powers of 2 enumerate both small unit groups. Reduction of the exponent
# modulo 9 names the cyclic quotient, so every pair occurs by CRT.
tables=[{pow(2,j,q):j%9 for j in range(q-1)} for q in (19,37)]
assert list(map(len,tables))==[18,36]
alltypes={partition(x,y) for x,y in product(range(9),repeat=2)}-{(2,)*12}
assert len(alltypes)==16
tests={}
for l in range(2,10000):
    if prime(l) and l not in (19,37):
        t=partition(tables[0][l%19],tables[1][l%37])
        if t in alltypes:
            tests.setdefault(t,l)
            if tests.keys()==alltypes: break
assert tests.keys()==alltypes
cost={l:t for t,l in tests.items()}
full=tuple(range(12))
def blocks(S,t):
    return tuple(tuple(i for i in S if t[i]==a) for a in range(3))
@cache
def adaptive(S):
    if len(S)<2: return (1,0)
    return min((l*max(adaptive(B)[0] for B in bs),l) for l,t in cost.items()
               if S not in (bs:=blocks(S,t)))

def trace(S,path=()):
    _,l=adaptive(S)
    if not l:
        if S: print(rows[S[0]], path, prod(path))
        return
    for B in blocks(S,cost[l]): trace(B,path+(l,))

pairs=list(combinations(full,2))
mask={l:sum(1<<k for k,(i,j) in enumerate(pairs) if t[i]!=t[j]) for l,t in cost.items()}
def covers(S):
    u=0
    for l in S: u|=mask[l]
    return u==(1<<len(pairs))-1
static=min((prod(S),S) for k in range(len(cost)+1) for S in combinations(cost,k) if covers(S))
leaf={t.index(2):l for l,t in cost.items() if t.count(2)==1}
groups=[(j,j+3,j+6) for j in range(3)]+[(9,10,11)]
predicted=[l for g in groups for l in sorted(leaf[i] for i in g)[:-1]]
assert sorted(predicted)==sorted(static[1])
print('full leaf prices',leaf)
print('truncated',[(l,tuple(i for i,a in enumerate(t) if a==2)) for l,t in cost.items() if t.count(2)>1])
print('fixed',static,log(static[0]))
print('adaptive',adaptive(full),log(adaptive(full)[0]))
trace(full)

jobs=[]
for g in groups:
    a,b,_=sorted(leaf[i] for i in g)
    partial=min(l for l,t in cost.items() if set(i for i,z in enumerate(t) if z==2)==set(g))
    assert partial>a
    jobs.append((a,b))
prefix=1
limits=[]
for a,b in sorted(jobs,key=lambda j:-j[1]):
    prefix*=a
    limits.append(prefix*b)
print('ordered hit bounds',limits)
assert max(limits)==adaptive(full)[0]==14007
assert static[0]==1239311346
# Check the class-two sample law on small odd prime-power groups.
for n in (3,9):
    from math import gcd
    def mul(A,B,c):
        x,y,z=A
        u,v,w=B
        return ((x+u)%n,(y+v)%n,(z+w+c*x*v)%n)
    for c in (1,3,9):
        for A in product(range(n),repeat=3):
            B=(0,0,0)
            for j in range(1,n+1):
                B=mul(A,B,c)
                if B==(0,0,0): break
            assert j==n//gcd(n,*A)
        for x,y,u,v in product(range(n),repeat=4):
            A=(x,y,0)
            B=(u,v,0)
            assert (mul(A,B,c)[2]-mul(B,A,c)[2])%n==c*(x*v-y*u)%n
print('individual orders and central differences checked')
