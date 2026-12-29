"""Exact sample construction at the Bell threshold for a complete graph."""
from collections import Counter
def q(x):return (x.bit_count()//2)%2
def rows(n):
    h=n//2
    B=[3<<(2*i) for i in range(h)]
    if n%2:B[-1]|=1<<(n-1)
    # Supported slopes all have parity h if n is odd. Determine the constant
    # phase from one coefficient per supported parity.
    s0=h%2 if n%2 else 0
    a=sum((-1)**(q(x)+(x&s0).bit_count()) for x in range(1<<n))
    assert abs(a)==1<<(n-h)
    phase={s0:q(s0)^int(a<0)}
    if n%2==0:
        phase[1]=int(sum((-1)**(q(x)+(x&1)) for x in range(1<<n))<0)
    for s in range(1<<n):
        if n%2 and s.bit_count()%2!=h%2:continue
        k=phase[s.bit_count()%2]
        bits=[(s>>(2*j))&1 for j in range(h)]
        c=[q(s&m)^bits[i]^bits[(i+1)%h] for i,m in enumerate(B)]
        c[0]^=k^q(s)
        for m in B:c[0]^=q(s&m)
        assert sum(c)%2==q(s)^k
        for b in range(1<<n):
            if all((b&m).bit_count()%2==v for m,v in zip(B,c)):
                yield s,b
if __name__=='__main__':
    for n in range(2,10):
        R=list(rows(n));h=n//2
        assert len(set(R))==len(R)==1<<(n+h)
        if n%2==0:
            pairs=Counter((s&~2,b&~2) for s,b in R)
            assert set(pairs.values())=={2}
        for x in range(1<<n):
            count=Counter(b^(s&x) for s,b in R)
            assert all(count[a]==2**h+(-1)**(q(x)+a.bit_count()) for a in range(1<<n))
        print(n,"sites,",len(R),"rows,",4**n,"cells checked")
