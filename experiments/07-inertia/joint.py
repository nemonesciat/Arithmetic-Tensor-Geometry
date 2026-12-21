"""Paper XXXIX, theorem 9. Synthetic measurements at marked latitudes."""
import json
from math import sin, cos, exp, pi, fsum


def measure(a, gauged, n=8192):
    def values(u):
        # A smooth bump supported strictly inside the marked interval.
        t = 4*(u-pi/2)/pi
        h = 1+exp(-1/(1-t*t)) if gauged and abs(t)<1 else 1
        g = sin(u)**2
        ell, f, angular = h, g/h, g/h**2
        A, B, C = ell*f, ell*angular/f, ell/f
        assert abs(A*C-ell**2)<1e-12 and abs(B/C-angular)<1e-12
        return A*exp(a*cos(u)), B*exp(-a*cos(u)), ell
    return [pi*fsum(col)/n for col in zip(*(values((i+.5)*pi/n) for i in range(n)))]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    result = {}
    for a in (-2,-1,0,1,2):
        x, y = measure(a,False), measure(a,True)
        assert abs(x[0]-y[0])+abs(x[1]-y[1]) < 1e-11 and y[2]-x[2] > .1
        result[a] = [round(v,10) for v in x[:2]+[x[2],y[2]]]
    print(json.dumps(result,indent=2))
