"""Exhaust binary masks for Paper XLIV. Standard Python, no data files."""
from itertools import product
from math import gcd


def check(n, d, widths):
    N = n**d
    grid = list(product(range(n), repeat=d))
    def shift(x, off):
        y = tuple((a+b) % n for a,b in zip(x,off))
        return sum(a*n**(d-j-1) for j,a in enumerate(y))
    edges = [[shift(x,tuple(int(k==i) for k in range(d))) for i in range(d)] for x in grid]
    cuts = [(1<<i | 1<<j) for i,js in enumerate(edges) for j in js]
    count = 0
    for r in widths:
        windows = [sum(1<<shift(x,off) for off in product(range(r),repeat=d)) for x in grid]
        R = r**d
        best, multiplicity = None, 0
        for mask in range(1<<N):
            # delta = error/(2*N*R) for complementary masks.
            error = sum(abs(2*(w & mask).bit_count()-R) for w in windows)
            c = sum((e & mask).bit_count()==1 for e in cuts)
            count += 1
            if r%2 == 0:
                assert r*c*R >= 2*N*R-2*error
            if not error:
                if best is None or c < best:
                    best, multiplicity = c, 0
                if c == best:
                    multiplicity += 1
        g = gcd(n,r)
        assert best == (None if g%2 else 2*N//g)
        if g%2 == 0:
            assert multiplicity == d*g
    return count


if __name__ == '__main__':
    total = sum(check(n,1,range(1,n+1)) for n in range(2,13))
    print("Cycle mask-width pairs:", total)
    print("Square mask-width pairs:",sum(check(n,2,range(1,n+1)) for n in (2,3,4)))
    print("width  gcd  exact minimum cuts on the 100-cycle")
    for r in range(8,17):
        g = gcd(100,r)
        print(r,g,200//g if g%2 == 0 else "impossible")
