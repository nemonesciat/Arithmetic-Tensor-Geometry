"""Exact finite certificates for Paper XVIII section 14. No floating point."""
from heapq import heappush, heappop
from resources import pulse_word


def directed(m, primes):
    n = 1 << m
    heap, best = [(1, 1)], {}
    while heap:
        cost, a = heappop(heap)
        if a in best:
            continue
        best[a] = cost
        for g in primes:
            if a*g % n not in best:
                heappush(heap, (cost*abs(g), a*g % n))
    return best


def cover(m, primes):
    n = 1 << m
    best = directed(m, primes)
    assert len(best) == n//4
    prices = {}
    for a, p in best.items():
        for b, q in best.items():
            r = a*pow(b, -1, n) % n
            h = max(p, q)
            for s in (r, n-r):
                prices[s] = min(prices.get(s, h), h)
    assert len(prices) == n//2
    words = {}
    for r, h in prices.items():
        w = pulse_word(r, m)
        words[w] = min(words.get(w, h), h)
    return max(words.values()), max(prices.values())


if __name__ == "__main__":
    for m in range(3, 12):
        a = cover(m, (-3,))
        assert a == (3**(2**(m-3)),)*2
        out = []
        for g in [(-3, 5), (-3, 5, -7), (-3, 5, -7, -11)]:
            w, u = cover(m, g)
            assert w <= u and w <= a[0] and u <= a[1]
            a = w, u
            out.append(a)
        print(m, out)
