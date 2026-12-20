"""Exact finite checks for Paper VII. Python standard library."""
from itertools import product
from functools import cache


def cost(n, p, H):
    j = 0
    while j < H and n % p == 0:
        n //= p
        j += 1
    return j


def minimax(table):
    """All subset states reached by all informative adaptive probes."""
    @cache
    def depth(live):
        if len(live) < 2:
            return 0
        best = len(live)
        for row in table:
            blocks = {}
            for i in live:
                blocks.setdefault(row[i], []).append(i)
            if len(blocks) > 1:
                best = min(best, 1 + max(depth(tuple(b)) for b in blocks.values()))
        return best
    return depth(tuple(range(len(table))))


def check(p, u, H, s, adaptive=True, mixed=False):
    k = H // 4
    assert H == 4*k
    points = list(product(range(p**(2*k)), range(p**k)))
    def query(x, y, a, b):
        X,Y=x-a,(y-b)**2
        if mixed:
            assert p==s==2
            return cost(X*X+2*X*Y+4*Y*Y,p,H)
        return cost(X*X-p**s*u*Y*Y,p,H)
    table = [tuple(query(x,y,a,b) for a,b in points) for x,y in points]
    if H == 4 and p <= 3 and (p != 2 or s == 1 or mixed):
        # At H=4, any nonunit Z and X,Y both divisible by p
        # force cost four. Check a grid including the other chart too.
        # For Z divisible by p, shifts enter XZ via a*Z^2, and Y via b*Z.
        for x,y,z in product(range(p**2),range(p**2),range(0,p**2,p)):
            answers = {query(x*z,y,a*z*z,b*z) for a,b in points}
            assert len(answers)==1
    # Independently count all possible distances and their ball sizes.
    assert len(set(zip(*table))) == len(points)
    sizes = [sum(v >= j for v in table[0]) for j in range(H+1)]
    for row in table:
        assert sorted(row) == sorted(table[0])
    branches = [a//b for a,b in zip(sizes,sizes[1:]) if a!=b]
    predicted = k*(p*p+p-2 if s==2 and (p!=2 or mixed) else 3*(p-1))
    assert sum(b-1 for b in branches) == predicted
    if adaptive:
        assert minimax(table) == predicted
    # Pairs distinguishable only by querying one endpoint force omissions
    # to form an independent set. Here that graph splits into cliques.
    twins = [frozenset(j for j in range(len(points)) if all(
        row[i]==row[j] for t,row in enumerate(table) if t not in (i,j)))
        for i in range(len(points))]
    blocks = set(twins)
    assert sum(map(len,blocks)) == len(points)
    kept = set(range(len(points))) - {min(b) for b in blocks}
    assert len(set(zip(*(table[i] for i in kept)))) == len(points)
    assert len(kept)==len(points)-len(points)//branches[-1]
    print('p',p,'cap',H,'s',s,'mixed',mixed,'branches',branches,'profiles',len(points),
          'adaptive' if adaptive else 'formula',predicted,'fixed',len(kept))


if __name__ == '__main__':
    for h in (4,8):
        check(2,3,h,2,mixed=True)
    for s in (1,2):
        check(3,2,4,s)
        check(2,3,4,s)
        check(2,3,8,s)
        check(5,2,4,s,False)
