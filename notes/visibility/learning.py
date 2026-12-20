"""Reproduce finite checks for Papers XIII §14, XIV §§11–13 and XV.
Run with Python 3 without -O. No external packages.
"""
from fractions import Fraction as F
from math import sin, cos, sqrt
from random import Random


def valuation(n):
    assert n
    k = 0
    while n % 11 == 0:
        n //= 11
        k += 1
    return k


def histories():
    for initial in (-1, 1):
        w = F(initial)
        for n in range(1000):
            assert w == 1 + (initial-1)/F(5**n)
            value = (9+w)**2
            expected = 0
            if initial == -1 and (n+1) % 5 == 0:
                expected = 2*(1+valuation(n+1))
            assert valuation(value.numerator)-valuation(value.denominator) == expected
            w = (4+w)/5


def binary():
    for i in range(1, 50):
        r = F(i, 100)
        assert sum((1-r*r)*r**(2*j) for j in range(30)) == 1-r**60
        assert (1-2*r)*r == F(1,8)-2*(r-F(1,4))**2
        centers = [F(0)]
        for k in range(1, 8):
            centers = sorted(c+(1-r)*d*r**(k-1) for c in centers for d in (-1,1))
            gap = min(y-x for x,y in zip(centers, centers[1:]))-2*r**k
            assert gap == 2*(1-2*r)*r**(k-1)


def cusp():
    ratios = []
    for k in range(3, 13):
        h = 2**(-k)
        y = cos(h)+sqrt(.09-sin(h)**2)
        assert abs(5*abs(y-complex(cos(h),sin(h)))-1.5) < 1e-12
        ratios.append(2*(3*h-5*(6/13)*y*sin(h))/h**3)
    assert min(ratios) > 10 and max(ratios) < 12
    assert abs(ratios[-1]-11) < 1e-5
    print("Critical output gap divided by h cubed", ratios[-1])


def sensitivity():
    # In the one-way model take real memory as terminal readout.
    # At uniform angle different positive frequencies are orthogonal.
    for n in range(1, 9):
        s = 0
        coeff = []
        for _ in range(n):
            coeff = [x/4 for x in coeff]+[F(s)]
            s = 3*s+1
        exact = sum(x*x for x in coeff)/2
        grid = 2*3**(n-1)+1
        measured = 0
        for j in range(grid):
            t = 6.283185307179586*j/grid
            m, a = 0, 0
            for _ in range(n):
                m, a, t = m/4-a*sin(t), 3*a+1, 3*t
            measured += m*m/grid
        assert abs(measured-float(exact)) < 1e-8*max(1, measured)
        if n >= 2:
            assert exact >= F((3**(n-1)-1)**2, 8)
        assert 1 <= sum(F(1,4)**j for j in range(n))**2 <= F(16,9)


def projection():
    # Finite-horizon covector sums compared to direct triangular transport.
    rng = Random(15)
    for _ in range(200):
        a,b,d,c,e = zip(*[(rng.choice([-3,3]), rng.randrange(-3,4),
                            F(rng.choice([-1,1]),4),rng.randrange(-2,3),rng.randrange(-2,3))
                           for j in range(15)])
        s,m = F(0), F(0)
        for A,B,D,C,E in zip(a,b,d,c,e):
            s,m = A*s+B*m+C, D*m+E
        u, response, factor = F(0), F(0), 1
        for A,B,D,C,E in reversed(list(zip(a,b,d,c,e))):
            response += factor*(C+u*E)
            u = (B+u*D)/A
            factor *= A
        assert response == s


if __name__ == "__main__":
    histories()
    binary()
    cusp()
    sensitivity()
    projection()
    print("Passed histories, binary gaps, cusp, two parameter directions and 200 covector checks.")
