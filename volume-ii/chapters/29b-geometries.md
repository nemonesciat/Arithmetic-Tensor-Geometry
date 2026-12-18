# Interlude

## What different geometries see

Put a red pin in the upper right corner of a square on a rubber sheet. Slide the top edge one unit to the right, keeping the bottom edge fixed. The pin travels with the sheet. A carpenter checking the angles will notice immediately. A painter measuring how much surface to cover will find the same area as before.

![A unit square and four images. The red pin follows the upper right corner through a quarter turn, a reflection, a shear and a projection.](figures/pin29b.svg)

Look at the last drawing. The pin is still visible. Which of the two corners at the right end of the original square did it come from?

With the first drawing in view we can answer. Cover it and the last drawing alone leaves two possibilities. A pin at either corner would have landed in the same place.

### Two ways to lose a distinction

The painter chose to ignore a difference between two shapes. The projection sent two corners to the very same point. Could a choice of what to measure ever force us to lose a distinction, even if every move we allow is reversible?

## A measurement that travels

Draw two arrows u and v from the same point. Write D(u,v) for the signed area of their parallelogram, positive when the turn from u to v through the smaller angle is counterclockwise. For parallel arrows set D to zero.

![Three ordered pairs on the same scale. A shear sends the upright arrow to a slant. Doubling the horizontal coordinate doubles the area. Reflection reverses its sign.](figures/signed29b.svg)

Apply a linear map A to both arrows. The matrix with the new columns is A times the matrix with the old columns. The determinant product rule gives

> D(Au, Av) = det(A) D(u, v).

Choose only moves with determinant 1 and the answer stays fixed. Signed area is an invariant for this group.

Allow all invertible moves and let each move act on the answer by multiplying it by its determinant. We can now measure first and transform the number, or transform the arrows first and measure. The two routes agree.

This agreement is called equivariance. Invariance is the special case in which every move leaves the answer alone.

## Twelve squares in two arrangements

Take the diagonal integer matrices A with diagonal (2, 6) and B with diagonal (1, 12). Each pair of columns spans a rectangle of area twelve. Imagine trying to turn one matrix into the other by reversible integer row and column operations.

![Two rectangles, two by six and one by twelve, shown on identical unit grids with the second coordinate running horizontally.](figures/twelve29b.svg)

Every entry of A is even. Adding an integer multiple of one row to another keeps the entries even. So do swaps, changes of sign and the corresponding column moves. B contains a 1. The proposed journey is impossible.

### How much is enough?

The absolute determinant records the product of the two Smith factors. Their first factor is the greatest common divisor of the entries. Knowing both measurements recovers the second factor by division.

For full-rank two by two integer matrices this pair of measurements is complete. Equal readings give the same Smith form by Chapter 25. Follow one reduction to that form, then run the other reduction backward. This gives the missing journey.

## All the rulers together

Write down the size of 12 at every place of the rationals. Most of the list consists of ones. Only three readings depart from that background.

![Ordinary and prime absolute values of 12 and minus 12 coincide.](figures/places29b.svg)

Multiplying the readings gives 12 × 1/4 × 1/3 = 1. Now try a different task. Hide the ordinary reading. Can we reconstruct the number from the prime readings alone?

A reading of 1/4 at 2 puts two factors of 2 upstairs. A reading of 1/3 at 3 puts a single 3 upstairs. A reading greater than 1 would put factors downstairs. Every other prime reports 1, so our reduced fraction has no further factors.

### The missing sign

For any nonzero rational q, the reading at p is p raised to the negative of the exponent of p in q. Unique factorization therefore recovers the numerator and denominator in lowest terms up to an overall sign.

If we regard q and −q as equivalent, the prime readings form a complete invariant. Even adding the ordinary absolute value cannot distinguish 12 from −12.

## Which question can we carry across?

Each dot below stands for one of the 36 unordered recipes obtained from Strassen’s binary recipe in Chapter 29. Place a dot according to the number of additions needed when every sum is formed separately.

![Four dots at eighteen additions, twenty-four at twenty-two and eight at twenty-four, all in a single orbit.](figures/costs29b.svg)

Choose a dot without looking. Will its seven products give the correct matrix multiplication? Yes. The changes of basis preserve the calculation once we change the output back.

Will eighteen additions suffice under our counting rule? Only four dots pass that test. A single unlucky choice could hide every one of them.

### A question about the whole orbit

Replace the cost of a particular recipe by the least cost anywhere in its orbit. This new number is invariant. Starting from another dot in the same orbit leaves exactly the same set of candidates.

The minimum here is 18 by [page 605 (Chapter 29)](29-orbits.md). Finding it took work. Knowing that a measurement is invariant tells us where its answer applies. It makes no promise about the effort needed to obtain it.

## A shear with a vanishing tilt

From here on, our objects are real two by two matrices. Each describes a motion of the plane. We allow the same change of coordinates on the way in and on the way out. This is a different rule from the independent row and column moves on page 613.

Consider the shear S that sends (x, y) to (x + y, y). Mark the points of the unit square and watch what the shear does to them.

![The original square in pale green and the image under three shears. The upper right corner moves by one, one half and zero respectively.](figures/tilt29b.svg)

The middle drawing uses half the displacement. Write S(t) for the general rule

> S(t)(x, y) = (x + ty, y).

Thus S(1) is S and S(0) is the identity I. All these maps have determinant 1. Every one can be undone by replacing t with −t.

Keep two operations separate. The shear moves points. A change of coordinates changes the description of the shear. Which of these drawings can describe the same shear?

## A change of scale in disguise

For t positive, let P(t) multiply the horizontal coordinate by t and leave the vertical coordinate alone. To describe the old motion in the new coordinates, undo P(t), perform S, then apply P(t).

![A route from (x,y) through (x/t,y) and (x/t+y,y) to (x+ty,y). The upper path gives the same answer directly.](figures/route29b.svg)

The final horizontal coordinate is t(x/t + y). The old x returns intact. Only the contribution from y carries a factor of t.

> P(t) S P(t)^(-1) = S(t).

This operation on a matrix is called conjugation. Two matrices related by conjugation are called similar. The orbit of a matrix under these changes is its similarity class.

### Try one point

Take t = 1/4 and start at (2, 1). Undoing the scale gives (8, 1). Shearing gives (9, 1). Restoring the scale gives (9/4, 1). A full unit of movement in the middle has become a quarter of a unit at the end.

## The points that stay put

Can any invertible change of coordinates turn S into I? Look for the points that the motion leaves alone. For S the equation x + y = x requires y = 0. For I every point qualifies.

![For the shear, only the horizontal axis is fixed. For the identity, the entire displayed plane is fixed. Marked points illustrate each fixed set.](figures/fixed29b.svg)

Suppose M fixes v. Then the transformed motion fixes Pv, because

> (P M P^(-1))(Pv) = P Mv = Pv.

Running the argument backward with the inverse gives every fixed point of the transformed motion. The fixed line can move, but an invertible map carries a line to a line. It cannot fill a plane.

### The endpoint

For every positive t the fixed points of S(t) still form a line. At t = 0 they fill the plane. S and I are inequivalent.

At the endpoint the motion is the identity, which is perfectly reversible. It is P(0), the proposed change of coordinates, that crushes the horizontal axis and loses its inverse.

## A reading forced at the limit

Let f assign a real number to every real two by two matrix. Assume that changing coordinates by conjugation never changes this number. Give the reading at S the name c.

![The nonzero off-diagonal entry tends to zero. The invariant reading stays at c along the sequence. Continuity fills the endpoint at c.](figures/forced29b.svg)

Set t = 1/n for the positive integers n. Page 617 gives f(S(1/n)) = c for every n. Three entries of the matrix stay fixed. The fourth, in the upper right, tends to zero. Thus the matrices approach I entry by entry.

Now assume f is continuous at I. This means that whenever matrices approach I, their readings approach f(I). Apply that rule to our sequence.

> f(I) = lim f(S(1/n)) = c = f(S).

We never chose a formula for f. The argument works for every continuous real-valued invariant of this action. Even an infinite list of such measurements must agree, one reading at a time.

Yet the fixed line on page 618 proves the two motions inequivalent. Where did that measurement escape the argument?

## The measurement that jumps

Call the dimension of the fixed space d(M). To compute it, subtract the original point from its image. The points left with zero displacement form the kernel of M − I.

> d(M) = 2 − rank(M − I).

![Two plots against t from zero to one. Fixed dimension has an isolated value two at zero. The displacement of the point (0,1) grows continuously from zero to one.](figures/jump29b.svg)

On the left, d stays at 1 however close a positive t comes to zero, then takes the value 2 at zero. We have found an invariant. It fails the continuity test.

On the right, measure how far the particular point (0, 1) travels. For S(t) with t nonnegative this distance is t. It changes continuously and separates S from I. It fails the invariance test, since S and S(1/2) give different distances.

### Two different demands

The first reading asks whether a displacement is exactly zero. The second asks how large it is in the chosen coordinates. Here a displacement can be made as small as we please while remaining nonzero at every step.

## Two journeys, one destination

The closure of an orbit consists of all limits of sequences from that orbit, including its own points. We use ordinary entrywise convergence here. A constant sequence already accounts for every point in the orbit itself.

![Two sequences of matrices converge to a common point Z. Each row represents a sequence in a separate orbit. The arrows indicate convergence.](figures/meeting29b.svg)

Suppose Z lies in the closures of the orbits of X and Y. Along a sequence of transforms of X approaching Z, a continuous invariant has the constant value f(X). Continuity gives f(Z) = f(X). The second journey gives f(Z) = f(Y). Hence

> f(X) = f(Z) = f(Y).

Neither journey needs to reach Z in a finite step. For the shear example the second journey can simply stand still at I.

### A limit on the conclusion

This proves one implication. If a continuous invariant gives unequal readings, the closures cannot meet. Equal readings from a particular list do not prove that the closures meet. Even the constant function is a continuous invariant.

## Three tests for a measurement

### 1    A fraction with no sign

At 2 a nonzero rational number has absolute value 8. At 3 it has absolute value 1/9. Every other prime gives 1. Recover both possibilities. What would the ordinary ruler add?

### 2    A motion that dies in two steps

Subtract I from S and call the resulting map N. Thus N(x, y) = (y, 0). Apply it twice. Compare its rank with that of the zero map. Use the scale change from page 617 to decide whether a continuous similarity invariant can distinguish N from zero.

![Two applications of N carry (2,1) to (1,0) and then to the origin, shown on a common grid.](figures/twice29b.svg)

### 3    Can we make the return journey?

Starting at I, choose a different invertible change of coordinates at every step. Can the resulting matrices approach S? Explain why equality of all continuous invariant readings can coexist with a one-way journey.

## Following the three tests

### 1    A fraction with no sign

The reading 8 is 2 cubed, so the exponent of 2 in the fraction is −3. The reading 1/9 supplies two factors of 3 upstairs. The possibilities are 9/8 and −9/8. The ordinary absolute value is 9/8 for both. It also follows from the product formula since (9/8) × 8 × (1/9) = 1.

### 2    A motion that dies in two steps

After one step the image lies on the horizontal axis. The second step sends the whole axis to zero. Thus N has rank one and its square is zero. The zero map has rank zero, so the two maps cannot be similar.

Conjugation distributes over subtraction. Since P I P^(-1) = I, subtracting I from the equation on page 617 gives

> P(t) N P(t)^(-1) = S(t) − I = tN.

As t tends to zero through positive values the right side approaches zero. Every continuous similarity invariant agrees on N and zero. This time even the rank of the motion itself drops.

### 3    Can we make the return journey?

Every conjugate of I is I. A sequence consisting entirely of I has only I as its limit. The orbit of S approaches I, while the orbit of I never leaves home.

## What the painter could never see

Return to the painter on page 611. A square and its sheared image require equal amounts of paint. We might have blamed the choice of area for missing the tilt. Perhaps a more sensitive instrument could detect it.

![A square is carried to a slanted image and to a nearly square image. The unchanged square at the right represents the identity motion.](figures/return29b.svg)

Now the objects on trial are the motions themselves. Require the instrument to report the same value in every linear coordinate system. Require also that tiny changes in the matrix near the identity produce tiny changes in the reading.

Together these conditions force the instrument to miss the difference between a shear and doing nothing at all.

A polynomial in the matrix entries is continuous, since it is built from finitely many additions and multiplications of entries and constants. So every polynomial invariant of conjugation faces exactly this obstruction.

### A direction for the next chapter

The readings agree both ways. The journey works only one way. What information would we keep if, beside each object, we recorded which others it can approach?
