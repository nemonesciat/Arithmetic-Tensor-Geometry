"""Minimax search on a population simplex, independent of the route formula."""
import heapq
import json
from math import cosh, tanh


def search(n, k, c=1, j=1, a=.5):
    # k = alpha times the initial kinetic energy. Continuous paths are
    # approximated by nearest-neighbor changes of one occupation quantum.
    def height(i, h):
        x, y, z = i/n, h/n, (n-i-h)/n
        return c*(1-x**3-y**3-z**3) + j*z - k*z/(1+a*z)

    todo = [(0., n, 0)]
    seen = set()
    while todo:
        b, i, h = heapq.heappop(todo)
        if (i, h) in seen:
            continue
        seen.add((i, h))
        if (i, h) == (0, n):
            break
        for u, v in [(i-1,h),(i+1,h),(i,h+1),(i,h-1),(i-1,h+1),(i+1,h-1)]:
            if min(u,v) >= 0 and u+v <= n and (u,v) not in seen:
                heapq.heappush(todo, (max(b, height(u,v)),u,v))
    peak = 0.
    best = 1e10
    for r in range(n+1):
        z = r/n
        f = 3*c*z*(1-z) + j*z - k*z/(1+a*z)
        peak = max(peak, f)
        best = min(best, max(peak, f + .75*c*(1-z)**3))
    return round(b, 9), round(best, 9)


def integrate(v):
    # m=g=1, N=2. Exact profile sech(x) multiplied by exp(i*v*x).
    dx = .005
    charge = momentum = energy = 0.
    for i in range(-6000,6001):
        x = i*dx
        rho = 1/cosh(x)**2
        charge += rho*dx
        momentum += v*rho*dx
        energy += .5*rho*(tanh(x)**2+v*v-rho)*dx
    assert abs(energy - (v*v-1/3)) < 1e-10
    return [round(t,10) for t in (charge,momentum,energy)]


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    out = {}
    for n in (40,80,160):
        row = {k: search(n,k) for k in (0,1,2,2.5,3,3.5,3.9,4,5)}
        assert row[0][0] == .75 and row[4][0] == row[5][0] == 0
        assert max(abs(x-y) for x,y in row.values()) < 5/n**2
        out[n] = row
    print(json.dumps(dict(grid_and_route=out,
                          charge_momentum_energy={v:integrate(v) for v in (0,.25,.5,1,2)}),
                     indent=2))
