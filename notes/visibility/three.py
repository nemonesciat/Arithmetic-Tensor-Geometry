"""Witnesses for Paper X, section 6. Arithmetic in (Z/2^h)[s]/Phi_19.
Use Kronecker substitution for the small polynomial products. Python 3.10+.
"""
from random import Random
from switch import clock, rows

def lift(data,bits):
    value=0
    for x in reversed(data):
        value=(value<<(2*bits+7))+(x%(1<<bits))
    return value

def reduce19(num,bits):
    width=2*bits+7  # fewer than 3*19 products per coefficient
    mask=(1<<width)-1
    a=[0]*19
    for k in range(35):
        a[k%19]+=num & mask
        num >>= width
    assert not num
    return [(x-a[18])%(1<<bits) for x in a[:18]]

def witness(tab,m,depth,seed):
    rng=Random(seed)
    x,y,z=[[rng.randrange(2) for _ in range(18)] for _ in range(3)]
    bits=depth+3
    vals=[]
    for j in range(19):
        # (1 + 2^m s^j) X. Reduce s^19=1, then eliminate s^18.
        a=x+[0]
        for k,c in enumerate(x):
            a[(j+k)%19]+=c<<m
        vals.append(lift([c-a[18] for c in a[:18]],bits))
    vals += [lift([c<<4 for c in y],bits)]*19 + [lift([c<<1 for c in z],bits)]*19
    for _,_,q,e in list(clock(4,depth))[:-1]:
        step=e if q<m else 0
        raw=[reduce19(sum(vals[i]*vals[j] for i,j in terms),bits) for terms in tab]
        if any(a & ((1<<step)-1) for row in raw for a in row):
            raise AssertionError('content below prediction')
        if not any((a>>step)&1 for row in raw for a in row):
            return False
        bits-=step
        vals=[lift([a>>step for a in row],bits) for row in raw]
    return True

if __name__=='__main__':
    tab=rows()
    for m in (1,4,5,9,10,16,17,30,31,64):
        seed=next(i for i in range(20) if witness(tab,m,76,i))
        print('m',m,'witness',seed,'verified through 76')
