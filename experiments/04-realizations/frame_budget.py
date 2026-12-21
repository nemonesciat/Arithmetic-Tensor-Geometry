"""Exact checks for Paper XXXV, draft 4. Run with Python 3, assertions enabled."""
from itertools import product
from math import isqrt


def four(m):
    if not m:
        return [0]*4
    if m % 4 == 0:
        return [2*x for x in four(m//4)]
    # Skip residuals forbidden by the three-square theorem.
    for a in range(isqrt(m), -1, -1):
        r = m-a*a
        h = r
        while h and h % 4 == 0:
            h //= 4
        if h % 8 == 7:
            continue
        for b in range(isqrt(r), -1, -1):
            s = r-b*b
            for c in range(isqrt(s), -1, -1):
                t = s-c*c
                if isqrt(t)**2 == t:
                    return [a, b, c, isqrt(t)]


def check(f):
    n = len(f)
    D, K = 1024*n**4, 32*n*n
    # B=2D*b, V=D*v. The last four entries are norm padding.
    B = [D-2*i+1 for i in range(1, n)] + [2*D, 0, D//2] + [0]*4
    U = [1]*(n-1) + [0, 1, 0] + [0]*4
    V = [D*(y-x) for x, y in zip(f, f[1:])] + [D*f[0], D*(f[0]-f[-1])]
    V.append(-2*sum(a*b for a,b in zip(V,B))//D)
    V.extend(four((K*D)**2-sum(a*a for a in V)))
    assert len(V) == len(U) == len(B) == n+6
    assert sum(a*a for a in V) == (K*D)**2
    assert sum(a*b for a,b in zip(V,B)) == sum(a*b for a,b in zip(V,U)) == 0
    assert 16*sum(map(abs,V)) < D*D
    def code(j):
        return [int(i < j) for i in range(n-1)] + [1,0,0] + [0]*4
    for j,y in enumerate(f):
        score = sum(a*b for a,b in zip(V,code(j)))
        assert score == D*y
        pre = [D*a+2*b*score for a,b in zip(B,U)]
        assert [(a+D*D)//(2*D*D) for a in pre] == code(y)
        assert all(abs(a-D*D) >= D for a in pre)


def cycle():
    x = 0
    orbit = []
    for _ in range(7):
        orbit.append(x)
        a,b,c = [(x >> i) & 1 for i in range(3)]
        u,v = -5*a+2*b+6*c, -a-6*b+6*c
        x = sum((z >= 0) << i for i,z in enumerate((2*u-6*v+3,4*u-v-3,-3*u-4*v-3)))
    assert orbit == [0,1,4,2,7,3,5] and x == 0


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    cycle()
    for n in range(2,7):
        for f in product(range(n),repeat=n):
            check(f)
        print(n,n**n,flush=True)
