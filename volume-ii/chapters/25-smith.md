# The steps in an integer grid

## Which dots can we reach?

Stand at the origin. You have two moves, (1, 2) and (2, 6). You may take either move any whole number of times, forwards or backwards.

Can you reach (5, 8)? What about (5, 9)?

![The two allowed moves start at the origin. One target lies on an occupied row and one lies between rows.](figures/walk25.svg)

Every move changes the second coordinate by an even number. That rules out (5, 9). To reach (5, 8), take seven copies of the first move and walk backwards along the second once.

Does every point on every even row admit a route?

Put the two moves side by side. We are holding the columns of X from [page 491 (Chapter 24)](24-areas.md). We already know its determinant is 2. We shall find exactly where that 2 lives.

## Change the moves

Call the first move u and the second v. Replace v by v − 2u. The new move goes straight up two steps.

![The move v splits into two copies of u and a vertical step. The same set of points has two different pairs of generators.](figures/moves25.svg)

Any walk made with the new moves is possible with the old ones. And we can recover v by taking the new vertical step and adding 2u. We have changed our instructions while keeping exactly the same reachable dots.

To reach a point (x, y) on an even row, take x copies of u. This brings us to (x, 2x). Finish with (y − 2x)/2 vertical steps. Negative counts mean walking backwards.

### A column operation

In the board of moves we subtracted twice column one from column two. We could subtract any integer multiple and undo the change by addition.

What would it mean to do the same thing to the rows?

## Change the coordinates

Keep every point, but give the point (x, y) the new address (x, y − 2x). The inverse address rule adds twice the first coordinate back. Both rules work at every integer point.

The two moves from page 498 now have addresses (1, 0) and (0, 2).

![A shear straightens the first move. Points and target receive the same new coordinates.](figures/address25.svg)

This time we subtracted twice row one from row two. The target (5, 8) must move too. Its new address is (5, −2). We can read off five horizontal steps and one backward vertical step.

### Which changes can we undo?

A square integer matrix with an integer inverse is called unimodular. Its determinant and that of its inverse are integers whose product is 1. Each must be 1 or −1.

Conversely, the inverse formula divides the transposed board of signed cofactors by the determinant. When the determinant is 1 or −1 the result has integer entries. This is exactly the test we need.

## A diagonal that still hides something

Suppose the moves are already horizontal and vertical, with step lengths 4 and 6. We seem to be finished.

Yet a change of coordinates exposes a step of size 2. Start by adding row two to row one. Then subtract column one from column two.

![Starting with diagonal entries 4 and 6, adding the second row and subtracting the first column exposes a 2.](figures/expose25.svg)

The new 2 is the remainder of 6 on division by 4. Exchange the columns to put it first. Subtract three times row one from row two, then twice column one from column two. Reverse the sign of the last row.

![The pivot 2 clears the 6 and the 4. A final sign change gives diagonal entries 2 and 12.](figures/clear25.svg)

The two answers (4, 6) and (2, 12) both give area 24. Both boards are diagonal. What makes the second answer preferable?

## A step that divides every move

On the first board every entry is even. Swapping two rows, reversing a sign or adding an integer multiple of one row to another keeps every entry even. The same holds for columns.

Any common divisor survives these moves. Each move can be undone, so the greatest common divisor stays exactly the same.

![The two diagonals have the same common divisor and determinant. Only the second puts the common divisor first.](figures/gcd25.svg)

The number 2 is therefore the smallest positive entry we could possibly expose. The second board has actually attained it. Moreover, 2 divides every remaining entry.

Write a | b to mean that b is an integer multiple of a. We want a diagonal whose positive entries form a chain.

> d(1) | d(2) | d(3) | ... | d(r)

This asks for more than increasing size. Four is smaller than six, yet four does not divide six.

Can we always arrange such a chain, even with a rectangular board?

## Put division to work

Take any nonzero integer board. Swap rows and columns to bring a nonzero entry to the upper left. Reverse the sign of its row if necessary. Call this positive corner entry the pivot d.

Look below it. For any entry b in that column, ordinary division gives

> b = qd + r,       0 ≤ r < d.

Subtract q copies of the first row from the row containing b. The entry becomes r.

![Division by 7 clears 21, turns 17 into 3 and turns negative 9 into 5.](figures/remainders25.svg)

If r is zero, we have cleared that position. If r is positive, swap that row to the top. Our new pivot is smaller. Restart with this better pivot.

Use column operations in exactly the same way on the first row. When the first column is already clear below the pivot, subtracting multiples of it from other columns leaves their lower entries alone.

Sooner or later we have a clear first row and column. There is still one place to check.

## The entry across the room

The corner is 6. Its row and column are clear. Deep in the remaining board sits a 10. Six does not divide ten.

Add the row containing 10 to the first row. Its first entry is zero, so the pivot remains 6. A copy of 10 has appeared in the first row.

![An interior 10 is copied into the top row. Removing a 6 leaves a smaller pivot candidate.](figures/corner25.svg)

Subtract column one from the column containing that copy. The remainder is 4. Swap it into the corner and restart.

### Why the search ends

Each restart strictly decreases a positive integer. Between restarts there are only finitely many positions to clear and finitely many entries to inspect.

If any remaining entry failed the divisibility test, we could bring it into the first row just as we did with 10. So when the process stops, d divides every entry of the remaining board.

That last inspection is what turns diagonalization into a divisibility theorem.

## Smith normal form

### Result 25.1    Derived here

Leave the finished row and column alone. Repeat the entire procedure inside the remaining rectangle. Every entry starts as a multiple of d, and the allowed moves preserve that fact. The next positive pivot must therefore be a multiple of d.

![Each completed pivot divides the entries in the remaining rectangle. A zero column is allowed at the end.](figures/chain25.svg)

Continue until the remaining rectangle is zero or one of its dimensions runs out. A zero board needs no moves at all.

### The existence theorem

For every m-by-n integer matrix A there are unimodular integer matrices U and V of sizes m and n such that

> U A V = D.

Here D has the same shape as A. Its only nonzero entries are positive diagonal entries d(1) through d(r), each dividing the next. The row moves accumulate on the left in U and the column moves on the right in V.

This is a Smith normal form. Its number r of positive entries is the rank over the rationals, since the two changes are invertible there. Could a different sequence of choices yield a different chain?

## The diagonal has left a record

Recall the determinantal divisors from [page 491 (Chapter 24)](24-areas.md). Write Δ(k) for the greatest common divisor of all minors of order k, and put Δ(0) = 1.

The elementary moves preserve these numbers. Even if someone hands us unfamiliar unimodular changes U and V, we can see directly why the record survives.

For a selected k-by-k minor of UA, keep the chosen rows of U and the chosen columns of A. By the Cauchy–Binet formula on [page 470 (Chapter 23)](23-dial.md) its determinant is a sum of products.

![Each term is an integer weight times an old minor. Applying the inverse gives the reverse comparison.](figures/weights25.svg)

Each term contains an integer minor of U multiplying an old minor of A. Every old common divisor survives. Apply the integer inverse of U to go back. The same argument works for multiplication on the right.

If the old minors all vanish, the displayed sum vanishes too. Thus even the zeros in the record are preserved.

We can now compute the record on whichever board is easiest.

## Why the chain is forced

On the diagonal board every nonzero minor of order k is a product of k selected diagonal entries. The row and column positions must match or a zero row or column appears.

Choose three entries, say the second, fourth and fifth. The first divides the second, the second divides the fourth and the third divides the fifth.

![The first three entries divide the corresponding entries in any later selection.](figures/divide25.svg)

In general the jth selected position is at least j. Thus d(1) × ... × d(k) divides every product of k selected entries. It is itself a minor, obtained by choosing the first k positions. It must be their greatest common divisor.

> Δ(k) = d(1) × ... × d(k),       1 ≤ k ≤ r.

Divide consecutive records to recover one step at a time.

> d(k) = Δ(k) / Δ(k − 1).

All larger minors vanish. Stop before dividing by zero. The original board therefore determines the entire chain. These unique positive integers are its invariant factors. The matrices U and V need not be unique.

## Read the answer without finding the moves

Consider the diagonal board with entries 6, 10 and 15. No entry divides either of the others. We can still read its Smith form without making a single row move.

![The three sizes of minors give greatest common divisors 1, 30 and 900.](figures/record25.svg)

For size one the common divisor is 1. For size two we have 60, 90 and 150. Their common divisor is 30. Size three supplies the single determinant 900.

Starting with the empty product 1, the successive ratios are

> 1/1 = 1,       30/1 = 30,       900/30 = 30.

Thus the chain is 1, 30, 30. The appearance of a unit step may seem surprising. None of our three original directions admitted a step of length one.

We changed the coordinate grid as well as the generators. A unit in this diagonal does not promise a vector of Euclidean length one in the original picture.

The record tells us which steps are possible in suitable coordinates. Finding a walk to a particular target takes a little more information.

## Keep the change of address

To solve Ax = b in integers, keep the two matrices from page 504. Set x = Vz and multiply the equation by U.

> Dz = Ub.

Compute the new address Ub. For each positive diagonal entry d(i), the corresponding coordinate must be divisible by d(i). Below the last pivot every remaining target entry must be zero. Any unused input coordinate is free.

![The address 5, negative 2 gives coordinates 5, negative 1. Undoing the column change gives 7, negative 1.](figures/solve25.svg)

For the original walk the row move sends (5, 8) to (5, −2). The diagonal 1, 2 gives z = (5, −1).

The new second move was v − 2u. Hence five copies of u and minus one copy of the new move give seven copies of u and minus one of v. This is x = (7, −1), just as on page 497.

The distinction matters. Divisibility is tested on the transformed target, and the coefficients must be translated back to the original moves.

## A different reading at each prime

Reduce UAV = D modulo a prime p. The changes U and V have determinants ±1, so they remain invertible. The rank is the number of invariant factors not divisible by p.

Return to the apparently unrelated diagonals on page 507.

![At each of the primes 2, 3 and 5 the surviving position changes on the original diagonal. The Smith diagonal keeps the same first position.](figures/primes25.svg)

Modulo 2 only 15 survives. Modulo 3 only 10 survives. Modulo 5 only 6 survives. In the Smith form 1, 30, 30 the first position survives all three tests.

### More than a yes or no

The chain 1, 2, 8 has rank one modulo 2. So does 1, 4, 4. Both determinants are 16. But their second determinantal divisors are 2 and 4.

The difference is visible modulo 4. In one case a minor of order two survives, and in the other every such minor vanishes. We can make that comparison without treating the integers modulo 4 as a field.

## A tensor product needs another look

Take two diagonal maps. The first has steps 1 and 2, the second 1 and 3. Each is already in Smith form. On a tensor product of two coordinate directions their step sizes multiply.

![A two by two multiplication table produces steps 1, 3, 2 and 6. The middle pair becomes 1 and 6.](figures/product25.svg)

Reading the pairs in order gives 1, 3, 2, 6. Sorting gives 1, 2, 3, 6. Two still fails to divide three.

Apply page 506 to the middle pair alone. Its common divisor is 1 and its determinant is 6. Replace that block by its Smith form and obtain

> 1, 1, 6, 6.

This works beyond diagonal inputs. If we change coordinates separately in the two factors, the tensor product of the changes has integer entries. Its inverse is the tensor product of their integer inverses. We may therefore simplify each factor first.

The products give a diagonal. The middle pair shows why the final divisibility check still matters.

## Multiplication copies every step

In Chapter 22 we fixed X and sent Y to XY. Reading one column at a time gave two copies of X. Suppose X has Smith steps a and b, with a dividing b.

Apply the same row and column reductions independently in the two copies. Their diagonal reads a, b, a, b. Exchange the middle two positions in both rows and columns.

![Two copies of the same map give the steps a, a, b, b after reordering.](figures/copies25.svg)

Here sorting succeeds because the two lists are identical. For the matrix on page 497 the steps become 1, 1, 2, 2. The successive products are 1, 1, 2, 4. We have recovered the record on [page 491 (Chapter 24)](24-areas.md).

The determinant was squared because each column passed through the same map. Now we can say something finer. Every invariant factor was repeated.

If X has only one positive step a, the same argument gives a, a, 0, 0. Even when the determinant is zero we still know which primes erase the two remaining directions.

## Workshop    /    Change the moves

### 1    A return walk

Using the moves on page 497, reach (−3, 4). Give the counts in both the straightened grid and the original grid. Explain why no different pair of original counts works.

### 2    An illegal shortcut

A student divides the second row of the diagonal board 4, 6 by 2. Which new target can now be reached? Can any unimodular changes turn the original board into this new one?

### 3    Finish the corner

Use the two-by-two diagonal board 6, 10. Perform the move on page 503 and continue until you reach Smith form. Keep track of any sign reversal.

### 4    A rectangular board

The two rows of A are (2, 4, 6) and (0, 6, 12). Find its invariant factors. Give all integer inputs sent to (8, 6).

## Workshop    /    Read the record

### 5    Three steps

An integer board has rank three. Its first three determinantal divisors are 2, 12 and 360. Find the steps and the ranks modulo 2, 3 and 5.

### 6    A forged record

A proposed record starts with Δ(1) = 2, Δ(2) = 6 and Δ(3) = 36. Every number divides the next. Can these be the determinantal divisors of an integer matrix?

### 7    Two readings of the same determinant

Take two diagonal boards with entries 1, 2, 8 and 1, 4, 4. How many inputs modulo 4 does each send to zero? Each input coordinate is one of 0, 1, 2 and 3.

### 8    Two tensor factors

Tensor a map with Smith steps 1, 4 with one having steps 1, 6. Find the new invariant factors and check the rank at the primes 2 and 3 directly from the unsorted products.

## Worked solutions    /    1 through 4

### 1    A return walk

The new address is (−3, 4 + 6) = (−3, 10). Divide the second coordinate by 2. The new counts are −3 and 5. Substituting v − 2u for the second move gives −13 and 5. Indeed, −13u + 5v = (−3, 4). The diagonal equations fix both counts and both changes are reversible.

### 2    An illegal shortcut

The new moves reach (0, 3). The old second coordinates were all multiples of 6. The absolute determinant dropped from 24 to 12, which no unimodular changes can do.

### 3    Finish the corner

Add row two to row one. Subtract column one from column two and exchange columns. The rows are now (4, 6) and (10, 0). Subtract twice row one from row two and exchange rows. This gives (2, −12) and (4, 6). Subtract twice the new first row from the second to get (0, 30) below. Add six copies of column one to column two. The steps are 2 and 30. No sign reversal was needed.

### 4    A rectangular board

The entries have common divisor 2. The minors are 12, 24 and 12, so the steps are 2 and 6. Let the last input be any integer t. The second equation gives y = 1 − 2t. The first gives x = 2 + t. Every triple (2 + t, 1 − 2t, t) works.

## Worked solutions    /    5 through 8

### 5    Three steps

The ratios give 2, 6 and 30. All vanish modulo 2. Only 2 survives modulo 3. Both 2 and 6 survive modulo 5. The ranks are therefore zero, one and two.

### 6    A forged record

The ratios would be 2, 3 and 6. Two fails to divide three. There is also a direct obstruction. If every entry is even, each product in a two-by-two determinant is a multiple of 4. Their differences cannot have greatest common divisor 6.

### 7    Two readings of the same determinant

For 1, 2, 8 the first coordinate must vanish. The second may be 0 or 2. The third may be anything. This gives 1 times 2 times 4, or 8 inputs. For 1, 4, 4 the last two coordinates are both free. This gives 16 inputs.

### 8    Two tensor factors

The products are 1, 6, 4, 24. The middle pair has common divisor 2 and product 24. Its steps are 2 and 12, giving the chain 1, 2, 12, 24. Among the original products only 1 survives modulo 2. Both 1 and 4 survive modulo 3. The new chain gives the same ranks, one and two.

## What a step remembers

The seventh problem separates two boards by counting how often an output repeats. Imagine being given only the counts, with no access to the boards themselves.

For a single step 8, ask how many residues are sent to zero as we increase the modulus through powers of 2.

![The count doubles at each step until the modulus reaches eight. It then stays at eight.](figures/kernel25.svg)

Modulo 16, exactly the even inputs work. Modulo 32 the input must be a multiple of 4. There are still eight choices. The count has stopped growing, precisely where the three factors of 2 in our step have been used up.

With several directions the counts multiply. If we could separate their contributions, we could recover the hidden powers of a prime from nothing more than a sequence of counts.

## Listen for the last doubling

Take a full-rank square integer board with three steps. Suppose all we know is how many inputs it sends to zero modulo successive powers of 2. Include modulus 1, where there is just one input.

![The solution counts grow by factors 4, 2, 2 and 1. Two steps have at least one factor of two, one has at least three.](figures/jumps25.svg)

The coordinate changes are invertible modulo every power, so counting on the diagonal gives the very same answers. For a single step containing e factors of 2, its odd part is invertible. Write the modulus as m = 2 raised to k. If k ≤ e, every input works. Otherwise the input must be a multiple of m divided by the full power of 2 in the step.

In either case the number of choices is 2 raised to the smaller of e and k. Each new digit doubles the count until k passes e.

### Read the jumps

The counts for independent coordinates multiply. The first jump is 4, so two steps are even. The next jump is 2, so only one step is divisible by 4. One is still divisible by 8. None is divisible by 16.

The three exponents, in increasing order, are 0, 1 and 3. We have recovered the parts 1, 2 and 8 without seeing a single entry of the board.

## Reassemble the integer steps

Suppose we also know the absolute determinant is 144. Its prime divisors are 2 and 3. No other prime can divide a step, since the product of the steps is 144.

Repeat page 517 with 3 in place of 2. Suppose the counts for moduli 1, 3 and 9 are 1, 9 and 9. The jump by 9 means two steps contain a factor of 3. Neither contains a second one.

![The divisibility order aligns the powers of two and three. The invariant factors are 1, 6 and 24.](figures/align25.svg)

Why put the largest powers together? Each step divides its successor, so the exponent of every prime must increase or stay put as we move to the right. This fixes the order for all primes at once.

Multiplying down the columns gives 1, 6 and 24. Their product checks against 144. We have learned the steps from counts alone once we knew which primes to test. Listing every input can be expensive. The proof tells us what the counts determine, regardless of how we obtain them.

### Notes and sources    /    Classical

[6] Smith normal form over the integers, University of Notre Dame. Compare the integer moves with the local calculation in Chapter 4.

[30] Andrew Putman, The Cauchy–Binet formula. For the argument on page 505, select the rows and columns before applying the formula.
