"""Recover the two-round table and certify the rank-four slice symbolically."""
import argparse
import csv
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from pathlib import Path

# Four times the output multiplier, followed by the linear form, page 636.
# Both inputs use the displayed form. The output vector uses it once more.
ROWS = (
    ( 2, ( 1,  0,  0,  1)),
    ( 2, (-1,  0,  0,  1)),
    (-4, ( 0,  0,  0,  1)),
    ( 1, ( 1,  1,  1,  0)),
    (-1, ( 1,  1, -1,  0)),
    (-1, ( 1, -1,  1,  0)),
    ( 1, ( 1, -1, -1,  0)),
)
LETTERS = 'abcd'
UNITS = tuple(tuple(int(i == j) for j in range(4)) for i in range(4))


def target():
    # Enumerate winners rather than reading the answer from a cubic.
    wins = Counter()
    for first, second in product(range(3), repeat=2):
        address = [0, 0, 0]
        address[first] += 1
        address[second] += 2
        wins[tuple(address)] += 1
    return wins


def dot(v, x):
    return sum(a*b for a, b in zip(v, x))


def contributions(rows, x, y):
    for weight, v in rows:
        factor = Q(weight, 4)*dot(v, x)*dot(v, y)
        yield tuple(factor*entry for entry in v)


def evaluate(rows, x, y):
    return tuple(map(sum, zip(*contributions(rows, x, y))))


def ledger(rows):
    wins = target()
    records = []
    for i, j in product(range(4), repeat=2):
        terms = list(contributions(rows, UNITS[i], UNITS[j]))
        for k, column in enumerate(zip(*terms)):
            name = LETTERS[i]+LETTERS[j]+LETTERS[k]
            result = sum(column)
            expected = wins[i,j,k]
            if result != expected:
                raise ValueError(f'{name}: {result} != {expected}')
            records.append([name, expected, *column, result])
    return records


def determinant():
    # Each board entry is zero or a single variable. Expand the determinant
    # over permutations, collecting like monomials with their signs.
    wins = target()
    board = []
    for j in range(4):
        row = []
        for k in range(4):
            terms = [LETTERS[i] for i in range(4) if wins[i,j,k]]
            if len(terms) > 1:
                raise ValueError('Expected at most one possible first player label')
            row.append(terms[0] if terms else '0')
        board.append(''.join(row))
    coeff = Counter()
    for perm in permutations(range(4)):
        factors = [board[j][perm[j]] for j in range(4)]
        if '0' in factors:
            continue
        inversions = sum(x > y for i,x in enumerate(perm) for y in perm[i+1:])
        coeff[''.join(sorted(factors))] += (-1)**inversions
    return board, {m:c for m,c in coeff.items() if c}


def verify():
    records = ledger(ROWS)
    board, poly = determinant()
    if board[0] != 'dcba' or poly != {'aaaa': 1}:
        raise ValueError(f'Unexpected board or determinant: {board}, {poly}')
    readings = [dot(v, (1,-1,0,-1)) for _,v in ROWS]
    if readings != [0,-2,-1,0,0,2,2]:
        raise ValueError(f'Unexpected workshop readings: {readings}')
    return records, board, readings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', type=Path, help='Write the signed contributions to this path')
    args = parser.parse_args()
    records, board, readings = verify()
    print(f'{len(records)} coefficients match, {sum(r[1] for r in records)} winning addresses')
    print('Weighted board rows:', ', '.join(board))
    print('Exact determinant polynomial: a^4')
    print('First readings at (1,-1,0,-1):', readings)
    print('Seven products suffice. See README.md for the lower-bound proof.')
    if args.csv:
        with args.csv.open('w', encoding='utf8', newline='') as f:
            writer = csv.writer(f, lineterminator='\n')
            writer.writerow(['address','expected',*[f'row{i}' for i in range(1,8)],'total'])
            writer.writerows(records)


if __name__ == '__main__':
    main()
