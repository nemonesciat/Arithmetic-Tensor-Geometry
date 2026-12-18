# What polynomials remember

## A square that cannot disappear

Press the sides of a unit square inward until its width is half what it was. This time the frame must enclose exactly one unit of area. How tall must it become?

![Three rectangles on the same scale have width and height one and one, one half and two, one quarter and four. Each has area one.](figures/press32.svg)

Halve the width again. The height doubles again. If we wanted to hide the frame inside a small box, the second squeeze has made our problem worse.

On [page 632 (Chapter 30)](30-boundary.md) we could shrink every entry of any tensor simply by multiplying one whole slot by a small positive number. Now require each change of coordinates to have determinant one. A squeeze in one direction must be paid for somewhere else.

Can a tensor still disappear? The drawing suggests a reason for saying no. The three lamps of Chapter 30 will give a reason for saying yes. We need a way to decide which answer belongs to which tensor.

## A rule for the moves

Work over the real numbers. Write e = (1, 0) and f = (0, 1). A two by two matrix of determinant one preserves signed area. Its inverse also has determinant one, and the product of two such matrices has determinant one.

These matrices form the special linear group, written SL(2, R). Here R stands for the real numbers. In three slots we choose three members independently. Call this group G.

![Three separate coordinate planes undergo a shear, a reciprocal stretch and a quarter turn. Each image encloses unit area.](figures/moves32.svg)

A triple g = (A, B, C) sends a pure term xyz to the term with lists Ax, By and Cz. Extend by addition as on [page 626 (Chapter 30)](30-boundary.md). Write gT for the result on an array T.

We impose the area condition on each of the three planes. The drawing of eight entries as corners of a cube is an address system. Its apparent volume on the page has no role in the rule.

All limits in this chapter are ordinary entrywise limits over the reals.

## An invariant with a formula

A polynomial in the entries is a sum of terms built from constants and products of entries, allowing repetitions. It is a polynomial invariant for a group when its value is unchanged by every allowed move.

Start with a two-slot board M. Changing the first slot by A multiplies M on the left by A. Changing the second slot by B multiplies M on the right by the transpose of B. A matrix and its transpose have the same determinant.

> det A × det M × det B = det M.

![Two boards of determinant one have unequal entry lengths. A third board has determinant two.](figures/det32.svg)

Every polynomial is continuous. Along a sequence of transformed boards the determinant keeps its original value. The limiting board must have that value too. Two boards with unequal determinants therefore have disjoint orbit closures.

### Try the converse at zero

A singular two by two board has rank at most one. If it is nonzero, all its columns lie on a single line. Rotate that line onto the first axis, then shrink the first direction by t and stretch the second by 1/t. The second row is empty. Every entry tends to zero.

## Where the stretch goes

Put eee at address 111. On each of the three planes apply the same diagonal change S(t). Send e to te and f to f/t, with t positive. The determinant is t times 1/t, exactly one.

An address with k occurrences of f picks up k factors of 1/t and three minus k factors of t. Its multiplier is t^(3−2k).

![The eight addresses grouped by number of letters f. Zero or one f gives a shrinking multiplier. Two or three give a growing one.](figures/weights32.svg)

Return to W = fee + efe + eef. Every occupied address contains precisely one f. Each term acquires the factor t.

> (S(t), S(t), S(t)) W = tW.

The changes become arbitrarily large in some directions. Every entry where that growth would appear is zero. So W can approach zero even though every move preserves area in each plane.

For D = eee + fff the same experiment gives t³eee + t^(−3)fff. One corner grows. This rules out a particular attempt. We still owe a proof that no other triple can do better.

## The null cone

The null cone for this action consists of the tensors whose orbit closure contains zero. Such tensors are called unstable. Equivalently, for every positive tolerance there is an allowed move bringing the tensor inside the ball of that radius about zero.

![Three stages of the shrinking W shown on a ray. Each earlier point is farther from zero. Zero is a limiting point and remains distinct from every positive stage.](figures/ray32.svg)

An invertible move cannot send a nonzero tensor exactly to zero. If it did, the inverse would have to send zero back to a nonzero tensor. A linear map always takes zero to zero.

### A necessary test

Let P be any continuous invariant. If T is unstable, the constant reading P(T) must agree with P(0) by taking a limit. In particular, every invariant polynomial with zero constant term must vanish on T.

One nonzero reading will therefore settle D. For a vanishing reading the reasoning runs out. A test can fail to detect an obstacle. We will have to show separately why a single test suffices for our eight entries.

## The polynomial we already built

Hold the third switch at 1 to get a board U and at 2 to get V. Give the boards weights x and y and take the determinant of the mixture.

> F(x, y) = det(xU + yV) = ax² + bxy + cy².

![Three determinant readings at the board U, the board V and the sum. Subtracting the first two from the last gives the middle coefficient.](figures/three32.svg)

We need only three ordinary determinants. The first two give a and c. Putting x = y = 1 gives a + b + c. Subtract a and c to recover b.

> Δ(T) = b² − 4ac.

For a two by two by two tensor this discriminant is Cayley’s hyperdeterminant. Each of a, b and c is quadratic in the eight entries. Every term of Δ has degree four. Doubling the entire tensor multiplies Δ by sixteen.

Chapter 30 followed the vanishing of this polynomial through all invertible moves. The smaller group makes it possible to follow the actual value. We can prove the transformation rule without expanding a polynomial in eight variables.

## Put the quadratic back on a board

The middle term bxy comes from two equal contributions if we put b/2 in each off-diagonal position of a symmetric board Q.

![A symmetric two by two board has diagonal a and c and two entries b over two off the diagonal. The two off-diagonal contributions add to bxy.](figures/half32.svg)

Let z be the column (x, y). Then F is the row z transposed, multiplied by Q and then by z. The determinant of Q is ac − b²/4. In particular,

> Δ = −4 det Q.

Suppose we substitute Lz for z, where L is a two by two matrix. The new board is Q multiplied on the right by L and on the left by the transpose of L. Its determinant picks up det L twice.

If instead we multiply the whole quadratic by k, every entry of Q is multiplied by k. Its two columns give the factor k².

These observations use division by two. In characteristic two this particular proof would break down at its first step. Our real setting matters.

## Three determinants, each twice

On [page 630 (Chapter 30)](30-boundary.md) the first two moves multiplied the mixture determinant by det A and det B. The third move replaced the weight column z by the transpose of C applied to z.

![The two board moves scale the quadratic. The third substitutes two new variables. Both effects reach the discriminant with exponent two.](figures/law32.svg)

Apply the two rules on page 681. Since a matrix and its transpose have the same determinant, we obtain

> Δ(gT) = (det A det B det C)² Δ(T).

Under the full invertible group this is a relative invariant. Its value is multiplied by a prescribed nonzero factor depending only on the move. Under G the factor is one. We have a polynomial invariant.

### The journey that closed

The mixture for D is xy, so Δ(D) = 1. The mixture for W is −x², so Δ(W) = 0. The two orbit closures under G are disjoint. In particular D cannot approach zero.

Chapter 30 took D arbitrarily close to W. The construction is still correct. What did its changes of coordinates spend that our new rules forbid?

## The bill for approaching W

On [page 627 (Chapter 30)](30-boundary.md) we used p = e + tf and q = e − tf. The second and third matrices both had columns p and q. Each determinant was −2t.

The first matrix had columns p/(2t) and −q/(2t). Its determinant was (−2t) times the two column multipliers, giving 1/(2t).

![Three positive settings show the product of the three determinants and its square. The square equals the discriminant at every setting.](figures/bill32.svg)

The product of the three determinants is 2t. Its square is 4t². Starting at D with reading one, our transformation law predicts exactly the value 4t² computed from the endpoint family on [page 631 (Chapter 30)](30-boundary.md).

At t = 1/2 even the two descriptions of the cost deserve a second look. The product is one, yet the individual determinants are 1, −1 and −1. Our particular triple fails the rule in two slots. Equality of one reading alone does not certify that a proposed triple is allowed.

## When the test reads zero

We have proved that every unstable array has Δ = 0. To go back, take an arbitrary real two by two by two tensor T with Δ = 0. We want to find determinant-one moves sending it as close to zero as we please.

Begin with its quadratic F. There is a nonzero real pair (x, y) for which F(x, y) = 0.

If a is nonzero, completing the square gives

> F(x, y) = a(x + by/(2a))².

Take y = 1 and x = −b/(2a). If a is zero, the condition b² − 4ac = 0 forces b = 0. The pair (1, 0) then works, even if F vanishes everywhere.

![A unit weight vector selects a singular mixture. A perpendicular first row completes it to an oriented orthonormal pair.](figures/choose32.svg)

Normalize the chosen pair to length one. Use (y, −x) as the first row of the third change and (x, y) as its second. Its determinant is y² + x² = 1. The new second board is singular. Call the two new boards U and V again.

## A single occupied corner

If V is the zero board, shrink the first direction in the third slot alone. Every entry in U is multiplied by t. The expanding direction meets only zeros. This case is finished.

Otherwise V has rank one. Write it as a column times a row. Rotate the column onto the first axis in the first plane. In the second plane rotate the list defining the row onto its first axis too. Both rotations have determinant one.

![The second board reduces to a nonzero top left entry h. The first board has four as yet undetermined entries r,s,u,v.](figures/corner32.svg)

The mixed board has rows (rx + hy, sx) and (ux, vx). Its determinant is

> (rv − su)x² + hvxy.

There is no y² term. Its discriminant is therefore (hv)². All changes so far preserve Δ. Since h is nonzero and Δ vanishes, the bottom right entry v of the first board must be zero.

That one forced zero is the last piece of the construction.

## Only four addresses remain

The first board can contain entries at 111, 121 and 211. The second can contain one at 112. Every occupied address now contains at most one occurrence of f.

![The four permitted corners of the switch cube form a star about 111. The remaining four corners are empty.](figures/star32.svg)

Apply S(t) in all three planes, just as on page 678. The coefficient at 111 is multiplied by t³. Each other possible coefficient is multiplied by t. Every entry tends to zero.

### The complete test in this format

For real two by two by two tensors, under independent determinant-one changes in the three slots,

> T is in the null cone exactly when Δ(T) = 0.

One direction needed a continuous invariant. The other needed actual changes of coordinates. The proof provides them, including the case in which every mixture is singular.

We have classified membership in the null cone. We have not classified the individual orbits inside it. Both a single lamp and W can disappear, yet their tensor ranks differ.

## A collapse hidden by a rotation

Consider U with rows (0, 1) and (1, 0), and V with rows (0, 0) and (0, 1). The occupied addresses are 121, 211 and 222. A simultaneous squeeze would enlarge the last entry.

![Before the turn, the second board is occupied at bottom right. After two quarter turns it is occupied at top left. The first board changes sign.](figures/turn32.svg)

The mixture has determinant −x². The second board is already singular. Turn each of the first two planes through a quarter turn, sending e to f and f to −e.

Follow the original addresses one at a time. The two terms efe and fee become −fee and −efe. The last term fff becomes eef. All three now contain a single f.

The same squeeze that failed before the turns now multiplies the whole result by t. The null cone can contain a tensor whose first visible pattern suggests growth. The choice of axes decides whether the simple squeeze is visible.

## How far from zero?

The reading Δ(D) = 1 excludes zero from the closure. Can we say how close a transformed D can get? Measure length by taking the square root of the sum of squares of all eight entries.

Rotate the last plane. This mixes the two boards without changing total squared length, since each pair of corresponding entries undergoes an ordinary rotation. The discriminant also stays fixed.

![At the start the middle coefficient is b. A quarter turn changes it to minus b. A continuous path crosses zero unless b was already zero.](figures/rotate32.svg)

After a quarter turn the two boards are −V and U. The new mixture determinant is F(y, −x). The coefficient of xy has changed from b to −b.

As the angle varies, the middle coefficient changes continuously. The intermediate value theorem gives an angle at which it vanishes. If b was zero to begin with, keep the original boards.

In these new coordinates we have Δ = −4 det U det V. Now the area bound from the hinged square can be used twice.

## The least possible length of D

For any board U with columns of lengths r and s, its absolute determinant is at most rs. Since (r − s)² is nonnegative, twice this area is at most r² + s². That sum is the squared Frobenius length of U.

Write m and n for the squared lengths of the two boards after the rotation on page 688. The two area bounds give

> |Δ(T)| ≤ 4(m/2)(n/2) = mn.

![With fixed total squared length two, the product of the two shares reaches one at the equal split.](figures/balance32.svg)

Apply the same inequality once more. The product mn is at most (m + n)²/4. Since m + n is the original squared length, we have proved

> 4|Δ(T)| ≤ ‖T‖^4.

### Result 32.1    The minimum length of D

Every transformed D has discriminant one. Its squared length is therefore at least two. D itself has two unit entries, so its length √2 is already the minimum.

For W the infimum is zero. No invertible move attains it. A minimum and an unattained infimum have now appeared in the same eight positions.

## A balance we can see

Split D into its two boards in any one slot. Each board carries squared length one. Now squeeze just that slot. The new squared length is t² + 1/t². It is smallest at t = 1.

For W, the first board has two unit entries and the second has one. Squeezing only that slot gives 2t² + 1/t². Try t² = 3/4. The new total is 3/2 + 4/3 = 17/6, below three.

![The starting shares of D are equal. In W the larger first share shrinks and the smaller second share grows.](figures/shares32.svg)

The imbalance in W supplied a direction of improvement. Moving in all three slots together did even more. Page 678 drove the length all the way toward zero.

One warning remains. Equal board lengths in a chosen basis need not persist after a rotation. A test for balance that depends on where we draw the axes can miss a direction of improvement. The last workshop problem gives an example.

## Workshop    /    Follow a polynomial

### 1    A squeeze without a loss of area

A square starts with side one. Its horizontal side is multiplied by t and its vertical side by 1/t. At t = 1/3 compute the area and the sum of the squared side lengths. Can the sum ever be below two?

### 2    Three determinant readings

For a pair of boards the determinants of U, V and U + V are 2, −1 and 4. Recover the quadratic and its discriminant. Can the tensor approach zero under G?

### 3    The wrong group

Multiply only the first slot of D by the matrix 3I. What happens to the eight entries and to Δ? Check by both degree and the transformation law.

### 4    A negative reading

Take U to be the identity and V to be the quarter turn sending e to f and f to −e. Compute the determinant of xU + yV. Can this tensor and D have intersecting orbit closures under G? Does the sign of the discriminant obstruct an invertible change even without the determinant-one rule?

## Workshop    /    Find the right axes

### 5    Every mixture is singular

Take U and V to have top rows (1, 0) and (0, 1), respectively, with both bottom rows zero. Verify that F vanishes identically. Find a squeeze in a single slot that sends the tensor toward zero.

### 6    One triple at half scale

At t = 1/2 the changes on page 683 have determinants 1, −1 and −1. Start with D. Can we change the instructions so that each determinant is one and the final tensor stays the same? Try exchanging e and f in two slots. Check carefully whether D survives that exchange.

### 7    How sharp is the bound?

For the two boards of problem 4 compute the squared length of the full tensor. Does it achieve equality on page 689?

### 8    Equal shares can deceive

Let both boards be the same nonzero board M. Their lengths are equal. Rotate the pair to the boards (U + V)/√2 and (V − U)/√2. What can a squeeze do now? Which additional measurement of the original boards would have warned us?

## Worked solutions    /    1 through 4

### 1    A squeeze without a loss of area

The area is one. The sum is 1/9 + 9 = 82/9. Subtracting two from t² + 1/t² gives (t − 1/t)², so two is a lower bound.

### 2    Three determinant readings

The middle coefficient is 4 − 2 − (−1) = 3. The quadratic is 2x² + 3xy − y². Its discriminant is 9 + 8 = 17. This nonzero reading rules out collapse.

### 3    The wrong group

Every entry triples. Degree four gives the factor 81. The first determinant is 9, so the transformation law gives 9² = 81 as well. Multiplication by 3I is outside G.

### 4    A negative reading

The mixture has rows (x, −y) and (y, x). Its determinant is x² + y² and its discriminant is −4. Since D has reading 1, their closures under G are disjoint. Even for unrestricted invertible real changes the multiplier on page 682 is strictly positive. The sign cannot switch.

## Worked solutions    /    5 through 8

### 5    Every mixture is singular

The bottom row is always zero. Apply S(t) in the first slot. Both top rows are multiplied by t. The bottom rows stay zero.

### 6    One triple at half scale

Exchanging e and f in only the last two slots turns D into eff + fee, so that attempt fails. Instead apply the diagonal matrix with entries 1 and −1 in each of the last two slots before the given changes.

The eee term is untouched and the fff term receives two minus signs. Thus D stays fixed. Each extra matrix has determinant −1. Composing them with the two offending changes corrects both determinants and leaves the output unchanged.

### 7    How sharp is the bound?

The two boards each have squared length two. The fourth power of the total length is sixteen, exactly four times the absolute discriminant.

### 8    Equal shares can deceive

The new boards are √2 times M and zero. Now squeeze the first board toward zero. The extra measurement is the dot product of the two lists of entries. Here it equals the entire squared length of M. The boards repeat each other perfectly.

## What the polynomial remembers

For D, one fourth-degree polynomial puts an exact floor under the length. For W, a choice of axes reveals how all three lights can fade together. Both conclusions required us to say which transformations were legal.

A spectral point in Chapter 31 respected all restrictions. The polynomial in this chapter is more selective. Its numerical value stays fixed under the special linear group. Its zero set survives all invertible changes. Each rule answers a different question.

### Notes and sources    /    Classical

[40] G. Ottaviani, Introduction to the Hyperdeterminant and to the Rank of Multidimensional Matrices. For background on Cayley’s polynomial and the discriminant construction.

[41] P. Bürgisser, A. Garg, R. Oliveira, M. Walter and A. Wigderson, Alternating Minimization, Scaling Algorithms, and the Null-Cone Problem from Invariant Theory. For the wider connection with tensor scaling. Our proof on pages 684–686 is confined to real two by two by two arrays.

We ended with two boards of equal length that repeated the same information. Can we keep track of both their lengths and their overlap in a single small matrix?
