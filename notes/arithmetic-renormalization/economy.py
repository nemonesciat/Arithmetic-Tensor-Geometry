"""Check the interaction range and the rational path budget."""
from fractions import Fraction

def v(n):
    assert n>0
    return (n & -n).bit_length()-1

def interaction(a,b,c,d):
    return min(v(a+b),v(c+d))+min(v(a+c),v(b+d))-v(a+b+c+d)-min(map(v,(a,b,c,d)))

for k in range(1,13):
    T=3*2**k
    actual=set()
    for r in range(1,k+1):
        for c in range(1,k+1):
            R,C=2**r,2**c
            x=(1,C-1,R-1,T-R-C+1)
            assert min(x)>0 and all(a%2 for a in x) and sum(x)==T
            actual.add(interaction(*x))
    assert actual==set(range(2-k,k+1))
    if k<=5:
        all_tables={interaction(a,b,c,T-a-b-c) for a in range(1,T,2)
                    for b in range(1,T-a,2) for c in range(1,T-a-b,2)}
        assert all_tables==actual
print("interaction range checked")

for den in range(1,21):
    for num in range(den+1):
        rho=Fraction(num,den)
        x=rho
        marked=reads=blocks=0
        for depth in range(1,31):
            x*=2
            bit=int(x>=1)
            x-=bit
            marked=2*marked+4*bit
            blocks+=bit
            reads=2*reads+2*(blocks-bit)+6*bit
            N=2**(depth+2)
            assert reads==2*marked-2*blocks and 0<=rho*N-marked<=4
print("path budgets checked")
