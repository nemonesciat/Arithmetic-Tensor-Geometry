"""Paper XIII §§11–13, XIV §§6–9. Standard library only."""
from math import atan, sin, cos, hypot
from random import Random

p, C = 11, 2**18


def v(a):
    assert a
    n = 0
    while a % p == 0:
        n += 1
        a //= p
    return n


def level(a, b):
    return v(a*a+b*b)//2


def pulse(m):
    return 1+v(m) if m % 5 == 0 else 0


def mul(x, y, M):
    a, b = x
    c, d = y
    return ((a*c-b*d) % M, (a*d+b*c) % M)


def poly(x):
    a, b, c, d = x
    S, W, R = a*a+b*b, c*c+d*d, a*c+b*d
    q, r = 256*S, 11*R
    E = q*q+r*r
    U, V = a**3-3*a*b*b, 3*a*a*b-b**3
    return (5*C*W*(U*(q*q-r*r)-V*2*q*r),
            5*C*W*(V*(q*q-r*r)+U*2*q*r),
            E*(C*S*(5*a+c)*W+605*c**5), E*C*S*(5*b+d)*W)


def local(x, M):
    a, b, c, d = x
    q, r = 256, 11*(a*c+b*d)
    h = pow(q*q+r*r, -1, M)
    A, B = mul(mul(mul((a,b),(a,b),M),(a,b),M),
               ((q*q-r*r)*h,2*q*r*h),M)
    # Divide out p^k from each memory component first. The quotient
    # scales back by p^(3k), so losing k digits does not lose precision.
    scale = p**level(c,d)
    e, f = c//scale, d//scale
    add = 121*scale**3*e**5*pow(C*(e*e+f*f),-1,M)
    return A, B, (a+c*pow(5,-1,M)+add)%M, (b+d*pow(5,-1,M))%M


def arithmetic(start, positive):
    raw = x = start
    content = 0
    M = p**12
    for m in range(1,10001):
        k = pulse(m) if positive else 0
        assert (x[0]**2+x[1]**2)%M == 1 and level(*x[2:]) == k
        nxt = local(x,M)
        content = 9*content+2*k
        if m <= 5:
            raw = poly(raw)
            assert min(v(t) for t in raw if t) == content
        if m <= 100:
            out = poly(x)
            assert min(v(t) for t in out if t) == 2*k
            r = x[0]*x[2]+x[1]*x[3]
            s = 5*C*(x[2]**2+x[3]**2)*(256**2+121*r*r)
            assert all((a-s*b)%M == 0 for a,b in zip(out,nxt))
        x = nxt
    expect = 2*sum((9**10000-9**(10000%j))//(9**j-1)
                   for j in (5,55,605,6655))
    assert content == (expect if positive else 0)
    print(start, 'rate', content/9**10000)


def gradient(t, a, b, beta=0., steps=20):
    s = x = y = 0.
    for _ in range(steps):
        u, v0 = cos(t), sin(t)
        h = a*a+b*b
        R = a*u+b*v0
        k = 11/256
        eta = 121/C
        f = a**5/h
        dx = 5*a**4/h-2*a**6/h**2
        dy = -2*b*a**5/h**2
        ds = 2*k*(x*u+y*v0+s*(b*u-a*v0))/(1+(k*R)**2)
        s, x, y = 1+3*s+ds, -v0*s+x/5+eta*(dx*x+dy*y), u*s+y/5
        assert hypot(x,y) <= s/2 and .5 <= hypot(a,b) <= 1.5
        t,a,b = 3*t+2*atan(k*R)+beta, u+a/5+eta*f, v0+b/5
    assert s >= (2.8**steps-1)/1.8
    return t,s


if __name__ == "__main__":
    arithmetic((1,0,1,0), True)
    arithmetic((1,0,0,1), False)
    rng = Random(13)
    for _ in range(500):
        t, phi = rng.uniform(-3,3), rng.uniform(-3,3)
        a, b = cos(phi), sin(phi)
        gradient(t,a,b)
        eps = 1e-7
        finite = (gradient(t,a,b,eps,6)[0]-gradient(t,a,b,-eps,6)[0])/(2*eps)
        assert abs(finite-gradient(t,a,b,0.,6)[1]) < 1e-4
    print('Both local schedules, integer contents through 5 steps and 500 bias tests passed.')
    # Two distinct inputs with identical outgoing memory and phase.
    for gain in (0.462, 0.5, 0.6, 0.7, 0.8, 0.85):
        t = 0.001
        Y = 3*t/(5*gain*sin(t))
        for ang in (t,-t):
            u = complex(cos(ang),sin(ang))
            w = 5*(Y-u)
            assert abs(w) < 1.5 and abs(u+w/5-Y) < 1e-12
            assert abs(3*ang+gain*(w*u.conjugate()).imag) < 1e-12
    assert all(v(5**m-1) == pulse(m) for m in range(1,1001))
    print('Six collision gains and 1000 symbolic readout terms passed.')
