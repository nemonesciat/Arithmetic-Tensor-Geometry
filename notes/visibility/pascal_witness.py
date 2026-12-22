"""Paper XLVI. Direct finite evolution, no fast-forward formula."""
from itertools import product


def bit(x, i):
    return (x >> i) & 1


def run(x, n, t):
    for _ in range(t):
        x = (x ^ (x << 1)) & ((1 << n) - 1)
    return x


def one(n):
    count = 0
    # blank, or either reading at every time 0 through 2i
    for table in product(*[[None] + list(product(range(2*i+1), (0, 1)))
                           for i in range(n)]):
        seed = 0
        for i, r in enumerate(table):
            if r is not None:
                t, b = r
                seed |= (bit(run(seed, n, t), i) ^ b) << i
        assert all(r is None or bit(run(seed, n, r[0]), i) == r[1]
                   for i, r in enumerate(table))
        count += 1
    print("one-read tables", count)


def pairs(n):
    count = 0
    for x in range(1 << n):
        d = 1
        while d < n:
            a, b = run(x, n, d), run(x, n, 2*d)
            for i in range(min(d, n-d)):
                assert bit(a ^ b, i+d) == bit(x, i)
                count += 1
            d *= 2
    print("paired checks", count)


def schedule():
    count = 0
    for answers in product((None, 0, 1), repeat=5):
        forced = {}
        tests = []
        for s, value in enumerate(answers):
            i = ((s+1) & -(s+1)).bit_length()-1
            d = 4**(s+1)
            j = 3*i+d
            if value is not None:
                if forced.setdefault(i, value) != value:
                    break
            tests.append((j, d//2 if value is None else d, value or 0, 2*d))
        else:
            x = sum(v << (3*i) for i, v in forced.items())
            for j, t, b, u in tests:
                assert t < u <= 2*j
                assert bit(run(x, j+1, t), j) == b
                assert bit(run(x, j+1, u), j) == 0
            count += 1
    print("compatible five-stage records", count)


if __name__ == "__main__":
    one(5)
    pairs(12)
    schedule()
