"""Reproduce the arithmetic renormalization example. Python 3, standard library."""
from collections import Counter
from itertools import product
from math import prod

# Ground vertex 1. Vertices 2 and 3 are interior to a single cell.
CELLS = {"U": (1, 1, 3), "V": (2, 4, 2)}


def block(name):
    a, b, c = CELLS[name]
    return [(0, 1, a), (2, 3, b)] + [
        (x, y, c) for x in (0, 1) for y in (2, 3)
    ]


def table(edges, q):
    result = Counter()
    for x, u, v in product(range(q), repeat=3):
        values = [x, 0, u, v]
        current = [0] * 4
        for i, j, weight in edges:
            delta = weight * (values[i] - values[j])
            current[i] += delta
            current[j] -= delta
        if current[2] % q == current[3] % q == 0:
            result[x, current[0] % q] += 1
    return result


def rank_mod_two(edges, n):
    # Bit rows of the grounded Laplacian. The unused column is zero.
    rows = [0] * n
    for i, j, weight, _ in edges:
        if weight % 2:
            mask = ((1 << i) ^ (1 << j)) & ~2
            rows[i] ^= mask
            rows[j] ^= mask
    rows[1] = 0
    pivots = {}
    for r in rows:
        while r:
            lead = r.bit_length()
            if lead not in pivots:
                pivots[lead] = r
                break
            r ^= pivots[lead]
    return len(pivots)


def truncated(edges, n, k):
    """log2 kernel size at 2^k by successive unit pivots."""
    q = 2**k
    rows = [[0]*n for _ in range(n)]
    for i, j, weight, _ in edges:
        rows[i][i] += weight
        rows[j][j] += weight
        rows[i][j] -= weight
        rows[j][i] -= weight
    rows.pop(1)
    for row in rows:
        row.pop(1)
    log_size = 0
    while rows and q > 1:
        pos = next(((i, j) for i, r in enumerate(rows)
                    for j, a in enumerate(r) if a % 2), None)
        if pos is None:
            log_size += len(rows)
            rows = [[a//2 for a in r] for r in rows]
            q //= 2
            continue
        i, j = pos
        pivot = rows.pop(i)
        inv = pow(pivot.pop(j), -1, q)
        for r in rows:
            factor = r.pop(j)*inv % q
            if factor:
                for l, x in enumerate(pivot):
                    r[l] = (r[l]-factor*x) % q
    return log_size


def hierarchy(switch, depth):
    edges = [(0, 1, 1, "U"), (0, 1, 1, "V")]
    vertices = 2
    log2_det_factors = []
    for level in range(depth):
        new = []
        # Each eliminated interior determinant is 48*w^2 before the
        # common multiplier from the finer generations.
        log2_det_factors.append(sum(4 + 2*((w & -w).bit_length()-1)
                                    for _, _, w, _ in edges))
        for i, j, w, label in edges:
            ids = (i, j, vertices, vertices+1)
            vertices += 2
            child = ({"U": "V", "V": "U"}[label] if switch else label)
            new.extend((ids[a], ids[b], w*t, child) for a, b, t in block(label))
        edges = new
        assert Counter(e[3] for e in edges) == Counter(U=6**(level+1), V=6**(level+1))
    # Incorporate the exact multiplier 4 for each finer elimination.
    v = sum(e + 4*(depth-1-j)*2*6**j for j, e in enumerate(log2_det_factors))
    if depth <= 3:
        # Grounding one terminal multiplies the interior determinant by
        # the effective conductance. Compare with an independent elimination.
        assert truncated(edges, vertices, v+2*depth+2) == v+2*depth+1
        assert truncated(edges, vertices, 1) == vertices-1-rank_mod_two(edges, vertices)
        print("switch" if switch else "stay", depth, "b(1..6)",
              [truncated(edges, vertices, k) for k in range(1,7)])
    return vertices, len(edges), 2*4**depth, v, rank_mod_two(edges, vertices)


def main():
    for a, b, c in CELLS.values():
        assert a+c == 4 and (b+2*c)**2-b*b == 48
    for k in range(1, 5):
        q = 2**k
        for name, expected in [("U", (1, 8, 24)), ("V", (2, 2, 48))]:
            f = table(block(name), q)
            assert len(f) == q and len(set(f.values())) == 1
            assert sum(f[x, 0] for x in range(q)) == prod(
                min(q, d & -d) for d in expected)
            for other in CELLS:
                reflected = table([(i, j, (-w-1) % q + 1)
                                   for i, j, w in block(other)], q)
                g = table(block(other), q)
                assert all(reflected[x, -j % q] == g[x, j]
                           for x, j in product(range(q), repeat=2))
    print("depth vertices edges conductance v2(interior determinant) ranks(stay/switch)")
    for n in range(1, 6):
        a = hierarchy(False, n)
        b = hierarchy(True, n)
        assert a[:-1] == b[:-1]
        assert (a[-1], b[-1]) == (6**(n-1), int(n == 1))
        print(n, *a, b[-1])


if __name__ == "__main__":
    main()
