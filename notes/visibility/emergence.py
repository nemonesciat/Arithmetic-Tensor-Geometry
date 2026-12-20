"""Paper XVII. Exact integer checks of feedback and orbit content."""
from math import gcd, isqrt, factorial
from fractions import Fraction


def factorial_sum(m):
    # Return m! and m! times the partial sum for exp(1).
    f = h = 1
    for j in range(1, m+1):
        f *= j
        h = j*h+1
    return f, h


def decision(name, a, b):
    t, q = 2*a+1, 2*b
    if name == "sqrt2-1":
        return (t+q)**2 <= 2*q*q
    if name == "golden-1":
        return t*t+t*q <= q*q
    if name == "cuberoot2-1":
        return (t+q)**3 <= 2*q**3
    if name == "e-2":
        f, h = factorial_sum(2*b.bit_length())
        assert f % q == 0
        return (t+2*q)*f <= q*h
    raise ValueError(name)


def check(name, n=256):
    a, b = 0, 1
    x, y = 1, 3
    f, h = factorial_sum(2*n+10)
    for j in range(n):
        i = int(decision(name, a, b))
        a, b = 2*a+i, 2*b
        if j < 12:
            x, y = 3**i*x*x, y*y
            assert gcd(x, y) == 3**a and y == 3**b
        if name == "sqrt2-1":
            assert a+b == isqrt(2*b*b)
        elif name == "golden-1":
            assert (2*a+b)**2 <= 5*b*b < (2*a+2+b)**2
        elif name == "cuberoot2-1":
            assert (a+b)**3 <= 2*b**3 < (a+b+1)**3
        else:
            assert (a+2*b)*f <= b*h and b*(h+1) <= (a+1+2*b)*f
    print(name, float(Fraction(a, b)), "verified prefixes:", n)


if __name__ == "__main__":
    for target in ("sqrt2-1", "golden-1", "cuberoot2-1", "e-2"):
        check(target)
    assert factorial_sum(12)[0] == factorial(12)
