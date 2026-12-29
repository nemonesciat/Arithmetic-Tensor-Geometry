"""Three independent quadratic characters with all later primes admitted."""
from math import isqrt
def prime(n):
    return all(n%j for j in range(2,isqrt(n)+1))
ps=[p for p in range(2,30) if prime(p)]
def neg(q,p):
    if p==2:return q%8==5
    return pow(q,(p-1)//2,p)==p-1
for i in range(3):
    q=33
    while not (all(neg(q,p)==(j==i or p==7) for j,p in enumerate(ps)) and prime(q)):
        q+=4
    print(q,[p for p in ps if neg(q,p)])
