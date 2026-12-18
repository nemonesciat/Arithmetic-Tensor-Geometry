# The geometry of a Dirichlet series

## A visitor with one request

Give a visitor a list a of squared length one. She may choose its signs and magnitudes. Ask her to make a single reading as large as possible at a real position σ.

> a(1) + a(2)2^(−σ) + … + a(N)N^(−σ)

The weights are the very lamps we have just studied. Draw their row as an arrow. Our visitor chooses a unit arrow and we read its projection against the first.

![A unit arrow turns toward the weight vector. Its largest reading occurs at alignment.](figures/project96.svg)

The largest possible reading is the length of the weight row. She attains it by dividing that row by its own length.

## How far can the visitor reach?

Write s = σ + it. For complex scores use the inner product that multiplies the first entry by the conjugate of the second and sums. Take the testing row k_s with entries n^(−σ) exp(it log n). Conjugation gives exactly the turn we need.

> D_a(s) = the inner product of a with k_s.

When σ > 1/2, the squared length of k_s is ζ(2σ). Cauchy–Schwarz applied to magnitudes gives absolute convergence for every square-summable a. It also gives the exact norm of the reading, √ζ(2σ), by taking the normalized testing row.

At σ ≤ 1/2, normalized finite pieces of that row give arbitrarily large readings. No one constant bounds the readings of all finite unit lists. This conclusion concerns the whole family of lists.

## The angle between two requests

Stand at two real positions u,v greater than one half. The test arrows have inner product ζ(u + v). The cosine of their angle is

> ζ(u + v) / √(ζ(2u)ζ(2v)).

Their normalized entries are precisely the positive square roots of the integer probabilities in Chapter 94. This is the same measurement that compared two sources on [page 1473 (Chapter 80)](80-axes.md).

Hold v fixed. As u falls toward one half the numerator stays finite because v + 1/2 exceeds one. The denominator grows without bound. The two normalized requests approach a right angle.

What if both visitors walk toward the same boundary? Surely if the distance between their positions goes to zero, their arrows must eventually agree?

## Two visitors at the edge

Put u = 1/2 + a and v = 1/2 + ca with c fixed and positive. For t > 0, comparison with the integral of x^(−1−t) from one to infinity gives

> 1/t ≤ ζ(1 + t) ≤ 1 + 1/t.

Multiply by t. The trapped quantity tends to one as t decreases to zero. Use this three times in the angle formula, with t equal to (1 + c)a, 2a and 2ca.

### Result 96.1    The limiting cosine at the boundary

> limiting cosine = 2√c / (1 + c).

At c = 4 the visitors approach the same point and their normalized arrows approach an angle with cosine 4/5. Its sine is 3/5.

We have met a familiar triangle. The arithmetic and geometric means of the two distances to the boundary have decided which triangle it is.

![At relative speed four a familiar triangle gives the limiting angle.](figures/angle96.svg)

## Two visitors walk toward the same door

Put the visitors at 1/2 + h and 1/2 + 4h. Their distance is 3h. Choose h so small that the two marks fall within the same pencil stroke. What angle should we draw between the unit arrows that represent their questions?

The limiting cosine is 4/5. We know the other leg. Draw a triangle with sides three, four and five.

![The relative approach fixes a familiar right triangle in the limit.](figures/trial1622.svg)

| Ratio c | 1 | 4 | 9 | 16 |
| --- | --- | --- | --- | --- |
| Cosine | 1 | 0.8 | 0.6 | 8/17 |
| Sine | 0 | 0.6 | 0.8 | 15/17 |

Give the first visitor a unit list pointing exactly along the second testing arrow. How much of the best possible answer does the first receive? The fraction tends to four fifths. The lost squared share tends to nine twenty-fifths.

Keep just the first hundred places and repeat. Each entry of each testing row tends to the same positive number as its partner. The two normalized rows now approach one another. Their cosine tends to one.

We have found another order of limits. With any fixed shelf the angle disappears. To preserve that triangle we had to let the visitors see the whole shelf first.

## A different visitor called zeta

The ordinary zeta series has a(n) = 1 for every n. This list has infinite squared length. The preceding theorem about all square-summable lists cannot be applied to it.

For σ > 1 the zeta series itself converges absolutely and its tail in magnitude is at most N^(1−σ)/(σ − 1), uniformly in the clock time. Both partial and full magnitudes are bounded by ζ(σ).

For nonnegative x and y bounded by B, factor the difference of their fourth powers. It is at most 4B³ times their distance in absolute value. Thus the error in the fourth mean on any interval is at most

> 4ζ(σ)³ N^(1−σ)/(σ − 1).

Choose N first to control this error and the tail in Chapter 95. Then choose the listening time for that one shelf. This proves the same fourth mean for ζ(σ + it) itself when σ > 1.

## Workshop

### 1    A short request

At σ = 1 and N = 2 find the maximizing real unit list with positive reading.

### 2    An unbounded family

At σ = 1/2 show that the maximum over unit lists through N is at least √log(N + 1).

### 3    The same ray

When do the normalized testing rows for two real positions above one half agree?

### 4    Reverse the walk

Replace c by 1/c. Why does the limiting cosine stay the same?

## Workshop    /    A longer look

### 5    A fifth visitor

Take c = 9. Find the limiting cosine and sine. Derive a formula for the sine for general c.

### 6    A divergent reading

At the real point σ = 1/2, take a(1) = 0 and a(n) = 1/(√n log n) for n at least two. Prove the list has finite squared length and the reading diverges.

### 7    No solution printed    /    A complex angle

For two positions on the same vertical line above one half in real part, express the magnitude of the normalized inner product using ζ. Why is it at most one?

### 8    Investigation    /    An uneven race

Let the two distances be a and a². Determine the limiting angle. Can both visitors approach the same boundary point while their normalized requests become perpendicular?

## Worked solutions

### 1    A short request

Normalize (1,1/2) to (2,1)/√5. The reading is √5/2.

### 2    An unbounded family

Its square is the harmonic sum through N, which dominates the integral from 1 to N + 1 of 1/x.

### 3    The same ray

Their first entries force the scaling between unnormalized rows to be one. Their entries at two then force the positions to agree.

### 4    Reverse the walk

Multiply numerator and denominator by c. Exchanging the visitors and choosing the second distance as the unit describes the same angle.

## Worked solutions    /    A longer look

### 5    A fifth visitor

The cosine is 6/10. The sine is 8/10. In general the missing numerator squared is (1 + c)² − 4c = (1 − c)². Take the absolute difference of 1 and c and divide by their sum.

### 6    A divergent reading

The squares give 1/(n(log n)²). The integral test with y = log x gives a convergent integral of 1/y² from log 2 onward. At the proposed point the extra factor 1/√n gives 1/(n log n). The same substitution leaves the divergent integral of 1/y.

### Check the direction of turning

For 7. Conjugate the entries of just the second testing row. The exponents on n now add in their real parts and subtract in their imaginary parts. Bound the absolute sum before normalizing.

For 8. In the three integral comparisons use 2a, 2a² and a + a². The factors tending to one cause no difficulty even as the ratio of the two distances tends to zero.

## Which half did we find?

The half in the testing problem came from squaring n^(−σ). The half in the functional equation of Volume I was the fixed real part under reflection from s to 1 − s. Our calculation puts the two lines on the same drawing.

It gives no reason for a zero to lie there. Indeed our inner product used ζ at a sum of real parts greater than one. We have never evaluated a zero by this construction.

### Notes and sources    /    Classical

The fourth mean for σ > 1 is an application of the classical mean value theorem for absolutely convergent Dirichlet series, applied to the square of the series.

The testing row is the vector representing point evaluation in the Hilbert space of square-summable Dirichlet coefficients. The angle calculation and the fourth mean above follow from the displayed estimates. Volume I, Chapters 41–43 explain the continuation and the separate issue of zero location.

Bring the two visitors back to the frame with four equal sides. We know its missing diagonal now.
