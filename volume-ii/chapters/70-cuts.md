# Can every cut be wrong?

## Three switches and a sign

Make three boards. Put one unit at the upper left of the first, one at the upper right of the second and one at the lower left of the third. Put a minus one at the lower right of every board.

![The three boards before and after changing the signs at their lower right corners.](figures/signs70.svg)

Make a second stack by turning all three minus signs to plus. Call the stacks Minus and Plus. Each has squared length six.

One of these stacks can be made arbitrarily small. The other cannot have its squared length brought below four.

Before we look for a move, let every switch in turn ask for a complete list of stretches. Let it ask for the integer steps as well. Which inspector will notice the difference?

## The wide cut

Read the four entries in row order. Write s for the common sign. The three rows of the flattened board are

![Each row has its own unit and a common signed entry.](figures/ledger70x2.svg)

| Board | 11 | 12 | 21 | 22 |
| --- | --- | --- | --- | --- |
| First | 1 | 0 | 0 | s |
| Second | 0 | 1 | 0 | s |
| Third | 0 | 0 | 1 | s |

Each row has squared length two. Two different rows have inner product one. Their Gram board is the identity plus the all-ones board.

The arrow (1,1,1) receives four times itself. Any arrow with entries adding to zero stays still. The squared stretches are 4, 1 and 1. The volume is two.

The first three columns supply a unit determinant. Every Smith factor is one. The height of the row space is two by Chapter 67. No step in the calculation needed the sign.

## The narrow cuts

Cut at the row switch. Read the top row of each little board in turn. Do the same for the bottom.

![The two rows of the long board.](figures/ledger70x3.svg)

| Setting | First | Second | Third |
| --- | --- | --- | --- |
| Top | 1, 0 | 0, 1 | 0, 0 |
| Bottom | 0, s | 0, s | 1, s |

Here the inspector can actually see a change. The two squared lengths are two and four, but the overlap is s. The Gram determinant is 8 − s² = 7. Its trace is six. Solve the quadratic with this sum and product.

> Squared stretches = 3 + √2,   3 − √2.

Columns one and five supply the two unit arrows. Both Smith factors are one. The height is √7. Transposing every little board interchanges the second and third boards, so the last binary cut has the same answers.

Keep the signed overlap if you want to remember which stack you saw. The two stretches alone have already lost it.

## Every receipt agrees

There are only three ways to separate one switch from the other two. Reversing a cut transposes the board. Here are the receipts for either stack.

![All the scalar cut data shown are independent of s.](figures/ledger70x4.svg)

| Cut | Smith list | Volume | Height of row space |
| --- | --- | --- | --- |
| Board | 1, 1, 1 | 2 | 2 |
| Row | 1, 1 | √7 | √7 |
| Column | 1, 1 | √7 | √7 |

All the local losses on [page 658 (Chapter 31)](31-measurements.md) are zero. The shares of squared stretch on each cut are identical between stacks. Even the three separate bills of Chapter 68 agree.

Take another copy, then another. On each fixed grouped cut we get pairwise products of stretches. The integer step lists stay primitive because the unit windows survive in tensor products.

If we record only these receipts, repeating the experiment will never settle our wager. What small piece of information did the wide inspector throw away?

## Fold the normal

A vector perpendicular to the three rows on [page 1345 (Chapter 70)](70-cuts.md) must have its first three entries equal to minus s times its last entry. Give the last entry the value −s.

![The two normal lists fold into two square boards with three shared ones and opposite final signs.](figures/fold70.svg)

Our primitive normal has entries (1,1,1,−s). For Minus all four entries are one. For Plus the last entry is negative.

Both missing arrows have length two. Fold each into two rows. One has equal rows. In the other the rows are perpendicular. The determinants are zero and minus two.

### Result 70.1    A pair the scalar cuts cannot separate

The common index is one. Apply [page 1341 (Chapter 69)](69-complement.md) or Chapter 36. The capacities are

> cap(Minus) = 0,       cap(Plus) = 3 · 4^(1/3).

Our second number is about 4.762. The height paid attention to every coordinate. It forgot how the coordinates were to meet again.

## The move that was too easy

From the wide inspector’s side of the desk the repair is simple. Change the sign of the last coordinate of each row of the flattened board. This move is orthogonal. It is also reversible over the integers.

Could the two binary players do that job between them? Give them a little board of four ones. The proposed sign change converts rank one into rank two. Reversible row and column changes preserve rank.

![Two separate switches can turn a product into another product. The single corner sign change breaks that property.](figures/split70.svg)

Allow even arbitrary invertible row and column changes for this test. They still cannot perform that sign change on all boards. And the two capacities already rule out any determinant-one equivalence of the two whole stacks, even if we invite the third player.

The word independent in the definition of capacity has done considerable work.

## Watch Minus fade

We can do better than predict the collapse. On every board add row one to row two, then column one to column two. For Minus the bottom right entry becomes the sum of the four old entries. It vanishes.

![The first three entries of each changed board. The fourth is zero.](figures/ledger70x7.svg)

| Board | 11 | 12 | 21 |
| --- | --- | --- | --- |
| First | 1 | 1 | 1 |
| Second | 0 | 1 | 0 |
| Third | 0 | 0 | 1 |

Subtract the second and third boards from the first. We are left with the three coordinate boards at 11, 12 and 21.

Use the diagonal move with entries t and 1/t on each binary switch. The three surviving entries acquire factors t², 1 and 1. On the board switch use factors 1/t, √t and √t, with t positive.

The final squared length is t² + 2t. We can make the wager end whenever we like by choosing t small enough.

## The fourth entry insists

Repeat the additions on Plus. Each lower right entry is now two. If we subtract the other boards from the first, the new lower right entry of that first board becomes minus two.

Under the attempted escape the two binary switches multiply that entry by 1/t². The board switch charges another 1/t. The entry grows in magnitude like 2/t³.

![At two successive settings the three wanted entries shrink while the uncanceled corner grows.](figures/escape70.svg)

A failed escape on its own tells us very little. The normal determinant has already forbidden every escape. The failed attempt shows us where one of them breaks.

In the original pair all the Smith steps were one. A wedge with primitive entries can fold to a determinant of magnitude two. Could we instead start with a nonprimitive board and remove every spare integer factor before testing?

## Workshop    /    Signed reports

### 1    Read the column switch

Write both rows of the other narrow cut explicitly. Locate a unit minor and check the signed overlap.

### 2    Just one sign

Replace the three lower right entries by a, b and c with each equal to plus or minus one. Find a primitive normal. When is collapse possible?

### 3    How many drawings?

For the eight sign choices of problem 2 show that every displayed scalar receipt in this chapter stays fixed. Count the collapsing stacks.

### 4    A finite escape

How small does t have to be in the construction on [page 1350 (Chapter 70)](70-cuts.md) to bring the squared length below 1/100? Give one rational t making all three slot changes rational too.

## Workshop    /    Who may act?

### 5    A grid of signs

Suppose we wish to multiply the four positions of every two by two board by prescribed signs. Which patterns can be produced using independent diagonal sign changes of rows and columns? Ignore the determinant-one condition here.

### 6    The repeated receipt

For the wide cut of a stack paired with another copy, compute the multiplicities of the squared stretches, the index and the volume. What can the height tell us about the three original corner signs?

### 7    No solution printed    /    The least cost

Construct explicit determinant-one moves attaining the real minimum of Plus. Try equalizing the three Gram directions at the wide cut after inspecting the folded normal.

### 8    Investigation    /    More than signs

Allow arbitrary integral a,b,c in problem 2. How many different absolute normal determinants can occur with all three Gram spectra fixed? Can any one set of spectra admit several distinct positive capacities?

## Worked solutions    /    Signed reports

### 1    Read the column switch

In consecutive pairs the first row is (1,0), (0,0), (0,1). The second is (0,s), (1,s), (0,s). Columns one and three are the unit vectors. The last column contributes the entire overlap s.

### 2    Just one sign

Use (−a,−b,−c,1). Its folded determinant is −a − bc. The unit minor survives. Capacity vanishes precisely when a = −bc.

### 3    How many drawings?

The wide Gram board adds the outer product of (a,b,c) with itself to the identity. Its extra stretch squared in that direction is three above the unit contribution. The narrow overlaps are b and c. Their squares are one. The same unit windows work throughout. Four choices collapse and four survive.

### 4    A finite escape

We need t below √1.01 − 1. Take t = 1/225. Its square root is 1/15 and the cost is 451/50625, below 1/100.

## Worked solutions    /    Who may act?

### 5    A grid of signs

A row sign occurs twice in the product of all four signs, as does each column sign. The product must be positive. Conversely give the first row multiplier one and let the column multipliers reproduce its two desired signs. Choose the other row multiplier to fix the lower left. The last sign is now forced by the product.

### 6    The repeated receipt

Pair the squared stretches 4, 1, 1 with themselves. Sixteen occurs once, four occurs four times and one occurs four times. The product is 4096. Its square root is 64. The unit three-column window paired with itself is a unit nine-column window. The height is therefore 64 for every choice of signs.

The result agrees with Result 67.2. The original logarithm of the height divided by three was (log 2)/3. The new reading is (log 64)/9. The missing signs did not return when we doubled the reading.

## The answer kept by the paper

The two arrows on [page 1348 (Chapter 70)](70-cuts.md) could be laid along one another by an ordinary orthogonal transformation. We needed the crease down the middle of the paper. The crease told us which two entries would be multiplied together and which product would be subtracted.

We have used that crease before. It turned a perpendicular direction into a polynomial invariant in Chapter 36. The distinction survives even when we bring every prime inspector to the desk.

### Notes and sources    /    Project argument, unrefereed

The counterexample concerns the three scalar cut profiles specified on pages 1345–1347. The actual Gram boards can differ. We make no claim about all possible measurements on a cut. The additive reading of Chapter 67 uses a fixed grouping of slots.

Suppose the paper itself comes in packets of p sheets. Can we strip off every common packet? Will the order of unpacking matter?
