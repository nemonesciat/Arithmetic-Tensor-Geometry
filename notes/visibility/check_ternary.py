"""Exact ternary heights, by odd ramification support. S/I/R = split/inert/ramified."""
from math import gcd, isqrt, prod
from itertools import count

def solve(primes):
    odd = primes[1:]
    Q = prod(odd)
    first = {}
    for mask in range(1 << len(odd)):
        a = prod(p for i,p in enumerate(odd) if mask >> i & 1)
        need = 3 * (1 << (len(odd)-mask.bit_count()))
        found = {}
        # All positive squarefree radicands are A*t or 2*A*t.
        # A nonsquarefree t repeats an earlier word after removing squares.
        for t in count(1,2):
            if len(found)==need and a*t>maxD:
                break
            if gcd(t,Q)!=1:
                continue
            for d in (a*t,2*a*t):
                if a==1 and isqrt(d)**2==d:
                    continue
                D = d if d%4==1 else 4*d
                word = ('R' if D%2==0 else ('S' if D%8==1 else 'I'))
                for p in odd:
                    word += 'R' if D%p==0 else ('S' if pow(D,(p-1)//2,p)==1 else 'I')
                if D < found.get(word,D+1):
                    found[word] = D
                    if len(found)==need:
                        maxD = max(found.values())
        first.update(found)
    assert len(first)==3**len(primes)
    return first

if __name__=='__main__':
    P=[2,3,5,7,11,13,17,19,23,29]
    print('k,labels,product,height,last_word,all_ramified')
    last={}
    for k in range(1,len(P)+1):
        rows=solve(P[:k])
        assert set(last.values()) <= set(rows.values())
        last=rows
        w=max(rows,key=rows.get)
        print(k,len(rows),prod(P[:k]),rows[w],w,rows['R'*k],sep=',',flush=True)
