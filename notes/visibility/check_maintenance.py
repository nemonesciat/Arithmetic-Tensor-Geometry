"""Independent finite checks for Paper LVII. Python 3.10+, no dependencies.
Use the degree-zero circle model (no free exact moves) and enumerate
all admissible states. This does not certify the general cochain theorem.
"""
from itertools import combinations


def cost(x, y):
    return (x ^ y).bit_count()


def check_cycle(d):
    m = d // 2
    mask = (1 << d) - 1

    def observation(x):
        return x ^ (((x << 1) & mask) | (x >> (d - 1)))

    fibres = {}
    for x in range(1 << d):
        fibres.setdefault(observation(x), []).append(x)
    first = (1 << m) - 1
    choices = fibres[observation(first)]
    assert choices == [first, mask ^ first]
    # The first suffix observation identifies the remaining stream.
    assert observation(first ^ 1) != observation(choices[1] ^ (1 << m))
    for x in choices:
        for target in choices:
            prices = {x: cost(0, x)}
            state = target
            for i in range(d):
                if target & (1 << i):
                    state ^= 1 << i
                    prices = {y: min(v + cost(u, y) for u, v in prices.items())
                              for y in fibres[observation(state)]}
            assert min(prices.values()) == d
            assert prices[0] == (d if x == target else 2*d - 2)


def radius(b):
    words = range(8)
    return min(max(min(cost(x, y) for y in centers) for x in words)
               for centers in combinations(words, 2**b))


if __name__ == "__main__":
    for d in range(4, 15, 2):
        check_cycle(d)
    assert [30 + 8 * radius(b) for b in range(4)] == [54, 38, 38, 30]
    print("Checked six cycles and all three-bit codebooks of sizes 1, 2, 4, 8.")
