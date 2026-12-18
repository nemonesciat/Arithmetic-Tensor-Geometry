# Does the order matter?

## Two ways to collect a three

Write three little boards side by side. A pair of digits names the row and column of a lamp. All lamps omitted from the list are dark.

![Three boards. The top row and the second board both carry a factor of three.](figures/ledger71x1.svg)

| Board | 11 | 12 | 21 | 22 |
| --- | --- | --- | --- | --- |
| First | 3 | 0 | 0 | 1 |
| Second | 0 | 3 | 0 | 0 |
| Third | 0 | 0 | 1 | 0 |

A collector asks for any row whose entries are multiples of three. We give her the top row, across all three boards. She divides it by three. Four ones remain.

A second collector begins afresh. He asks instead for any whole board whose entries are multiples of three. We give him the second. He divides it by three. A three remains on the first board.

Why can he not collect that three as well?

## A factor with nowhere to go

The surviving three shares its row with a one on another board. It shares its column with a one on still another. Even on its own board it has company.

We have overlooked a privilege. The collectors may first add integer multiples of one row to another. Perhaps that will uncover a hidden packet. We ought to look at the minors.

![The three lists of rows each contain a full set of unit pivots after the second collection.](figures/ledger71x2.svg)

| Desk | Positions to read | Determinant |
| --- | --- | --- |
| Rows | second 2, third 1 | 1 |
| Columns | third 2, second 1 | 1 |
| Boards | 22, 12, 21 | 1 |

At the row desk the number following a board names a column. At the column desk it names a row. Each desk has a maximal minor equal to one. No integer change of basis with integer inverse can uncover a common divisor of all those minors.

## Removing a packet without choosing a row

Unfold one slot of size r into r independent integer rows M. Gather every integer point in their rational span. Call this larger lattice the saturation. Choose a basis for it and put the basis rows in U.

> M = A U,       |det A| = δ.

Indeed A records the old rows in the new basis. Its determinant in absolute value is the index. In Smith coordinates the old rows take steps s_i along the first r axes and the new rows take unit steps. The index is the product of the steps.

![Two rows generating a sublattice of index three inside a saturated plane.](figures/packet71.svg)

Choose the orientation so that det A is positive. Fold U back up to a tensor S. We shall say we have saturated this slot. A different basis of the same orientation differs by a determinant-one move.

## The price of the packet

A single row divided by three looked like a very uneven change to a tensor. Separate the equal part from the uneven part. Put h = δ^(1/r). Then A = h g with det g = 1.

### Result 71.1    One collection

> cap(T) = δ^(2/r) cap(S).

The real determinant-one moves after g range through exactly the same group as before. Every surviving entry has been multiplied by h. The length is squared in taking capacity. Taking an infimum preserves this common factor even when the best length is never attained.

![The same index has different costs in two and three directions.](figures/ledger71x4.svg)

| Index | Slot size | Multiplier on squared length |
| --- | --- | --- |
| 3 | 2 | 3 |
| 3 | 3 | cube root of 9 |

The same three bought different amounts of shrinkage. This is already enough to suspect that the two collectors have left different real problems.

## Can another desk undo our work?

Imagine that the row desk is finished. Its maximal minors have gcd one. We now saturate the board desk. Write B for the integer matrix that restores the old boards from the new.

![Columns sharing an address are mixed by the restoring matrix B.](figures/restore71.svg)

Look from the row desk. For each fixed column address the old list of columns is obtained by mixing the new columns with B. Thus the entire old row unfolding is the new one multiplied on the right by an integer matrix.

Expand any old maximal minor by multilinearity. It is an integer sum of new maximal minors. Their gcd divides every old minor and must be one.

The argument works for any other desk. If all slots have full row rank, one visit to each suffices. Rank stays full because each change is invertible over the rationals. The order question survives.

## What the invariant collects

Let F be a homogeneous polynomial of positive degree d with integer coefficients, invariant under the real determinant-one moves. Suppose F(T) is nonzero. In each slot stretch one row by t and a second by its reciprocal.

A monomial acquires a power of t given by the difference of its two row counts. Polynomial equality for every input and every positive t forces that difference to vanish for every monomial with nonzero coefficient. Every row occurs d/r times. In particular r divides d.

> F(T) = δ^(d/r) F(S).

This follows also by taking out the common h on [page 1360 (Chapter 71)](71-primitive.md). Now the remaining factor is a nonzero integer. If |F(X)| ≤ L ‖X‖^d for all X, Chapter 37 gives

> cap(T) ≥ δ^(2/r) L^(−2/d).

We can multiply the successive charges along a collection route. Use the index actually found at each visit.

## Follow the two routes

Replace the two threes on [page 1357 (Chapter 71)](71-primitive.md) by a prime p. More generally put u at the first position and v at the second. In the order 11, 12, 21, 22 a signed normal to the boards is (−v,0,0,uv), up to overall sign. Fold it into a square and take its determinant P.

> |P| = u v²,       cap = 3 (2u v²)^(1/3)

for positive u,v by Chapter 36. Put u = v = p.

![Two complete routes with different terminal determinants.](figures/ledger71x7.svg)

| First desk | Final (u,v) | Charge | Absolute P |
| --- | --- | --- | --- |
| Rows | (1,1) | p | 1 |
| Boards | (p,1) | cube root of p² | p |

The last column is the absolute determinant of the remaining normal. The two terminal tensors cannot be related by determinant-one moves. Even allowing signs cannot reconcile the absolute determinants.

## A check in six places

The invariant P has degree six. A collection of index p at the row desk removes three factors of p from P. The board desk removes two. Start with p³.

![Accounting in the invariant and in the real capacity.](figures/ledger71x8.svg)

| Route | Removed from P | Left in P | Restored capacity |
| --- | --- | --- | --- |
| Rows | p³ | 1 | 3p × cube root of 2 |
| Boards | p² | p | 3p × cube root of 2 |

For the second equality multiply the cube root of p² by the cube root of 2p. The missing factor has returned.

We have now seen a tensor with a prime dividing an invariant although every individual unfolding is primitive. Here primitive means that the maximal minors have gcd one. This is why an attempt to read all arithmetic obstructions from those gcds needs care.

Could the prime inspector use part of the factor still locked in P? We shall have to specify which changes of scale the inspector can make.

## Workshop    /    The collection

### 1    Three indices

For general positive u,v on [page 1363 (Chapter 71)](71-primitive.md) find the three initial indices directly from minors.

### 2    A hidden packet

Use the rows (1,1,0) and (1,7,12). Give a saturation, a restoring matrix and the charge on squared length.

### 3    A zero invariant

Why could the argument on [page 1362 (Chapter 71)](71-primitive.md) fail to give a positive lower bound for three boards with signed normal (1,0,0,0)? Give such boards with primitive board desk.

### 4    The wrong product

Use the example with u = v = 3 to show what goes wrong if we multiply all the initial indices raised to their respective powers d/r. Test divisibility in the invariant itself.

## Workshop    /    Changing the order

### 5    Two prime powers

Take u = p² and v = p³. Collect rows first and then boards. Reverse the order. Give both total capacity multipliers and both final absolute determinants.

### 6    One degree for all

For slots of sizes 2, 3 and 5, what divisibility condition does the row count impose on a nonzero homogeneous invariant? Does this prove existence at the smallest allowed degree?

### 7    No solution printed    /    A different basis

Prove that changing the oriented saturation basis at one visit does not affect the indices at subsequent visits in a fixed order. Allow arbitrary choices of oriented bases at those visits as well.

### 8    Investigation    /    Choosing a route

Build a table for u and v from one through twelve. Mark the routes that extract the greatest charge. Can the board desk win strictly in this family? Find a proof or a counterexample.

## Worked solutions    /    The collection

### 1    Three indices

The row lists have disjoint supports with nonzero scores u,v in one and 1,1 in the other. Their nonzero minors are signed products from opposite lists. The gcd is gcd(u,v). The columns have scores u,1 and 1,v. We can take a unit from each, giving index one. The board minors have absolute values zero, v or uv. The index is v.

### 2    A hidden packet

Subtract the first row from the second and divide the result by six. The new rows (1,1,0) and (0,1,2) have a unit minor. The restoring rows are (1,0) and (1,6). The charge is six.

### 3    A zero invariant

Take the three individual unit boards at 12, 21 and 22. The minor on these columns is one. The normal folds to a singular matrix, so P vanishes. Its remaining integer value need not have absolute value at least one.

### 4    The wrong product

The row desk asks for 3³ and the board desk for 3². Their product 243 does not divide 27. The two desks see some of the same factors.

## Worked solutions    /    Changing the order

### 5    Two prime powers

The row desk removes p² from both u and v. We have (1,p). The board desk takes p from v and we finish at (1,1). The charge is p² times p^(2/3), namely p^(8/3). The final determinant has absolute value one.

In reverse the board desk takes p³ from v and leaves (p²,1). No other desk can collect anything. The charge is p² and the remaining absolute determinant is p². Its cube root compensates for the smaller collection.

### 6    One degree for all

Equal counts require divisibility by each of 2, 3 and 5, hence by 30. They leave many possible coefficients to be tested against row additions. The count proves no existence assertion.

For example, on a single slot of size two the count permits the degree-two monomial xy. Adding the second coordinate to the first changes it. Since it is the only monomial with equal counts of degree two, no nonzero invariant of that degree exists there.

## A three that would not come out

The second collector was right to stop. Every desk could produce a unit minor. Yet a three had survived in a quantity that none of the desks could alter by determinant-one moves.

We could still measure its contribution to real capacity. There it produced a cube root. Put the same question to the inspector at three and we shall encounter a small difficulty with the ruler.

### Notes and sources    /    Project argument, unrefereed

Saturation here always takes place in the rational row span with the ambient integer lattice fixed. Chapter 25 supplied the Smith steps. The capacity identity uses homogeneity and the group action. The invariant estimate uses Chapter 37, [page 791 (Chapter 37)](37-certificates.md). The order example uses the signed normal formula of Chapter 36.

If a volume contains a single factor of three and we must distribute it equally over three directions, how much can each direction actually receive?
