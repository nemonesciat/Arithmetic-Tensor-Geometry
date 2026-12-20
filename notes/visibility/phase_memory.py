"""Exact local checks for XIII and numerical checks for XIV. Run with python -B."""
from cmath import exp, phase
from math import atan, pi
from itertools import product
from fractions import Fraction
from changing import index, step, val


def pulse(m):
    k, result = 6, int(m % 2 == 0)
    while m % k == 0:
        k *= 7
        result += 1
    return result


# Iterate the original integer arrays, without reducing the tensor to a clock.
for a, b in [(-1, 2), (0, 1)]:
    T = [[[2,-11,0],[-11,-2,0],[0,0,0]],
         [[11,2,0],[2,-11,0],[0,0,0]],
         [[0,0,a],[0,0,b],[a,b,0]]]
    x = (2,11,0)
    d = 0
    for n in range(9):
        assert val(index(x, T), 7) == d
        assert val(T[2][1][2], 7) == d
        assert x[0]**2 + x[1]**2 == 5**(3**(n+1))
        if n < 8:
            x, T = step(x, T)
            d = 2*d + (pulse(n+1) if a else 0)
print("Both integral tensors passed through step eight.")

# Independent modular cubing. Recover exact valuations as long as the
# tested residue is nonzero modulo the working power.
mod = 7**12
a, b, d = 2, 11, 0
for m in range(1, 10001):
    v = val((2*b-a) % mod, 7)
    assert v == pulse(m)
    assert b % 7 != 0
    d = 2*d + v
    a, b = (a**3-3*a*b*b) % mod, (3*a*a*b-b**3) % mod
limit = Fraction(1, 3) + sum(Fraction(1, 2**(6*7**j)-1) for j in range(4))
assert d == sum((2**10000 - 2**(10000 % s))//(2**s-1)
                for s in [2, 6, 42, 294, 2058])
assert 0 < limit - Fraction(d, 2**10000) < Fraction(6, 2**10000)
print("10000 valuation terms passed. Rate", float(limit))


def turn(u, w):
    return 2*atan((w*u.conjugate()).real/16)


def advance(u, w):
    return u**3*exp(1j*turn(u, w)), u+w/4


def lift(z, y):
    S = z.real**2+z.imag**2
    R = (y*z.conjugate()).real
    return 4*z**3*(16*S+1j*R)**2, (y+4*z)*S*(256*S**2+R**2)


count = 0
for a, b, c, d in product(range(-4, 5), repeat=4):
    z, y = complex(a, b), complex(c, d)
    if not z or abs(y) > 1.5*abs(z):
        continue
    u, w = advance(z/abs(z), y/abs(z))
    Z, Y = lift(z, y)
    assert abs(Z/abs(Z)-u) < 1e-12
    assert abs(Y/abs(Z)-w) < 1e-12 and abs(w) <= 11/8+1e-12
    count += 1
print(count, "normalized polynomial images passed.")

# Approximate pasts by finite boundary contractions. Truncate the memory
# before the oldest time. Check the one-step inverse estimate for nearby images.
samples = []
for k in range(3**5):
    angles = [0.2]
    for j in range(24):
        angles.append((angles[-1]+2*pi*(k//3**j % 3))/3)
    v = [exp(1j*t) for t in reversed(angles)]
    h = [0.0]*len(v)
    for iteration in range(40):
        u = [x*exp(1j*t) for x,t in zip(v,h)]
        w = [0j]
        for x in u[:-1]:
            w.append(x+w[-1]/4)
        new = [(h[i+1]-turn(u[i],w[i]))/3 for i in range(len(u)-1)]+[0.0]
        err = max(abs(a-b) for a,b in zip(new,h))
        h = new
    assert err < 1e-12
    U, W = advance(u[-2], w[-2])
    assert max(abs(U-v[-1]),abs(W-w[-1])) < 1e-12
    samples.append((u[-2], w[-2], W))
near = 0
for i,(u,w,W) in enumerate(samples):
    for v,b,B in samples[:i]:
        e = abs(W-B)
        if e < 0.1:
            assert max(abs(phase(u/v)),abs(w-b)) <= 8*e+1e-12
            near += 1
assert near
print("243 truncated pasts and", near, "nearby image pairs passed.")
