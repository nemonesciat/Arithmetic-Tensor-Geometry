"""Exact minimax discriminants for cheapest binary splitting. Python 3.10+."""
from math import isqrt


def sieve(B):
    ok = bytearray([1]) * (B+1)
    ok[:2] = bytes(2)
    for p in range(2, isqrt(B)+1):
        if ok[p]:
            ok[p*p::p] = bytes((B-p*p)//p+1)
    return [p for p in range(2,B+1) if ok[p]]

def run(K=14, cap=16000000):
    primes=sieve(isqrt(cap))
    squarefree=bytearray([1])*(cap+1)
    for p in primes:
        squarefree[p*p::p*p]=bytes(cap//(p*p))
    first=[{} for _ in range(K+1)]
    rough=[0]*(K+1)
    floors=[0]*(K+1)
    base=[0]*(K+1)
    seen=0
    tables=[[int(pow(i,(p-1)//2,p)==p-1) for i in range(p)]
            for p in primes[:K]]
    small=primes[:K]
    for D in range(5,cap+1):
        if D%4==1 and squarefree[D]:
            bits=int(D%8==5)
            for k,p in enumerate(small,1):
                if D%p==0:
                    break
                if k>1:
                    bits |= tables[k-1][D%p] << (k-1)
                rough[k]+=1
                if rough[k]==2**k:
                    floors[k]=D
                first[k].setdefault(bits,D)
        elif D%4 or D//4%4 not in (2,3) or not squarefree[D//4]:
            continue
        seen+=1
        if seen & (seen-1)==0 and seen<=2**K:
            base[seen.bit_length()-1]=D
        if len(first[K])==2**K:
            break
    print('k,n,unrestricted,unramified,optimal,all_split,last_word')
    for k in range(1,K+1):
        assert len(first[k])==2**k, 'increase cap'
        w=max(first[k],key=first[k].get)
        assert base[k]<=floors[k]<=first[k][w]
        print(k,2**k,base[k],floors[k],first[k][w],first[k][0],
              format(w,'0%db'%k)[::-1],sep=',')

if __name__=='__main__':
    run()
