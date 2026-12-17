# Notes and sources

## What the arguments use

The same picture can play several roles in a proof. The hinged frame supplies a bound, the tilted grid tests whether a factorization is necessary, and the lamp at the origin supplies a term that would otherwise be easy to lose. See page 866 for background facts, page 867 for a worked circle and page 868 for quoted results.

### The nine parts

I    Geometry and invariance
II    Tensors and the cost of a restriction
III    Relations and small errors
IV    The geometry of numbers
V    Dual lattices and waves
VI    Infinite sums and integration
VII    Change and reconstruction
VIII    From Fourier coefficients to scale
IX    Zeta and the functional equation

### Further reading

The source pages separate classical results from recent manuscript claims. A cited theorem can have wider scope than the special case developed here.

## I    What the ruler leaves undecided

A length reading is one number. A rule explaining what it means must say which changes are allowed. Turning both rods together preserves their angle. Moving the hinge can change the angle. On page 7 the same determinant responds differently to the two experiments.

### Why the irrational scale is allowed

The proof on page 35 first obtains linearity for rational multiples. For a real number t choose the decimal cut after n places, calling it r. The distance between rz and tz is at most N(z) times 10 to the power −n. It tends to zero even if t has no repeating decimal expansion.

The triangle inequality bounds a change in norm by the norm of the change. Apply it to the two inputs rz + y and tz + y, then to rz − y and tz − y. Both measured lengths converge. Their squares converge too, since the difference of squares is a vanishing difference times a bounded sum. This justifies the limit in the polarization argument.

### Why the ellipse stays

A stretched Euclidean ruler still satisfies the parallelogram identity. Page 36 separates that fact from invariance under the ordinary rotations of the original coordinates. Without the ellipse, the circle could seem forced by a weaker hypothesis than the one we actually need.

## II    Which array pays the cost?

Page 59 describes a result reported in [4]. Fix finitely many sites in the plane. A shared label with d choices contributes half the perimeter of its sites’ convex hull times log₂ d. A segment contributes its length times log₂ d. A single point contributes zero. Independent labels add these costs.

### A small experiment with the two errors

Take two sites one unit apart. One shared bit is the identity matrix of side two. With n copies, order the binary addresses alike at both ends. The target is an identity matrix of side 2 to the power n. Its weight is n and its Frobenius norm is the square root of that side length.

Change just one diagonal entry by 1. The relative Euclidean error tends to zero, yet 1 fails every positive power-of-two divisibility test. Now change one entry by 2 to the power n. This passes divisibility by that same power, while its relative Euclidean size grows like the square root of the side length.

### Keep track of the quantifiers

The reported theorem allows a sum of restricted wire products. The binary precision condition is on their sum Z. Both error tests refer to their own arrays in the same decomposition. The lower bound concerns at least one wire product. The experiment above compares the tests. It supplies no cheap construction and proves no general lower bound.

## III    Which coefficients are unknown?

The tables on page 160 ask for a polynomial that vanishes at specified points. Each monomial supplies a column. A vector of coefficients in the kernel gives a relation on those rows. To ask for rational coefficients we must say so. A kernel over the reals can be larger than the rational solutions suggest.

### One row that changes its answer

Consider the row with entries 1 and √2. Over the reals the weights −√2 and 1 give zero. Over the rationals, any solution with nonzero second weight would express √2 as a ratio of rational numbers. A zero second weight forces the first to vanish as well.

The two statements concern exactly the same row. Only the permitted weights changed. Similarly, failure to find a relation in a fixed list of monomials rules out just that list of possibilities.

### Why a formal derivative appears so early

On page 150 the derivative is a polynomial obtained by factoring a difference. The construction needs no limiting quotient. On page 152 a positive integer cannot annihilate a nonzero rational coefficient. In characteristic two the coefficient 2 disappears. Page 515 shows the consequence for the square. The later example identifies a precise hypothesis used by the earlier proof.

## IV    The small fact behind cancellation

Page 10 uses inverses modulo a prime. Page 226 constructs them by permuting remainders. The following argument proves the cancellation fact that makes the permutation work and also justifies the product of primes on page 11.

Let p be prime and a an integer not divisible by p. Among the positive integers of the form up + va with u,v integers choose the smallest, g. Such integers exist since p is one of them.

Divide p by g with remainder. The remainder is another integer combination of p and a. If positive it would be smaller than g. Thus g divides p. Repeat with a to see that g divides a as well. Since p is prime and does not divide a, g must be 1.

### Two uses of the same equation

Reducing up + va = 1 modulo p shows that v is an inverse of a. If p divides ab, multiplying the equation by b also shows that p divides b.

For distinct primes dividing a nonzero integer, remove one prime at a time. Every other prime still divides the remaining quotient by the cancellation just proved. Hence the product divides the integer. Repeated splitting into smaller factors gives existence of prime factorization for integers above one. Cancellation shows that any two prime lists agree up to order.

The Gaussian integer argument on page 267 earns this reasoning again with a different division rule.

## V    Why the reciprocal is a transpose

Put the lattice generators in the columns of an invertible real matrix M. We want the columns of a second matrix B to give reading 1 on their own generators and 0 on the others. The table of readings is the transpose of B multiplied by M. This table must be the identity.

Consequently B is the transpose of the inverse of M. Taking absolute determinants shows that the two fundamental cell volumes multiply to one. There is no assertion that either volume separately equals one.

### The convention matters

The wave on page 319 counts whole turns. An integer reading therefore gives 1 on the unit circle. With a phase measured directly in radians, a full turn requires 2π. Mixing these conventions can change every reciprocal spacing in a calculation.

### A small check

Take the rectangle with sides 2 and 3 along the axes. The whole-turn reciprocal has sides 1/2 and 1/3. Its area is 1/6. A unit horizontal frequency gives an integer reading on every original lamp, but it is already twice the shortest horizontal reciprocal step.

That last observation is the source of an ambiguity. Sampling tells us which frequencies agree on the grid. It need not identify which one generated the readings. Compare the five lamps on page 391.

## VI    What the area argument assumes

One background property of the real numbers is the existence of a least upper bound for each nonempty set bounded above. It appears in the price argument on page 90 and the convergence argument on page 334. Negating a set turns the upper statement into the corresponding lower one.

### Fill a gap between rectangles and curves

On page 467 we use integrability of a continuous function f on a closed bounded interval. Here is the missing argument. First f is bounded. Otherwise bisect repeatedly, keeping a closed half on which its absolute value is unbounded. The left endpoints have a supremum belonging to all the retained intervals. Continuity there contradicts unboundedness on every one of them.

For a prescribed positive height tolerance, split every interval whose spread exceeds that tolerance into two equal halves. If this process never finished, we could keep a half with arbitrarily many further subdivisions at each stage. The same common-point argument would contradict continuity, since all values sufficiently close to that point are within a third of the tolerance of its value.

Hence some finite partition has spread at most the tolerance on every piece. The difference between its upper and lower sums is at most the tolerance times the interval length. Apply page 422. A one-point interval has integral zero directly.

This proof uses completeness and continuity. No derivative is required.

## VII    Four questions about a square

The word square has been doing several jobs. A useful way to keep them apart is to try removing one hypothesis at a time.

### A local question

A differentiable path constrained to a circle has perpendicular velocity by page 525. A stationary point also passes this test. Prescribing the rotating velocity at every point is a stronger requirement. Its uniqueness argument appears on page 543.

### A question about a whole family of norms

The two-lamp calibration in Chapter 29 uses a norm on every finite list, unchanged by reordering and padding with zeros, and multiplicative under tensor products. Page 537 supplies an octagonal counterexample to the idea that a single mixer test on pairs would suffice. Pages 538–541 give the calibrated proof. The general classification is due to Aubrun and Nechita [21].

### A question about powers

The square in the real product rule produces two equal contributions. Page 515 tests this statement in another field. Counting the contributions is still valid when their sum vanishes.

### A question about waves

The conservation calculation on page 543 uses a quarter turn to make a dot product vanish. The tangent construction on page 553 asks the separate existence question. A proof that two motions cannot disagree does not by itself produce a motion.

## VIII    Where each limit is paid for

Suppose two procedures both use the word sum. One may involve finitely many lamps and the other infinitely many. The estimates below explain why the distinction matters.

### A Fourier coefficient

In Chapter 32 the translated Gaussian tails are controlled over a whole period. Truncate the translates first. The integral of the omitted part against a unit wave is bounded by its maximum absolute size on a period of length one. Only after controlling that error do we unfold the intervals.

### A reconstruction

Even a correct list of coefficients needs a uniqueness argument. The Fejér averages in Chapter 33 recover a continuous periodic function. The point mass there acts on test functions. Assigning a very large ordinary value to one point would give a different operation.

### A change of scale

For positive real weights on page 670 the lamps cannot cancel. The two inequalities on page 810 justify the exchange of summation and integration. In Chapter 40 the weights rotate. Absolute bounds there replace the earlier ordering argument.

### Why one dimension matters

The one-dimensional Gaussian contributes a factor of one over the square root of the scale. A product in two perpendicular coordinates contributes its square. On page 813 the same two-dimensional scale law survives a change to leaning lattice coordinates.

## IX    From agreement to exclusion

Page 735 uses convergence of a Cauchy sequence of complex numbers. For a real Cauchy sequence, every sufficiently late tail has arbitrarily small spread. Its terms are bounded since the discarded beginning is finite. The infima of the tails increase toward their supremum, which lies between the infimum and supremum of every tail. The shrinking spreads force convergence to that number. Apply this to both coordinates.

### Three steps with different conclusions

On page 739 agreement at points accumulating inside a connected open domain proves uniqueness among holomorphic functions. Existence for the completed function was supplied by the integral on page 713.

On page 771 the functional equation pairs values. The polynomial on page 776 shows exactly why these symmetries and real-axis positivity still permit zeros off the middle line.

On page 782 a different ingredient enters. The Euler product controls a combination of three heights to the right of one. An assumed zero on the boundary would make the combination tend to zero. The order comparison excludes that zero.

### One last domain check

Page 794 proves the infinite mean-square identity only to the right of one. A convergent numerical expression on the other side of an equality cannot extend a proof that depended on a uniform tail estimate. This is a good place to mark the last legal use of that estimate in the margin.

## Sources I    Geometry and arithmetic

Bracketed reading notes at the ends of chapters link to their sources. The entries here give additional routes into the arguments. Select its bracketed number to open the source. Page numbers in the prose refer to this volume.

[1] P. Jordan and J. von Neumann, On Inner Products in Linear, Metric Spaces (1935). The real polarization proof begins on page 33.

[23] V. Strassen, Gaussian Elimination Is Not Optimal (1969). See the seven products on page 98 and the separate circuit comparison on pages 100–103.

[5] Y. Zhao, Graph Theory and Additive Combinatorics. The construction on pages 74–82 uses arithmetic progressions and the sphere method of Behrend.

[14] E. Croot, An Outline of the Thue-Siegel Theorem (2007). Compare the coefficient counting argument on page 186.

[15] N. Mascot, number theory lecture notes, section 7.3. Blichfeldt’s lemma supplies the collision used in Minkowski’s theorem.

[18] K. Conrad, The Gaussian Integers. Compare the role of division on pages 251–268 with the integer cancellation proof in these notes.

[21] G. Aubrun and I. Nechita (2011), Theorem 1.1 on multiplicative norms. The extra calibration in our application selects the quadratic case.

## Sources II    Analysis and waves

[24] J. Lebl, Basic Analysis I. Compare real completeness, continuous functions, the mean value theorem and integration with Chapters 20 and 24–27.

[25] E. M. Stein and R. Shakarchi, Fourier Analysis, An Introduction (2003). See periodic reconstruction, the Gaussian, Poisson summation and theta functions. Our frequencies count cycles per unit length.

[26] MIT Fourier series notes on Cesàro means. Compare the positive kernel and uniqueness argument in Chapter 33.

[27] E. M. Stein and R. Shakarchi, Complex Analysis (2003). Compare Goursat’s triangle argument, local primitives and power series with Chapter 39. We use circular Fourier coefficients for the expansion.

[28] NIST Digital Library of Mathematical Functions, section 5.2. Compare Gamma, its poles and its reciprocal with pages 759–761.

[29] NIST Digital Library of Mathematical Functions, section 20.7. Compare the theta transformations with Chapter 35. Check the nome and the factor π before translating formulas.

[30] NIST Digital Library of Mathematical Functions, section 25.4. Compare the completed zeta functional equation with page 771. Our factor s(s − 1)/2 removes the poles.

## Sources III    Zero tests and prime dials

[31] T. Tao, The Riemann zeta function and the prime number theorem, 246B Notes 4 (2021). Compare the trigonometric identity attributed to Mertens. Chapter 43 uses logarithms of lengths of finite Euler products before passing to a limit.

[32] H. Hedenmalm, P. Lindqvist and K. Seip, A Hilbert space of Dirichlet series and systems of dilated functions in L²(0,1). For further study of the prime-variable method associated with Harald Bohr and the geometry of Dirichlet series.

### A distinction about the average

In Chapter 44 we first use finitely many monomials. The proof only needs the average of each nonconstant frequency to tend to zero. We do not appeal to an infinite-dimensional equidistribution theorem.

### How to read the research notes

The next page identifies manuscripts by edition. A statement of what a manuscript reports is a guide to reading it. A complete verification would have to check the proofs and the dependencies in that particular edition. No conclusion in Chapters 37–44 relies on the research claims listed there.

## Research editions and scope

[4] OpenAI, Arithmetic tensor geometry, 11 December 2026. Pages 58–59 preview the planar two-error statement. The exact cut bound is proved separately. See [C] for the geometric cost.

[9] OpenAI, The matrix multiplication exponent is nine fourths, 24 November 2026. The reported value is an external input on pages 104–105 and in the comparison on page 109. Page 103 proves the connection with asymptotic rank without that value.

[C] OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, 24 November 2026. A bit shared among several sites costs the mean width of their convex hull. For a triangle this is half its perimeter.

[13] OpenAI, Schanuel’s conjecture, 11 December 2026. Page 155 proves a conditional implication for π − e. Our constructed pair on page 152 uses a separate elementary argument.

[A] OpenAI, The extended Riemann hypothesis for Dedekind zeta functions, 11 December 2026. Compare the shared-label calibration with page 110. The proof of the open strip in Chapter 43 never uses this manuscript.

[B] OpenAI, The abc conjecture, 11 December 2026. The outline describes the geometric tensor functional on an identity matrix and a shared index. Agreement on these examples gives no automatic transfer of a proof.

[33] OpenAI mathematics repository, revision history. Check the edition before comparing theorem statements. The entries above describe the named editions only.

## What we import

### Rank and determinant

We use Gaussian elimination. In echelon form the nonzero rows are independent. The pivot columns are independent and span the columns. Reversible row operations preserve row space and all column relations. Both ranks therefore count pivots. With m rows there are at most m pivots.

We use the determinant in arbitrary dimension, linear in each column separately, zero on repeated columns and one on the identity. Scaling the columns gives the diagonal rule. Adding a multiple of another column adds a determinant with a repeated column, hence zero.

For rows (1, 2, 0), (0, 3, 4), (2, 0, 5), expand along the first row. The first minor gives 15. The second gives 0 − 8. Including the alternating sign gives 15 − 2(−8) = 31.

### Length, area and change

Chapter 3 takes the triangle inequality for p-norms with p at least one as given. The rational-to-real step in polarization is explained on page 853. From Chapter 20 we assume the usual real powers of positive bases, circle area and circumference.

We use volume over a disk for continuous bounded heights. Inner and outer grids differ only near the circle. Their area gap tends to zero, so multiplying it by a height bound makes the possible volume gap vanish. Integrability passes to a subinterval by inserting its endpoints into the partition and keeping only its part of the upper and lower sum gap.

Chapter 30 takes arc length and addition of signed angles in radians from geometry. It identifies the velocity of an existing rotation. Uniqueness alone would not construct the motion.

## A circle before the general law

### A numerical reading for Chapter 39

Take f(z) = 1/(1 − z) on the circle z = E(u)/2, where E(u) makes one positive turn as u goes from zero to one. At u = 0 the reading is 2. Halfway round it is 2/3. How much of the profile belongs to the second wave?

Add the powers of z from degree zero through N. Multiplying this sum by 1 − z leaves 1 minus the next power. The omitted tail of f therefore has length at most twice (1/2) raised to N + 1, at every angle.

Correct by E(−2u) and average. In the finite sum only the term z² survives for N at least two. It gives 1/4. The tail changes the average by at most its uniform bound, so the exact reading is 1/4. At radius 1/3 the same calculation gives 1/9. Return to page 726 to find out why the square appears.

### One distance for the entire rectangle

Suppose a continuous function on a closed bounded rectangle fails to have one distance for some positive output tolerance. For each positive n choose two points less than 1/n apart with outputs separated by at least the tolerance.

Quarter the rectangle and keep a closed quarter containing infinitely many first points. Repeat. Choose a pair from each retained rectangle by its first point, always increasing the index. The first points approach the common point of the nested rectangles because their diameters shrink to zero.

The second points approach it too. Their distance to it is bounded by the distance of the first point plus the gap between partners. Both tend to zero. Continuity forces both outputs toward the same value, a contradiction. Apply this on page 728.

## Which bounds do we quote?

### An algorithm and a lower bound

Strassen’s seven products [23] give the construction on page 98. Expanding it checks the upper bound. Proving that six cannot work is a different question.

For multiplication in a finite-dimensional associative algebra with identity, the Alder–Strassen lower bound for bilinear rank is twice the dimension minus the number of maximal two-sided ideals. We quote this theorem. See A. Alder and V. Strassen, On the algorithmic complexity of associative algebras (1981).

For square matrices the only proper two-sided ideal is zero. Indeed, if a matrix in an ideal has a nonzero entry, multiplication on the left and right by single-entry matrices selects that entry and places it anywhere. Scaling and adding then gives every matrix. So at side four the bound is twice 16 minus one, or 31.

### The circuit convention

Page 101 counts exact operations over the reals. Allowing division by nonzero rational functions in an identity does not lower this exponent. Strassen’s division elimination for bounded-degree outputs gives constant-factor overhead here because the outputs have degree two. We quote this result from V. Strassen, Vermeidung von Divisionen (1973).

### Research comparisons

Page 865 identifies the research manuscripts separately. The reported exponent enters the numerical comparisons in Chapter 7. Neither the seven-product expansion nor the finite bound above uses it. The conditional argument on page 155 and the elementary construction on page 152 also have different premises.
