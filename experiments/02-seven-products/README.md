# 02 · Nine addresses, seven products

Volume II, Chapter 30, pages 632–642. Run `python run.py` here. Inspect [ledger.csv](ledger.csv) for every signed contribution.

## Predict

Three players play two rounds. Exactly one player wins each round. Label each player a for no wins, b for the first only, c for the second only and d for both. There are three choices of winner per round, giving nine winning addresses among 64 possibilities. For instance bca means players one and two won in that order.

For one round this is the three-entry tensor W. For two rounds we group both switches of each player together. Can seven products really reproduce all nine ones while leaving the other 55 addresses dark?

## Derive the recipe

Give each slot the same four weights a, b, c, d. The target cubic is 3a²d + 6abc. The coefficient 3 counts the placements of d. The coefficient 6 counts the permutations of abc. Symmetry makes each ordered score recoverable by dividing by its multiplicity.

The first part equals ((d+a)³ + (d−a)³)/2 − d³. The second is the average of st(a+sb+tc)³ over s,t each equal to ±1. Opposite signs cancel every monomial unless b and c both occur an odd number of times. This leaves abc with coefficient six.

Each weighted cube supplies one row. For inputs x and y, multiply the readings v·x and v·y, then send that product to the output vector λv.

| Row | v in order a,b,c,d | λ |
|---|---|---:|
| 1 | (1,0,0,1) | 1/2 |
| 2 | (−1,0,0,1) | 1/2 |
| 3 | (0,0,0,1) | −1 |
| 4 | (1,1,1,0) | 1/4 |
| 5 | (1,1,−1,0) | −1/4 |
| 6 | (1,−1,1,0) | −1/4 |
| 7 | (1,−1,−1,0) | 1/4 |

The script stores 4λ as an integer and uses exact fractions. It calculates the target independently from the winners. At address ijk it adds λvᵢvⱼvₖ across the seven rows. Every entry agrees. This proves the identity for arbitrary input lists by bilinearity. The construction works over the rationals and reals. The fractions prohibit using the same formula over the binary field of Experiment 01.

## Why six products cannot work

Fix the first slot at (a,b,c,d). The other two slots now form the board below. Each entry tells which first label would complete a winning address.

| | a | b | c | d |
|---|---|---|---|---|
| **a** | d | c | b | a |
| **b** | c | 0 | a | 0 |
| **c** | b | a | 0 | 0 |
| **d** | a | 0 | 0 | 0 |

Reversing the columns takes six swaps of adjacent columns and gives an upper triangular matrix with a down its diagonal. The determinant is a⁴. The program independently expands all 24 permutation terms symbolically.

Consider **any** decomposition into pure terms. Restrict its first readings to a = 0. They must detect every nonzero triple (b,c,d), since otherwise the entire board would vanish while its first row still contained a nonzero entry. These readings therefore have rank three. Select three independent ones.

Restore a = 1. Solve the three linear equations in b,c,d that set those readings to zero. Their coefficient matrix is invertible, so the solution exists. Three terms are now silent. The board still has determinant one and rank four. Each surviving term contributes at most one rank-one matrix, so at least four others are required. That proves a lower bound of seven, even for asymmetric recipes.

The lower bound uses this argument. Checking the seven displayed rows alone establishes only the upper bound. Counted products are between input-dependent readings. Constants, additions and elapsed time have different costs.

## Try a falsification

At aaa, the seven contributions are 1/2, −1/2, 0, 1/4, −1/4, −1/4, 1/4. Flip the fifth multiplier. A forbidden entry lights up with score 1/2. At bca four quarters add to one. Find a different winning address where only two rows contribute.

Source: [Yu, Chitambar, Guo and Duan, The Tensor Rank of the Tripartite State W to n Copies](https://arxiv.org/abs/0910.0986). The two-copy result concerns the grouped product. The polynomial path and interpolation of Chapter 30 give a different bound, twelve terms for two copies.
