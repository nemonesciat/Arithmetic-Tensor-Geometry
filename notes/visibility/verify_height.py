# Independent check of the reported last signatures. Use residue sets, no Euler test.
from csv import DictReader
from pathlib import Path
from math import isqrt
primes = [2,3,5,7,11,13,17,19,23,29,31,37,41,43]
squares = {p:{i*i%p for i in range(1,p)} for p in primes}
def hits(d,word):
    if d%8 != (1 if word[0]=='0' else 5): return False
    for p,b in zip(primes[1:],word[1:]):
        if d%p==0 or (d%p in squares[p]) != (b=='0'): return False
    return True
for row in DictReader(Path(__file__).with_name("height.csv").open()):
    for col,w in [('optimal',row['last_word']),('all_split','0'*int(row['k']))]:
        D=int(row[col])
        assert hits(D,w) and all(D%(i*i) for i in range(2,isqrt(D)+1))
        # Removing a square preserves all signs. Only exclude perfect squares.
        assert not any(hits(d,w) and isqrt(d)**2!=d for d in range(5,D,4))
print('28 first occurrences confirmed')
