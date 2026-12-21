"""Exact denominator witnesses and a rank-one fixed-point switch."""
from fractions import Fraction as F
from math import isqrt


def primes(b):
    for p in range(2,b+1):
        if b%p == 0 and all(p%j for j in range(2,isqrt(p)+1)):
            yield p


def normal(b, width):
    for p in primes(b):
        if p == 2:
            if width >= 4:
                return p, [1]*4
        elif p%4 == 1 and width >= 2:
            for a in range(1,isqrt(p)+1):
                c = isqrt(p-a*a)
                if a*a+c*c == p:
                    return p,[a,c]
        elif width >= 3:
            for a in range(1,isqrt(2*p)+1):
                for c in range(1,isqrt(2*p-a*a)+1):
                    d = isqrt(2*p-a*a-c*c)
                    if a*a+c*c+d*d == 2*p:
                        return p,[a,c,d]
    return None


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def check(b,width):
    witness = normal(b,width)
    if witness is None:
        return
    p,v = witness
    v += [0]*(width-len(v))
    def reflect(x):
        scale = F(2*dot(v,x),dot(v,v))
        return [z-scale*a for z,a in zip(x,v)]
    basis = [[int(i==j) for i in range(width)] for j in range(width)]
    columns = list(map(reflect,basis))
    assert all(reflect(col)==row for col,row in zip(columns,basis))
    assert {t.denominator for col in columns for t in col} <= {1,p}
    assert any(t.denominator == p for col in columns for t in col)
    D = b
    while D <= 64*width*p:
        D *= b
    beta = F((D-1)*b*b//2,b*b*D)
    e = basis[0]
    u = [1,1]+[0]*(width-2)
    w = [1,-1]+[0]*(width-2)
    def active(x):
        return [beta*a+F(c*dot(w,x),D) for a,c in zip(e,u)]
    for x in ([0]*width,e):
        assert [round(z) for z in active(x)] == x
        assert all(abs(z-F(1,2)) >= F(1,4*D) for z in active(x))
    # Row by row, this strict inequality forces decay for all integer states.
    norm = sum(map(abs,reflect(w)))
    assert all(abs(beta*a)+abs(c)*norm/D < F(1,2)
               for a,c in zip(reflect(e),reflect(u)))
    return p


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    for b in range(2,101):
        row = [check(b,k) for k in (2,3,4)]
        factors = list(primes(b))
        assert row == [next((p for p in factors if p%4==1),None),
                       next((p for p in factors if p!=2),None),min(factors)]
        if b in [2,3,5,6,10,12,15,30]:
            print(b,row)
    print("99 radices checked, widths 2 through 4")
