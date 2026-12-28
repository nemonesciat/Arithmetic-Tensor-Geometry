"""Exhaustive local square-class and splitting counts. Only Python stdlib."""
from itertools import product
from math import prod
from fractions import Fraction

def bit(a,p):
    assert a%p
    return int(pow(a,(p-1)//2,p)!=1)

def report(P,aux):
    n=len(P)
    support=[prod(p**e for p,e in zip(P,x)) for x in product(range(2),repeat=n)]
    A=[prod(p**e for p,e in zip(aux,x)) for x in product(range(2),repeat=len(aux))]
    T={tuple(bit(m,p) for p in P) for m in A}
    assert all(any(bit(q,p) for q in P if q!=p) for p in P)
    local=set()
    words=set()
    for a,m in product(support,A):
        d=a*m
        row=tuple((int(d%p==0),bit(d//p if d%p==0 else d,p)) for p in P)
        local.add(row)
        words.add(''.join('R' if e else 'I' if b else 'S' for e,b in row))
        for i,(e,b) in enumerate(row):
            assert b==(bit(m,P[i])+sum(f*bit(q,P[i]) for q,(f,_) in zip(P,row) if q!=P[i]))%2
    predicted=sum(len({tuple(t[i] for i in U) for t in T})
                  for U in ({i for i in range(n) if a%P[i]} for a in support))
    assert len(local)==2**n*len(T) and len(words)==predicted
    assert all({w[i] for w in words}==set('SIR') for i in range(n))
    assert sum(Fraction(1,2**w.count('R')) for w in words)<=Fraction(5,2)**n
    return len(T),len(local),len(words)

if __name__=='__main__':
    P=(17,41,73,89,97,113)
    print('auxiliary primes | offsets | full pairs | splitting words')
    for aux in [(),(5,),(29,),(61,),(5,13),(5,13,29),(5,13,29,37),(5,13,29,37,53),(5,13,29,37,53,61),(5,13,29,37,61,149)]:
        print(aux,*report(P,aux))
