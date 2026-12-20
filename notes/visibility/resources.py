"""Paper XVIII. Exhaust finite horizons with exact dyadic arithmetic."""
from math import gcd


def pulse_word(r, m):
    x, y = 1, r
    bits = 2*m+3
    word = []
    for _ in range(m):
        x, y = 2*y*(x+2*y), x*(y-x)
        e = ((x | y) & -(x | y)).bit_length()-1
        assert 0 <= e <= 2
        bits -= e
        x, y = (x >> e) % (1 << bits), (y >> e) % (1 << bits)
        word.append(e)
    return bytes(word)


def rational_cover(B, modulus, words):
    return {words[(y*pow(x, -1, modulus)) % modulus]
            for x in range(1, B+1, 2) for y in range(-B+(1-B%2), B+1, 2)
            if gcd(x, y) == 1}


def power_cover(g, E, modulus, words):
    return {words[(s*pow(g, e, modulus)) % modulus]
            for s in (-1, 1) for e in range(-E, E+1)}


def two_primes(m, words, q=5):
    # Enumerate all exponents capable of improving the current bound.
    # First find a finite covering box by doubling, then prune by exact height.
    modulus = 2**m
    best = {}
    cap = 1
    while len(best) < modulus//2:
        for i in range(-cap, cap+1):
            for j in range(-cap, cap+1):
                ht = max(3**max(i, 0)*q**max(j, 0), 3**max(-i, 0)*q**max(-j, 0))
                r = pow(3, i, modulus)*pow(q, j, modulus) % modulus
                for a in (r, modulus-r):
                    best[a] = min(ht, best.get(a, ht))
        cap *= 2
    limit = max(best.values())
    powers = []
    for g in (3, q):
        t = 0
        while g**(t+1) <= limit:
            t += 1
        powers.append(range(-t, t+1))
    for i in powers[0]:
        for j in powers[1]:
            ht = max(3**max(i, 0)*q**max(j, 0), 3**max(-i, 0)*q**max(-j, 0))
            r = pow(3, i, modulus)*pow(q, j, modulus) % modulus
            for a in (r, modulus-r):
                best[a] = min(best[a], ht)
    price = {}
    for r, w in words.items():
        price[w] = min(price.get(w, best[r]), best[r])
    shells = [price[bytes([1]*j+[0])] if j+1 == m else
              min(v for w, v in price.items() if w.startswith(bytes([1]*j+[0])))
              for j in range(1, m)]
    product = 1
    for g in shells:
        product *= g
    assert max(shells) <= max(price.values()) <= max(best.values()) <= product
    print(3, q, "horizon, shell, word, residue heights", m,
          max(shells), max(price.values()), max(best.values()))


def run():
    fib = [0, 1]
    for _ in range(15):
        fib.append(sum(fib[-2:]))
    for m in range(3, 13):
        modulus = 2**m
        words = {r: pulse_word(r, m) for r in range(1, modulus, 2)}
        full = set(words.values())
        two_primes(m, words)
        if m == 8:
            two_primes(m, words, 73)
        assert len(full) == fib[m+1]
        E = 2**(m-3)
        B = 2*E
        if m <= 10:
            assert rational_cover(B, modulus, words) < full
            assert rational_cover(B+1, modulus, words) == full
        for g in (3, 5, 11, 13):
            assert power_cover(g, E-1, modulus, words) < full
            assert power_cover(g, E, modulus, words) == full
        for k in range(1, m+1):
            groups = {}
            for r, w in words.items():
                groups.setdefault(r % (2**k), set()).add(w)
            assert max(map(len, groups.values())) == fib[m-k+2]
        print(m, len(full), B+1, E, "passed")


    for m in range(13, 17):
        two_primes(m, {r: pulse_word(r, m) for r in range(1, 2**m, 2)})


if __name__ == "__main__":
    run()
