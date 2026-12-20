"""Bounded rational search for the binary map in Paper X. Python 3.10+."""
from math import gcd
from collections import Counter

def length(a, b, steps):
    # Homogeneous pair modulo a shrinking power of two.
    # On the two survivor branches remove 1 or 2 common bits.
    bits = 2*steps+2
    for i in range(steps):
        if a%4 == 2:  # b remains odd
            return i
        e = 2-a%2
        bits -= e
        mask = (1<<bits)-1
        a,b = (a*(a-b)>>e)&mask, (2*b*(a+2*b)>>e)&mask
        assert b%2 == 1
    return steps

def search(bound=2048,steps=128):
    hist = Counter()
    best = []
    longest = -1
    for b in range(1,bound+1,2):
        for a in range(-bound,bound+1):
            if gcd(a,b) != 1 or (b==1 and a in (-5,-4,-1,0,1,4)):
                continue
            n = length(a,b,steps)
            hist[n] += 1
            if n > longest:
                longest,best = n,[]
            if n == longest:
                best.append((a,b))
    print("additional candidates",sum(hist.values()),"max completed",longest,best)
    print("reaching depth",steps,hist[steps])
    assert longest < steps

if __name__ == "__main__":
    search()
