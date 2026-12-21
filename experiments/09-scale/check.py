"""Cross-check published witnesses using direct occupations and complex phases."""
import cmath
import json
from itertools import combinations, combinations_with_replacement
from math import comb, tau
from pathlib import Path

checked = 0
for row in json.loads(Path(__file__).with_name('results.json').read_text()):
    d, f = row['labels'], row['faults']
    for m, n, weights in row['front']:
        assert m == len(weights)
        for live in combinations(weights, m-f):
            sums = {sum(w) % d for w in combinations_with_replacement(live, n)}
            assert sums == set(range(d))
            # Overlap with each codeword depends only on the label difference.
            for delta in range(d):
                overlap = sum(cmath.exp(1j*tau*j*delta/d) for j in sums)/d
                assert abs(overlap - int(delta == 0)) < 1e-12
            checked += 1
    price, weights, n, p, q = row['with_pointer']
    assert (len(weights)+p)*(n+q) == price
    assert comb(p+q-1,q) >= d
    assert any([len(weights),n,weights] == bank for bank in row['front'])

# No pruning for the ten-state obstruction, including repeated weights.
best = max(len({(a+b)%10 for a,b in combinations_with_replacement(A,2)})
           for A in combinations_with_replacement(range(10),4))
assert best == 9
print('Verified', checked, 'surviving lists and all 715 four-mode weight multisets modulo ten.')
