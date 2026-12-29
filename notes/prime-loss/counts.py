"""Enumerate joint root records at the identity on tori."""
from itertools import product
from math import lcm,prod

assert __debug__
print('dimension,requests,joint,independent,bits')
for n in (1,2,3):
    for q in [(4,6),(6,10,15),(2,4,8,16),(3,5,7),(4,4)]:
        M=lcm(*q)
        if M**n>50000:
            continue
        # A/M in each circle, then (M/m)A/M = A/m.
        records={tuple(tuple(a%m for a in z) for m in q)
                 for z in product(range(M),repeat=n)}
        N=len(records)
        assert N==M**n
        for i,m in enumerate(q):
            assert len({r[i] for r in records})==m**n
        print(n,'+'.join(map(str,q)),N,prod(q)**n,(N-1).bit_length(),sep=',')
