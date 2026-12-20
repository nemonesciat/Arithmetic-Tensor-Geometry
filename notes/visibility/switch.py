"""Paper X. Independent convolution test over a finite free ring. Python 3.10+."""
from random import Random
from fractions import Fraction

def clock(b, depth):
    v = [0,b,1]
    content = ticks = 0
    for n in range(depth+1):
        assert min(v)==content
        step = int(v.count(content)==1)
        yield n, content, ticks, step
        v = [x+min(1+x,v[i-1]) for i,x in enumerate(v)]
        content = 2*content+step
        ticks += step

def rows():
    # Compute the actual mask. Use period 19 to store only one of three copies.
    q = 4447
    tags = [pow(3634,3*j+i,q) for i in range(3) for j in range(57)]
    idx = {z:19*(k//57)+k%19 for k,z in enumerate(tags)}
    ans = {}
    for z in tags:
        pairs = sorted(tuple(sorted((idx[x], idx[y]))) for x in tags
                       if (y:=(z-x)%q) in idx and x<y)
        assert len(pairs)==3 and 2*z%q not in idx
        assert ans.setdefault(idx[z],pairs)==pairs
    return [ans[i] for i in range(57)]

# Multiplication in Z[t]/(t^4+t+1), reduced modulo the current power of 2.
def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    r,s,t=b*h+c*g+d*f,c*h+d*g,d*h
    return (a*e-r,a*f+b*e-r-s,a*g+b*f+c*e-s-t,a*h+b*g+c*f+d*e-t)

def probe(table,b,m,seed,depth):
    # None means baseline. A witness over this ring detects a nonzero polynomial.
    rng=Random(seed)
    draw=lambda: tuple(rng.randrange(2) for _ in range(4))
    x,y,z=draw(),draw(),draw()
    u=[draw() for _ in range(19)]
    f=[tuple((a<<shift)+(0 if i or m is None else w<<m)
             for a,w in zip(v,u[j]))
       for i,(v,shift) in enumerate([(x,0),(y,b),(z,1)]) for j in range(19)]
    bits=depth+3
    transcript=[]
    if not any(a%2 for row in f for a in row):
        return None
    for _ in range(depth):
        g=[]
        for pairs in table:
            vals=[mul(f[i],f[j]) for i,j in pairs]
            g.append(tuple(sum(col) for col in zip(*vals)))
        drop=min((a & -a).bit_length()-1 for row in g for a in row if a) if any(any(row) for row in g) else bits
        if drop>1:
            return None
        transcript.append(drop)
        bits-=drop
        f=[tuple((a>>drop)%(1<<bits) for a in row) for row in g]
    return transcript

def check():
    b,depth=4,76
    tab=rows()
    data=list(clock(b,depth))
    print('Tie depths', [n for n,h,u,s in data if not s])
    trials=[None,*range(13),15,16,17,24,32,48,64]
    for m in trials:
        want=[s if m is None or u<m else 0 for n,h,u,s in data[:-1]]
        for seed in range(300):
            got=probe(tab,b,m,seed,depth)
            if got==want:
                break
        else:
            raise AssertionError(m)
        if m is not None:
            n,h,_,_=next(row for row in data if row[2]==m)
            first=next(i+1 for i,(_,_,u,s) in enumerate(data) if u>=m and s)
            assert first==next(i+1 for i,d in enumerate(got) if d!=data[i][3])
            cap=(1<<first)-1+data[first][1]
            print(m,n,first,cap,1+Fraction(h,1<<n),'witness',seed)
        else:
            print('Baseline witness',seed)
    print(len(trials),'direct mask checks to depth',depth)

if __name__=='__main__':
    check()
