"""Project mod-four cycle jets to exactly liftable dyadic necessary data."""
from collections import Counter
from itertools import product
from functools import lru_cache

def branch():
    # A = d [[x,u],[z,v]] singular, B = [[y,w],[d*z,t]].
    ok=set()
    for y,w,t in product(range(4),repeat=3):
        ok.add((0,0,0,0,y,w,t))
    for d in (1,2):
        for x,u,z,v in product(range(4),repeat=4):
            if not (x|u|z|v)&1 or (x*v-u*z)%4:
                continue
            for y,w,t in product(range(4),repeat=3):
                if (x*y+z*(w+d*u)+v*t)%4:
                    continue
                if not (x|z|v)&1:
                    # u odd, substitute z=x*v/u before testing one extra digit.
                    Y=y+v*(d+w*pow(u,-1,8))
                    if not (Y|t)&1 and (x*Y+v*t)%8:
                        continue
                ok.add((d*x%4,d*u%4,d*z%4,d*v%4,y,w,t))
    return ok

one=branch()
both=one | {(y,w,z,t,x,u,v) for x,u,z,v,y,w,t in one}
freq=Counter(tuple(i%2 for i in a) for a in both)

@lru_cache(None)
def passing(key):
    return freq[key]*512

def classify(f,cycle):
    a=cycle[0]
    def pol(x,y):
        return f(x^y)^f(x)^f(y)
    if len(cycle)==1:
        zero=all(pol(a,y) in (0,a) for y in (1,2,4))
        return ('fixed zero' if zero else 'fixed rank one',32768)
    b=cycle[1]
    coords={(a*i)^(b*j)^(7*k):(i,j,k) for i,j,k in product(range(2),repeat=3)}
    x,y,z=coords[pol(a,b)]
    u,_,v=coords[pol(a,7)]
    _,w,t=coords[pol(b,7)]
    return ('pair',passing((x,u,z,v,y,w,t)))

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
            counts[classify(f,cycle)]+=1
    assert sum(counts.values())==8154
    print(counts, sum(n*c for (r,n),c in counts.items()))

if __name__=='__main__':
    run()
