"""Round stored entries independently. Exact accumulation on binary codewords."""
import csv

def stress(p):
    order=list(range(0,p+1,2))+list(range(1,p+1,2))[::-1]
    f=[None]*(p+1)
    for i,j in zip(order,order[1:]+order[:1]): f[i]=j
    v=[b-a for a,b in zip(f,f[1:])]
    u=[sum(max(0,-t) for t in v) if b>0 else sum(max(0,t) for t in v) for b in v]
    D=1<<(128*p*p-1).bit_length()
    for k in range(D.bit_length()+2):
        unit=1<<k
        def store(numer):
            return (unit*numer+D)//(2*D)
        bad=ties=0
        for i,a in enumerate(u):
            acc=store(D+a*(2*f[0]-2*i-1))
            for j in range(p+1):
                if j: acc+=store(2*a*v[j-1])
                bad+=int((2*acc+unit)//(2*unit)!=int(f[j]>i))
                ties+=int((2*acc)% (2*unit)==unit)
        yield (p,k,bad,ties,(p+1)*D<min(u)*unit)

if __name__=='__main__':
    with open('coefficients.csv','w',newline='') as stream:
        w=csv.writer(stream,lineterminator='\n')
        w.writerow('dimension fractional_bits wrong_coordinates ties sufficient_bound'.split())
        for p in [4,8,16,32,64,128,256,512]:
            rows=list(stress(p))
            assert all(not b and not t for _,_,b,t,safe in rows if safe)
            w.writerows(rows)
            print(p,[k for _,k,b,t,_ in rows if not b and not t],next(k for _,k,_,_,safe in rows if safe))
