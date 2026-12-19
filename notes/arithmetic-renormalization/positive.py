"""Construct the strictly positive binary tensor of Paper IV over Q.
No external libraries. The common denominator is a p-unit.
"""
from fractions import Fraction as F
from math import lcm
from partition import forms, step, val
from itertools import combinations_with_replacement

R = range(16)


def inverse(cols):
    a = [list(row)+[F(i == j) for j in R] for i, row in enumerate(zip(*cols))]
    for i in R:
        j = next(j for j in range(i, 16) if a[j][i])
        a[i], a[j] = a[j], a[i]
        a[i] = [x/a[i][i] for x in a[i]]
        for j in R:
            if j != i:
                a[j] = [x-a[j][i]*y for x, y in zip(a[j], a[i])]
    return [r[16:] for r in a]


def matrix(p, B, s, ex):
    cols = [[F(16*(j == 0)) for j in R]]
    for i, k in enumerate(list(range(1, 8))+list(range(9, 16)), 1):
        cols.append([F(1+p*((j == k)-(j == (k//8)*8)), p**ex[i]) for j in R])
    # Approximate small real difference columns without losing local precision.
    m = p**(6*B+120)
    for i in range(15):
        for j in R:
            cols[i][j] = (cols[i][j]+F(m*((i == j)-(j == 15)), p**(6*B+20)))/(1+m)
    cols.append([F(1, p**12)-sum(cols[i][j]*s[i] for i in range(3)) for j in R])
    t = inverse(cols)
    assert min(cols[15]) > 0 and min(t[15]) > 0
    return cols, t


def tensor(p, B=30, *, alternating=False):
    s = [p**6, p**18, p**(6*B)]
    ex = [0]+list(range(13, 27))
    ex[3] = 33
    cols, t = matrix(p, B, s, ex)
    two, three = forms(p)
    pairs = list(combinations_with_replacement(range(3), 2))
    rules = [(3+i, j, k, 1) for i, (j, k) in enumerate(pairs)]

    def terms(i, c):
        return [(v*p**(6*j), [i]*j + [(i-1) % 3]*(len(c)-1-j))
                for j, v in enumerate(reversed(c)) if v]

    def quartic(out, c, js):
        js = sorted(js)
        rules.append((out, 3+pairs.index(tuple(js[:2])), 3+pairs.index(tuple(js[2:])), c))

    for i in range(3):
        rules.append((i, 9+i, 12+i, 1))
        for v, js in terms(i, three):
            quartic(9+i, v, [i]+js)
        for v, js in terms((i-1) % 3, two):
            for u, ks in terms((i-2) % 3, two):
                quartic(12+i, v*u, js+ks)
    # Choose a scalar that dominates every negative real contribution.
    H = 6*B+100
    maxcol = [max(map(abs, col)) for col in cols]
    maxrow = [max(map(abs, row)) for row in t]
    bound = sum(c*maxcol[i]*maxrow[j]*maxrow[k] for i, j, k, c in rules)
    scale = 33+2*val(16, p)
    L = scale-val(16, p)-2
    bound += F(2, p**L)*maxcol[15]*maxrow[15]
    while p**H * min(cols[15])*min(t[15])**2 <= bound:
        H += 1
    rules.append((15, 15, 15, p**H))
    # Clear separate denominators first for speed.
    a = lcm(*(v.denominator for col in cols for v in col))
    b = p**L*lcm(*(v.denominator for row in t for v in row))
    C = [[int(v*a) for v in col] for col in cols]
    T = [[int(v*b) for v in row] for row in t]
    d = a*b*b
    shift = val(d, p)-scale
    assert shift >= 0
    g = p**shift
    weights = []
    for j in R:
        for k in R:
            tmp = [0]*16
            if alternating:
                tmp[15], rem = divmod((T[15][j]-T[15][k])*b, p**L)
                assert not rem
            for out, left, right, v in rules:
                tmp[out] += v*T[left][j]*T[right][k]
            for i in R:
                w, rem = divmod(sum(tmp[h]*C[h][i] for h in R), g)
                assert not rem and w > 0 and w % p
                weights.append((i, j, k, w))
    return weights, scale, ex


def check(p):
    weights, scale, ex = tensor(p)
    # Exact evaluation modulo p^precision. Any nonzero residue certifies its valuation.
    precision = 5000
    modulus = p**precision
    weights = [(i, j, k, w % modulus) for i, j, k, w in weights]
    x = [1]*16
    w, h, values = [1, 3, 30], 0, []
    for n in range(1, 7):
        y = [0]*16
        for i, j, k, z in weights:
            y[i] += z*x[j]*x[k]
        x = [u % modulus for u in y]
        a = [h+6*u for u in w]
        m = [min(u+6, a[i-1]) for i, u in enumerate(a)]
        if n % 3 == 1:
            pred = [a[i]+a[j] for i, j in combinations_with_replacement(range(3), 2)]
            start = 3
        elif n % 3 == 2:
            pred = [u+3*m[i] for i, u in enumerate(a)] + [2*(sum(m)-u) for u in m]
            start = 9
        else:
            nxt = step(w)
            h = 8*h + 6*(7+2*(sum(nxt)-sum(w)))
            w = nxt
            pred = [h+6*u for u in w]
            start = 0
        expected = scale*(2**n-1)+12*2**n+min(v-ex[start+i] for i, v in enumerate(pred))
        assert min(val(u, p) for u in x) == expected
        assert val(sum(x) % modulus, p) == expected+val(16, p)
        values.append(expected)
    print(p, len(weights), values)


if __name__ == '__main__':
    for prime in (2, 3, 5):
        check(prime)
