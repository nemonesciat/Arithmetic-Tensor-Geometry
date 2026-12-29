"""All binary four-coordinate payoffs. No game solver or dependencies."""
from itertools import combinations

def color(x, y):
    return (4 - (x ^ y).bit_length()) % 2

def maximal(c):
    for s in range(1, 1 << 16):
        if s.bit_count() != 4:
            continue  # a maximal one-color family branches twice at each of its two levels
        if all(color(i,j) == c for i,j in combinations([i for i in range(16) if s >> i & 1],2)):
            yield s

red, blue = list(maximal(0)), list(maximal(1))
assert (len(red),len(blue)) == (64,8)
assert all((r & b).bit_count() == 1 for r in red for b in blue)
hits = 0
for a in range(1 << 16):
    hit = all(a & r for r in red)
    assert hit == any(a & b == b for b in blue)
    hits += hit
print(f"red={len(red)} blue={len(blue)} blockers={hits} nonblockers={65536-hits}")
