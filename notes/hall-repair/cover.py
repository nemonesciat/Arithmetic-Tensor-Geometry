"""Test the threshold reduction independently on all nonempty graphs up to four vertices."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from itertools import combinations, product
from math import prod
from check import frame, heights, PRIMES, number, match, val

def test(n):
    q=PRIMES[n-1]
    W=q**(n+1)
    h=[]
    for p in PRIMES[:n]:
        j=0
        while p**j<W:
            j+=1
        h.append(j)
    h=tuple(h)
    pairs=list(combinations(range(n),2))
    count=0
    for mask in product((0,1),repeat=len(pairs)):
        edges=[e for e,x in zip(pairs,mask) if x]
        if not edges:
            continue
        clauses=[tuple(t+(i not in edge) for i,t in enumerate(h)) for edge in edges]
        a,b=frame(h,clauses)
        assert heights(a,b,n)==h
        L,rem=divmod(prod(b),prod(a)*number(h))
        assert not rem
        # Test every distinct graph attainable as thresholds change.
        choices=[]
        for i,p in enumerate(PRIMES[:n]):
            steps={0,h[i]}
            for x in set(a):
                for y in set(b):
                    t=h[i]+val(x,p)-val(y,p)
                    if 0<t<h[i]:
                        steps.add(t)
            choices.append(steps)
        ratio=min(number(e) for e in product(*choices) if match(a,b,number(h)//number(e)))
        tau=min(sum(s) for s in product((0,1),repeat=n)
                if all(s[i] or s[j] for i,j in edges))
        for k in range(n+1):
            assert (L*ratio<=L*(q*W)**k)==(tau<=k)
            count+=1
    return count

if __name__=="__main__":
    print(sum(test(n) for n in range(2,5)), "cover budget checks passed")
