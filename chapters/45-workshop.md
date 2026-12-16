# From a square to the zeta function

## The frame on your desk

Draw two arrows of length 5 from the same corner. Call them u and v. Their tips and the sum u + v determine the other three corners of a frame. Imagine a lamp at every integer combination of the arrows.

![A square and a leaning frame each have sides of length five. The leaning frame uses a three four five triangle.](figures/frame45.svg)

Your task is to decide which lamp measurements detect a moving hinge, then recover a functional equation from the square. Keep one drawing large enough to add the reciprocal arrows later.

### Three places to pause

Pages 798 through 803 contain the investigation. A short hint for each stage appears on page 804. The worked argument begins on page 805. The last challenge has its own solution on page 813. Try writing a reason beside each equality before looking at the solutions.

The final problem changes the shape of the frame again. It tests whether the mechanism you found survives the change.

## I   Detect the hinge

Set u = (5,0). Take v = (0,5) for frame A and v = (3,4) for frame B. Use the two arrows as columns of a matrix M.

### 1   A measurement that misses

Compute the squared Frobenius norm of each M. Predict what happens to it if the hinge moves continuously with both rods rigid. Is the coordinate sum of all four entries equally dependable?

### 2   A measurement that sees

Write down the Gram matrix G of each pair. Verify directly that det G equals the square of the area. Which entry changes when the hinge moves?

### 3   No coordinates supplied

A third frame has the same side lengths. Its long diagonal measures 9. Find its area without choosing axes. Would a photograph showing just the four lengths and that diagonal tell you which side of u the other arrow lies on?

### 4   A limit

As the hinge closes completely, which of the following can stay bounded away from zero? Consider the first rod length, the absolute determinant and the smallest possible length of Mx for a unit vector x.

## II   Put the lamps in rows

A lamp with address (m,n) stands at mu + nv. At scale t > 0 its brightness is exp(−πt |mu + nv|²). Denote the sum over all integer pairs by S(t).

### 5   One address

Find the squared distance as a polynomial in m,n for each frame. Compare the two addresses (1,1) and (1,−1). Which frame distinguishes them?

### 6   A test with four lamps

Make a two by two table of brightnesses at m,n equal to 0 or 1. If every brightness factors as a function of m times a function of n, what must the determinant be? Test each frame at every positive t.

### 7   All the lamps

For frame A, express S(t) using Θ. Explain how to justify the product by first summing over finite squares. What is S(t) for the rescaled square with both rods divided by 5?

### 8   A warning about coordinates

Does the failure of a product in the chosen coordinates prove that no other lattice basis can separate the sum? State exactly what the four-lamp test has proved.

## III   Build the reciprocal frame

A reading arrow a assigns the number a · x to position x. Find arrows a,b with

> a · u = b · v = 1,     a · v = b · u = 0.

### 9   Draw first

For frame B, which rod is a perpendicular to? Draw its possible direction, then solve for both arrows. Repeat for A.

### 10   All whole readings

Prove that the arrows reading integers at every lamp are precisely the integer combinations of a,b. Find the area of the reciprocal cell for each frame. Compare it with the area you found on page 798.

### 11   Reconstruct the sum

Use the Gaussian transform and the lattice summation rule of Chapters 31 and 34. Name the reciprocal brightness sum S*(t) using the same convention as S(t). Find the two missing quantities in

> S(t) = C(t) S*(q(t)).

Check the result by applying the rule twice. In the square case compare with the product of two one-dimensional identities.

## IV   Recover a line from a square

Use the square after dividing both rods by 5. Its reciprocal is itself. You have two expressions for S(t), one from the rows and one from the reciprocal lattice.

### 12   A square root with a reason

Eliminate S from those expressions to recover the transformation of Θ(t). Why is the sign of the square root determined? Which fact about the lamp readings would fail for complex signed weights?

### 13   Remove the origin

Write R(t) for the total of the strictly positive integer lamps on a line. Recover R(t) from Θ(t), then transform R(t). Identify the term you would miss by treating the positive half-line as a full lattice.

### 14   An experimental check

Set t = 1/4. Bound R(4) above by a geometric series and below by its first term. Use those bounds to locate R(1/4) in an interval shorter than 1/100,000. How much of its value comes from the correction alone?

## V   Give the lamps a scale

For this page take s real and greater than one. Weight brightness by t^(s/2) and integrate with relative widths dt/t over all positive scales.

### 15   A single lamp

For the lamp at n ≥ 1 substitute v = πn²t. Determine the dependence on n and identify the remaining integral. Why are relative widths helpful here?

### 16   An infinite row

Start with the first N lamps. Pass to the infinite sum by first working on a closed scale interval [a,b] with a > 0. Give both inequalities needed to identify the full integral with the sum of all separate integrals. You may use positivity.

### 17   Split and invert

Split at one. Keep A(s) for the integral from one upwards. In the lower part use your answer to Problem 13 and invert the scale. Find the reflected label and integrate the origin correction.

### 18   Remove the poles

What quadratic factor removes the two possible poles, respects reflection and turns the origin correction into the constant 1/2? State your resulting formula for ξ.

## VI   Decide what has been proved

### 19   Change the domain

A student says, “Every step of the lamp calculation worked for positive real s above one. So the same integral works at −1 by reflection.” Locate the failure. Name the expression which does work there.

### 20   Close the argument

List the facts about holomorphic functions needed to connect the scale calculation to the complex series on Re s > 1. Explain why agreement at 2 alone would be insufficient.

### 21   Test a purported consequence

A second student writes, “Every zero of ξ is carried to a zero by reflection. Therefore every zero is fixed by reflection.” Give a counterexample to the inference. Which operation really fixes the vertical middle line point by point?

### 22   Change the frame again

Return to B. Rotate each original arrow by a quarter turn counterclockwise and divide by the original area. Do the new arrows generate its reciprocal lattice? Find the uniform rescaling of B that gives area one. Does its full lamp sum then obey a reflection rule even though the four-lamp determinant was nonzero?

## Hints • one step at a time

### I   Length and area

The long diagonal is a sum after choosing the sign of v. Expand its square. To test a nearly closed frame use the input (1,−1)/√2.

### II   A small determinant

A product table must satisfy B(0,0) B(1,1) = B(0,1) B(1,0). Compare exponents before computing any exponentials.

### III   The reading arrows

Test a reading at the two generators first. To find the scale factor of the planar Gaussian, multiply two one-dimensional factors. Keep the cell area separate.

### IV   The central lamp

Take the positive square root before removing the origin. For n ≥ 1 use n² ≥ n to replace a difficult tail by a geometric one.

### V   The two limits

A finite sum of lamps lies below the full sum. In the other direction, every compact interval contributes at most the total of all the single-lamp integrals. Grow the interval last.

### VI   A rotated copy

Write J(x,y) = (−y,x). Compute (Ju) · v and (Jv) · u. A minus sign or an exchange of generators leaves the lattice unchanged.

## I   A ruler and an area

### 1   The first reading

Each column contributes 25 to the squared Frobenius norm. The total is always 50. The sum of entries changes from 10 to 12. It depends even on how we turn the whole drawing.

### 2   The second reading

The Gram matrix has rows (25,c) and (c,25), where c = u · v. Both off-diagonal entries record the same change. In A we have c = 0. In B we have c = 15. Thus

> det G = 625 − c²

gives 625 and 400. The ordinary determinants of the column matrices are 25 and 20, precisely the corresponding areas.

### 3   Working from the diagonal

The larger squared diagonal is 50 + 2|c|. Therefore |c| = 31/2. Squaring the area gives 625 − 961/4 = 1539/4. The area is 9√19/2. Reflection across the first rod preserves these data and reverses the side.

### 4   Closing

As v approaches u, the unit input (1,−1)/√2 produces (u − v)/√2, tending to zero. The area tends to zero too. The first rod stays at length 5.

## II   A mixed term becomes visible

### 5   From arrows to addresses

In A the squared length is 25(m² + n²). In B add 30mn. The two addresses give 50 and 50 in A, but 80 and 20 in B.

### 6   Test for separation

Put q = exp(−πt), so 0 < q < 1. The top row in both tables is (1,q^25). The bottom row starts with q^25. Its last entry is q^50 in A and q^80 in B.

The two determinants are zero and q^80 − q^50 respectively. The second is strictly negative. A single separated product would have proportional rows.

### 7   From a box to the plane

In A each entry equals q^(25m²) q^(25n²). Summing over |m|,|n| ≤ N gives a square of a finite sum. Increasing N collects every lamp with positive weights, giving Θ(25t)². After rescaling we have Θ(t)².

### 8   The scope of the test

The nonzero minor prohibits a separated product in these coordinates. Changing the lattice basis changes which four lamps sit at these addresses. That requires a new argument.

## III   Read every lattice point

### 9   Solve the two small systems

In B, a is perpendicular to v. Its first entry is 1/5. Its second entry y solves 3/5 + 4y = 0. The two arrows are

> a = (1/5,−3/20),       b = (0,1/4).

In A the arrows are (1/5,0) and (0,1/5).

![The reading arrows in frame B and the original rods, drawn with different scales for legibility.](figures/dual45.svg)

### 10   Why the list is complete

If a reading arrow gives integers j,k on u,v, subtract ja + kb. The remainder is perpendicular to both independent rods, hence zero. Conversely ja + kb reads jm + kn at the lamp (m,n), an integer.

The reciprocal areas are 1/20 for B and 1/25 for A. Each original cell area times its reciprocal cell area equals one.

## III   Follow the two scale factors

### 11   Transform the lamp

Let V be the area of a fundamental cell. The function exp(−πt |x|²) in two dimensions is a product in ordinary perpendicular coordinates. Each coordinate contributes a factor 1/√t to the Fourier transform and replaces t by 1/t.

This separation of the continuous Gaussian is valid even if the lattice rods lean. Sampling on a leaning grid was the operation that spoiled the earlier factorization.

The lattice rule adds the factor 1/V. Therefore

> S(t) = S*(1/t)/(Vt).

### Return trip

The reciprocal of the reciprocal has the original generators as its reading arrows. Its cell area is 1/V. At scale 1/t the return factor is Vt. The two factors cancel.

For A we can check independently. The transformed expression is Θ(1/(25t))² divided by 25t. Applying the one-dimensional rule twice to the two factors of Θ(25t)² gives exactly that result.

## IV   One line of light

### 12   Take a square root

The unit square has V = 1 and its reciprocal is the same square. We obtain

> Θ(t)² = Θ(1/t)² / t.

Every term is positive, so Θ(t) = Θ(1/t)/√t. Equality of complex squares alone would leave a sign choice.

### 13   Subtract one lamp

The two directions give equal contributions. Substitute Θ(t) = 1 + 2R(t) and rearrange.

> R(t) = R(1/t)/√t + (1/√t − 1)/2.

The correction is the difference between the transformed central contribution and the single lamp we removed, divided by two.

### 14   A compressed interval

Put q = exp(−4π), about 0.00000349. Then q ≤ R(4) ≤ q/(1 − q). Consequently

> 1/2 + 2q ≤ R(1/4) ≤ 1/2 + 2q/(1 − q).

The width is 2q²/(1 − q), below 1/100,000 even using q < 1/1000. The correction supplies exactly 1/2.

## V   Add the measured areas

### 15   A single change of variable

The substitution v = πn²t leaves dt/t = dv/v. The weight becomes v^(s/2) π^(−s/2) n^(−s), while the lamp becomes exp(−v). The integral is

> π^(−s/2) n^(−s) Γ(s/2).

### 16   Prove equality in both directions

Call the total of these separate areas B and the improper integral of the full weighted row I. At first allow I to be infinite. We know B is finite because s > 1.

For every N the integral for the first N lamps is at most I. Let N grow. This gives B ≤ I.

On a fixed interval [a,b] the omitted lamps are bounded by the tail of Σ exp(−πan), using n² ≥ n. The scale weight with ordinary widths is bounded there. Thus the integral of the sum on this interval is the limit of the finite integrals there, each at most B.

Let a decrease to zero and b increase without bound. We obtain I ≤ B as well. Hence

> I = π^(−s/2) Γ(s/2) ζ(s).

## V   Fold the lower scales

### 17   Keep both contributions

The upper integral is A(s). In the lower part, the term R(1/t)/√t changes the exponent from s/2 to (s − 1)/2. Inverting then changes its sign. The resulting integral is A(1 − s).

The two elementary terms of the correction contribute

> 1/(s − 1) − 1/s = 1/[s(s − 1)].

Each lower endpoint term vanishes because s > 1.

### 18   The normalization

A quadratic vanishing at 0 and 1 must be a constant multiple of s(s − 1). Reflection changes both signs after exchanging the factors. Multiplication turns the rational correction into that constant. Choose 1/2 to obtain

> ξ(s) = 1/2 + s(s − 1)[A(s) + A(1 − s)]/2.

At this stage the equality with the measured product has been established for real s > 1. The right side is meaningful much farther afield. The distinction matters in the last three steps.

## VI   The scope of the proof

### 19   Which integral?

At s = −1 the original weight is t^(−1/2) with relative widths. For t ≤ 1/4 the correction alone in R(t) is at least 1/(4√t). The integral dominates a quarter of the integral of 1/t² near zero. It diverges.

The folded formula still gives Λ(−1) = A(−1) + A(2) + 1/2. Both upper integrals converge.

### 20   A bridge of equalities

Chapter 38 proved that A is entire. Chapter 40 established holomorphy of the series and the Gamma factor on the shared open half-plane. Chapter 39 permits the comparison there because the half-plane is connected and the real interval has accumulation points inside it. Adding s − 2 would preserve agreement at 2 alone.

### 21   Fixed sets and fixed points

The function (s − 1/2)² − 1 has a pair of zeros exchanged by the half turn. The operation fixing the entire vertical line pointwise is s becoming 1 − conj(s). The half turn by itself fixes only 1/2.

## VI   A surprise in the leaning frame

### 22   Rotate before measuring

Let V = det(u,v) > 0 and J(x,y) = (−y,x). Then (Ju) · v = V and (Jv) · u = −V. Each rotated arrow is perpendicular to its original. The reading arrows are therefore

> a = −Jv/V,        b = Ju/V.

Exchanging two generators or negating one leaves their integer combinations unchanged. The reciprocal grid is the original grid rotated and divided by V.

![A leaning cell of area one and its quarter turn generate reciprocal lattices. The lengths agree in pairs.](figures/rotate45.svg)

Divide both rods of B by √20 to give area one. Its reciprocal is now a rotation of the original lattice. The radial brightness depends only on distance, so the two totals agree at every scale.

> S(t) = S(1/t)/t.

The four-lamp determinant is still nonzero after rescaling. We have found a symmetry of the entire sum that did not require a product in the chosen coordinates.
