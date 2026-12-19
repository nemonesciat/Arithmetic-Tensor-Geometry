"""Paper IV. Determinant witnesses in half-units, r = twice the price.
A pair (row,k) represents sqrt(2)^(r*k mod 2) times row after a common
power of two is removed.  k counts inspected sites of an actual generator.
"""
from positive import tensor, matrix
from fractions import Fraction as Q

def val(x):
    assert x
    return (x & -x).bit_length()-1

R=range(16)
def basis(items,P,r,det=False):
    index=0
    # Keep ORIGINAL pivot vectors. Residuals are only used for elimination.
    mask=(1<<P)-1
    kept=[]
    originals=items.copy()
    while items:
        v,s,i,j=min(((val(t),r*k%2,i,j) for i,(row,k) in enumerate(items)
                   for j,t in enumerate(row) if t), default=(P,0,0,0))
        if v==P:
            break
        index+=2*v+s
        row,k=items.pop(i)
        kept.append(originals.pop(i))
        inv=pow(row[j]>>v,-1,1<<P)
        for u,(a,l) in enumerate(items):
            if a[j]:
                c=((a[j]>>v)*inv)&mask
                items[u]=([(x-c*y)&mask for x,y in zip(a,row)],l)
    assert len(kept)==16
    return index if det else kept

def solve(weights,r,h,P=2304):
    mask=(1<<P)-1
    w=[[[0]*16 for _ in R] for _ in R]
    for i,j,k,c in weights:
        w[j][k][i]=c&mask
    # Permute axes for computing all pair contractions.
    w=[[list(row) for row in zip(*layer)] for layer in w]
    B=[([1]*16,0)]+[([int(i==j)<<(r//2) for i in R],1) for j in R]
    past={}
    g=0
    for t in range(1,h+1):
        cand=[]
        for a,c in B:
            m=[[sum(x*y for x,y in zip(a,row))&mask for row in mat] for mat in w]
            for b,d in B:
                out=[sum(x*y for x,y in zip(b,row))&mask for row in zip(*m)]
                if r*c%2 and r*d%2:
                    out=[(x<<1)&mask for x in out]
                cand.append((out,c+d))
        e,_,k=min((val(x),r*k%2,k) for row,k in cand for x in row if x)
        g=2*g+e
        P-=e
        assert P>r//2
        mask=(1<<P)-1
        cand=[([x>>e for x in row],k) for row,k in cand]
        pins=[]
        for j in R:
            v,_,l=min((val(row[j]),r*k%2,k) for row,k in cand if row[j])
            pins.append(([int(i==j)<<(v+(r+r*l%2)//2) & mask for i in R],l+1))
        B=basis(cand+pins,P,r)
        index=basis(B.copy(),P,r,True)
        assert 2*P>index
        if t in (3,5):
            total=32*g+index
            reads=sum(k for row,k in B)
            past[t]=B,g,index
            print(r,t,g,index,total,reads)
            assert (total,reads)==expected[r,t]
    B0,g0,i0=past[3]
    assert i0==index
    B0=[([x&mask for x in a],l) for a,l in B0]
    # The normalized modules coincide iff the union has the same index.
    assert basis(B+B0,P,r,True)==index
    assert g-g0=={124:1136,125:1142,126:1146}[r]

expected={(124,3):(11834,63),(124,5):(48186,255),
          (125,3):(11897,33),(125,5):(48441,161),
          (126,3):(11930,33),(126,5):(48602,161)}

def symmetric():
    ex=[0]+list(range(13,27))
    ex[3]=33
    _,T=matrix(2,30,[2**6,2**18,2**180],ex)
    x=[val(abs(row[8].numerator))-val(row[8].denominator) for row in T[:3]]
    assert x==[-4,9,10]
    for expected_x in ([12,19,33],[128,129,150],[1044,1039,1061]):
        m=[min(x[i]+6,x[i-1]) for i in range(3)]
        x=[x[i]+m[i]+2*sum(m) for i in range(3)]
        assert x==expected_x
    cap=(41+Q(max(x),512))/2
    upper=(53+Q(2415787749,205520896))/3
    lower=upper-Q(210,3*4**34)
    assert Q(49,3)<cap<lower<upper<22<Q(107,4)
    for a in (lower,upper):
        print('target, unrestricted, adaptive symmetric, fixed symmetric',
              float(a),float((Q(571,12)-a)/Q(125,2)),float(2-a/22),1.5)

if __name__=='__main__':
    symmetric()
    weights=tensor(2,alternating=True)[0]
    for r in (124,125,126):
        solve(weights,r,5)
    print('all determinant and union checks passed')
