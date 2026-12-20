"""Exact mask check and optional search over prime cyclic cosets (Python 3.10+)."""
from collections import Counter
from sys import argv

def verify():
    q, a = 4447, 3634
    sets = [{pow(a, 3*i+j, q) for i in range(57)} for j in range(3)]
    keep = set.union(*sets)
    assert len(keep) == 171 and pow(a,171,q)==1
    assert not keep.intersection({2*x%q for x in keep})
    for i, left in enumerate(sets):
        for j, right in enumerate(sets):
            tally = Counter((x+y)%q for x in left for y in right)
            for k, output in enumerate(sets):
                wanted = 4 if i==j==k else int({i,j}=={k,(k-1)%3})
                assert all(tally[z]==wanted for z in output)
    print('All 9 ordered convolutions checked on all 171 outputs.')

def prime(n):
    return n>=2 and all(n%i for i in range(2,int(n**.5)+1))

def search():
    # For prime modulus the subgroup of each order is unique.
    # Even fiber size puts -1 in H, forcing reverse mixed incidences.
    for q in range(7,4448,6):
        if not prime(q):
            continue
        for h in range(5,(q-1)//3+1,2):
            if (q-1)%(3*h):
                continue
            f=[i for i in range(2,3*h+1) if (3*h)%i==0 and prime(i)]
            a=next(pow(i,(q-1)//(3*h),q) for i in range(2,q)
                   if all(pow(i,(q-1)//j,q)!=1 for j in f))
            H={pow(a,3*i,q) for i in range(h)}
            def count(X,Y):
                return sum((1-x)%q in Y for x in X)
            if count(H,H)!=4:
                continue
            A={a*x%q for x in H}
            B={a*x%q for x in A}
            if (count(A,A)==count(B,B)==count(A,B)==0
                and sorted([count(H,A),count(H,B)])==[0,1]):
                return q,h,a
if __name__=='__main__':
    verify()
    if '--search' in argv:
        print('First prime, subgroup size, generator',search())
