# What an integer can certify

## Five lamps and a wager

Set four switches, each with positions 1 and 2. A lamp lives at each of the sixteen possible addresses. Only five are lit. Call this the pyramid. Four lamps form its base. Which one stands above them? We shall draw it in Chapter 39.

![The addresses 1111, 1112, 1212 and 2121 have score one. Address 2222 has score two.](figures/five37.svg)

The sum of the five squared scores is 8. A friend claims to have found a succession of determinant-one moves that brings this sum below 5. The moves may use any real numbers and may light up all sixteen lamps.

Would you take the wager? Verifying a proposed sequence might be tedious. Rejecting a single bad sequence would still leave every other player free to try again.

In Chapter 36 we found the exact capacity of a particular format. Here we shall settle the wager without finding the capacity. We begin by rearranging the addresses into a square.

## Two digits for a row, two for a column

Let the first two digits choose a row and the last two choose a column. Use the order 11, 12, 21, 22 on both sides. For example, the lamp at 1212 sits on the diagonal in row 12. The lamp at 1112 sits just above that diagonal.

![A four by four upper triangular matrix. The diagonal entries are one, one, one and two, with one extra entry at row 11 and column 12.](figures/board37.svg)

This flattening uses every entry exactly once. The sum of all sixteen squares is still 8. Read the determinant of the board. Everything below the diagonal vanishes, so the product of the diagonal entries gives 2.

Write D(T) for this determinant and S(T) for the squared length. We have two numbers. The first has a chance of surviving the allowed moves. The second is precisely what our friend wants to change.

We must check which row and column operations the four switches actually induce.

## One move appears twice

Mix the two positions of the first switch by a matrix A. Among rows whose second digit is 1, the pair 11 and 21 is mixed by A. Among rows whose second digit is 2, the pair 12 and 22 is mixed by the very same A.

![Each slot mixes two disjoint pairs. The first two slots act on rows and the last two act on columns.](figures/shear37.svg)

Each operation multiplies the determinant by det A. We could put the paired rows next to one another first and undo that permutation afterwards. Its sign would appear twice and cancel. The net factor is (det A)².

We saw this doubled action when we froze one input of matrix multiplication on [page 441 (Chapter 22)](22-columns.md). The table gives the same conclusion for each of our four switches. Every mixing matrix has determinant one.

> D(gT) = D(T) = 2.

This is already enough to exclude a sequence tending to zero. A determinant is continuous and the zero board has determinant zero. But a squared length of 5 is some distance from zero. How much room can a determinant of 2 require?

## Where the integer enters

Imagine losing the original board. A page of calculations survives, recording only that the input was integral and the determinant was nonzero. How much information have we kept?

Every term of a determinant is a signed product of entries. For an integer board the determinant is an integer. The smallest possible magnitude of a nonzero integer is one.

![Integrality fixes a minimum nonzero magnitude. Invariance carries that value through every move. A size estimate converts it to a length bound.](figures/chain37.svg)

The same reasoning works for any polynomial F with integer coefficients. We require that F be invariant under our moves and that F(T) be nonzero. Then

> 1 ≤ |F(T)| = |F(gT)|.

After the first move the entries might involve square roots. We never round them to integers. The only use of integrality was at the beginning, where we knew exactly which numbers were allowed.

To finish the argument we need an upper estimate for the size of F on a short array. Notice the reversal. An upper estimate for the polynomial will give a lower estimate for length.

## How the degree sets the exponent

Suppose every term of F contains d factors of the entries, counting repetitions. Such a polynomial is homogeneous of degree d. Assume d is positive. Suppose also that for every real array X we have

> |F(X)| ≤ C ‖X‖^d

with a fixed positive C. Substitute X = gT. Divide by C, take the positive dth root and square. Every reading obeys the same bound, so its infimum does too.

### Result 37.1    A capacity bound from the degree

> cap(T) ≥ (|F(T)| / C)^(2/d).

![Degrees two, four and six give a linear bound, a square root and a cube root for squared length.](figures/degree37.svg)

For integral inputs and integer coefficients a nonzero value lets us replace |F(T)| by one. If we know the actual magnitude we should keep it. Our determinant has degree four and value two.

The exponent 2/d has two sources. The polynomial scales with degree d and capacity scales with degree two. We have made no assumption that the inequality is sharp or even that we know the best constant.

## A bound available by inspection

Each coordinate of X has magnitude at most ‖X‖. Therefore a product of d coordinates has magnitude at most the dth power of ‖X‖. Multiply by the absolute coefficient of each term and add. The triangle inequality proves that we may take C to be the sum of the absolute coefficients.

For a determinant of size four, each term chooses one position in every row and every column. Here are three of the choices.

![Three permutations of four columns. The chosen entries contribute with signs plus, minus and plus.](figures/terms37.svg)

There are 4 × 3 × 2 × 1 = 24 choices. Each coefficient has magnitude one. We obtain |D(X)| ≤ 24 S(X)². With D(T) = 2 this gives

> cap(T) ≥ √(2/24),      about 0.289.

Our first estimate excludes collapse. It leaves plenty of room below 5. We have treated every selected entry as though it could spend the whole squared length. Four distinct entries cannot all do that.

## Spending the same length four times

Pick any one determinant term. Call its four entries a, b, c and d. Their squares add to at most S. Their product is largest in magnitude, for a fixed sum of squares, when the four magnitudes agree.

> |abcd| ≤ (S/4)².

To see this, bound |ab| by (a² + b²)/2 and do the same for |cd|. Apply the very same two-number inequality to the two resulting averages. The workshop supplies the details.

![The row weights of the opening board are 2, 1, 1 and 4. Their running products finish at eight.](figures/box37.svg)

Adding the new bound over all 24 terms gives |D| ≤ 24(S/4)². For our board this forces S to be at least 4√(2/24), about 1.155.

There is still waste. Every term takes one entry from each of the same four rows. The table records the entire weight of each row. We can put that information to work by remembering what the determinant measures.

## Four rows enclose a volume

Call the four row lengths a, b, c and d. The absolute determinant is their four-dimensional volume. As on [page 775 (Chapter 36)](36-capacity.md), replace each successive edge by the part perpendicular to the preceding edges. This keeps the volume and can only shorten the edges.

Thus |D| ≤ abcd. Here the four squared row lengths add to exactly S. The estimate on the preceding page now applies once to the entire volume.

> |D| ≤ (S/4)²,          S ≥ 4√|D|.

![Three increasingly strong lower bounds for the same squared length, about 0.289, 1.155 and 5.657.](figures/bounds37.svg)

With D = 2 the last bound is 4√2, about 5.657. Our friend cannot win. Even an infinite sequence of moves cannot have a limiting squared length below 5.

The invariant never changed. The improvement came entirely from the geometry of the estimate. The constant in the volume inequality is sharp for the identity board. That fact alone says nothing about whether our particular orbit reaches equality.

## A small remainder can be enough

Suppose the entries are very large integers. To prove that an integer determinant is nonzero, we may need only a single remainder. Compute it modulo a prime. A nonzero answer rules out the integer zero.

For the opening board, reduction leaves the triangular shape intact. We can still multiply the diagonal entries.

![The determinant vanishes modulo two but is two modulo three. The first result is inconclusive.](figures/mod37.svg)

Modulo two we learn that the determinant is even. It might be zero. Modulo three we learn that it is not zero. If this were our only information, |D| ≥ 1 would guarantee capacity at least 4.

### Use both scraps of evidence

An even nonzero integer has magnitude at least two. The two small computations together recover the full guarantee of page 794 without determining the integer itself. For instance, −4 and 8 would also pass both remainder tests.

These tests belong to the original integer board. We never reduce an arbitrary real change of coordinates modulo a prime. The real identity D(gT) = D(T) carries the conclusion for us.

## Look across the cube

Could another invariant improve the answer? Pair each four-digit address with its opposite by exchanging 1 and 2 at all four switches. The sixteen addresses fall into eight pairs. Three are drawn below.

![Each digit of one address is paired with its opposite. The corresponding products in the opening array are two, one and zero.](figures/opposite37.svg)

Multiply the scores at the two ends of each pair. Give the product a plus sign if the first address contains an even number of twos and a minus sign otherwise. Its opposite has the same parity, since the two counts add to four. Either end can supply the sign.

Add the eight signed products, counting each pair once. Call the result H. This is a quadratic polynomial with integer coefficients.

The rule might seem arbitrary. Its signs are the familiar signs of a two by two determinant. We will see them by holding three digits still and letting the fourth vary.

## What the opposite lamps read

List the pairs by starting at the end whose first digit is 1. In our example only two pairs have both ends lit. The extra lamp at 1112 has a dark partner.

![Two positive products contribute two and one. The remaining six products vanish.](figures/pairs37.svg)

The reading is H(T) = 3. The estimate for its magnitude follows immediately from the inequality 2|ab| ≤ a² + b². The eight pairs use every position exactly once. Adding their estimates gives

> 2|H(X)| ≤ S(X).

If H survives all four switches, we will have raised the lower bound from 4√2 to 6. There is a reason the estimate can compete with a four-dimensional volume. No square on the right has been counted twice.

Before carrying that conclusion to the whole orbit we must prove the invariance. Try first to see why multiplying the two positions of a switch by reciprocal factors preserves every product.

## A determinant inside the pair sum

Group the last three digits into opposite pairs. Pick one such pair, say 112 and 221. The two entries beginning with either 1 or 2 and ending in 112 make a column u. The entries ending in 221 make a column v.

Use u(1) and u(2) for the two entries of u. The two opposite products from these columns appear with opposite signs.

![The first-digit signs give u(1)v(2) minus u(2)v(1), the determinant of two columns.](figures/signs37.svg)

The remaining three digits supply one common sign. For the chosen ending 112 there is one occurrence of 2, so the contribution is the negative of

> u(1)v(2) − u(2)v(1).

A move on the first switch multiplies both columns by the same determinant-one matrix. Their determinant stays fixed. There are four pairs of endings, so this proves invariance of the entire sum under the first switch.

Any digit can play the leading role. The sign counts twos without regard to their order. Thus H survives all four switches and every attainable squared length is at least 6.

## Approach from above

A lower bound excludes moves. An upper bound for capacity needs just one move we can actually perform. In each of the first two switches multiply position 1 by t and position 2 by 1/t. Choose t positive with t² = √2.

The four rows acquire factors √2, 1, 1 and 1/√2. Now use the fourth switch. From each column ending in 2 subtract two thirds of its partner ending in 1. This shear has determinant one.

![The transformed board has diagonal entries square root of two, one, one and square root of two. Its extra entries are square root of two over three and minus two thirds.](figures/move37.svg)

The diagonal contributes 2 + 1 + 1 + 2 = 6. The two additional entries contribute 2/9 + 4/9. Our new squared length is 20/3.

Why two thirds? Before the shear the extra entry weighed two. Subtracting a fraction x leaves a contribution 2(1 − x)² there and creates another of size x² in the third row. Minimizing their sum gives the chosen fraction. We are optimizing this particular shear. Other moves remain available.

## An interval is an answer

Every possible squared length is at least 6. One actual squared length is 20/3. The infimum must lie between them.

> 6 ≤ cap(T) ≤ 20/3.

![The segment from six to twenty thirds is highlighted. The determinant bound lies just to its left and the starting weight eight to its right.](figures/interval37.svg)

At the original board we could have saved at most two units. Our two moves have saved four thirds. At most two thirds remain available, even if we allow infinitely many further adjustments.

### Can the determinant alone be sharp here?

To reach the determinant estimate we would need S = 4√2. The pair sum forbids even approaching that value. Equality in a volume estimate for some boards does not make it the exact capacity formula for every board.

The flattening hid a restriction. We have four rows, but an allowed row operation must come from changes on two binary switches. Page 789 showed how a single move repeats. We cannot freely redesign the four rows independently.

## How much does a denominator cost?

Let T now have rational entries. Choose a positive integer q that clears all denominators. Every attainable squared length of qT is q² times the corresponding reading for T, since the allowed transformations are linear.

> cap(qT) = q² cap(T).

![Dividing the original array by two or three scales the determinant to the fourth power and the pair sum to the second power.](figures/rational37.svg)

Suppose an integer polynomial invariant F of degree d obeys the bound for a homogeneous polynomial on page 791 and F(T) is nonzero. Apply the integer argument to qT and divide the resulting bound by q².

> cap(T) ≥ (1/C)^(2/d) / q².

The denominator costs a square whatever the degree of the invariant. Clearing denominators contributes d powers to the polynomial. Converting back to squared length leaves two.

A larger common denominator still works but weakens this guarantee. If we know the actual value of F(T), use it directly. The certificate on page 791 applies to real inputs whenever the value is known.

## Workshop    /    How much is enough?

### 1    Four distinct entries

Starting with 2|ab| ≤ a² + b², prove the four-entry bound on page 793. When can a nonzero product give equality?

### 2    A little more arithmetic

A determinant is divisible by three and has remainder two modulo five. Find the smallest possible absolute value. What lower bound on squared length follows for a four by four flattening of the kind on page 788?

### 3    Reverse one lamp

In the opening board change the score at 2222 from 2 to −2. Recompute D and H. Which lower estimate is now stronger? Explain why the arithmetic uses absolute values.

### 4    A vanishing determinant

Light only 1111 and 2222 with unit scores. Find D, H and S. Use these three readings to determine capacity exactly. What would we have missed by relying solely on the flattening determinant?

## Workshop    /    Tightening the interval

### 5    A vanishing pair sum

Start with a four by four identity board. Reverse the sign of its bottom right entry. Find D and H. Use the starting squared length to finish the capacity calculation.

### 6    The best fraction

Complete the square in 2(1 − x)² + x². Find the minimizing fraction and the saving relative to x = 0. Check D and H on the board after the shear on page 799.

### 7    Two ways to clear a denominator

Take the opening tensor divided by three. Use only integrality after clearing denominators and the estimate 2|H| ≤ S to obtain a lower bound. Then use the actual value of H on the rational tensor. What upper bound follows by scaling our construction?

### 8    Manufacturing a larger integer

A colleague replaces F by 100F to obtain an apparently stronger certificate. Track the constant C as well as the value. Does the bound improve? What if the colleague instead uses F² with the bound obtained by squaring the original estimate?

## Worked solutions    /    How much is enough?

### 1    Four distinct entries

Put u = (a² + b²)/2 and v = (c² + d²)/2. Then |abcd| ≤ uv ≤ ((u + v)/2)². The last expression is the square of the average of all four squares. Equality for a nonzero product requires equal magnitudes in each pair and u = v. All four magnitudes must agree. If S counts other entries as well, they must vanish for equality with (S/4)².

### 2    A little more arithmetic

Zero has the wrong remainder. The next candidates are 3 and −3. The second has remainder two modulo five, so the least magnitude is three. The guarantee is S ≥ 4√3.

### 3    Reverse one lamp

The upper triangular board has D = −2. The opposite products now contribute −2 and 1, so H = −1. The volume estimate gives 4√2 while the pair estimate gives 2. Either orientation of a volume requires room. A negative value can certify a positive lower bound.

### 4    A vanishing determinant

The middle two rows are empty, hence D = 0. The pair sum is 1 and S is 2. Its lower bound 2 is already attained. The determinant by itself would have given only zero as a lower bound.

## Worked solutions    /    Tightening the interval

### 5    A vanishing pair sum

The determinant is −1 and the opposite products cancel, giving H = 0. The volume bound requires S ≥ 4. The four unit magnitudes already give 4. Together with problem 4 this shows why it is useful to keep both tests.

### 6    The best fraction

The expression is 3(x − 2/3)² + 2/3. At x = 2/3 we save 2 − 2/3 = 4/3. The board remains upper triangular with diagonal product 2. The two new off-diagonal positions have dark opposites. The diagonal contributes 2 + 1 to H.

### 7    Two ways to clear a denominator

Clearing with q = 3 gives a nonzero integer pair sum, so the squared length of the cleared tensor is at least 2. Dividing by nine gives 2/9. The actual rational pair sum is 1/3, raising the lower bound to 2/3. Scaling the move on page 799 gives an upper bound of 20/27.

### 8    Manufacturing a larger integer

The estimate for 100F has constant 100C. The quotient |F(T)|/C is unchanged. Squaring gives the square of that quotient and doubles the degree. The new exponent is half the old exponent, giving exactly the original bound. A larger written number alone buys nothing.

## What the certificate leaves undecided

For the pyramid we found a preserved integer, improved the estimate on its size, and then found a different integer that did better still. A legal move supplied the other end of the interval.

One nonzero invariant is enough to exclude collapse. One zero invariant settles very little. The two short examples in the workshop each escape a different test. That observation leaves a more serious question. If an array has positive capacity, must some polynomial invariant detect it?

### Notes and sources    /    Derived here

[43] J.-G. Luque and J.-Y. Thibon, The polynomial invariants of four qubits (2003). For the degree-two and degree-four invariants of four binary slots. The address order, signs and normalization used here are specified on pages 788 and 796. We use real arrays and prove the invariance we need directly.

For the broader connection between capacity and invariant polynomials see reference 41 on [page 695 (Chapter 32)](32-polynomials.md). Our argument uses only the implication from a nonzero invariant of positive degree to positive capacity. It gives no converse and no general bound on the degree needed.

The next difficulty is to find useful invariants systematically. The determinant inside the opposite pairs suggests a place to start. What happens if we take several copies of the same tensor and pair their slots in different ways?
