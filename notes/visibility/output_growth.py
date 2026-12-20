"""Paper X draft 4. Independent counts and finite dyadic return checks."""
from itertools import product
from math import sqrt
from collections import Counter


def word(k,h,c,n):
    v = [0,h,c]
    answer = 0
    for _ in range(n):
        w = [a+min(1+k*a,k*v[i-1]) for i,a in enumerate(v)]
        e = min(w)
        answer = (k+1)*answer + e
        v = [a-e for a in w]
    return answer


def weights(k,n):
    for h in range(n+1):
        total = 1
        c = 1
        while True:
            b = c
            for j in range(h,0,-1):
                b += min(k*b,k*j-1)
            if h+1+b >= n:
                break
            total += 1
            c += 1
            if c >= h:
                total += max(0,n-1-h-c-(k*h*(h+1)//2-h))
                break
        yield total


def count(k,n):
    return 1+sum(weights(k,n))


def ceil_log(x):
    return (x-1).bit_length()


def questions(k,n):
    sizes = list(weights(k,n))
    s = sum(sizes)
    depth = ceil_log(s)
    pos = worst = 0
    for w in sizes:
        level = ceil_log((s+w-1)//w)
        width = 1 << (depth-level)
        assert pos % width == 0
        pos += width
        worst = max(worst,3+level+ceil_log(w))
    assert pos <= 1 << depth and worst <= ceil_log(s+1)+4
    return ceil_log(s+1),worst


def wide(k,n):
    # Contribution of c >= max(1,h), excluding the flat and single-zero words.
    return sum(max(0,n-1-max(1,h)-k*h*(h+1)//2)
               for h in range(1+int(sqrt(2*n/k))))


def check_counts():
    for k in (2,3,4):
        for n in range(2,21):
            direct = {word(k,h,c,n) for h,c in product(range(n+2),repeat=2)}
            assert len(direct) == count(k,n), (k,n,len(direct),count(k,n))
        print("degree",k+1,"N(1000)",count(k,1000),
              "wide(10^6)/10^9",wide(k,10**6)/10**9,
              "limit",2*sqrt(2/k)/3)


def ternary(n):
    # Enumerate actual normalized G outputs. Check every odd target pair.
    m = 1 << n
    counts = Counter()
    for h,r in product((2,4),repeat=2):
        # Allow for the different powers removed from the two target ratios.
        U = m * (2**(r-1) if h==2 else 1)
        V = m * (2**max(2,r-1) if h==2 else 2**(r+2))
        for u,v in product(range(1,U,2),range(1,V,2)):
            x = [1,(1<<h)*u,2*v]
            a,b,c = [z*(2*z+x[i-1]) for i,z in enumerate(x)]
            if h==2:
                a,b,c,e = b,c,a,2
            else:
                a,b,c,e = c,a,b,3
            if b%(2**(e+r+1))!=2**(e+r) or c%(2**(e+2))!=2**(e+1):
                continue
            d = pow(a>>e,-1,m)
            counts[h,r,((b>>(e+r))*d)%m,((c>>(e+1))*d)%m] += 1
        expected = 2**(r-3) if h==2 and r==4 else 1
        for i,j in product(range(1,m,2),repeat=2):
            assert counts[h,r,i,j]==expected,(h,r,i,j,counts[h,r,i,j])
    print("ternary target bits",n,"pairs with transitions",len(counts))


def coupled():
    # Evaluate the quartic directly, removing common powers after each step.
    def P(a,b):
        return a*(a-b),2*b*(a+2*b)
    def ord2(z):
        return (z & -z).bit_length()-1 if z else 10**6
    for u,v in product(range(-2,3),repeat=2):
        x,z = [2,4,4],[2048*u,2048*v]
        h = [1,2,2]
        for _ in range(4):
            X = [a*(2*a**3+x[i-1]**3)+1024*a**3*sum(z) for i,a in enumerate(x)]
            Z = [w+1024*a**3*sum(x) for w,a in zip(P(*P(*z)),z)]
            h = [a+min(1+3*a,3*h[i-1]) for i,a in enumerate(h)]
            assert list(map(ord2,X))==h
            t = min(h)
            assert min(map(ord2,Z))>=t+sum(a-t for a in h)
            x,z,h = [a>>t for a in X],[a>>t for a in Z],[a-t for a in h]
    print("25 coupled starts through four steps")


def intermediate(d,n):
    # Every unit-second-coordinate start, up to input precision 2n.
    bins = {0}  # primitive pair with even second coordinate
    for z in range(1<<(2*n)):
        x,y,word,bits = z,1,0,2*n+1
        for _ in range(n):
            a = x*(x-y)*(x**(d-2)+x*y**(d-3)+y**(d-2))
            b = 2*y**(d-1)*(x+2*y)
            low = a | b
            e = (low & -low).bit_length()-1
            assert 0 <= e <= 2
            bits -= e
            mask = (1<<bits)-1
            x,y = (a>>e)&mask,(b>>e)&mask
            word = d*word+e
        bins.add(word)
    assert len(bins) == 3*2**(n-1)
    return len(bins)


if __name__=="__main__":
    print("lower bound and ordered-code budget",questions(3,1000))
    for d in (4,5,6):
        print("two-coordinate degree",d,[intermediate(d,n) for n in range(1,9)])
    check_counts()
    for n in range(1,7):
        ternary(n)
    coupled()
