"""Paper IV. Exact checks for the one-bit construction and order test."""
from fractions import Fraction as F
from math import lcm
from itertools import product
from positive import matrix, tensor, R

def build(p):
    ex=[0]+list(range(13,27)); ex[3]=33
    cols,t=matrix(p,30,[p**6,p**18,p**180],ex)
    u=[x*p**12 for x in cols[15]]
    assert all(x.denominator%p and (x.numerator-x.denominator)%p==0 for x in u)
    row=t[15]
    v=[x/min(row) for x in row]  # positive, rescale again for p-integrality
    v=[x*lcm(*(y.denominator for y in v)) for x in v]
    W={(i,j,k):w for i,j,k,w in tensor(p,alternating=True)[0]}
    c=W[0,0,1]/u[0]
    delta=[c*u[i]-W[i,0,1] for i in R]
    assert all(x.denominator%p and x.numerator%p==0 for x in delta)
    def form(j,k):
        return int(j==0 and k==1)-int(j==1 and k==0)+(
            (int(j==1 and k==2)-int(j==2 and k==1))*u[0]+
            (int(j==2 and k==0)-int(j==0 and k==2))*u[1])/u[2]
    assert all(sum(form(j,k)*u[k] for k in R)==0 for j in R)
    V={(i,j,k):w+delta[i]*form(j,k) for (i,j,k),w in W.items()}
    # Increase the coefficient of the auxiliary square if needed.
    boost=0 if min(V.values())>0 else p*(1+int(-min(V.values())/min(u)))
    C={(i,j,k):boost*u[i]*v[j]*v[k] for i,j,k in V}
    U={a:w+C[a] for a,w in V.items()}
    assert min(U.values())>0
    assert all(U[i,j,k]+U[i,k,j]==W[i,j,k]+W[i,k,j]+2*C[i,j,k] for i,j,k in U)
    assert all(U[i,0,1]*u[0]==U[0,0,1]*u[i] for i in R)
    D=lcm(*(x.denominator for x in U.values()))
    assert D%p and all(int(D*x)%p for x in U.values())
    print(p,'boost needed',bool(boost),'positive unit entries',len(U))

def order():
    # Left two leaves both 0. All other spins are summed.
    for add in (0,8):
        def evaluate(reverse):
            def w(i,j,k):
                a=k if reverse else j
                return add+(i==a)*(2-a)
            return sum(w(i,j,k)*w(j,0,0)*w(k,a,b)
                       for i,j,k,a,b in product(range(2),repeat=5))
        pair=[evaluate(r) for r in (False,True)]
        assert [x%8 for x in pair]==[0,4]
        print('ordered pair',pair)

if __name__=='__main__':
    order()
    for p in (2,3,5):
        build(p)
