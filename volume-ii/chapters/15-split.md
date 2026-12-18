# Two ways to be wrong

## The lamp that reads three

The desired score is zero. The dial reads 3. One inspector will forgive an error of size at most 1. A second will forgive any integer multiple of 4.

Neither will take the 3. Yet between them they can account for it exactly.

![The reading three lies one unit to the left of four. The two signed steps are four and minus one.](figures/walk15.svg)

The second inspector takes 4. The first takes the step back from 4 to 3. We have split a single discrepancy into two signed pieces.

> 3 = -1 + 4.

Now put the same reading on a second lamp. Each lamp has an explanation. Can both explanations fit inside one ordinary allowance of 1?

The answer depends on what the first inspector does with the two steps. Throughout this chapter the inspector lays them at right angles and measures the length of the resulting arrow.

## A circle misses the grid

The two readings give the point (3,3). The second inspector can choose any point whose two coordinates are multiples of 4. The nearest such point is (4,4).

![In the plane a circle of radius one centered at three three misses the lattice. The shortest segment to four four has length square root of two.](figures/miss15.svg)

The step back is (-1,-1). Its squared length is 2. An ordinary allowance of 1 falls short. An allowance of √2 works exactly.

Why can no other choice do better? In each coordinate the distance from 3 to a multiple of 4 is at least 1. This already forces the sum of the two squares to be at least 2. The point (4,4) attains both coordinate minima together.

That last observation lets us solve the same problem for an array with a million addresses.

## State the agreement

Let T be a desired integer array and A an integer array of proposed scores, with the same addresses. Put E = A - T. Choose a positive integer m and an ordinary allowance R ≥ 0.

We accept the proposal if there are integer arrays U and V with

> E = U + V          ‖U‖ ≤ R,

and every entry of V divisible by m. The length is the Frobenius norm. Either piece may be zero.

For m = 2^k, k a positive integer, the divisibility condition is exactly M₂(V) ≤ 1/2^k. This connects the rule to page 20. For m = 12 we could instead require divisibility by 4 and by 3 on that same piece V.

### What is free to vary?

For now A is fixed. We may choose the split independently at each address. There is no rank restriction on U or V. Later we shall ask how few pure terms can produce an acceptable A. That is a second optimization problem.

The integer requirement matters. Near the end of the chapter we shall see what goes wrong if we simply drop it.

## How far to the nearest multiple?

Write an integer e as mq + r with 0 ≤ r < m. The two multiples on either side of it are mq and m(q + 1). When r = 0 we are already at a multiple.

![Between eight and twelve the distances of eleven to the two ends are three and one.](figures/nearest15.svg)

The two possible signed steps from these centers to e are r and r - m. More distant centers offer no improvement. Write d(e) for the least possible absolute step, keeping m fixed.

> d(e) = min(r, m - r).

For e = 11 and m = 4, the ordinary remainder is 3. The shorter step is -1. For e = -5 we have -5 = 4(-2) + 3. Again the shorter step is -1, now from -4.

### Halfway

When m is even and r = m/2, either sign works. The score 2 sits equally far from 0 and 4. Once the length is settled, the split can still have choices.

## The exact cost of a split

For a fixed modulus m write C(E) for the least ordinary length of U in a split E = U + V. The letter C here denotes a cost. On page 283 it denoted a particular two-piece construction.

List the entries of E as e₁, e₂ and so on. For every choice of V the absolute value of each ordinary step is at least its own d(e). Squaring and adding gives a lower bound.

> C(E)² ≥ d(e₁)² + d(e₂)² + · · · .

Choose a nearest multiple at each address and put those multiples in V. The choices fit together because every array of multiples is allowed. Each step now attains its lower bound.

### Result 15.1    Squared distance to the nearest grid point

> C(E)² = d(e₁)² + d(e₂)² + · · · .

The proposal passes precisely when this sum is at most R². This is a decision we can make with integers whenever R² is an integer.

The geometry is distance to a rectangular grid. If a later problem requires the centers to satisfy an additional relation, these coordinate choices may cease to fit together. The lower bound will still hold.

## One board, four best splits

Take m = 4. Here is an error board, one possible array of centers, and the ordinary steps left over.

![The error board has rows 3,6 and minus 5,2. Subtracting centers 4,4 and minus 4,0 leaves minus 1,2 and minus 1,2.](figures/board15.svg)

Check the lower left corner carefully. The step from -4 to -5 is -1. At the upper right, 6 sits halfway between 4 and 8. The lower right entry also has two nearest choices.

The squared cost is 1 + 4 + 1 + 4 = 10. The two ties occur at separate addresses. Either can be resolved without affecting the other, giving four optimal splits.

### A quick count for modulus four

An odd integer costs one squared unit. A number congruent to 2 modulo 4 costs four. A multiple of 4 costs zero. Thus a large board can be priced just by counting two kinds of entries.

The positions of those entries will matter again as soon as we ask what kind of tensor could have produced them.

## What survives a change of representative?

Replace any entry of E by that entry plus a multiple of m. The nearest centers move by the same amount. Every possible ordinary step survives, including its sign.

![Four positions in a repeating pattern of distances zero, one, two and one.](figures/period15.svg)

For example, the costs of 3, 7 and 11 are all 1 at modulus 4. We can keep just a remainder at every address. Arrays with identical remainders form a residue class.

The cost is zero exactly on the class of the zero array. It is unchanged by reversing every sign. It also obeys a triangle inequality.

> C(E + F) ≤ C(E) + C(F).

Indeed, add optimal splits. The centers add to another array of multiples. The ordinary parts add with length at most the sum of their lengths. The best split of the sum can only be cheaper or equal.

Consequently C(A - T) measures distance between residue classes. Two different integer arrays can be at distance zero when their remainders agree.

## A cheaper device

Return to the five lamps of page 253. The target D has five ones, one at each matching triple. Set m = 4 and R = 1. How many pure terms are needed if the device only has to pass the split test?

Keep the first four unit products and omit the fifth. This leaves exactly one error of -1. It fits the allowance.

![Five selected columns of the target form the identity. The proposal omits the last diagonal entry.](figures/omit15.svg)

Could three terms suffice? They might put huge multiples of 4 all over the board. The Euclidean length of the proposal itself is unrestricted.

### Look only at parity

Every center is even. Any odd discrepancy therefore requires an odd ordinary step, costing at least one squared unit. Our allowance permits at most one odd discrepancy in the entire array.

We know nothing yet about its position. Fortunately we can afford to lose a whole question.

## Four replies survive

Ask the five matching questions of page 256. These select a five-by-five board from A. Its target is the identity. At most one selected entry can have the wrong parity.

Discard the column containing that entry and the row with the same index as the discarded column. If there is no bad entry, discard the last column and last row.

![A parity error in row two column four is removed with column four. Removing row four leaves matching row and column labels.](figures/minor15.svg)

The remaining four-by-four board agrees with the identity modulo 2. Its determinant is odd. In the determinant expansion the diagonal product is odd, while every other product uses an even off-diagonal entry.

An odd integer cannot be zero. Thus these four columns are independent even over the real numbers. Each pure term supplies only multiples of a single first list. At least four terms are required.

The four-term construction on page 324 is optimal. We never had to reduce the individual lists modulo 2. Only the final scores had to be integers.

## A price for each missing lamp

Replace five by N labels. Keep an even modulus and require integer scores. Suppose a sum of r pure terms is accepted with ordinary allowance R.

Let b be the number of columns of the selected N-by-N board containing at least one parity error. Each such column consumes at least one squared unit. Thus b ≤ R².

Deleting those columns and the rows with the same labels leaves an identity modulo 2 of size N - b. The argument on page 325 gives r ≥ N - b. When no columns remain this just says r ≥ 0.

Conversely, each omitted diagonal term costs one squared unit. We can omit as many as the allowance permits, up to all N.

> Least number of terms = max(0, N - floor(R²)).

Here floor means the greatest integer no larger than its argument. The empty sum produces the zero array.

The proof works for real lists with integer final scores. The achieving lists even have integer entries. This is an exact answer for the diagonal target under the stated rules. A general target need not offer independent questions of this kind.

## The split workshop

### 1    A negative remainder

Use modulus 8. Find the nearest centers and signed steps for -13, -12 and -11. Treat the three readings as one array. What is its cost? How many best splits are there?

### 2    One more lamp

At modulus 4 an array has seven odd errors and two errors congruent to 2. All other entries are multiples of 4. Can allowance 4 absorb one more odd error at a fresh address? What about one more error congruent to 2 instead?

### 3    A distant neighbor

At modulus 6 find the distance between the residue classes of (100,1) and (4,6). Give a different representative of the first class that displays the distance directly.

### 4    Two prime tests

Every center must be divisible by 4 and by 3. Find the least ordinary cost for (11,14,-6). Explain why using a different center for each prime would answer another question.

## Test the assumptions

### 5    A lamp count

There are 25 labels in the grouped game on page 263. Require integer scores, modulus 8 and allowance 5/2. Determine the least number of terms. How large must the allowance be to save a seventh term?

### 6    An odd modulus

Does the formula on page 326 survive at modulus 9? Find a prime that can replace 2. Explain why a wrong residue still costs at least one squared unit. How far can you generalize?

### 7    Coupled centers

The two errors are (3,-3). Both centers must now equal the same multiple of 4. Find the new cost by expanding (3 - 4k)² + (-3 - 4k)². Compare with the unrestricted choice.

### 8    A vanishing price

Remove the integrality requirement on the pieces. Let the center be any rational number of 2-adic size at most 1/4. For the reading 3 consider centers 12n/(4n + 1) for positive integers n. Show that the ordinary cost can approach zero. Is zero attained?

## Worked solutions    /    1 through 4

### 1    A negative remainder

The centers for -13 and -11 are -16 and -8. The signed steps are 3 and -3. For -12 choose either -16 or -8, giving 4 or -4. The squared cost is 9 + 16 + 9 = 34. There are two optimal splits.

### 2    One more lamp

The board already costs 7 + 2 x 4 = 15 squared units. The allowance supplies 16. An extra odd error fits exactly. An extra error congruent to 2 brings the total to 19 and fails.

### 3    A distant neighbor

The difference (96,-5) has nearest center (96,-6), leaving (0,1). The distance is 1. Subtract (96,-6) from (100,1) to obtain (4,7), one unit above (4,6).

### 4    Two prime tests

A common center must be a multiple of 12. Nearest centers include (12,12,0), leaving (-1,2,-6). The cost is √41. The last center may also be -12. With independent inspections even a reading such as 4 can have different nearest centers, namely 4 for the first test and 3 for the second. Neither choice passes both divisibility tests.

## Worked solutions    /    5 through 8

### 5    A lamp count

The squared allowance is 25/4, so six terms may be omitted. The minimum is 19. A seventh omission requires allowance at least √7, and that value works.

### 6    An odd modulus

Every multiple of 9 vanishes modulo 3. A wrong residue modulo 3 forces a nonzero integer ordinary step. Its square is at least 1. The retained determinant equals 1 modulo 3, hence is nonzero. Every integer m greater than 1 has a prime divisor, and the same argument works with any such divisor. At m = 1 the zero device passes for free.

### 7    Coupled centers

The sum of squares is 18 + 32k². Its minimum is 18 at k = 0. The cost is √18. Independent centers (4,-4) would give √2. The lower bound from separate rounding survives, but the required pair of centers is forbidden.

### 8    A vanishing price

The denominator is odd and 12n is divisible by 4. Each center passes. The step is 3/(4n + 1), positive and tending to zero. To attain zero we would need the center 3 itself. Its 2-adic size is 1. We have another infimum without a minimum, this time caused by changing the allowed arithmetic.

## What made the proof work?

In the five-lamp problem we used three facts. A wrong parity forced a nonzero ordinary step. A nonzero integer step had size at least 1. Finally, the squared lengths of the steps added.

The determinant cared about the first fact. The integer grid supplied the second. Where did the third come from?

![Four unit steps cost four under a sum, two under Euclidean length and one under a maximum.](figures/compare15.svg)

All three measurements see exactly the same four errors. If the allowance is 2, the sum rejects them, Euclidean length accepts them at equality and the maximum has room to spare.

Before repeating a construction we should understand which part of its price we have chosen ourselves.

### Notes and sources    /    Classical

[3] Arithmetic tensor geometry, introduction. Compare the use of two error allowances with the integer model on page 319. We imposed an unrestricted grid of centers and studied a diagonal target. The proofs here concern that model alone.
