"""Offline matching schedules on Cartesian grids and exact NAND repair checks."""
from itertools import product, permutations
from random import Random


def schedule(dest,n,d):
    """Map each source tuple to a destination tuple. Return parallel swaps."""
    def lines(order):
        out = []
        for t in range(n):
            pairs = []
            for y,row in order.items():
                for i in range(t%2,n-1,2):
                    if row[i] > row[i+1]:
                        pairs.append(((i,)+y,(i+1,)+y))
                        row[i],row[i+1] = row[i+1],row[i]
            out.append(pairs)
        return out
    if d == 1:
        return lines({():[dest[i,][0] for i in range(n)]})
    # Decompose the regular bipartite multigraph of fibers by augmenting paths.
    tails = list(product(range(n),repeat=d-1))
    left = {y:[(i,)+y for i in range(n)] for y in tails}
    colors = {}
    middle = []
    last = {y:[None]*n for y in tails}
    for c in range(n):
        matched = {}
        def augment(y,seen):
            for src in left[y]:
                z = dest[src][1:]
                if z not in seen:
                    seen.add(z)
                    if z not in matched or augment(matched[z][1:],seen):
                        matched[z] = src
                        return True
            return False
        for y in tails:
            assert augment(y,set())
        sub = {}
        for z,src in matched.items():
            left[src[1:]].remove(src)
            sub[src[1:]] = z
            last[z][c] = dest[src][0]
            colors[src] = c
        middle.append(schedule(sub,n,d-1))
    front = lines({y:[colors[(i,)+y] for i in range(n)] for y in tails})
    inner = [[((c,)+a,(c,)+b) for c,steps in enumerate(middle)
              for a,b in steps[t]] for t in range(len(middle[0]))]
    return front+inner+lines(last)


def verify(dest,n,d):
    state = {x:x for x in dest}
    steps = schedule(dest,n,d)
    assert len(steps) == (2*d-1)*n
    for layer in steps:
        used = set()
        for a,b in layer:
            assert a not in used and b not in used
            assert sum(abs(x-y) for x,y in zip(a,b)) == 1
            used.update([a,b])
            state[a],state[b] = state[b],state[a]
    assert all(dest[token] == pos for pos,token in state.items())


def damaged(x,k):
    for flip in range(-1,2*k):
        bits = [x,0]*k
        if flip >= 0:
            bits[flip] ^= 1
        yield sum(bits[::2])-sum(bits[1::2])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    rng = Random(36)
    for n,d in [(2,2),(3,2),(4,2),(2,3),(3,3),(2,4)]:
        nodes = list(product(range(n),repeat=d))
        tests = permutations(nodes) if n**d <= 4 else (rng.sample(nodes,len(nodes)) for _ in range(100))
        for perm in tests:
            verify(dict(zip(nodes,perm)),n,d)
    print("524 mesh permutations checked")
    count = 0
    for x,y in product(range(2),repeat=2):
        for a,b in product(damaged(x,5),damaged(y,5)):
            # Doubled signed score, followed by independent +/- quarter-unit error.
            for error in (-1,1):
                assert (2*(15-2*(a+b))+error > 0) == (not (x and y))
                count += 1
    print(count,"NAND fault and error cases checked")
