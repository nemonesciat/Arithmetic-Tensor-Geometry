"""Check signed threshold dynamics on small Rule 110 rings.

The simulation starts after conjugation, on bit codes. It verifies the local
thresholds, not the general complexity reduction or an infinite noisy tape.
"""
from itertools import product

D = 512


def robust_bit(score, polarity):
    # Twice the signed score is odd. In units 1/(8D), add +/-3 (margin 4).
    assert score % 2 and abs(score) <= 17
    h = 4*score + 3*polarity
    rounded = tuple((z+4*D)//(8*D) for z in (4*D+h, h, 2*D+3*polarity, 2*D+3*polarity))
    assert rounded == (int(score > 0),0,0,0)
    return rounded[0]


def tick(bits, bank, polarity, dummy):
    next_bits, next_bank = [], []
    for i in range(len(bits)):
        x = (bits[i-1],bits[i],bits[(i+1)%len(bits)])
        row = []
        for j,pattern in enumerate(product(range(2),repeat=3)):
            # Match a zero by reading 1-x. Constants persist in the dummy frame.
            hits = sum((0 if dummy else b) == c for b,c in zip(x,pattern))
            row.append(robust_bit(2*hits-5,polarity*(-1)**(i+j)))
        next_bank.append(row)
        count = 0 if dummy else sum(b for j,b in enumerate(bank[i]) if (110 >> j) & 1)
        next_bits.append(robust_bit(2*count-1,polarity*(-1)**i))
    return tuple(next_bits), next_bank


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Assertions required")
    cases = 0
    for n in range(3,9):
        for x in product(range(2),repeat=n):
            expected = tuple((110 >> (4*x[i-1]+2*x[i]+x[(i+1)%n])) & 1 for i in range(n))
            for dummy,sign in product((False,True),(-1,1)):
                y,bank = tick(x,[[0]*8 for _ in x],sign,dummy)
                z,_ = tick(y,bank,-sign,dummy)
                assert z == ((0,)*n if dummy else expected)
                cases += 1
    print(cases,"ring/frame/error combinations verified")
