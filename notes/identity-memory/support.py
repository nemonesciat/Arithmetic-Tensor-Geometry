"""Finite audit for CVIII. Python 3 with NumPy. All convolutions are integer."""
from itertools import product,combinations
import numpy as np

def mult(x,y,d=5):
    # Bit 0 is the unit. Bit i is e_i. Addition is XOR.
    assert x < (1<<d) and y < (1<<d)
    z=(y if x&1 else 0) ^ ((x&~1) if y&1 else 0)
    if x&2:
        z ^= ((y&4)>>2) ^ ((y&24)>>2)
    if x&4:
        z ^= y & ~7
    return z

def fwht(a):
    v=a.copy()
    k=1
    while k<len(v):
        halves=v.reshape(-1,2*k)
        l,r=halves[:,:k],halves[:,k:]
        l[:],r[:]=l+r,l-r
        k*=2
    return v

def table():
    m=[[mult(x,y) for y in range(32)] for x in range(32)]
    for x in range(32):
        assert m[1][x]==m[x][1]==x
    two={(m[x][y],m[y][x]) for x,y in product(range(32),repeat=2)}
    assert all((a^b)!=18 for a,b in two)
    assert {a^c for a,b in two for c,d in two if b==d}==set(range(32))
    print('two leaves',len(two),'pairs, largest pure fibre',
          max(sum(a==i for a,b in two) for i in range(32)))
    rows=set()
    for x,y,z in product(range(32),repeat=3):
        xy=m[x][y]
        rows.add((m[xy][z],m[m[y][x]][z],m[z][xy],m[x][m[y][z]]))
    for k in range(1,4):
        for menu in combinations([1,2,3],k):
            n=32**(k+1)
            pure=np.zeros(n,dtype=np.int64)
            for row in rows:
                pure[sum(row[i]<<(5*j) for j,i in enumerate((0,)+menu))]=1
            h=fwht(pure)
            a=pure
            print('menu',menu,'rank cap, support, max fibre, zero fibre, min fibre')
            for t in range(1,12):
                sizes=a.reshape(-1,32).sum(axis=0)
                print(t,a.sum(),sizes.max(),sizes[0],sizes.min())
                if a.all():break
                # n<=2^20, bound n^3 <= 2^60 on all inverse intermediates.
                raw=fwht(fwht(a)*h)
                assert raw.min()>=0 and not (raw%n).any()
                a=(raw>0).astype(np.int64)
                if t==1 and k==1:
                    s=np.flatnonzero(pure)
                    assert set(np.flatnonzero(a))=={x^y for x in s for y in s}
            assert a.all()
if __name__=='__main__':table()
