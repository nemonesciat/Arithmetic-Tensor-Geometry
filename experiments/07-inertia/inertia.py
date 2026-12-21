"""Checks for Paper XXXIX. Python standard library, run with assertions."""
from fractions import Fraction as F
from math import pi, sin, cos, sqrt, atan, fsum
import json


def mean(fn, n=8192):
    return fsum(fn((k+.5)*pi/n) for k in range(n))/n


def cap(lam, v):
    # mu = 1. Integrate the field energy after changing x to polar angle.
    s = sqrt(1-v*v)
    def slope(u):
        return sin(u)*sqrt(lam+sin(u)**2)/s
    w = pi*mean(lambda u: sin(u)**2/slope(u))
    e = pi*mean(lambda u: ((1+v*v)*slope(u)+sin(u)**4/slope(u))/2)
    p = pi*v*mean(slope)
    t = atan(1/sqrt(lam)) if lam else pi/2
    assert abs(w-2*s*t) < 1e-7
    assert abs(e-v*p-s*(sqrt(lam)+t)) < 1e-7
    if lam == 0:
        assert abs(e*e-p*p-pi**2/4) < 1e-10
    return [round(x,8) for x in (w,e,p)]


def probes(n):
    def delta(u):
        return .5*(cos(n*u)-cos((n+2)*u))
    poisson = mean(lambda u: delta(u)*.75/(1.25-cos(u)))
    direct = mean(lambda u: delta(u)*(1+.5*cos(n*u)))
    exact = F(3,8*2**n)
    assert abs(poisson-float(exact)) < 1e-12 and abs(direct-.125) < 1e-12
    return [str(exact),round(direct,8)]


def interpolate():
    # f = 1 + (T2 - T4)/4. Recover five coefficients by divided differences.
    xs = [F(i,8) for i in range(5)]
    ys = [1+(x**2-x**4)/4 for x in xs]
    poly = [F(0)]*5
    basis = [F(1)]
    for k, x in enumerate(xs):
        for i, a in enumerate(basis):
            poly[i] += a*ys[0]
        basis = [a-x*b for a,b in zip([F(0)]+basis,basis+[F(0)])]
        ys = [(b-a)/(xs[i+k+1]-xs[i]) for i,(a,b) in enumerate(zip(ys,ys[1:]))]
    assert poly == [1,0,F(1,4),0,F(-1,4)]
    return list(map(str,poly))


def reserve():
    count = 0
    for j in range(1,8):
        alpha = F(3,3+j)
        for A in (F(1,16),F(1,2),F(4),F(16)):
            z = min(F(1,4),A/52)
            d = min(A*z/4,F(1,4))
            def edge(t):
                return 3*t*(1-t)+j*t-(3+j+d)*t/(1+alpha*t)
            assert edge(z)+A*z**2-23*z**3 >= A*z**2/4
            for i in range(101):
                t = z*i/100
                assert edge(t)+3*(1-t)**3/4 >= F(1,8)
                count += 1
    return count


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    print(json.dumps(dict(width_energy_momentum=[cap(l,v) for l in (0,1,3) for v in (0,.6,.8)],
                          poisson_and_direct={n:probes(n) for n in (2,8,16,32)},
                          coefficients=interpolate(), tie_checks=reserve()),indent=2))
