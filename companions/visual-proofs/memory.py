"""Check the finite examples on the arithmetic-memory pages. Python 3."""
from itertools import product

points = [(1, 0), (0, 1), (1, 1)]
D = ((1, 0, 0), (0, 1, 0), (-1, -1, 1))

def cost(x, h):
    return next((i for i in range(h) if x % (2**(i+1))), h)

def coeff(values):
    return [sum(D[i][k]*D[j][l]*values[3*k+l] for k,l in product(range(3), repeat=2))
            for i,j in product(range(3), repeat=2)]

def row(x,y):
    def m(u,v):
        return (u*u,v*v,u*v)
    return [a*b for a,b in product(m(*x),m(*y))]

def witness(x,t,y,z):
    q = x*t*(y*y+y*z)+(x*x+x*t+t*t)*z*z
    return q,q+2*x*x*y*z

def check():
    rows = [row(x,y) for x,y in product(points, repeat=2)]
    for grid in product(range(3), repeat=9):
        C = coeff([(1,2,0)[j] for j in grid])
        assert tuple(cost(sum(a*b for a,b in zip(C,r)),2) for r in rows)==grid
    print('All 19683 cap-two tables reconstructed')
    separated = 0
    for x,t,y,z in product(range(8),repeat=4):
        a,b = witness(x,t,y,z)
        diff = cost(a,3)!=cost(b,3)
        assert diff==(x%2==1 and t%4==0 and y%2==1 and z%4==2)
        separated += diff
    assert separated==64
    print('64 separating lifts in one projective cell among 4096 residues')
    lines = [(1,i) for i in range(4)]+[(0,1),(2,1)]
    for a,b in product(lines,repeat=2):
        # A primitive vector has an odd coordinate. Complete it to an integral basis.
        def send(u,v,target):
            if u!=1: u,v=v,u
            return (u,(v+(target-v)*u)%4)
        assert send(*a,0)==(1,0) and send(*b,2)==(1,2)
    print('All 36 projective cells transport to the tested pair')

def count_three():
    # Work in the nine sample-value coordinates. Each column is a cardinal polynomial.
    lines = [(1,i) for i in range(4)] + [(0,1),(2,1)]
    basis = [coeff([int(i==j) for j in range(9)]) for i in range(9)]
    evals = [[sum(a*b for a,b in zip(row(x,y),c)) for c in basis]
             for x,y in product(lines,repeat=2)]
    ranks = [0]*10
    for grid in product(range(3),repeat=9):
        base = [(1,2,0)[j] for j in grid]
        pivots = {}
        for line in evals:
            if sum(a*b for a,b in zip(line,base))%4:
                continue
            bits=0
            for i,a in enumerate(line):
                if grid[i]==0:
                    assert a%2==0
                    a//=2
                bits |= (a%2)<<i
            while bits:
                k=bits.bit_length()-1
                if k not in pivots:
                    pivots[k]=bits
                    break
                bits ^= pivots[k]
        ranks[len(pivots)]+=1
    total=sum(n*2**r for r,n in enumerate(ranks))
    print('cap-three ranks',ranks,'states',total,'bits',(total-1).bit_length())

if __name__=='__main__':
    check()
    count_three()
