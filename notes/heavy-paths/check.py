"""Two randomized moves separated by one observed response. Integer fifths."""
from itertools import product

def check():
    count = strict = 0
    # q[i,b] gives the weight of final move 0. Denominator 5 throughout.
    for p, *q in product(range(6),repeat=5):
        def weight(i,b,j):
            t=q[2*i+b]
            return (5-p if i else p)*(5-t if j else t)
        # Opponent chooses a separate response after each first move.
        upper=min(max(weight(i,reply[i],j) for i,j in product(range(2),repeat=2))
                  for reply in product(range(2),repeat=2))
        # A pure policy chooses i, then j separately after each response.
        lower=max(min(weight(i,b,final[b]) for b in range(2))
                  for i in range(2) for final in product(range(2),repeat=2))
        assert upper==lower
        greedy=min(max(weight(int(p<3),b,j) for j in range(2)) for b in range(2))
        strict+=greedy<lower
        count+=1
    print(count,strict)
if __name__=='__main__':
    check()
