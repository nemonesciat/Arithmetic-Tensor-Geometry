"""Independent integer checks of XCVII. Python 3.10+, standard library."""
from itertools import permutations, product
from collections import Counter
import json

def fits(a, b, k):
    # Augment a matching using actual divisibility, with no guard assumption.
    owner = {}
    def aug(i, seen):
        for j, y in enumerate(b):
            if j in seen or y % (a[i]*k):
                continue
            seen.add(j)
            if j not in owner or aug(owner[j], seen):
                owner[j] = i
                return True
        return False
    return all(aug(i, set()) for i in range(len(a)))

def make(row, D):
    xs = []
    for t in row:
        block = list(range(D+1))
        block.insert(0, block.pop(t))
        xs.extend(block)
    return [2**t*3**(i*D) for i,t in enumerate(xs)]

def run():
    counts = Counter()
    edges = list(permutations(range(3), 2))
    for vals in product(range(1,5), repeat=6):
        d = [[0]*3 for _ in range(3)]
        for (i,j),v in zip(edges,vals):
            d[i][j] = v
        if any(d[i][k] > d[i][j]+d[j][k] for i,j,k in permutations(range(3))):
            continue
        counts['tables'] += 1
        D = max(vals)
        frames = [make(row,D) for row in d]
        # k divides 6**D by primewise marginal matching.
        for i,j in product(range(3),repeat=2):
            hits = []
            a,b = frames[i],[6**D*x for x in frames[j]]
            for u,v in product(range(D+1), repeat=2):
                t = 2**u*3**v
                yes = fits(a,b,6**D//t)
                if v < D and yes != (u >= d[i][j]):
                    raise ValueError((d,i,j,u,v))
                if yes:
                    hits.append(t)
                counts['matching_queries'] += 1
            if min(hits) != 2**d[i][j]:
                raise ValueError((d,i,j,hits))
            counts['ordered_pairs'] += 1
    return counts

if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True, indent=2))
