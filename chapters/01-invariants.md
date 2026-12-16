# What does geometry preserve?

## Two frames, one puzzle

Take four identical strips of wood. Pin them end to end to make a square, then push one corner sideways. The joints turn freely. As the square leans over, what stays the same?

![A square and a slanted frame with the same four side lengths](figures/frames.svg)

Run a ruler along the four sides. Each strip keeps its length, so the distance around the frame stays fixed. Yet the area shrinks as the frame leans. Push far enough and the frame folds flat.

### An invariant needs a rule

A quantity is invariant if it stays the same under every change we agree to allow. Turn the whole frame on a tabletop and its area stays fixed. Let the joints bend and the very same area can change.

This puzzle raises a question that will follow us through the book. What can a measurement tell us about a change it cannot detect?

The four side lengths cannot tell the two frames apart. Yet they determine the greatest area the frame can enclose.

> Which shape would you build to enclose the most area? How could you prove that no other shape does better?

## A grid that remembers direction

Start at the origin of a sheet of graph paper. Walk one step right and two steps up. Call that arrow u = (1, 2). Now draw a second arrow v from the same starting point. We have two choices for v.

![Grid drawings of two parallelograms with a common first arrow](figures/grids.svg)

Copy each arrow to the tip of the other. Add corresponding coordinates to find the opposite corner. We get (3, 3) in A and (−1, 3) in B. Each strip has length √5 by Pythagoras.

### Read a matrix by columns

Put the two horizontal steps in the first row and the two vertical steps in the second. Read down each column to recover one arrow.

![Matrices A and B with color coded columns](figures/matrices.svg)

The entries of B differ from those of A by a single minus sign. How much of a difference can one sign make?

## The sign tells you which way

Imagine turning from the first arrow toward the second along the shorter arc. In A you turn clockwise. In B you turn counterclockwise. We can keep track of that difference by giving the area a sign.

For arrows u = (a, b) and v = (c, d), the signed area is called the determinant. Here is the rule for computing it.

> D = ad − bc

### Why subtract?

Suppose u points horizontally to the right. Then b is zero. Base times signed height gives ad. If u points straight up instead, a positive horizontal step c takes you clockwise. That contribution is −bc. Page 8 checks the full area formula using the Pythagorean theorem and projection.

![Signed area computations for the two frames](figures/signs.svg)

The enclosed areas are 3 and 5. The negative sign on the first answer records orientation. To see why sign and size are separate, swap the order of the arrows. You trace the same frame in the opposite order. Its determinant changes sign and its area stays put.

## A size that misses the sign

The Pythagorean theorem gives the squared length of u as a² + b². Add the squared lengths of the two arrows. Call the result S.

> S = a² + b² + c² + d²

The square root of S is called the Frobenius norm of the matrix. It is the ordinary Euclidean length you would get by listing the four entries as coordinates of a single point in four dimensions.

![Two equal totals of squared lengths and different enclosed areas](figures/totals.svg)

### Change the rules

Try a harder version of the opening puzzle. Let the two arrows have different lengths. Keep only their combined squared length S fixed at 10. A long, thin frame might now compete with the square.

Could you beat area 5 by giving one arrow more of the available length? Try squared lengths 9 and 1. Even at a right angle they give area 3. We need an argument that covers every possible split.

## Where the missing area went

The dot product P = ac + bd measures alignment. Turn the drawing so u is horizontal, keeping its original coordinate labels. The arrow (a/r, b/r) points along u and has length one, where r is the length of u.

![Projection of a slanted side onto a horizontal base](figures/shadow.svg)

A quarter turn sends u to (−b, a). This perpendicular step contributes −ab + ba = 0 to P. A unit step along u contributes (a² + b²)/r = r. So only the shadow of v contributes, and its length is |P|/r. Write s for the length of v. By Pythagoras the height squared is s² − P²/r². Multiply by the base squared, r², to get the area squared.

> area² = r²s² − P²

We can check the determinant formula from page 6 without trusting the drawing. Substitute r² = a² + b² and s² = c² + d². Expand the product and subtract the square of ac + bd.

> (a² + b²)(c² + d²) − (ac + bd)² = (ad − bc)²

So the area really is |D|. If u is zero, the frame is flat and both sides vanish. For frame A, the alignment is 4. Its area squared is 25 − 16 = 9. For B, the alignment vanishes.

## A ceiling and an exact account

We now know that a tilt costs area. What does unequal length cost? Write S = r² + s² as before. Expand the two squares below. Their difference is exactly r²s².

> (S/2)² − ((r² − s²)/2)² = r²s²

Replace the right side by D² + P² from page 8 and rearrange. This is the whole argument in one line.

> (S/2)² = D² + P² + ((r² − s²)/2)²

![Squared area, alignment and unequal length contributions for three cases](figures/bars.svg)

Every term on the right is a square. None can be negative. So D² is at most (S/2)², or equivalently |D| is at most S/2.

### When do we reach the ceiling?

For S positive, equality requires both other squares to vanish. The arrows must meet at a right angle and have equal lengths. The square wins even under our looser rules. A mirror image wins too.

## What a prime can see

The determinant measures area. Its prime factors also tell us when two directions collapse into one. Fold the grid every three steps. Numbers differing by a multiple of 3 now agree. We are working modulo 3.

![Arrows from each frame collapse to a line at a different prime](figures/primes.svg)

In A the sum u + v = (3, 3) becomes (0, 0) modulo 3. The two arrows are now opposites. In B, try doubling u. You get (2, 4), which is the opposite of v = (−2, 1) modulo 5. Again one direction is lost.

### Why those primes?

Two columns are dependent if one is a multiple of the other, including a zero column. For u = (a, b) and v = (c, d), try multiplying u by c/a when a is nonzero modulo a prime p. This matches v exactly when bc = ad. If a is zero, use b or observe that u is zero. Thus dependence modulo a prime means the determinant vanishes there.

Division here means solving a multiplication puzzle. Modulo 5, dividing 1 by 2 gives 3 because 2 × 3 leaves remainder 1. Every nonzero remainder has an inverse modulo a prime. Page 226 proves this.

Our ceiling now has arithmetic force. A nonzero integer determinant of size at most 5 cannot be divisible by a prime greater than 5. Length still limits the possible primes.

## How many primes can fit?

Take u = (11, 3) and v = (−3, 11). They meet at a right angle and have the same length. The frame is a square. Its determinant is 121 + 9 = 130, and its combined squared length S is 260.

> 130 = 2 × 5 × 13

These are exactly the primes for which the columns lose independence. Could any integer frame with the same S and nonzero determinant accommodate four distinct primes? Even the four smallest give 2 × 3 × 5 × 7 = 210. Our ceiling is 130. Three is the best possible here.

### Why logarithms appear

A base-two logarithm answers a question about exponents. For example, log₂ 8 = 3 because 2 cubed is 8. Multiplying powers of two adds their exponents. That is why a logarithm turns a product into a sum.

> log₂ 2 + log₂ 5 + log₂ 13 = log₂ 130

For any such frame the product of the distinct prime divisors divides the absolute determinant. It can be smaller, since this product counts each prime just once. Take logarithms and the weighted count of these primes is at most log₂(S/2).

### A different question

We counted primes selected by one particular determinant. To count primes in an interval we would have to arrange for the primes in that interval to leave a detectable trace. The inequality alone gives us no such construction.

## Try it with a pencil

### 1   A mirror

Start with B and reverse the sign of both horizontal coordinates. Find S, the signed area and the dot product. Does the new frame still achieve the largest possible area?

### 2   A limit on hidden primes

An integer matrix with two rows and two columns has S = 26 and nonzero determinant. Can its columns lose independence modulo both 3 and 5? Can they lose independence modulo 13 alone?

### 3   The exception

What breaks in the preceding question if the determinant may vanish? Give an example with S = 26.

### 4   A third index

Take two copies of the table A. Stack them as two layers of a single array. An entry now has three addresses, its row, column and layer. What is the sum of squared entries? Does knowing this sum tell you whether the layers are identical?

> For the last question, try replacing the second layer with B. Which measurement notices the replacement? Which one misses it?

## Solutions and a next question

### 1   A mirror

The reflected arrows are (−1, 2) and (2, 1). We get S = 10, D = −1 − 4 = −5 and P = −2 + 2 = 0. A negative determinant can attain the ceiling. In fact this frame is a square.

### 2   A limit on hidden primes

The ceiling is 13. Divisibility by both primes would force a nonzero determinant of magnitude at least 15. For 13, take (2, 3) and (−3, 2). They have squared length 13 each and determinant 4 + 9 = 13.

### 3   The exception

Choose (1, 0) and (5, 0). Their squared lengths add to 26. The determinant is zero, which is divisible by every prime. The arrows were already on a line before we reduced their coordinates.

### 4   A third index

The sum is 10 + 10 = 20 with either choice of second layer. Compare corresponding entries instead. The sum of their squared differences is zero for identical layers. Replacing the second layer with B gives 16, since a single entry changes by 4.

### Where this leaves us

We measured a whole array, then compared its layers. The second test depends on how we chose those layers. What can we still detect if someone is allowed to rotate the coordinate system used to describe them? Try one such rotation on the next page.

## A first tensor experiment

Keep both frames from page 5. Put each matrix on a transparent sheet. Choose a row, a column and a sheet to find an entry. This is a tensor with three indices. The two layers share the same grid.

### Rotate the pair at each position

At one position, call the entries x and y. Think of (x, y) as an arrow. Rotate it through the same angle at all four positions. Here is one rotation you can do with fractions.

> new pair = ((3x − 4y)/5, (4x + 3y)/5)

![The pair (2, −2) rotates to (2.8, 0.4) on the same circle](figures/rotation.svg)

Check the upper right position. The pair (2, −2) becomes (2.8, 0.4). The squared length stays at 8. Expand (3x − 4y)² + (4x + 3y)². The mixed terms cancel, leaving 25 times the original squared length. Dividing by 25 restores it exactly.

Add over all four positions. The tensor still has total squared size 20, yet some entries are now fractions. That is a warning for our future work. A change that preserves Euclidean geometry can take us outside the world of integer arrays.
