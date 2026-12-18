# What the smaller minors remember

## The columns arrive in the wrong order

Ask a friend to multiply every matrix Y by the identity on the left. The friend does the arithmetic correctly, then quietly exchanges the two columns of every answer.

Feed in the two test matrices shown below, one at a time. Put their answers side by side as four-entry lists. As in Chapter 22 we read down the first column before starting the second.

![Two inputs put their ones in the first output column. The exchange moves them to the second.](figures/swap24.svg)

Watch just the first two positions of the lists. The correct answers give the two sides of a unit square. After the exchange both sides have become zero in those positions.

The whole operation still has determinant one. Two exchanges of individual coordinates have supplied two minus signs.

Where did the square go?

## Follow one square

Call the four coordinate directions 1, 2, 3 and 4. On this page the symbol 12 means the ordered pair of directions 1 and 2. It has nothing to do with the number twelve.

Our two lists started along 1 and 2. They ended along 3 and 4. Look at their shadows on the two coordinate planes in turn.

![The square disappears from plane 12 and reappears on plane 34.](figures/shadows24.svg)

Let u and v be the two lists after any operation. The signed area in positions i and j is

> u(i) v(j) − u(j) v(i).

Write the two lists as columns. Selecting rows i and j cuts out a little square board. Its determinant is called a minor of order two.

The first shadow has area zero. The second has area one. The square survived intact. We were looking in the wrong plane.

## A board for all six squares

In Chapter 6 we took six shadows of one parallelogram. We can repeat that experiment with each of the six coordinate squares as input.

Write A for the four-by-four board of our operation. In column 12 of a new board record the six shadows made by columns 1 and 2 of A. Continue in the same order for every pair.

![The exchange sends 12 to 34 and reverses 13 and 24. Rows are output pairs.](figures/pairs24.svg)

Read down column 13. Direction 1 goes to 3 and direction 3 goes to 1. The plane stays put, but its two sides arrive in reverse order. Hence the entry −1.

This six-by-six array of minors is the second compound matrix of A. We write C₂(A). The row names tell us where to look. The column names tell us what to send.

## When a single square spreads out

Take X with rows (1, 2) and (2, 6). Let A send Y to XY. Its first and third columns are

> u = (1, 2, 0, 0),     v = (0, 0, 1, 2).

They describe what happens to square 13. A single multiplication has spread its area across four coordinate planes.

![The four mixed shadows are the products of the coordinates of two copies of the first column of X.](figures/mixed24.svg)

For instance, selecting rows 2 and 4 gives a diagonal board with entries 2 and 2. Its determinant is 4. The six readings in order are (0, 1, 2, 2, 4, 0).

The two arrows are perpendicular. Each has length √5, so the area is 5. The six readings recover it another way.

> √(0 + 1 + 4 + 4 + 16 + 0) = 5.

Adding the readings themselves would have given 9. This is the Gram determinant calculation from Chapter 6 applied to these two arrows.

## Send a tilted square

So far we have used coordinate squares. Suppose we know only the six signed areas of a tilted parallelogram. Can we predict its new shadows without reconstructing its sides?

Let U be the four-by-two board of its sides. To find the new shadow in rows 1 and 4, keep just those rows of A. Multiply that two-by-four board by U and take the determinant.

![Each intermediate pair supplies one product in the new area.](figures/routes24.svg)

[Page 470 (Chapter 23)](23-dial.md) lets us choose two intermediate positions at a time. Each choice supplies a minor from the selected rows of A times the corresponding shadow of U.

Sum all six products. This is exactly row 14 of C₂(A) acting on our six readings. Every other row works the same way.

### Two moves

Apply B first and A second. Following each starting square through both moves proves

> C₂(AB) = C₂(A) C₂(B).

## A surviving square at determinant zero

Change just the 6 in X to 4. The two columns of X now lie on one line. The determinant of X is zero and so is the determinant of the four-entry operation A.

Does every square collapse? Try the two starting pairs 12 and 13.

![Pair 12 gives proportional columns. Pair 13 uses separate copies of the surviving line.](figures/survive24.svg)

For 12 the second image is twice the first. For 13 we still have exactly the arrows on page 482. Their area is still 5.

Each output column of XY must lie on the line through (1, 2). We can choose its multiple independently in the two columns. The entire image therefore has dimension two.

Every surviving parallelogram lies in that same plane. Its six shadows can change together only by a common factor. In this case A has rank two and C₂(A) has rank one.

## Count the pairs that survive

A linear map of rank r has r independent output directions. Choose input vectors giving these outputs, then complete the input basis with a basis of the kernel. Start the output basis with those r images.

In these coordinates the first r directions pass through unchanged and all others vanish. A square survives exactly when both its directions pass through.

![Four possible directions give six pairs. The survivors form smaller triangles.](figures/count24.svg)

Why are we free to change bases in a question about minors? By page 483 the area board of an invertible change has an inverse. Just use the area board of the reverse change. Multiplying on either side by an invertible board preserves rank.

### Result 24.1    Rank of the second compound

There are r choices for the first surviving direction and r − 1 for the second. Each unordered pair has been counted twice. Thus

> rank C₂(A) = r(r − 1)/2.

This division counts pairs in the ordinary integers, even when the entries of the board are taken modulo 2.

## The dial revisited

At three quarters the operation from [page 462 (Chapter 23)](23-dial.md) removes the common diagonal part of a matrix. Call this direction I. Three independent directions remain fixed. Name them U, V and D, where U and V are the two off-diagonal units and D has diagonal entries 1 and −1.

![In a basis adapted to the dial, three pairs stay fixed and three acquire the dial factor.](figures/dial24.svg)

Every coordinate parallelogram using I acquires the factor 4t − 3. The other three keep their areas. At the critical setting the area board has rank three, exactly as page 485 predicts.

Now turn the dial to one half. The lost direction returns with a minus sign. The three affected squares return with reversed orientations.

A measurement of unsigned area alone would miss the difference between half strength and full strength on these squares. The signed readings remember it.

## A mistake all the squares miss

Suppose the friend has read our test. This time every entry of the correct answer is negated. We work over the real numbers.

![Reversing both arrows preserves their signed area.](figures/reverse24.svg)

On every selected pair of columns the two minus signs multiply to one. All 36 signed readings agree with the correct ones. The four-dimensional determinant agrees as well.

> C₂(−A) = C₂(A).

Could a more ingenious friend make a different error that escapes every one of these tests?

For the moment assume the correct operation A is invertible. Let B be the proposed answer and suppose the two area boards agree. Undo the correct operation after applying B. Call the resulting map T.

> T = inverse(A) B,          C₂(T) = C₂(I₄) = I₆.

We have reduced the question to a map that leaves every coordinate square with its original six shadows.

## Pin one arrow down

Write u and v for the first two columns of T. Their shadow in rows 1 and 2 is one. Their shadows in rows 1 and 3 and in rows 2 and 3 both vanish.

Read the rows of the two-column board as short arrows. The first two arrows are independent. The third has determinant zero with each of them. The only arrow parallel to both independent directions is zero.

The same argument kills the fourth row. So the first two columns lie in plane 12. Repeating with columns 1 and 3 puts the first column in plane 13 as well.

![Two coordinate planes meet along their shared direction.](figures/intersection24.svg)

Their intersection is precisely line 1. Thus the first column is a multiple of direction 1. Use two planes through each remaining direction to obtain the same conclusion for every column.

The map T is diagonal. We still have to find the four multipliers.

## The last sign

Let the four diagonal multipliers be a, b, c and d. Each pair has product one. In particular

> ab = ac = ad = 1.

Since a is nonzero, b, c and d are equal. Now bc = 1 forces their common value to square to one. Its reciprocal a has that same value.

![The three pairs through the first direction determine relative sizes. One more pair fixes the square.](figures/sign24.svg)

Over the reals T is the identity or its negative. Multiplying back by A proves that B is A or −A. We can settle the sign by checking one entry known to be nonzero.

Over the field with two elements the two signs coincide. In this case agreement on every signed square determines the invertible operation exactly.

### A limit of the proof

We used the inverse of A on page 487. For a rank-one map every square collapses. Many different maps then have the very same area board.

## A prime can erase a volume

Return to X with rows (1, 2) and (2, 6). Its determinant is 2. The operation A on two columns has determinant 4. Reduce every entry modulo 2.

![Two of four coordinate directions survive reduction. Their pair is the only surviving square.](figures/prime24.svg)

The reduced X keeps the top entry of a column and erases the bottom. The operation A keeps positions 1 and 3. Its only surviving coordinate square is 13.

The same answer is already present on page 482. Among the six readings for square 13, only the 1 stays nonzero. Every other input square uses direction 2 or 4 and disappears.

Taking a minor uses only multiplication and subtraction. We can therefore reduce the entries first or take the minor first.

A determinant divisible by 2 tells us some direction was lost. A single odd minor of order two certifies that at least two directions survived.

## An arithmetic record of the loss

An integer board can have many minors of a given size. Take the positive greatest common divisor of their absolute values, using zero if all vanish. Call the result Δ(k) for size k. These numbers are the determinantal divisors.

For our X subtract twice row one from row two. Then subtract twice column one from column two. The result is diagonal with entries 1 and 2. Do this in both copies inside A.

![The diagonal form has entries 1, 2, 1, 2. Minimum powers of two accumulate as more positions are chosen.](figures/divisors24.svg)

Why does the calculation survive these moves? Adding an integer multiple of one row to another changes each affected minor by an integer multiple of another minor, possibly with a sign. If both rows occur, the extra term vanishes. Hence every old common divisor still divides every new minor. Undo the move for the reverse implication. Columns work the same way.

The diagonal board gives Δ₁, Δ₂, Δ₃, Δ₄ equal to 1, 1, 2, 4. The first even answer occurs at size three. No three images remain independent modulo 2. Indeed, three independent columns would have three independent rows in their four-by-three board, giving an odd minor.

## Workshop    /    Which square survived?

### 1    Follow the order

For the exchange on page 481, follow square 14 through one exchange and then a second. Give the sign at each step.

### 2    A spread of shadows

For X on page 482, find the six readings for input square 24. Check the area using both lengths and shadows.

### 3    Three surviving directions

A four-by-four board has a second compound of rank three. Find the rank of the original board. What can you conclude if the second compound has rank zero?

### 4    A second turn of the dial

On page 486 take t = 5/8. Which squares change sign? By what factor does the determinant of the six-by-six area board change from its full-strength value?

## Workshop    /    What can the tests decide?

### 5    The tilted input

Use the X on page 482. The sides of a parallelogram are (1, 0, 1, 0) and (0, 1, 0, 0). Find its new shadow in rows 1 and 4 directly and by summing over intermediate pairs.

### 6    An impostor of rank two

Take the diagonal board with entries 1, 1, 0, 0. Over the reals find a diagonal board with exactly the same signed areas that is neither this board nor its negative.

### 7    A second prime

Replace the 6 in X by 10. Compute all four determinantal divisors of the operation on two columns. Find its rank modulo 2, 3 and 5.

### 8    How much survives?

Two integer boards have diagonal entries (1, 1, 2, 2) and (1, 1, 1, 4), respectively, and zero elsewhere. Compare their determinants, their ranks modulo 2 and their third determinantal divisors. Which measurement distinguishes the two losses?

## Worked solutions    /    1 through 4

### 1    Follow the order

The first exchange sends (1, 4) to (3, 2). Reordering gives square 23 with sign −1. The next exchange sends (2, 3) to (4, 1), again with sign −1. The two signs multiply to one and we are back at 14.

### 2    A spread of shadows

The images are (2, 6, 0, 0) and (0, 0, 2, 6). The readings are (0, 4, 12, 12, 36, 0). The sum of their squares is 1600, giving area 40. Each side has squared length 40 and the sides are perpendicular.

### 3    Three surviving directions

The ranks 0, 1, 2, 3, 4 give pair counts 0, 0, 1, 3, 6. Thus three surviving pairs require rank three. Zero pairs leave rank zero or one.

### 4    A second turn of the dial

The factor 4t − 3 is −1/2. The three pairs through I change sign. The determinant on the six pairs is multiplied by (−1/2)³ = −1/8.

## Worked solutions    /    5 through 8

### 5    The tilted input

The new sides are (1, 2, 1, 2) and (2, 6, 0, 0). Rows 1 and 4 give 1 times 0 minus 2 times 2, or −4. The original nonzero shadows are 12 with value 1 and 23 with value −1. Row 14 of the area board reads 0 from column 12 and 4 from column 23. Thus the sum is also −4.

### 6    An impostor of rank two

Use 2, 1/2, 0, 0. The only nonzero reading is still the one from square 12 to itself. The product of its two factors is one.

### 7    A second prime

The row and column moves on page 491 give 1 and 6 in each copy. The divisors are 1, 1, 6, 36. Modulo 2 or 3 only the two ones survive. Modulo 5 all four survive.

### 8    How much survives?

Both determinants are 4. The ranks modulo 2 are two and three. The first board has triple products 2, 2, 4, 4 and the second has 1, 4, 4, 4. Their greatest common divisors are 2 and 1. The third divisor detects the difference even before we reduce the boards.

## A choice of ruler

There was a small liberty in the proof on page 491. We could subtract twice a row because the multiplier was an integer. What if we had simply divided a row by 2?

Over the rationals the move is reversible. On the integer grid it can move a point off the grid. Even if every entry of that row is even, dividing it may change what survives at the prime 2.

For instance, the diagonal board with entries 1 and 2 has determinant 2. Divide its second row by 2 and the determinant becomes 1. We just restored a direction modulo 2 by changing which moves we allow.

### Notes and sources    /    Classical

[9] Keith Conrad, Exterior Powers. The exterior square of a linear map acts on pairs. Compare the calculation on page 483. The six coordinates use the same order as Chapter 6.

[30] Andrew Putman, The Cauchy–Binet formula. Apply the formula to a selected pair of rows and a selected pair of columns to recover the composition rule.

Which changes of integer coordinates are reversible on the grid itself? And how simple can a board become if we use only those changes?
