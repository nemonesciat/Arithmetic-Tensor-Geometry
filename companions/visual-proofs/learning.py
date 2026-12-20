"""Paper VI draft 3. Direct witnesses and online root tracking. Python 3."""
from itertools import product
from math import gcd
from memory import cost, row, witness, points, coeff
from adaptive import card, dot

def pairs():
    # Each pair of four children is isolated by a transported witness.
    lines = [(1,j) for j in range(8)]+[(j,1) for j in range(0,8,2)]
    def axis(x,t,y,z):
        q,b = witness(x,t,y,z)
        return q, q+2*(b-q)
    def diag(x,t,y,z):
        q=x*x*y*z+t*t*z*z+x*t*y*y-2*x*t*y*z
        return q,q+2*x*t*y*z
    def support(f):
        return {(X,Y) for X,Y in product(lines,repeat=2)
                if cost(f(*X,*Y)[0],4)!=cost(f(*X,*Y)[1],4)}
    for f in (axis,diag):
        hits=support(f)
        assert len(hits)==2
        print(f.__name__,sorted(hits))
        for x,t,y,z in product(range(16),repeat=4):
            if (x%2==t%2==0) or (y%2==z%2==0):
                a,b=f(x,t,y,z)
                assert cost(a,4)==cost(b,4)
    # Transport both witnesses into the cell with second entries 0 mod 4.
    targets=set()
    for f in (axis,diag):
        for rev,i,j in product(range(2),range(0,8,2),range(0,8,2)):
            def moved(x,t,y,z):
                X,Y=(x,t+i*x),(y,z+j*y)
                return f(*Y,*X) if rev else f(*X,*Y)
            hit=support(moved)
            if all(t%4==z%4==0 and x==y==1 for (x,t),(y,z) in hit):
                targets.add(frozenset(hit))
    assert len(targets)==6
    print('All six pairs in one parent cell')

def solve(M,b,p):
    a=[list(r)+[v] for r,v in zip(M,b)]
    for i in range(len(a)):
        j=next(j for j in range(i,len(a)) if gcd(a[j][i],p)==1)
        a[i],a[j]=a[j],a[i]
        inv=pow(a[i][i],-1,p)
        a[i]=[z*inv%p for z in a[i]]
        for j in range(len(a)):
            if i!=j:
                a[j]=[(z-a[j][i]*w)%p for z,w in zip(a[j],a[i])]
    return [r[-1] for r in a]

def binary(H):
    """No grid scan. One hard parity mask, unknown sample values."""
    M=2**H
    actual=[1,3,2,2,2,1,6,2,6]
    actual=[(v+8*(j+7)**H)%M for j,v in enumerate(actual)]
    C=coeff(actual)
    observed=[cost(dot(row(x,y),C),H) for x,y in product(points,repeat=2)]
    calls=9
    baseline=coeff([1<<v for v in observed])
    equations=[]
    rhs=[]
    for i in (2,3,4,6,7,8):
        X,Y=points[i//3],points[i%3]
        a,b=X.index(1)^1,Y.index(1)^1
        def lift(P,j,n):
            Q=list(P)
            Q[j]+=n
            return Q
        branches=[(x,y) for u,v in product((0,2),repeat=2)
                  for x,y in [(lift(X,a,u),lift(Y,b,v))]
                  if dot(row(x,y),baseline)%4==0]
        assert len(branches)==2
        for x,y in branches[:2 if i in (2,3) else 1]:
            move_x=dot(row(lift(x,a,2),y),baseline)%4==2
            for n in range(2,H):
                calls+=1
                if dot(row(x,y),C)%(2**(n+1)):
                    if move_x:
                        x=lift(x,a,2**n)
                    else:
                        y=lift(y,b,2**n)
            r=[s*t for s in card(x) for t in card(y)]
            equations.append([r[k]//2 if k in (1,5) else r[k] for k in range(1,9)])
            rhs.append(-r[0])
    result=solve(equations,rhs,M)
    inv=pow(actual[0],-1,M)
    assert result==[(actual[k]*inv*(2 if k in (1,5) else 1))%M for k in range(1,9)]
    assert calls==8*H-7
    print('binary mask, cap',H,'calls',calls)

def chart(p,H):
    # Base tz(ty+xz), with t^2 yz fixed to one.
    roots=[([1,0,j,1],1) for j in range(3)]
    roots+=[([j,1,1,0],3) for j in range(2)]
    roots+=[([j,1,-j,1],2) for j in range(3)]
    # After factoring tz and fixing the pivot, three coefficients remain.
    C=[0,0,0,0,0,1,0,1,0]
    free=[i for i in range(9) if i!=5]
    def values(X):
        return row(X[:2],X[2:])
    def ev(X,B):
        return sum(a*b for a,b in zip(values(X),B))
    actual=C[:]
    # Force the last candidate at every stage using the invertible rows.
    probes=[X[:] for X,_ in roots]
    for h in range(1,H):
        for X,(_,k) in zip(probes,roots):
            X[k]+=(p-1)*p**h
        M=[[values(X)[i] for i in free] for X in probes]
        delta=solve(M,[-(ev(X,actual)//p**h) for X in probes],p)
        for i,d in zip(free,delta):
            actual[i]+=d*p**h
    calls=0
    for h in range(1,H):
        for X,k in roots:
            for j in range(p):
                Y=X[:]
                Y[k]+=j*p**h
                if j<p-1:
                    calls+=1
                    if ev(Y,actual)%p**(h+1):
                        continue
                X[k]=Y[k]
                break
        M=[[values(X)[i] for i in free] for X,k in roots]
        delta=solve(M,[-(ev(X,C)//p**h) for X,k in roots],p)
        for i,d in zip(free,delta):
            C[i]+=d*p**h
    assert C==actual and calls==8*(p-1)*(H-1)
    print('prime',p,'cap',H,'exact recovery in',calls,'calls')

if __name__=='__main__':
    pairs()
    for h in (2,3,4,16,100):
        binary(h)
    for p in (3,5,7,11):
        chart(p,6)
