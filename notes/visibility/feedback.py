"""Paper XI finite checks. Python 3.10+. No third-party dependencies."""
from itertools import product
from math import ceil, log2
from output_growth import count, weights


def first_return(r, n):
    # Actual rotating map, primitive input (1,r).
    x, y = 1, r
    word = []
    for _ in range(2):
        x, y = 2*y*(x+2*y), -x*(x-y)
        t = x | y
        e = (t & -t).bit_length()-1
        word.append(e)
        x, y = x >> e, y >> e
        if x % 2:
            return tuple(word), y*pow(x,-1,2**n) % 2**n
    raise AssertionError("no return")


def test_rotation(n):
    for bit,word in ((0,(0,2)),(1,(1,))):
        seen = set()
        for t in range(2**n):
            actual, value = first_return(2*t+bit,n)
            assert actual == word
            assert first_return(2*(t+2**n)+bit,n) == (actual,value)
            seen.add(value)
        assert len(seen)==2**n


def tag(x,y):
    if y%2==0:
        return "I"
    return ("E","O","J","O")[(x*pow(y,-1,4))%4]


def test_shear():
    edges = set()
    for x,y in product(range(64),repeat=2):
        if (x|y)%2==0:
            continue
        a,b = x*(x-y),2*y*(x+2*y)
        e = ((a|b)&-(a|b)).bit_length()-1
        assert e=={"O":1,"E":2,"J":1,"I":0}[tag(x,y)]
        u,v = (a-b)>>e,a>>e
        edges.add(tag(x,y)+tag(u,v))
        if tag(x,y) in ("I","J"):
            assert (u-v)%4==0 and v%2
        if (x-y)%4==0:
            assert tag(u,v)=="I"
    assert edges==set("IO JO OE OJ OI EE EJ EI".split())
    print("shear transitions",sorted(edges))


def block_budget(n):
    # Worst upper bound for identifying a single clipped order in [0,n].
    k = ceil(2*n/log2(n))
    best = 0
    spent = 0
    top = n
    while top>=0:
        size = min(k,top+1)
        low = top+1-size
        spent += low
        best = max(best,spent+top*(size-1).bit_length())
        top = low-1
    return best


def test_price(k,n):
    w=list(weights(k,n))
    assert sum(w)+1==count(k,n)
    assert all(x>=y for x,y in zip(w,w[1:]))
    for h,t in enumerate(w):
        assert 1+min(n,h+1)+max(1,t) <= n+2
    print("degree",k+1,"digits",n,"bins",sum(w)+1,
          "cached upper",n+2,"one-order fresh upper",block_budget(n))


if __name__=="__main__":
    test_shear()
    for n in range(1,16):
        test_rotation(n)
    print("both first returns permute all target residues through 15 bits")
    for k in (2,3,4):
        for n in (8,64,1000):
            test_price(k,n)
