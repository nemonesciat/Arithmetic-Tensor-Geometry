"""All binary unital algebras in dimensions 2 and 3 with 1 fixed. No isomorphism quotient."""
from itertools import product

def predicted(n,assoc):
    for p,q in product(range(1,n+1),repeat=2):
        for t in range(max(p,q),min(n,p+q)+1):
            k=n-t
            if assoc:
                if k==0 and p==q==n or k>0 and (p+q>t or k>=max(p,q)):
                    yield p,q,t
            elif k>0 or min(p,q)>=2:
                yield p,q,t

def audit(n):
    m=1<<n
    v=range(m)
    seen=[set(),set()]
    counts=[0,0]
    for table in product(v,repeat=(n-1)**2):
        def mul(x,y):
            s=(y if x&1 else 0)^((x&~1) if y&1 else 0)
            for i,j in product(range(n-1),repeat=2):
                if (x>>(i+1))&1 and (y>>(j+1))&1:s^=table[i*(n-1)+j]
            return s
        a=[[mul(x,y) for y in v] for x in v]
        assert all(a[1][x]==a[x][1]==x for x in v)
        basis=[1<<i for i in range(1,n)]
        assoc=all(a[a[x][y]][z]==a[x][a[y][z]] for x,y,z in product(basis,repeat=3))
        counts[0]+=1;counts[1]+=assoc
        for u in range(1,m):
            left=a[u];right=[a[x][u] for x in v]
            p,q,t=[len(set(r)).bit_length()-1 for r in (left,right,zip(left,right))]
            seen[0].add((p,q,t))
            if assoc:seen[1].add((p,q,t))
            hidden=[x for x in v if left[x]==0]
            assert len(hidden)==len({right[x] for x in hidden})*sum(right[x]==0 for x in hidden)
    for i in range(2):
        assert seen[i]==set(predicted(n,i)),(n,i,seen[i],set(predicted(n,i)))
    print(n,counts,'profiles',list(map(len,seen)),'extra',sorted(seen[0]-seen[1]))
if __name__=='__main__':
    for n in (2,3):audit(n)
