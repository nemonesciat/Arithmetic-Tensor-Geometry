"""Independent certificate of ternary coverage and the last obstruction."""
from csv import DictReader
from math import prod, isqrt
from pathlib import Path
from check_ternary import solve

P=[2,3,5,7,11,13,17,19,23,29]
sq={p:{x*x%p for x in range(1,p)} for p in P}
def word(D,k):
    s='R' if D%2==0 else 'S' if D%8==1 else 'I'
    return s+''.join('R' if D%p==0 else 'S' if D%p in sq[p] else 'I'
                     for p in P[1:k])

def fundamental(D):
    if D<=1: return False
    if D%4!=1:
        if D%4 or D//4%4 not in (2,3): return False
        D//=4
    # At most the final rough factor still needs trial division.
    for p in P:
        if D%(p*p)==0: return False
        if D%p==0: D//=p
    return all(D%(i*i) for i in range(31,isqrt(D)+1,2))

for row in DictReader(Path(__file__).with_name('ternary.csv').open()):
    k=int(row['k'])
    w,H=row['last_word'],int(row['height'])
    rows=solve(P[:k])
    assert len(rows)==3**k and max(rows.values())==H
    assert all(word(D,k)==s and fundamental(D) for s,D in rows.items())
    step=prod(p for p,c in zip(P,w) if c=='R')
    assert rows[w]==H and not any(word(D,k)==w and fundamental(D)
                                  for D in range(step,H,step))
    print(k,H,'certified')
