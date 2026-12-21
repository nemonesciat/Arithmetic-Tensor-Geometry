"""Compile topologically ordered NAND pairs to sparse orthogonal reflections.
Run with Python 3. No truth table is used by the compiler.
"""
from itertools import product
from random import Random

V = (1, -1, -1, -1)
D = 64


def compile_frame(m, gates, dark=False):
    """Input vertices 0..m-1. Output is the last gate. Return slot pairs."""
    g = len(gates)
    if not m or not g:
        raise ValueError("need inputs and a gate")
    n = 2*m + 5*g
    # Each input is held with its complement. Unused nodes self-invert.
    rows = [(i, i) for i in range(n)]
    for i in range(m):
        rows[i] = (m+i, m+i)
        rows[m+i] = (i, i)
    tail = {}
    free = 2*m+g
    for i, pair in enumerate(gates):
        if len(pair) != 2 or any(not 0 <= j < m+i for j in pair):
            raise ValueError("not a topological NAND list")
        row = []
        for j in pair:
            if j in tail:
                old = tail[j]
                rows[free] = (old, old)
                rows[free+1] = (free, free)
                tail[j] = free+1
                free += 2
            else:
                tail[j] = j if j < m else m+j
            row.append(tail[j])
        rows[2*m+i] = tuple(row)
    used = [0]*n
    swaps = []
    for i, pair in enumerate(rows):
        for k,j in enumerate(pair):
            assert used[j] < 5
            a = used[j]
            used[j] += 1
            # Dummy bank has the same slot indices as the five active slots.
            swaps.append((12*i+5+k, 12*j+a+(7 if dark else 0)))
    return swaps, 2*m+g-1


def reflect(x, pairs):
    """Apply H exactly, storing the result times four."""
    out = [4*t for t in x]
    for i,j in pairs:
        delta = sum(s*(x[4*i+k]-x[4*j+k]) for k,s in enumerate(V))
        for k,s in enumerate(V):
            out[4*i+k] -= delta*s
            out[4*j+k] += delta*s
    return out


def encode(bits):
    return [t for b in bits for t in [b,0,0,0]*5+[0]*28]


def base(x):
    """Return 2D times the original affine map."""
    out = []
    for i in range(len(x)//48):
        s = sum(v*x[48*i+20+k] for k,v in enumerate(V*2))
        out.extend([D+3-2*s,3-2*s,D//2,D//2]*5+[0]*28)
    return out


def tick(x,pairs,sign):
    hx = reflect(x,pairs)
    assert reflect(hx,pairs) == [16*z for z in x]
    # Apply the fixed base to hx/4, then H again. Units are 1/(32D).
    pre = reflect([a+3*b for a,b in zip(base(hx),base([0]*len(x)))],pairs)
    return [(z+sign*4+16*D)//(32*D) for z in pre]


def check(m,gates,inputs):
    expected = list(inputs)
    for i,j in gates:
        expected.append(1-expected[i]*expected[j])
    for dark in (False,True):
        pairs,out = compile_frame(m,gates,dark)
        assert len(set(k for pair in pairs for k in pair)) == 2*len(pairs)
        n = len(pairs)//2
        bits = list(inputs)+[1-x for x in inputs]+[0]*(n-2*m)
        x = encode(bits)
        for t in range(n):
            x = tick(x,pairs,1 if t%2 else -1)
            assert x == encode(x[::48])
        assert x[out*48] == (1 if dark else expected[-1])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    rng = Random(3505)
    cases = 0
    for gates in product(list(product(range(2),repeat=2)),list(product(range(3),repeat=2))):
        for bits in product(range(2),repeat=2):
            check(2,gates,bits)
            cases += 1
    for _ in range(8):
        gates = [(0,rng.randrange(4+i)) for i in range(10)]
        check(4,gates,[rng.randrange(2) for _ in range(4)])
        cases += 1
    print(cases, "circuit/input cases in both frames")
    large,_ = compile_frame(1000,[(0,i) for i in range(1000)])
    print(len(large), "reflections for 1000 inputs and 1000 gates")
