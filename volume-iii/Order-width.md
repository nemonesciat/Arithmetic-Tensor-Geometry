# XCIX · Why one extra exponent level matters

[Draft and staircase diagram](../notes/order-width/paper-xcix.pdf) · [Proof map and code](../notes/order-width/) · [Previous lesson](Simultaneous-width.md)

## A sequence for the book

Begin with four places in order. Every forward comparison costs 1 and every backward comparison costs 2. Ask how many positions are needed if all four lists contain the same entries. Compare the first three cut columns with the balancing columns.

| Place | Cut 1 | Cut 2 | Cut 3 | Balance | Balance | Balance |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 2 | 1 | 1 | 2 | 3 |
| 2 | 2 | 1 | 1 | 0 | 2 | 3 |
| 3 | 2 | 3 | 1 | 0 | 1 | 2 |
| 4 | 1 | 2 | 3 | 0 | 1 | 2 |

Read vertically. Each consecutive rise of two needs its own cut. Charge each position its last value minus its first value plus one. The charges are 2, 1, 3, 0, 0, 0. Every charge is nonnegative. Their sum is exactly six because the endpoint totals agree. The third cut accounts for the rise from the first to the last place. This is the extra unit the old lower bound missed.

## Now forbid the 3

A rise of two must go from 0 to 2. Each position covers a rectangle of ordered pairs. The three cut positions require three copies of level 1 in the common inventory by counting crossings. With a total of six places this leaves only three slots for zeroes and twos together. The staircase theorem permits at most three points for loads 1 and 2. Four points require a fourth extreme slot. Seven positions suffice.

The extra symbol 3 allows rises from 1 to 3 alongside rises from 0 to 2. One level serves two purposes. Track the range at 2 separately from the alignment cost at 3. It is possible to save positions while increasing a coefficient bound.

## How to combine the papers

Use XCVII's normalization, XCVIII's reduction and XCIX's two-stage problem. A tropical coordinate witnesses a price when its difference is tight. Once the witnesses are selected the required common histogram is an interval problem. Show the exact order results together. Retain the hub as a different family and the equilateral example as the comparison with symmetry.

Equal sums already force the main lower bound. Equal histograms do more work when the available levels are limited. Neither hypothesis follows merely from equal Shannon entropy. The price measures a specific directed geometry on split tensor frames.
