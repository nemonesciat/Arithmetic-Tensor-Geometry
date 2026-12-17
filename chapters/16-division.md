# Division on a square grid

## Where does division happen?

Draw a number line. Mark the multiples of 5, then put your pencil at 17. Which mark is closest?

![The multiples 10, 15 and 20 lie on the line. The target 17 is two units from 15 and three from 20.](figures/nearmark.svg)

From 15 we must travel two units to the right. From 20 we must travel three units to the left. Each trip tells us a division story.

> 17 = 5 × 3 + 2       and       17 = 5 × 4 − 3.

Ordinary school division chooses the answer with a nonnegative remainder smaller than 5. For the next few pages we will choose a nearest mark instead. With 19 the distinction matters. We would use 20 and step back one unit.

### A promise about every target

Two consecutive marks are five units apart. No point between them can be farther than 5/2 from both ends. The hardest place to land is exactly halfway.

On a line, the marks are multiples and the remainder is a displacement. What happens if we give those multiples a second direction?

## The multiples of a single arrow

Our numbers are Gaussian integers, the points a + bi with a and b ordinary integers. Take the divisor 3 + 2i. What does it mean to mark all its multiples?

Multiplying by 1 gives the arrow (3, 2). Multiplying by i gives its quarter turn (−2, 3). Multiplying by m + ni gives m copies of the first arrow and n copies of the second.

![Multiples of 3 plus 2i form a tilted square grid. One cell has corners zero, 3 plus 2i, 1 plus 5i and minus 2 plus 3i.](figures/divisorgrid.svg)

The two moves are perpendicular. Each has length √13. The multiples divide the plane into squares of side √13.

### What are we looking for?

Take any target Gaussian integer a. Choose a nearby multiple of 3 + 2i. The address of that multiple is the quotient q. The arrow from the multiple to the target is the remainder r.

> a = (3 + 2i)q + r.

The address q and the point (3 + 2i)q play different roles. Confusing them would be like confusing the number 3 with the mark 15 on page 251.

## How far away can a corner be?

Stand in a square cell of side s. Measure parallel to its edges, even when the square is tilted.

Choose the nearer side in each direction. Those two sides meet at a corner. The distance to that corner has two perpendicular components, each of magnitude at most s/2.

![The two perpendicular legs from a target to a nearby corner are each bounded by half the side. At the center both reach the bound.](figures/nearestcorner.svg)

By Pythagoras the squared distance is at most

> (s/2)² + (s/2)² = s²/2.

The center is tied among four corners and reaches this bound. Even there, the distance is strictly smaller than s.

### Read the inequality as arithmetic

For a nonzero Gaussian divisor b the side length is the length of b. Its square is the arithmetic norm N(b). The squared distance back to the target is N(r).

> N(r) ≤ N(b)/2 < N(b).

Pythagoras has given us a whole number that gets smaller at each step.

## Straighten the grid before rounding

We could draw the tilted squares for every divisor. There is an easier calculation. Divide the whole picture by b. This undoes the rotation and scaling from page 240. Every multiple bq goes to its address q on the ordinary grid.

How do we divide by a complex number? Multiply the top and bottom of the fraction by the conjugate of the denominator. The denominator becomes a positive real number.

> 17/(3 + 2i) = 17(3 − 2i)/13 = 51/13 − (34/13)i.

![The exact quotient is inside the unit cell from 3 to 4 horizontally and minus 3 to minus 2 vertically. The nearest corner is (4, minus 3).](figures/quotientcell.svg)

The real coordinate is about 3.92. The imaginary coordinate is about −2.62. Round each to a nearest integer. This gives

> q = 4 − 3i.

The exact quotient was a point in the plane. Our chosen quotient is a Gaussian integer. Now we have to travel back to the original picture to find the remainder.

## Check the trip home

Multiply the address by the divisor. Keep an eye on the sign of the last term.

> (3 + 2i)(4 − 3i) = 12 − 9i + 8i − 6i² = 18 − i.

The target is 17. Subtract the chosen multiple from the target.

> r = 17 − (18 − i) = −1 + i.

![In the original grid the chosen multiple is (18, minus 1). The remainder goes one left and one up to (17,0).](figures/triphome.svg)

The divisor has norm 13. The remainder has norm 2. Our promise on page 253 allowed at most 13/2.

### What if we simply drop the fractions?

Truncating both coordinates toward zero gives 3 − 2i. Multiplying by 3 + 2i gives 13. The remainder is 4, whose norm is 16. That is larger than the norm of our divisor.

The equation 17 = 13 + 4 is perfectly true. The choice of quotient failed to give us the decrease we need. Rounding to a nearest integer in each coordinate guarantees it.

## Four answers can all be right

Divide 1 by 1 + i. The exact quotient is (1 − i)/2. Both coordinates are halfway between consecutive integers.

![Four possible quotients zero, one, minus i and one minus i give remainders one, minus i, i and minus one.](figures/fourquotients.svg)

All four remainders have norm 1. The divisor has norm 2. We have attained the factor of one half from page 253 with actual Gaussian integers.

### The division theorem

For any Gaussian integers a and b with b nonzero, there are Gaussian integers q and r such that

> a = bq + r       and       N(r) < N(b).

To summarize the construction, divide exactly, round both coordinates, then subtract bq from a. The remainder has integer coordinates because a, b and q do. The square argument proves the strict inequality. [18]

When r is zero we say b divides a, written b | a. Equivalently, a lies on the grid of multiples of b.

Our next objective is unique factorization. It may seem odd to begin with a division rule that can give four answers. We need to discover what stays the same whichever answer we choose.

## A measurement that survives division

Suppose a = bq + r. Imagine coloring every point in the plane that is a multiple of a particular nonzero Gaussian integer d.

If a and b are colored, so is bq, since a multiple of a multiple is still a multiple. The difference a − bq is colored too. That difference is r.

Now run the reasoning backward. If b and r are colored, then bq + r is colored. That sum is a.

![A common divisor of a and b divides b and r, and conversely, since r equals a minus bq and a equals bq plus r.](figures/divisortest.svg)

The pairs (a, b) and (b, r) have exactly the same common divisors. The argument did not use the size of r. Every legal choice in a tie preserves the same collection.

### Put the two observations together

The identity a = bq + r keeps the common divisors unchanged. The geometric estimate N(r) < N(b) makes the second entry smaller in norm.

If the remainder is nonzero, we may repeat the operation on the new pair. This is the Euclidean algorithm.

## Run the algorithm to the end

Begin with 17 and 3 + 2i. Page 255 gave the first line.

> 17 = (3 + 2i)(4 − 3i) + (−1 + i).

For the second division, the exact quotient is

> (3 + 2i)/(−1 + i) = (−1 − 5i)/2.

We have another tie. Choose the nearby Gaussian integer −2i. The multiple is (−1 + i)(−2i) = 2 + 2i. Subtract to get 1. Division by 1 finishes the calculation.

![The second entries in the successive pairs are 3 plus 2i, minus 1 plus i, one and zero. Their norms are thirteen, two, one and zero.](figures/fallingnorms.svg)

Every common divisor of our original pair divides 1 and 0. So the only common divisors are the four units 1, −1, i and −i. These are the Gaussian integers with a Gaussian integer inverse, found on page 250. Such a pair is called coprime.

### Why every run stops

The successive nonzero norms of the second entries are strictly decreasing positive integers. Even if we choose differently at every tie, this cannot go on forever. Eventually the remainder must be zero.

## What does greatest mean on a grid?

In ordinary arithmetic we might choose the largest positive common divisor. In the complex plane, which direction should count as positive?

Fortunately the last nonzero entry of the Euclidean algorithm has a property that needs no choice of direction. Call this entry g. The final pair is (g, 0).

Every divisor of g divides 0 as well, since zero is obtained by multiplying by zero. Page 257 therefore proves two facts.

### First, g divides both original numbers

It divides both entries of the final pair. The common divisors stayed the same at every step.

### Second, every common divisor divides g

Any common divisor of the original pair divides both final entries, in particular g. These two properties define a greatest common divisor, abbreviated gcd.

### What can change in a tie?

If another run gives h, then g divides h and h divides g. Write h = gu and g = hv. Substitution gives g = guv. Because g is nonzero, cancellation gives uv = 1.

Thus u is a unit. The two answers differ only by a quarter turn, a half turn, a three-quarter turn or no turn at all. Numbers differing by multiplication by a unit are called associates.

## Recover the arrow for thirteen

In Chapter 14 we knew that 5² + 1 is divisible by 13. In Chapter 15 we used an arrow of norm 13 to build the lattice. Could division find such an arrow for us?

Run the Euclidean algorithm on 13 and 5 + i. Start by straightening the grid.

> 13/(5 + i) = 13(5 − i)/26 = (5 − i)/2.

Choose q = 2 from the four nearest corners. Then

> 13 − 2(5 + i) = 3 − 2i.

The next division is exact because (3 − 2i)(1 + i) = 5 + i. Our gcd is 3 − 2i. Its norm is 9 + 4 = 13.

![The gcd arrow (3, minus 2) turns counterclockwise to the arrow (2,3) from Chapter 15.](figures/turngcd.svg)

Multiply the answer by i. We get 2 + 3i, the very arrow we started with on page 232.

This finds the point in one example. To prove that this method always works when we know a square root of −1 modulo a prime, we need one more consequence of the division algorithm.

## Read the divisions backward

We know that 17 and 3 + 2i are coprime. Can we actually make 1 from Gaussian integer multiples of those two numbers?

Use b = 3 + 2i and r = −1 + i to keep the writing short. Page 258 gave us the two equations

> r = 17 − (4 − 3i)b       and       1 = b + 2ir.

Replace r in the second by the first. Collect the coefficient of b.

> 1 = 2i × 17 + (1 − 2i(4 − 3i))b

> 1 = 2i × 17 + (−5 − 8i)(3 + 2i).

Check the last product by hand. Its real part is −15 + 16 = 1. Its imaginary part is −10 − 24 = −34. The other term supplies exactly 34i.

### Bézout’s identity

For any two Gaussian integers a and b, at least one nonzero, the gcd produced by the algorithm can be written

> g = sa + tb

with Gaussian integers s and t. The starting entries have this form, using weights (1, 0) and (0, 1). Each new remainder is the older entry minus a multiple of the newer one. That preserves the form, all the way down to g.

For a coprime pair, multiply through by the inverse of the final unit to put 1 on the left.

## A way to find the two squares

Take an ordinary prime p and an integer r such that p divides r² + 1. Compute a Gaussian gcd g of p and r + i. We will prove that N(g) = p.

First notice that p divides a Gaussian integer exactly when it divides both coordinates. Multiplying by p multiplies each coordinate by p. This simple test rules out two possibilities.

### Could the gcd be a unit?

If it were, page 261 would give 1 = sp + t(r + i). Multiply the equation by r − i.

> r − i = sp(r − i) + t(r² + 1).

Both terms on the right are multiples of p. The imaginary coordinate on the left is −1. Impossible.

### Could the gcd be an associate of p?

Then p itself would divide r + i, whose imaginary coordinate is 1. This is impossible too.

### Only one norm remains

Since g divides p, write p = gh. Taking norms gives p² = N(g)N(h). Each norm is a positive integer. The only positive divisors of p² are 1, p and p².

We excluded N(g) = 1. If N(g) were p² then N(h) would be 1, making g an associate of p. That leaves N(g) = p. Writing g = x + yi gives the promised two squares.

## The same lattice, found by division

In the last proof, which of the two reflected lattices on page 238 contains the answer? We can say more than which one. We can recover every point.

Take all Gaussian integer combinations of p and r + i. Begin with ordinary integer weights k and y.

> kp + y(r + i) = (kp + ry) + yi.

These are exactly the points (X, Y) with X ≡ rY modulo p. The imaginary coordinate is Y = y. The real coordinate differs from rY by a multiple of p.

### Would complex weights add more dots?

Every Gaussian integer weight is an ordinary integer plus i times another integer. So allowing these weights adds quarter turns of the original combinations and sums of such points. Page 234 proved that the lattice is closed under this turn. No new dots appear.

### Now use the gcd

Both starting numbers are multiples of g. Every combination is therefore a multiple of g. Conversely, Bézout’s identity makes g itself a combination. Multiplying that identity by any Gaussian integer shows that every multiple of g is a combination too.

The grid of multiples of g is precisely our lattice. Its two basis arrows are g and ig. We have reached the square basis of Chapter 15 by a second route, starting with the two numbers p and r + i.

## Two meanings of a prime

When we say that 13 is prime, we usually mean among ordinary integers. In the Gaussian integers it has the factorization

> 13 = (3 − 2i)(3 + 2i).

Both factors have norm 13. Neither is a unit. What should we call the pieces that cannot be split any further?

### Irreducible

A nonzero Gaussian integer that is not a unit is irreducible if every factorization of it into two factors has a unit on at least one side.

For example, 3 − 2i is irreducible. If we split it into two factors, their norms must multiply to 13. One norm must be 1.

### Prime

A nonzero Gaussian integer that is not a unit is prime if, whenever it divides a product, it divides at least one of the factors.

These definitions ask different questions. The first looks at a factorization of the number itself. The second asks about every product it might divide.

A prime is irreducible. If d = ab and d is prime, it divides a or b. Say a = dc. Then d = dcb. Cancel the nonzero d to get 1 = cb, so b is a unit. The other case works the same way.

For unique factorization we need the reverse direction.

## How a divisor picks a factor

Let d be irreducible. Suppose d divides ab. If it divides a, we are finished. So assume it does not divide a.

What could divide both d and a? Every divisor of d is either a unit or an associate of d. Indeed, when we write d as a product, one factor must be a unit. An associate of d cannot divide a, or d itself would divide a.

Therefore d and a are coprime. Use the identity from page 261.

> 1 = sd + ta.

Multiply both sides by b.

> b = sdb + tab.

![The first term contains d explicitly. The second term contains ab, which is divisible by d by hypothesis. Therefore d divides their sum b.](figures/dividesboth.svg)

The first term on the right contains d. The second is divisible by d because ab is. Hence d divides b.

Every Gaussian irreducible is prime. Notice where the geometry entered. The square gave us smaller remainders. That allowed the Euclidean algorithm to finish, which supplied the identity we just used.

## Why splitting must stop

Take a nonzero Gaussian integer z that is not a unit. If it is irreducible, we already have a factorization with one piece. Otherwise split it as z = ab, where neither factor is a unit.

The norms are positive integers greater than 1, and their product is N(z). Each is therefore strictly smaller than N(z).

![The number 10 splits into 2 and 5, then into four factors. The norms descend from 100 to 4 and 25, then to 2, 2, 5 and 5.](figures/factortree.svg)

The picture uses 2 = (1 + i)(1 − i) and 5 = (2 + i)(2 − i). Each final factor has ordinary prime norm, so each is irreducible.

### A proof for every starting number

Suppose some nonzero nonunit had no factorization into irreducibles. Choose one with smallest norm. It could not itself be irreducible. So it would split into two nonunits of smaller norm.

By our choice of the smallest failure, both smaller pieces would factor into irreducibles. Putting their factorizations together would factor our supposed failure. That is a contradiction.

We know that a factorization exists. Could two different ways of splitting a number lead to genuinely different pieces?

## Why the pieces must match

Suppose a number has two factorizations into irreducibles, allowing a unit in front of each. Choose one irreducible d on the left.

The right side is a product divisible by d. By page 265, d must divide one of the factors. For a long list, first group everything after the first factor into one block. If d divides the block, open it and repeat. It cannot divide the leading unit, since its norm is greater than 1.

The factor it divides is itself irreducible, so it must be d times a unit. Move it to the front, absorb that unit into the leading unit and cancel d on both sides.

![Two examples of associates. Multiply the first entry by the unit in the last column to obtain the middle entry.](figures/matchfactor.svg)

Repeat. If one list ended before the other, a unit would equal a unit times a nonempty product of nonunits. Taking norms rules this out.

### Unique factorization in the Gaussian integers

Every nonzero nonunit is a product of irreducibles. Any two such products agree up to the order of the factors and multiplication of individual factors by units, with the overall unit adjusted accordingly.

The choices in rounding have disappeared. The only remaining freedom in each irreducible factor is a turn through a multiple of ninety degrees.

## Two answers for sixty-five

On page 245 we found two different ways to write 65 as a sum of two squares. Has unique factorization just ruled one of them out?

Let a = 1 + 2i and b = 2 + 3i. Let c be the conjugate of b, so c = 2 − 3i. The products are

> ab = −4 + 7i       and       ac = 8 + i.

Their norms are both 65. But the numbers themselves differ. A factorization theorem compares products that give the same number.

### Factor the ordinary number 65

Write f = 1 − 2i, the conjugate of a. We have af = 5 and bc = 13. All four pieces are irreducible because their norms are ordinary primes.

![Two ways of grouping a, f, b and c pair ab with fc or ac with fb. Both complete products are 65.](figures/regroup65.svg)

In the first grouping, fc is the conjugate of ab. In the second, fb is the conjugate of ac. Multiplying each pair gives the norm of the chosen number.

The two representations use exactly the same four pieces of 65. They differ in which pieces we put together before taking a norm.

## Workshop • follow the remainder

### 1   A division with no tie

Divide 8 + i by 2 + i. Find the exact quotient, round it, and calculate the remainder. Check the norm bound from page 253.

### 2   Another nearest corner

On page 260 we chose 2 when dividing 13 by 5 + i. Choose 3 instead. Finish the Euclidean algorithm. Which unit relates your gcd to the one on page 260?

### 3   Find a representation of 29

Since 12² + 1 = 145, use the method of page 262 on 29 and 12 + i. For the first quotient try 2. Check that your choice really is nearest. Find the gcd and recover a sum of two squares.

### 4   Does a composite norm settle it?

The Gaussian integer 3 has norm 9. If it split into two nonunits, what would their norms have to be? Can an integer point have squared length 3? Decide whether 3 is irreducible, and compare with the Gaussian integer 5.

### 5   A hidden quarter turn

A student writes 2 = (1 + i)(1 − i). Another writes 2 = (−i)(1 + i)². Do these factorizations agree in the sense of page 267? Explain exactly where the unit went.

## Solutions • divide and check

### 1   A division with no tie

Multiply numerator and denominator by 2 − i. The exact quotient is (17 − 6i)/5. The nearest Gaussian integer is 3 − i. Its multiple is (2 + i)(3 − i) = 7 + i. The remainder is 1, of norm 1. This is below half the divisor norm, which is 5/2.

### 2   A different corner

The remainder is 13 − 3(5 + i) = −2 − 3i. The next division is exact.

> (−2 − 3i)(−1 + i) = 5 + i.

So a gcd is −2 − 3i. Multiplying the earlier gcd 3 − 2i by −i gives this answer. A different rounding choice turned the arrow clockwise.

### 3   The prime 29

The exact quotient is 29(12 − i)/145 = (12 − i)/5. Its coordinates are 2.4 and −0.2. The nearest dot is 2. Subtracting twice the divisor gives 5 − 2i. The next multiplication confirms that we are done.

> (5 − 2i)(2 + i) = 12 + i.

The gcd gives 29 = 5² + 2². As an extra check, the first coordinate minus 12 times the second is 5 − 12(−2) = 29. The arrow belongs to the intended lattice.

## Solutions • which factors count?

### 4   A composite norm

Two integers greater than 1 whose product is 9 must both be 3. But the only squares no larger than 3 are 0 and 1. No two of these sum to 3. A Gaussian integer of norm 3 cannot exist.

Thus 3 is irreducible in the Gaussian integers, and page 265 makes it prime. By contrast, 5 has norm 25 and splits as (2 + i)(2 − i). Each factor has norm 5.

Having prime norm guarantees irreducibility. The example of 3 shows that the converse fails.

### 5   A hidden quarter turn

Multiply 1 + i by −i. The result is 1 − i. Therefore the second factor in the first expression is an associate of the first. Moving its unit to the front gives exactly the other factorization.

### Further reading

[18] Keith Conrad, The Gaussian Integers. Compare the sections on division, the Euclidean algorithm and unique factorization with pages 251–268.

### A question to carry forward

Suppose a whole number is a sum of two squares. In the Gaussian integers that makes it a product of a number and its conjugate. What happens to the exponent of a prime such as 3, which stays prime on the grid and is its own conjugate?
