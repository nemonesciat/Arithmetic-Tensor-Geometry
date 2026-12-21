"""Test whether all site values survive any one signed comparison loss."""
from itertools import combinations, product
import json


def full(n, edges, prime):
    # Rank over a small prime field by ordinary row reduction.
    pivots = {}
    for i, j, sign in edges:
        row = [0]*n
        row[i], row[j] = 1, -sign % prime
        for k in range(n):
            if row[k] == 0:
                continue
            if k in pivots:
                row = [(a-row[k]*b) % prime for a,b in zip(row,pivots[k])]
            else:
                pivots[k] = [(a*pow(row[k],-1,prime)) % prime for a in row]
                break
    return len(pivots) == n


def least(n, prime):
    pairs = list(combinations(range(n), 2))
    for m in range(n+1,len(pairs)+1):
        winners = 0
        for support in combinations(pairs,m):
            for signs in product((-1,1),repeat=m):
                edges = [(i,j,s) for (i,j),s in zip(support,signs)]
                if all(full(n,edges[:k]+edges[k+1:],prime) for k in range(m)):
                    winners += 1
        if winners:
            return dict(links=m, labelled_signed_designs=winners)
    return None


if __name__ == '__main__':
    data = {p: {n: least(n,p) for n in (3,4,5)} for p in (2,3)}
    assert all(x is None for x in data[2].values())
    assert data[3][3] is None and data[3][4]['links'] == data[3][5]['links'] == 6
    print(json.dumps(data,indent=2))
