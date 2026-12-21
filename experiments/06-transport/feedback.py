"""Independent checks of Paper XXXVIII, draft 2. Python standard library."""
from cmath import exp
from math import pi, cos
from itertools import combinations_with_replacement
import json


def pole(delta):
    # Physical arm propagation, odd half-wave n=1, unit mean length.
    def determinant(k):
        a, b = [exp(1j*k*t) for t in (1+delta, 1-delta)]
        return (1+a/3)*(1+b/3)-4*a*b/9

    k = pi
    for _ in range(8):
        derivative = (determinant(k+1e-6)-determinant(k-1e-6))/2e-6
        k -= determinant(k)/derivative
    assert abs(determinant(k)) < 1e-12 and k.imag < 0
    return -k.imag/(pi*pi*delta**2/4)


def residual(times):
    # Initial charge 2, remove one unit in four equal taps.
    q, p, n, last = 1., 0., 2., 0.
    for t in times:
        offset = complex(q-n/2, p)*exp(-1j*(t-last))
        q, p = n/2+offset.real, offset.imag
        n -= .25
        last = t
    return ((q-n/2)**2+p*p)/2


def search(t):
    schedules = combinations_with_replacement([j*t/16 for j in range(17)], 4)
    best = min(map(residual, schedules))
    assert abs(best-cos(min(t, pi)/2)**2/8) < 1e-13
    return round(best, 12)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    ratios = [round(pole(2**-j), 9) for j in range(3, 10)]
    assert abs(ratios[-1]-1) < 1e-4
    print(json.dumps(dict(pole_width_over_prediction=ratios,
                          vibration_by_window_in_pi={str(t): search(t*pi)
                                                     for t in (.25, .5, .75, 1, 2)}),
                     indent=2))
