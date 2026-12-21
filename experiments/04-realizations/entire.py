"""Exact tests for Paper XXXV revision 2. Python 3.10+, assertions enabled."""
from itertools import product
import csv

def lift(scores, D):
    # Q(1/2 + W score/D) in each coordinate.
    assert all(t % 2 and abs(8*t)<D for t in scores)
    x=tuple((D+3*t)//D for t in scores)
    y=tuple((D+4*t)//D for t in scores)
    assert x==y
    return x

def step(f,r):
    n=len(f)
    a=[0]*n
    for j,x in zip(f,r): a[j]+=x
    w=sum(a)
    g=n*r[-1]
    scores=[1+2*(g-w+a[0])]+[2*(v-g)-1 for v in a[1:]]+[2*(w-g)-3]
    return lift(scores,128*(n+1)*(4*n+3))

def code(n,i):
    return tuple(int(j==i) for j in range(n))+(0,)

def recurrent(graph):
    live=set(graph)
    while True:
        nxt={graph[x] for x in live}
        if live==nxt:return live
        live=nxt

def entire(n):
    corners=list(product((0,1),repeat=n+1))
    sources=list(product((0,1,4,-3),repeat=n+1)) if n<=4 else []
    total=0
    for f in product(range(n),repeat=n):
        graph={x:step(f,x) for x in corners}
        intended={code(n,i):code(n,j) for i,j in enumerate(f)}
        assert all(graph[x]==y for x,y in intended.items())
        assert all(graph[graph[x]] in intended for x in graph)
        assert recurrent(graph)==recurrent(intended)
        total+=len(recurrent(graph))
        # All two-bank corner inputs have exactly these readouts.
        for r in sources: assert step(f,r) in graph
    return (n,n**n,len(corners)*n**n,len(sources)*n**n,total)

def index(x,i):
    return 4*x[i-1]+2*x[i]+x[(i+1)%len(x)]
def patterns(x):
    return tuple(tuple(int(index(x,i)==p) for p in range(8)) for i in range(len(x)))
def tick(rule,x,b):
    out=[]
    for i in range(len(x)):
        triple=x[i-1],x[i],x[(i+1)%len(x)]
        scores=[2*sum(bit for j,bit in enumerate(b[i]) if rule>>j&1)-1]
        for p in range(8):
            scores.append(1-2*sum(bit if (p>>(2-j))&1==0 else 1-bit for j,bit in enumerate(triple)))
        out.append(lift(scores,128*17))
    return tuple(a[0] for a in out),tuple(a[1:] for a in out)
def rings(n):
    count=0
    for x in product((0,1),repeat=n):
        b=patterns(x)
        for rule in range(256):
            y=tuple(rule>>index(x,i)&1 for i in range(n))
            z=tick(rule,x,b)
            assert z==(y,b)
            assert tick(rule,*z)==(y,patterns(y))
            count+=1
    return n,count

if __name__=='__main__':
    if not __debug__: raise RuntimeError("Enable assertions")
    for name,head,rows in [
      ('entire','states rules duplicated_starts all_pair_starts recurrent_total',[entire(n) for n in range(1,6)]),
      ('rings','length configurations_times_rules',[rings(n) for n in range(1,7)])]:
        print(name,rows)
        with open(name+'.csv','w',newline='') as fp:
            w=csv.writer(fp,lineterminator='\n')
            w.writerow(head.split())
            w.writerows(rows)
