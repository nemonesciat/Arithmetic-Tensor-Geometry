"""Independent finite algebra checks. Run with Python 3.10+."""
from itertools import permutations, combinations
from math import factorial
from collections import Counter

def check(d):
    words = list(permutations(range(d)))
    bit = {w:1 << k for k,w in enumerate(words)}
    pivots = {}
    for w in words:
        for t in range(1,d):
            row = 0
            for indices in combinations(range(d), t):
                left, right = iter(w[:t]), iter(w[t:])
                row ^= bit[tuple(next(left if j in indices else right) for j in range(d))]
            while row:
                k = row.bit_length()
                if k not in pivots:
                    pivots[k] = row
                    break
                row ^= pivots[k]
    anchors = sum(bit[w] for w in words if w[0]==0)
    for w in words:
        if w[0]: continue
        terms = [(0,)]
        for x in w[1:]:
            terms = [v for u in terms for v in (u+(x,), (x,)+u)]
        b = sum(bit[u] for u in terms)
        assert b & anchors == bit[w]
        assert all((r & b).bit_count()%2 == 0 for r in pivots.values())
    assert len(words)-len(pivots)==factorial(d-1)
    print(d,len(words),len(pivots),factorial(d-1))

def orbit():
    words = [w for d in range(4) for w in permutations(range(3),d)]
    bit = {w:1 << k for k,w in enumerate(words)}
    seen, stack = {1}, [1]
    while stack:
        g = stack.pop()
        for x in range(3):
            h = g ^ sum(bit[w+(x,)] for w in words if x not in w and g & bit[w])
            if h not in seen:
                seen.add(h)
                stack.append(h)
    mask = sum(bit[w] for w in words if len(w)<3)
    fibers = Counter(g & mask for g in seen)
    top = sorted(''.join(str(int(bool(g & bit[w]))) for w in words if len(w)==3)
                 for g in seen if g & mask == 1)
    assert len(seen)==256 and set(fibers.values())=={4}
    assert top==['000000','011110','101011','110101']
    print('G(3,3) size, fibers, size per fiber',len(seen),len(fibers),4)
    print('identity fiber',*top)

if __name__ == '__main__':
    print('degree words shuffle_rank nullity')
    for d in range(1,7): check(d)
    orbit()
