"""Finite witnesses for XXII, draft 2. Standard Python, no dependencies."""
from itertools import product



def step(z, r, b, p=None):
    n = len(z)
    zz = [z[i-1]**2 + 2*z[i]*(z[(i+1) % n] + b[i]*r[i]) for i in range(n)]
    rr = [y*y + a*x*x for x, y, a in zip(z, r, b)]
    if p:
        return [x % p for x in zz], [x % p for x in rr]
    return zz, rr


def record(n):
    rows = []
    for b in product(range(2), repeat=n):
        z, r = [1]+[0]*(n-1), [0]*n
        for t in range(n+1):
            assert z == [int(i == t % n) for i in range(n)]
            assert r == [b[i] if i < t else 0 for i in range(n)]
            if t < n:
                z, r = step(z, r, b)
        rows.append(tuple(r))
    assert len(set(rows)) == 2**n
    # At fixed depth all choices of the same number of visible slots
    # have the same count, but they need not identify the same bits.
    for mask in range(1 << n):
        assert len({tuple(x for i, x in enumerate(row) if mask >> i & 1)
                    for row in rows}) == 2**bin(mask).count("1")


def return_check(n):
    # Values on more points than the polynomial degree give a coefficient
    # check over this prime field, not a proof over all characteristics.
    p, D = 65537, 2**n
    assert 2*D < p
    for theta in (0, 1, 3, -1):
        for e in range(2*D+1):
            z, r = [e]+[0]*(n-1), [0]*(n-1)+[theta]
            for t in range(n+1):
                if 0 < t < n:
                    assert z[0] == 0
                if t == n:
                    assert z[0] == pow(e, D, p)
                z, r = step(z, r, [1]*n, p)
            assert z[0] == (4*pow(theta*e, D, p)+2*pow(e, 2*D, p)) % p


def banks(n, answer, sign, feedback):
    """Formal F5 series. One live bit on cyclic bypass banks, no logic gates."""
    D = 2**n
    tau = n+2
    L = tau+3
    zero = [0]*(D+1)
    one = [1]+zero[1:]

    def add(*args):
        return [sum(v) % 5 for v in zip(*args)]

    def mul(a, b, factor=1):
        out = zero.copy()
        for i, v in enumerate(a):
            if v:
                for j in range(D+1-i):
                    out[i+j] = (out[i+j]+factor*v*b[j]) % 5
        return out

    def sq(a):
        return mul(a, a)

    X, Y = [zero]*L, [zero]*L
    X[L-tau] = one if answer else zero
    x = one
    z = [None, [0, 1]+zero[2:]]+[zero]*(n-1)
    for t in range(tau+n+5):
        E = add(sq(x), *(sq(v) for v in z[1:]), *(mul(a, b, 4) for a, b in zip(X, Y)))
        yield x, E
        if feedback:
            # The kick uses only past coefficients strictly below D.
            z[1] = add(z[1], [0]+x[:D])
        XX = [add(sq(X[i-1]), sq(Y[i])) for i in range(L)]
        YY = [mul(X[i], Y[(i+1) % L], 2) for i in range(L)]
        YY[0] = add(YY[0], mul(z[n], z[n], 3*sign))
        zz = [None, add(mul(x, z[1]), mul(z[1], z[2], 2))]
        for i in range(2, n):
            zz.append(add(sq(z[i-1]), mul(z[i], z[i+1], 2)))
        zz.append(add(sq(z[n-1]), mul(X[0], z[n], 2*sign)))
        x = add(sq(x), mul(z[1], z[1], 3))
        z, X, Y = zz, XX, YY


def total_reading():
    # Both signs see the same unperturbed word.

    for A in (0, 1):
        assert ((1+2*A)**2 - (1-2*A)**2) % 5 == 8*A % 5
    for n in range(2, 7):
        for A, feedback in product((0, 1), repeat=2):
            pos = banks(n, A, 1, feedback)
            neg = banks(n, A, -1, feedback)
            for t, ((x, e), (y, f)) in enumerate(zip(pos, neg)):
                assert x[:-1] == y[:-1]
                if not feedback:
                    assert e[:-1] == f[:-1]
                    if t == n+3:
                        assert (e[-1]-f[-1]) % 5 == 8*A % 5
                    if t == 2*n+3:
                        assert (x[-1]-y[-1]) % 5 == 2**(n+1)*A % 5


if __name__ == "__main__":
    for n in range(2, 9):
        record(n)
        if n >= 3:
            return_check(n)
    total_reading()
    print("508 binary laws, all record masks, ring returns through order 256, terminal contrast passed.")
