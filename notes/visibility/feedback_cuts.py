"""Compare the two-route inequalities with all actual schedules on small grids."""
from itertools import product
def check(c,d,b,tmax):
    frames=[x for x in product(range(2),repeat=c+d) if sum(x)+sum(x[c:])<=2*b]
    reachable={(0,)*(c+d)}
    total=miss=0
    for t in range(1,tmax+1):
        reachable={tuple(a+b for a,b in zip(u,v)) for u in reachable for v in frames}
        for x in product(range(t+1),repeat=c+d):
            y=sum(x[c:])
            a=sorted(x[:c],reverse=True)
            volume=sum(a)+2*y<=2*b*t
            valid=volume and all(sum(a[:s])+y<=t*(b+s//2) for s in range(1,c+1,2))
            assert valid==(x in reachable)
            total+=1
            miss+=volume and not valid
    return total,miss
if __name__=='__main__':
    data=[check(c,d,b,4) for c in range(1,5) for d in range(1,4) for b in range(1,4)]
    print('demand vectors, failures of volume alone',*[sum(col) for col in zip(*data)])
