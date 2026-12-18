# How much of a digit can we spend?

## Six steps for two feet

Give the inspector at two our old board with rows (1,1,0) and (1,7,12). All its areas are even. Can she change the two rows, keeping determinant one, until every entry is even?

![One factor each of two and three in the gcd of the areas.](figures/ledger72x1.svg)

| Window | Area | Twos | Threes |
| --- | --- | --- | --- |
| 12 | 6 | 1 | 1 |
| 13 | 12 | 2 | 1 |
| 23 | 12 | 2 | 1 |

If all entries were even, each area would be divisible by four. Yet each area is fixed. The second foot cannot take the step.

Allow fractions with odd denominators. The objection still stands. Allow limits of such fractions in the ruler at two. Still the same objection. But put two factors of two in every area and something rather pleasing happens.

## Moving a digit across

Consider two rows with one unit entry apiece in separate columns. Multiply the second row by eight. Its one has gone three steps inward at two. Multiply the first row by two and the second by a half.

![Three valuation steps divided between two rows as zero and three, one and two, then two and one.](figures/steps72.svg)

The sizes are now one half and one quarter. Transferring one further step exchanges them. Either way the larger size is one half. Squaring gives a quarter.

Write v_p(x) for the exponent of p, with zero assigned infinite valuation. The size is p^(−v) for valuation v. To minimize the maximum size we must raise the least valuation. That reversal is worth remembering when a denominator appears.

## The inspector’s rules

Take r independent rows M over the p-adic numbers. We may act on the left by any r by r matrix of determinant one over that field. Call the infimum of the squared maximum entry size c_p. Only this row player may move.

Let a be the least valuation of the maximal minors. For integer M it is v_p(δ). If every entry after a move has valuation at least m, every maximal minor has valuation at least rm. These minors are fixed. Consequently

> m ≤ floor(a/r).

The floor rounds down even for a negative argument. If a = −1 and r = 3, at least one entry must have a denominator at p. The next question is whether the worst denominator can be held to a single digit.

## An assistant who must leave

Clear denominators by a common power of p, run Smith elimination over the p-adic integers and restore the scale. At each stage an entry of least valuation divides all remaining entries, so swaps and integral additions suffice to clear its column and row. Remove units by unit scalings.

We obtain U M W diagonal with powers of p and possibly extra zero columns. Both changes and their inverses are integral at p. Correct the determinant of U by a unit on one row. The diagonal valuations still sum to a.

![The row player acts on the left. The temporary column change on the right is removed after balancing.](figures/assist72.svg)

The assistant W was never granted a move. Multiplication by W cannot increase the maximum size, since every new entry is an integral combination. The inverse gives the reverse inequality. We may remove W at the end with no change in the answer.

## Deal out all the steps

Write a = rk + b with 0 ≤ b < r. Give k + 1 steps to b rows and k to the others. The required changes from the diagonal valuations sum to zero. Powers of p with those changes as exponents give a legal diagonal move.

### Result 72.1    The row player

> c_p = p^(−2k).

For an integer board define c∞ as the minimum real squared length divided by r. [Page 1333 (Chapter 69)](69-complement.md) gives V^(2/r). Since V = δ E(R), multiplication gives

> c∞ ∏ c_p = E(R)^(2/r) ∏ p^(2b/r).

Each b belongs to its own prime. The row space R supplies the part that even perfectly divisible steps would leave behind. Every factor on the right is at least one. We have separated a direction from a remainder.

## The same area in another plane

The old board has V = 18 and δ = 6. The height is three. Both remainders are one. For comparison use rows on separate axes with steps one and eighteen.

![Two real minima agree and the local minima at three differ.](figures/ledger72x6.svg)

| Board | Height | c at 2 | c at 3 | Product incl. real |
| --- | --- | --- | --- | --- |
| Old | 3 | 1 | 1 | 18 |
| Axes | 1 | 1 | 1/9 | 2 |

At three the second board has two steps to share. The first board spent the corresponding real size in the tilt of its plane. The inspector cannot transfer that tilt to the two rows.

There is another possibility. Perhaps the paper has a crease and another player is entitled to turn it. We must then find the least possible size of the list of areas itself.

## Give the square back to its players

Return to the three boards of Chapter 36. Put their four signed maximal minors into a square N. Write P = det N and suppose P is nonzero. The board player fixes N. The row and column players act on it by the inverse transposes of their moves, by the complementary-minor rule of Chapter 69.

Apply our two-row calculation to N. One square player alone can raise its least valuation to floor(v_p(P)/2). Even both cannot do better since P is fixed.

Now freeze the square players. The three-board player can share that least valuation of the minors among three rows. We have found the best least entry valuation

> floor(floor(v_p(P)/2)/3) = floor(v_p(P)/6).

Indeed both sides name the largest integer j satisfying 6j ≤ v_p(P). Moves on different slots commute. Every possible play has been considered.

## Six at a time

Let C_p allow all three players. Divide the real capacity by 3 times the cube root of two, as suggested by Chapter 36. The normalized real answer C∞ is |P|^(1/3).

### Result 72.2    Three square boards

Write v_p(P) = 6k + b with 0 ≤ b < 6. For rational boards and P nonzero,

> C_p = p^(−2k),       C∞ ∏ C_p = ∏ p^(b/3).

The product follows by factoring the positive rational |P|. Try the family of [page 1363 (Chapter 71)](71-primitive.md) with v = 1.

![The local cost falls as soon as a complete group of six arrives.](figures/ledger72x8.svg)

| u | Absolute P | Local cost at p | Product |
| --- | --- | --- | --- |
| p⁵ | p⁵ | 1 | cube root of p⁵ |
| p⁶ | p⁶ | 1/p² | 1 |
| p⁷ | p⁷ | 1/p² | cube root of p |

All three desks started primitive. Even so, at the sixth step the players together manage a complete digit.

## Workshop    /    Whole steps

### 1    Negative steps

Divide −7 steps among three rows. Give the best least valuation and the squared maximum size.

### 2    A square

At five take the diagonal entries 1, 25, 625. Give a determinant-one move attaining the best maximum size.

### 3    Changing scale

Multiply a full row board by a nonzero rational t. What changes in the remainders and in the product of [page 1374 (Chapter 72)](72-digits.md)?

### 4    Equality

Characterize the integer full row boards with product one in Result 72.1. Give an example where the Smith steps differ.

## Workshop    /    The crease

### 5    Return to the collectors

For u = v = p on [page 1363 (Chapter 71)](71-primitive.md) compute the three-player product directly from P. Repeat on each terminal tensor. Why can the answers differ?

### 6    Six digits by hand

Use u = p⁶, v = 1. Find diagonal powers on the two square slots and the board slot which bring each of the four scores to valuation at least one. Verify each determinant.

### 7    No solution printed    /    When P vanishes

Treat separately the cases of dependent boards and three independent boards with rank-one normal. Show that the local infimum is zero in each case.

### 8    Investigation    /    More room on the ruler

Suppose steps of size 1/e become available and the original prime still has size 1/p. Repeat the two minimizations for P nonzero. For which e does every rational P lose its remainder?

## Worked solutions    /    Whole steps

### 1    Negative steps

The division is −7 = 3(−3) + 2. Use −3, −2, −2. One size is p³ and the other two are p². The cost is p⁶.

### 2    A square

The valuations are 0, 2, 4. Multiply the rows by 25, 1, 1/25. The three entries are now 25. Their maximum size is 1/25. The determinant has valuation six and rules out a better answer.

### 3    Changing scale

Every maximal minor receives the factor t^r. Thus a changes by r v_p(t) and b stays fixed. The plane is unchanged. At each place the squared cost acquires the squared size of t. These factors multiply to one.

### 4    Equality

The height must be one and every b must vanish. A primitive integral vector of minors of length one has a single signed unit entry. The corresponding columns form a basis and every other column has zero coordinates in it by column replacement. Thus the row plane is coordinate and δ is a perfect rth power. These conditions suffice. Use the diagonal 1,4 for r = 2.

## Worked solutions    /    The crease

### 5    Return to the collectors

The initial absolute determinant is p³ and the product is p. After the row collection it is one and the product is one. After the board collection it is p and the product is p^(1/3). Collection is an integer operation that changes the tensor. A factor removed by a real square or cube root need not have a corresponding root among the legal local moves.

### 6    Six digits by hand

On the rows use exponents −1,1. On the columns use −2,2. The four valuations, listed by boards and then by address, become 3,3,1,−1. The two entries of the first board have met halfway.

On the boards use exponents −2,0,2. They sum to zero, as do both earlier pairs. The resulting four valuations are 1,1,1,1. Every score is p. The normal determinant still has valuation six, so the result is optimal.

## An exact answer that invites a mistake

We have twice answered the inspector by dividing a valuation by a degree and rounding down. For three boards the degree was six. A binary cube carries an invariant of degree four. Try dividing by four.

The two lamps on [page 1258 (interlude after Chapter 63)](63b-places.md) support the guess. So do all the cubes whose two lamps we can find by changing coordinates over the inspector’s field. The last qualification is where the trouble lies.

### Notes and sources    /    Project argument, unrefereed

The local elimination is the valuation-ring version of Chapter 25. The complementary transformation is the signed list of Chapter 36 or the codimension-one case of Chapter 69. All products here have only finitely many nonunit factors. To choose the real unit here, take the reference board with unit invariant in each formula. Its minimum squared length supplies the divisor. The identity rows cost r. Three boards cost 3 times the cube root of two at |P| = 1. The next cube costs two at |Δ| = 1. We need a fresh calculation before using this prescription in another format.

When the ruler cannot see the desired position, should we put more marks on it or give it more directions?
