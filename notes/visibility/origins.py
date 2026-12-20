"""Finite checks for Paper X, draft 3. Python 3.10+."""
from math import gcd
from itertools import product
from collections import Counter


def height_box():
    survivors = set()
    checked = 0
    for a in range(-24, 25):
        for b in range(1, 25, 2):
            if gcd(a,b) != 1:
                continue
            checked += 1
            x,y = a,b
            seen = set()
            while y % 2 and max(abs(x),y) <= 24 and (x,y) not in seen:
                seen.add((x,y))
                x,y = x*(x-y),2*y*(x+2*y)
                g = gcd(x,y)
                assert 12 % g == 0
                if y < 0:
                    g = -g
                x,y = x//g,y//g
            if (x,y) in seen:
                survivors.add((a,b))
    assert survivors == {(a,1) for a in (-5,-4,-1,0,1,4)}
    print(checked,"primitive candidates,",sorted(survivors))


def step(x):
    return tuple(a*(2*a+x[i-1]) for i,a in enumerate(x))


def order(x):
    return (x & -x).bit_length()-1 if x else 1000


def inverse_test(n):
    # Independent check of both inverse maps by enumerating preimages.
    # u,v known modulo 2^(n+2) gives both outputs modulo 2^n.
    m = 2**n
    counts = Counter()
    for u,v in product(range(1,4*m,2),repeat=2):
        if (v+u)%4 != 2:
            continue
        tag = order(1+v)
        if tag not in (1,2):
            continue
        raw = step((1,4*u,2*v))
        assert min(map(order,raw)) == 2
        x,y,z = (a//4 for a in raw)
        if tag == 1:
            x,y,z = step((x,y,z))
        assert (order(y),order(z),order(x)) == (0,2,1)
        counts[tag,(z//4)*pow(y,-1,m)%m,(x//2)*pow(y,-1,m)%m] += 1
    assert len(counts) == 2*(m//2)**2
    for (tag,_,_),k in counts.items():
        assert k == (4 if tag == 1 else 2)
    print(n,"output bits,",len(counts),"branch-target pairs")


def mask_count(n):
    from switch import clock
    rows = list(clock(4,n))
    q = rows[-1][2]
    prefixes = {value << (n-i) for i,value,_,_ in rows}
    assert len(prefixes) == q+1


if __name__ == "__main__":
    height_box()
    for n in range(1,9):
        inverse_test(n)
    for n in range(1,101):
        mask_count(n)
    print("100 mask prefix counts checked")
