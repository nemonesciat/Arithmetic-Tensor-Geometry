"""Finite regression for the pulse coding lemma. Run with Python 3.11+ without -O."""
from itertools import product


L = 12
def code(n):
    return 2*(n+1)**2

def pulse(d,extra):
    pos,step,wait = 0,1,extra
    for tick in range(1,2*d+3):
        if pos == d and wait:
            wait = False
        else:
            pos += step
            if pos == d: step = -1
        if pos == 0: return tick

def events(a):
    for i in range(2):
        for m in [3,5,7,9,11,13]+[code(n) for n in sorted(a[i])]:
            yield i,m

def simulate(a,S):
    # Replay the list three times. Truncating a gap above L preserves length <= L factors.
    w = ''
    ends = []
    for j,(i,m) in enumerate(list(events(a))*3):
        w += '0'*min(2**j,L)
        w += (str(i+1) if i in S else '0')*m
        ends.append(len(w))
    return w+'0'*L,ends

def predict(a,S,l,prefix):
    # Find multi-event words in the early prefix, then add the single-event words.
    result = {'0'*l}
    for t in range(len(prefix)-l+1):
        u=prefix[t:t+l]
        if '0' in u.strip('0'):
            result.add(u)
    for i in S:
        for m in range(1,l+1):
            for left in range(l-m+1):
                right=l-left-m
                if (not left or not right or (m>=3 and m%2) or
                        any(code(n)==m for n in a[i])):
                    result.add('0'*left+str(i+1)*m+'0'*right)
    return result

def main():
    for d in range(1,101):
        for b in (0,1):assert pulse(d,b)==2*d+b
    checks=0
    for bits in product((0,1),repeat=4):
        a=[{n for n in range(2) if bits[2*i+n]} for i in range(2)]
        for S in [(0,),(1,),(0,1)]:
            w,ends=simulate(a,S)
            for l in range(1,L+1):
                actual={w[t:t+l] for t in range(len(w)-l+1)}
                assert actual==predict(a,S,l,w[:ends[l-1]+l])
                checks+=1
            for i in S:
                for n in range(3):
                    assert (('0'+str(i+1)*code(n)+'0') in w)==(n in a[i])
    print(f"{checks} language comparisons, 200 reflector timings and all marker checks passed.")
if __name__=='__main__':main()
