"""Exact tests for Paper XXXVI. Python 3, assertions enabled, no dependencies."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor


def dot(x, y):
    return sum(a*b for a,b in zip(x, y, strict=True))


def frames(columns, remaining, chosen=()):
    if not remaining:
        yield chosen
        return
    for x in columns:
        yield from frames([y for y in columns if not dot(x,y)], remaining-1, chosen+(x,))


def reflect(x, start):
    s = sum(x[start:start+4])/2
    return tuple(a-s if start <= j < start+4 else a for j,a in enumerate(x))


def capacity(cols):
    # Open frame is identity. Suppression must hold strictly on the noise box.
    return 1+2*sum(F(9,16)*max(map(abs,c))+F(1,32)<F(1,2) for c in cols)


def links(cols):
    k=len(cols)
    zero=(0,)*k
    for x in [zero]+[tuple(sign*int(i==j) for i in range(k))
                     for j in range(k) for sign in (-1,1)]:
        closed=[dot(x,row) for row in zip(*cols)]
        if F(9,16)*max(map(abs,closed))+F(1,32)>=F(1,2):
            continue
        for y,expected in [(x,x),(closed,zero)]:
            for delta in product((-1,1),repeat=k):
                out=tuple(floor(F(9,16)*a+F(t,32)+F(1,2)) for a,t in zip(y,delta))
                assert out==expected
        yield x


def shift(data, n, stages):
    # Only positive first-axis links carry a message. Silence is zero.
    for _ in range(stages):
        data={(x[0]+1,)+x[1:]:v for x,v in data.items() if x[0]+1<n}
    return data


def split_sizes(m, q, length):
    """r[i] is the residual alphabet after slot i, a[i] the first part."""
    r = [1]
    a = []
    for _ in range(length):
        if r[-1] > q:
            return None
        a.append(q//r[-1])
        r.append((m+a[-1]-1)//a[-1])
    return (a,r) if r[-1] <= q else None


def pipeline(data, m, q):
    """Number inputs nearest the cut first. Simulate every directed edge."""
    length = len(data)
    a,r = split_sizes(m,q,length)
    # Track each component's path. Payloads with identical endpoints and
    # transmission times on a link travel together as one mixed-radix symbol.
    arrivals = {}
    low, high = {}, {}
    for tick in range(1,length+2):
        packets = {}
        for i,z in enumerate(data):
            source = length-1-i
            if tick == 1:
                packets.setdefault(source,[]).append((i,0,a[i],z%a[i]))
            if tick == 2:
                packets.setdefault(source,[]).append((i,1,r[i+1],z//a[i]))
        for pos,parts in arrivals.items():
            packets.setdefault(pos,[]).extend(parts)
        arrivals = {}
        for pos,parts in packets.items():
            # The labels and bases follow the public schedule, even for zeros.
            value,base = 0,1
            for _,_,size,digit in parts:
                assert 0 <= digit < size
                value += base*digit
                base *= size
            assert 0 <= value < base <= q
            for i,k,size,_ in parts:
                value,digit = divmod(value,size)
                if pos+1 == 2*length-1-i:
                    (low if k==0 else high)[i] = digit
                else:
                    arrivals.setdefault(pos+1,[]).append((i,k,size,digit))
            assert value == 0
    return tuple(low[i]+a[i]*high[i] for i in range(length))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    cols=[tuple(F(a,2) for a in x) for x in product(range(-2,3),repeat=5)
          if dot(x,x)==4 and next(a for a in x if a)>0]
    # Every frame has 32 independent column-sign choices, preserving capacity.
    hist=Counter(capacity(c) for c in frames(cols,5))
    hist={k:32*v for k,v in hist.items()}
    assert hist=={1:3840,9:38400},hist
    print("One-digit frames by alphabet size", hist)
    unit=[tuple(F(i==j) for j in range(5)) for i in range(5)]
    first=[reflect(x,0) for x in unit]
    second=[reflect(x,1) for x in first]
    for frame,q in [(first,9),(second,11)]:
        assert all(dot(x,y)==int(i==j) for i,x in enumerate(frame) for j,y in enumerate(frame))
        assert len(list(links(frame)))==capacity(frame)==q
    print("Two-digit columns times four", [tuple(int(a*4) for a in x) for x in second])
    n=8
    for dim in (1,2,3):
        left=list(product(range(n//2),*([range(n)]*(dim-1))))
        goal=lambda data:{(x[0]+n//2,)+x[1:]:v for x,v in data.items()}
        for offset in range(10):
            data={x:(i+offset)%10 for i,x in enumerate(left)}
            assert shift(data,n,n//2)==goal(data)
            low=shift({x:y%9 for x,y in data.items()},n,n//2)
            high=shift({x:y//9 for x,y in data.items()},n,n//2)
            assert {x:low[x]+9*high[x] for x in low}==goal(data)
        assert 10**len(left)>9**((n//2)*n**(dim-1))
    print("30 half-grid transfers checked in one and two passes")

    assert split_sizes(10,9,4)==([9,4,3,2],[1,2,3,4,5])
    assert split_sizes(10,9,5) is None and 10**5 < 9**6
    for data in product(range(10),repeat=4):
        assert pipeline(data,10,9)==data
    print("10000 four-message path instances delivered in five ticks")
