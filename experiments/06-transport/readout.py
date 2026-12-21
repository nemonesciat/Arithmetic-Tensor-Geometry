"""Paper XXXVIII, theorem 16. Exact spectral arithmetic and a complex Fourier reader."""
from fractions import Fraction as F
from cmath import exp, pi
from math import sqrt
import json


def trial(d, r, s):
    levels = [1+2*(j//r) for j in range(d)]
    weights = [1/(F(a)+s) for a in levels]
    S = sum(weights)
    T = sum(w*w for w in weights)
    success = S*S/(d*T)
    energy = sum(a*w*w for a,w in zip(levels,weights))/T
    assert energy == d*success/S-s
    # Any competing dual setting gives a lower bound no larger than this cost.
    for t in [F(-9,10), F(0), F(1), F(5), F(1000)]:
        assert d*success/sum(1/(t+a) for a in levels)-t <= energy
    reader = [[exp(2j*pi*i*j/d)/sqrt(d) for j in range(d)] for i in range(d)]
    for i, b in enumerate(reader):
        state = [sqrt(d/float(T))*float(w)*x for w,x in zip(weights,b)]
        probs = [abs(sum(x.conjugate()*y for x,y in zip(row,state)))**2 for row in reader]
        assert abs(sum(probs)-1) < 1e-10 and abs(probs[i]-float(success)) < 1e-10
    return [str(success), str(energy**2/4)]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    cases = [trial(d,r,s) for d in range(2,17) for r in (1,2,4)
             for s in (F(-1,2),F(0),F(1),F(3))]
    print(json.dumps(dict(cases=len(cases),four_labels_one_component_s1=trial(4,1,1)),indent=2))
