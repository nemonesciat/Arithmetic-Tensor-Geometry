"""Regression tests for LXXVIII. No dependencies, no training, no unbounded oracle."""
from itertools import product
from collections import defaultdict

def lift():
    trials=0
    for bits in range(256):
        def f(a,b,c): return (bits >> (4*a+2*b+c)) & 1
        for x in product(range(2),repeat=4):
            a,b,c,d=x
            def B(left,right):
                u,v=left
                w,z=right
                return (f(u,v,w),f(v,w,z))
            assert B((a,b),(c,d))==(f(a,b,c),f(b,c,d))
            trials+=1
    return trials

def projection():
    checks=0
    for d in range(2,7):
        masks=range(1<<d)
        for tag in masks:
            for listed in (False,True):
                admissible=[u for u in masks if (u&tag)!=tag or listed]
                for s in masks:
                    actual={u&s for u in admissible}
                    expected={r for r in admissible if (s&r)==r}
                    assert actual==expected
                    if s&tag==tag:assert (tag in actual)==listed
                    checks+=1
    return checks

def finite():
    # Two pair tags and one triple tag. A tiny finite catalogue uses even widths
    # 2,4,6. Every third-site projection, including nonconsecutive ones, is tested.
    k=8
    masks=range(1,8)
    tags={2:3,4:5,6:7}
    trials=0
    for flags in range(8):
        def allowed(r,m):
            t=tags.get(m)
            return t is None or (r&t)!=t or bool(flags & (1<<(m//2-1)))
        packets=[]
        for i in (1,2,4):
            packets.extend(product((0,i),repeat=k))
        for r in masks:
            if r.bit_count()>1:
                packets.extend((r,)*m for m in range(2,k+1,2) if allowed(r,m))
        # Enough padding to represent any window of length <= k, even at endpoints.
        # The second occurrence of each packet has full padding.
        seq=[];ends=[]
        for j,p in enumerate(packets*2):
            seq.extend([0]*(1<<j if j<3 else k))
            seq.extend(p);ends.append(len(seq))
        seq.extend([0]*k)
        for s in masks:
            stream=bytes(v&s for v in seq)
            for l in range(1,k+1):
                actual={stream[t:t+l] for t in range(len(stream)-l+1)}
                expected={stream[t:t+l] for t in range(ends[l-1])}
                for i in (1,2,4):
                    if i&s:expected.update(bytes(a) for a in product((0,i),repeat=l))
                for r in masks:
                    if r&s!=r or r.bit_count()<2:continue
                    for m in range(1,l+1):
                        for left in range(l-m+1):
                            right=l-left-m
                            if left*right==0 or (m%2==0 and allowed(r,m)):
                                expected.add(bytes(left)+bytes([r])*m+bytes(right))
                assert actual==expected,(flags,s,l)
                for width,tag in tags.items():
                    if l==width+2 and tag&s==tag:
                        assert (bytes([0]+[tag]*width+[0]) in actual)==allowed(tag,width)
                trials+=1
    return trials

if __name__=='__main__':
    assert __debug__
    print('Binary local windows:',lift())
    print('Projection identities:',projection())
    print('Finite projected factor sets:',finite())
