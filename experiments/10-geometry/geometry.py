"""Paper XLII. Exact enumeration with integer determinants and rational polynomials."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
import json


def lap(n, edges):
    a = [[0]*n for _ in range(n)]
    for u,v in edges:
        a[u][u] += 1
        a[v][v] += 1
        a[u][v] -= 1
        a[v][u] -= 1
    return a


def minor(a, skip):
    # Leading pivots are positive for the connected graphs used below.
    m = [row[skip:] for row in a[skip:]]
    prev = 1
    for k in range(len(m)-1):
        x = m[k][k]
        assert x > 0
        for i in range(k+1,len(m)):
            for j in range(k+1,len(m)):
                m[i][j], rem = divmod(x*m[i][j]-m[i][k]*m[k][j], prev)
                assert rem == 0
        prev = x
    return m[-1][-1]


def characteristic(n, edges):
    # Newton identities from traces of powers of the deleted Laplacian.
    p = [[int(i==j) for j in range(n)] for i in range(n)]
    traces, coeff = [], [1]
    for k in range(1,n+1):
        nxt = [[0]*n for _ in range(n)]
        for u,v in edges:
            for j in range(n):
                z = p[u][j]-p[v][j]
                nxt[u][j] += z
                nxt[v][j] -= z
        p = nxt
        traces.append(sum(p[i][i] for i in range(n)))
        c, rem = divmod(-sum(x*y for x,y in zip(coeff,reversed(traces))),k)
        assert not rem
        coeff.append(c)
    return tuple(reversed(coeff))


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def divide(a,b):
    a = list(a)
    q = [0]*(len(a)-len(b)+1)
    while len(a) >= len(b):
        i = len(a)-len(b)
        q[i] = Q(a[-1],b[-1])
        for j,x in enumerate(b):
            a[i+j] -= q[i]*x
        trim(a)
    return q,a


def gcd(a,b):
    while b:
        a,b = b,divide(a,b)[1]
    return [Q(x,a[-1]) for x in a]


def extend(poly, char):
    deriv = [i*x for i,x in enumerate(char)][1:]
    squarefree = divide(char,gcd(char,deriv))[0]
    extra = divide(squarefree,gcd(poly,squarefree))[0]
    out = [0]*(len(poly)+len(extra)-1)
    for i,x in enumerate(poly):
        for j,y in enumerate(extra):
            out[i+j] += x*y
    return out


def trial(n):
    edges = set(combinations(range(n),2))
    poly, rows = [1], []
    for f in range(n-1):
        chars = set()
        worst, ties = Q(0),0
        for lost in combinations(sorted(edges),f):
            live = lap(n,edges.difference(lost))
            r = Q(minor(live,2),minor(live,1))
            if r > worst:
                worst, ties = r,0
            ties += int(r == worst)
            chars.add(characteristic(n,lost))
        for char in sorted(chars):
            poly = extend(poly,char)
        t = n-1-f
        assert worst == (Q(n+t,(n-1)*t) if f else Q(2,n))
        assert ties == (1 if f < 2 else 2*comb(n-2,f-1))
        rows.append(dict(n=n, failures=f, masks=comb(len(edges),f),
                         worst=str(worst), maximizing_masks_for_pair=ties,
                         exact_polynomial_degree=len(poly)-2))
    return rows


if __name__ == '__main__':
    rows = [r for n in range(3,8) for r in trial(n)]
    print(json.dumps(rows,indent=2))
