"""Reproducible, serial comparison for Chapters 53-55. No third-party packages."""
from random import Random
from time import perf_counter_ns
from statistics import median

P,Q = 12289,40961
M = P*Q
# Lengths, roots, and inverse lengths are fixed recipe constants.
PLANS = {n:tuple((p,pow(w,1024//n,p),pow(n,-1,p)) for p,w in [(P,49),(Q,40)])
         for n in [2**k for k in range(1,11)]}

def direct(x,y):
    # Python negative indices implement the wrap in this range.
    return [sum(a*y[j-i] for i,a in enumerate(x)) for j in range(len(x))]

def wave(x,roots,p,stride=1):
    n=len(x)
    if n==1:
        return x
    u=wave(x[::2],roots,p,2*stride)
    v=wave(x[1::2],roots,p,2*stride)
    out=[0]*n
    for j in range(n//2):
        t=roots[j*stride]*v[j]%p
        out[j]=(u[j]+t)%p
        out[j+n//2]=(u[j]-t)%p
    return out

def lane(x,y,p,w,scale):
    roots=[1,w]
    for _ in range(2,len(x)):
        roots.append(roots[-1]*w%p)
    a=wave([u%p for u in x],roots,p)
    b=wave([v%p for v in y],roots,p)
    z=wave([u*v%p for u,v in zip(a,b)],roots,p,-1)
    return [scale*t%p for t in z]

def stitch(a,b):
    k=((b-a)%Q*5853)%Q
    t=a+P*k
    negative=t-M
    return negative if t>251684864 else t

def borrowed(x,y):
    """Equal lengths in PLANS and signed inputs of magnitude at most 400."""
    first,second=PLANS[len(x)]
    return [stitch(a,b) for a,b in zip(lane(x,y,*first),lane(x,y,*second))]

def sample(n):
    r=Random(52000+n)
    return [[r.randint(-400,400) for _ in range(n)] for _ in range(2)]

def measure(n,repeats=11):
    x,y=sample(n)
    expected=direct(x,y)
    assert borrowed(x,y)==expected
    times={direct:[],borrowed:[]}
    for turn in range(repeats):
        for f in ((direct,borrowed) if turn%2==0 else (borrowed,direct)):
            start=perf_counter_ns()
            result=f(x,y)
            elapsed=perf_counter_ns()-start
            assert result==expected
            times[f].append(elapsed)
    return [median(times[f])/1e6 for f in (direct,borrowed)]

if __name__=='__main__':
    from sys import version
    print(version)
    print('n direct_ms borrowed_ms (median of 11 warm calls)')
    for n in (16,32,64,128,256,512,1024):
        print(n,*measure(n))
