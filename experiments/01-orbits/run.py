"""Rebuild the binary Strassen orbit by feeding matrix units into the algorithm."""
import argparse
import csv
from collections import Counter
from itertools import product
from pathlib import Path

# Each matrix is an integer. The low four bits are top left, top right,
# bottom left, bottom right. Print in that order, so the identity reads 1001.
UNITS = (1, 2, 4, 8)
I = 9


def bits(m):
    return tuple(int(bool(m & unit)) for unit in UNITS)


def show(m):
    return ''.join(map(str, bits(m)))


def pack(values):
    return sum((v % 2) << i for i, v in enumerate(values))


def multiply(x, y):
    a, b, c, d = bits(x)
    e, f, g, h = bits(y)
    return pack((a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


# Discover the invertible matrices by trying both inverse equations.
INVERSE = {x: y for x, y in product(range(16), repeat=2)
           if multiply(x, y) == I == multiply(y, x)}


def left(x):
    a, b, c, d = bits(x)
    return a^d, c^d, a, d, a^b, c^a, b^d


def right(y):
    e, f, g, h = bits(y)
    return e^h, e, f^h, g^e, h, e^f, g^h


def assemble(products):
    p, q, r, s, t, u, v = products
    return pack((p^s^t^v, r^t, q^s, p^q^r^u))


def readings(function):
    # A linear form is determined by its values on the four matrix units.
    return tuple(pack(row) for row in zip(*(function(x) for x in UNITS)))


def recipe(a, b, c):
    # Route X and Y into the original recipe, then bring the output back.
    lhs = readings(lambda x: left(multiply(multiply(INVERSE[a], x), b)))
    rhs = readings(lambda y: right(multiply(multiply(INVERSE[b], y), c)))
    outputs = []
    for j in range(7):
        column = assemble([i == j for i in range(7)])
        outputs.append(multiply(multiply(a, column), INVERSE[c]))
    return tuple(zip(lhs, rhs, outputs))


def evaluate(rows, x, y):
    result = 0
    for l, r, out in rows:
        if (l & x).bit_count() % 2 and (r & y).bit_count() % 2:
            result ^= out
    return result


def verify(rows, truth):
    for x, y, expected in truth:
        got = evaluate(rows, x, y)
        if got != expected:
            raise ValueError(f'X={show(x)}, Y={show(y)}: {show(got)} != {show(expected)}')


def cost(rows):
    # Count each sum separately, including the four output accumulations.
    lhs = sum(max(0, l.bit_count()-1) for l, _, _ in rows)
    rhs = sum(max(0, r.bit_count()-1) for _, r, _ in rows)
    out = sum(max(0, sum(bool(w & unit) for _, _, w in rows)-1) for unit in UNITS)
    return lhs, rhs, out


def census():
    truth = [(x, y, multiply(x, y)) for x, y in product(range(16), repeat=2)]
    base = sorted(recipe(I, I, I))
    ordered, ids, sizes, costs, records = set(), {}, Counter(), Counter(), []
    for a, b, c in product(sorted(INVERSE), repeat=3):
        rows = recipe(a, b, c)
        verify(rows, truth)
        key = tuple(sorted(rows))  # Preserve multiplicity.
        if (list(key) == base) != (a == b == c):
            raise ValueError('Unexpected stabilizer element or missing diagonal element')
        if len(set(rows)) != 7:
            raise ValueError('Repeated product')
        ordered.add(rows)
        charges = cost(rows)
        if key not in ids:
            ids[key] = len(ids)+1
            costs[sum(charges)] += 1
        sizes[ids[key]] += 1
        records.append([show(a), show(b), show(c), ids[key], *charges, sum(charges),
                        *['/'.join(map(show, t)) for t in rows]])
    if (len(INVERSE), len(ordered), len(ids), set(sizes.values()), costs) != (
            6, 216, 36, {6}, {18: 4, 22: 24, 24: 8}):
        raise ValueError('Census differs from Chapter 29')
    return records, costs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, help='Write the full census to this path')
    args = parser.parse_args()
    rows, costs = census()
    print(f'{len(rows)} ordered recipes, {len(rows)*256:,} matrix pairs checked across recipes')
    print(f'{sum(costs.values())} collections, 6 changes per collection')
    for n, count in sorted(costs.items()):
        print(f'{n} direct additions: {count} collections')
    if args.csv:
        with args.csv.open('w', encoding='utf8', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['A','B','C','collection','left','right','output','total',
                             *[f'term{i}' for i in range(1,8)]])
            writer.writerows(rows)


if __name__ == '__main__':
    main()
