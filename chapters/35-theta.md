# The theta transformation

## Two ways to crowd the lamps

Keep the lamps at the integers. Instead of moving them closer together, stretch the bell until it covers more lamps. Can a list of brightnesses tell which change we made?

![A wide bell sampled at integer positions and the standard bell sampled at half integers. Corresponding sample heights match at every address.](figures/crowd35.svg)

In the first drawing the bell has height g(x/2). In the second the height is g(x) and the lamps have spacing 1/2. Lamp number n reads g(n/2) in both experiments.

### A familiar series in a new variable

On page 377 we gave address n the weight q raised to n². Now choose q = e^(−πt) with t positive. We use a capital theta to keep track of the change of variable.

> Θ(t) = θ(q) = Σ e^(−πtn²).

The sum runs over all integers n. It converges because 0 < q < 1 and n² ≥ |n| for integer n. We can use the same geometric bound as before.

The first drawing uses t = 1/4. Why does a quarter in the exponent produce twice the width?

## Which length changed?

To give the standard bell g the height e^(−πtx²) at every x, we must feed it a new position. Call the multiplier a. Comparing the exponents gives

> (ax)² = tx².

The positive multiplier is a = √t. We can therefore read Θ(t) by sampling the standard bell at the positions n√t.

![A table of scale parameters, sample spacings on the standard bell and corresponding spacings on the dual grid.](figures/knobs35.svg)

### Two lengths that move in opposite directions

For t = 4 the new sampling step is two. Looking instead at the original integer positions, the bell has half its old width. For example, it reaches the old height g(1) at x = 1/2.

In general the width at any fixed fraction of the peak is multiplied by 1/√t. The equivalent spacing on the standard bell is multiplied by √t.

This distinction settles which number to insert for the grid spacing on page 623. There is one more length in the table. It belongs to the dual grid.

## Exchange the grids

For the standard bell the transform is the very same bell. Poisson summation on a grid of spacing a says

> Σ g(an) = (1/a) Σ g(k/a).

Set a = √t. The left side is Θ(t). On the right, squaring the new position k/√t gives k²/t. Thus the sum on the right is Θ(1/t). The multiplier stays outside.

### The theta transformation

For every positive real t,

> Θ(t) = (1/√t) Θ(1/t).

There are two operations here. Replacing the grid by its dual inverts the parameter. Dividing by the original cell length changes the weight. That cell has length √t because we started with a quadratic exponent.

### Check it backwards

Apply the same rule at 1/t. The multiplier is now √t. Substitution gives

> Θ(t) = (1/√t) × √t × Θ(t).

The two changes undo each other. This is a useful check on the formula. Does the check alone force the exponent one half?

## What did the check prove?

Imagine a proposed rule that replaces t by 1/t and multiplies the sum by 1/t. At the second exchange it would multiply by t. This rule also passes the backwards check.

More generally any positive multiplier C(t) satisfying C(t)C(1/t) = 1 would pass. Even the constant multiplier one would do.

![Three proposed multipliers evaluated first at four and then at one quarter. Every pair has product one.](figures/undo35.svg)

### A stronger requirement

In our problem the average height of a stack on a grid of spacing a has already been measured. One period contains the entire area of the bell, which is one. So its average height is 1/a.

That average is the coefficient of the constant wave. In the Poisson formula it is the common multiplier times g(0), and g(0) = 1. Thus the multiplier has to be 1/a.

Once the spacing is √t, the factor 1/√t is forced by the area calculation. Reversibility alone left several answers open. We needed to know what the transformation was measuring.

## Two sums for the cost of one

At t = 4 only a little light reaches the two nearest neighbors of the origin. At t = 1/4 several lamps shine brightly.

![Bars for the samples at integer addresses from minus four to four for t equal to four and one quarter. Both panels use the same height scale.](figures/paired35.svg)

By the theta transformation,

> Θ(1/4) = 2 Θ(4).

The terms at 0 and ±1 of the narrow bell give 1 + 2e^(−4π). Page 625 bounds what remains by 2e^(−16π) divided by 1 − e^(−20π). That is less than four times 10^(−22).

### Transfer the error too

Doubling the approximation doubles its absolute error. We obtain

> Θ(4) ≈ 1.000006975,    Θ(1/4) ≈ 2.000013949.

These decimals have been rounded separately. The very small error bound above belongs to the expression before rounding.

We can choose the list whose distant terms are cheaper to ignore.

## One estimate for all large scales

For t ≥ 1 write q = e^(−πt). The central lamp contributes one. The positive and negative addresses come in equal pairs. Hence

> Θ(t) − 1 = 2(q + q⁴ + q⁹ + …).

Keeping just the first pair gives a lower bound. Replacing every positive square by its root makes the terms larger and gives a geometric upper bound.

> 2q ≤ Θ(t) − 1 ≤ 2q / (1 − q).

Since π > 3 and e³ > 10, we have q < 1/10 throughout this range. The convenient estimate

> 0 < Θ(t) − 1 < 3e^(−πt)

will be enough for most purposes. In particular Θ(t) tends to one as t increases without bound.

### Why keep the one separate?

Every fixed lamp away from zero fades. The central lamp does not. If we try to integrate the full brightness over all large scales, the central lamp alone contributes the area of a strip of height one and unlimited width.

Removing that lamp leaves a quantity whose tail can be bounded by the area under a decreasing exponential.

## What happens on a square grid?

Put a lamp at every pair of integers (m,n) and assign it the height e^(−πtm² − πtn²). The independent choices of m and n give a product of two copies of the line sum, as on page 382.

> Square grid total = Θ(t)².

Apply the transformation to each factor.

> Θ(t)² = (1/t) Θ(1/t)².

![Two perpendicular steps each of length square root of t form a cell of area t. The dual cell has reciprocal side lengths and area one over t.](figures/cells35.svg)

### Where did the root go?

The two roots multiplied. The equivalent standard grid has cell area √t × √t = t. This agrees with the determinant calculation on page 633.

For three independent integer coordinates the factor is 1/(t√t). In each extra direction another length enters the cell volume.

The power of two in the bell and the number of independent directions play different roles. One tells us how to convert the parameter into a length. The other tells us how many lengths to multiply.

## Take away the central lamp

Let R(t) count the positive addresses alone, with their Gaussian weights.

> R(t) = Σ e^(−πtn²),      n = 1, 2, 3, … .

Then Θ(t) = 1 + 2R(t). Substitute this expression on both sides of the theta transformation.

> 1 + 2R(t) = (1/√t) [1 + 2R(1/t)].

Subtract one and divide by two.

> R(t) = R(1/t)/√t + (1/√t − 1)/2.

### The cost of removing a point

The central lamp on the left had height one. The central lamp on the right was multiplied by 1/√t. Removing both leaves a difference, even though we removed the same address from each list.

At t = 1/4 the formula becomes R(1/4) = 2R(4) + 1/2. The extra half accounts for almost the entire answer.

Keep this correction in view. The positive addresses are the ones we need for a sum over positive integers. They no longer obey the simple exchange rule of the full lattice.

## The crowded end of the scale

When t is small, many lamps are bright. A bound obtained by ignoring the square in n² becomes wasteful. Instead turn the scale over.

For 0 < t ≤ 1, page 644 applies at 1/t. Multiply its estimate by 1/√t and use page 641.

> 0 < Θ(t) − 1/√t < 3e^(−π/t) / √t.

### A relative error

Divide through by the leading height 1/√t. The relative excess lies between zero and 3e^(−π/t). Thus

> √t Θ(t) tends to 1 as t decreases to zero.

Even the absolute excess tends to zero. To see this, put v = 1/t. Since e^(πv) ≥ 1 + πv by page 563, the upper bound is at most 3√v/(1 + πv), which tends to zero.

### A bound we shall use

The same estimate gives Θ(t) ≤ 4/√t throughout this range. Therefore R(t) ≤ 2/√t. Although this ceiling rises without bound near zero, the area under it from zero to a positive number d ≤ 1 is only 4√d.

Indeed 4√t has derivative 2/√t for t positive. Integrate from a positive lower endpoint first, then let that endpoint decrease to zero.

## Put the mirror in the middle

A scale of four pairs with a scale of one quarter. Their ordinary distances from one differ. We would like a coordinate in which paired scales sit equally far from the center.

Write t = e^(u). Replacing u by −u replaces t by 1/t. Equal steps in u multiply the scale by equal factors.

![A line marked at exponent coordinates minus two, minus one, zero, one and two. Opposite positions carry reciprocal scale labels.](figures/mirror35.svg)

The heights still have a multiplier. We can share it equally between the two sides. Multiply page 641 by the positive fourth root of t.

> t^(1/4) Θ(t) = t^(−1/4) Θ(1/t).

The factor on the right is the fourth root of the reciprocal scale. Define

> H(u) = e^(u/4) Θ(e^(u)).

Then H(u) = H(−u). We have made the exchange into an ordinary reflection of a graph.

The fourth root came from dividing the adjustment equally between the two sides. It is a choice of normalization. The cell length itself is still √t.

## Where does one half enter?

Try a whole family of weights on the same scale axis. For a real number s write

> W(s,u) = e^(su/2) Θ(e^(u)).

The division by two will earn its place on page 651. For the moment it is a convenient way to label the weights.

### Reflect the scale

Page 641 gives Θ(e^(−u)) = e^(u/2) Θ(e^(u)). Multiply by the reflected weight e^(−su/2). The two exponentials combine.

> W(s,−u) = W(1 − s,u).

![The real parameter line with three pairs of labels reflected through one half.](figures/pairs35.svg)

The fixed label solves s = 1 − s. Its value is 1/2. At that label W becomes the even function H on page 648.

This calculation concerns real weights on a positive scale. So far we have no complex variable and no statement about zeros. We have identified the exchange of labels that will reappear when we integrate over scales.

## What reflection can and cannot force

The rule s becomes 1 − s exchanges partners. It fixes their midpoint. Does a function that respects this exchange have to vanish only at the midpoint?

Consider the polynomial

> p(s) = (s − 1/4)(s − 3/4).

Substituting 1 − s reverses the two factors and changes both signs. The product stays the same. Its two zeros are 1/4 and 3/4.

![A parabola symmetric about one half crosses the axis at one quarter and three quarters. Its lowest point lies strictly below the axis.](figures/roots35.svg)

### A logical test

The polynomial is a test of an inference. Reflection symmetry carries a zero to a partner. It does not make the partners coincide.

Our weighted theta profiles are themselves strictly positive for real s and u. Seeing a midpoint in their labels gives us no zeros at all.

To reach a zeta function we still need a way to turn the contribution of the nth lamp into a reciprocal power of n. Why should measuring a bell over many scales accomplish that?

## Follow one lamp through every scale

Freeze a positive integer n. Now vary t. At that single address the brightness as a function of scale is

> e^(−πn²t).

The second lamp follows the first lamp’s history four times as fast. The third runs nine times as fast. Measure the area under each history.

![Three exponential histories at addresses one, two and three on a common scale axis. The corresponding total areas decrease as reciprocal squares.](figures/history35.svg)

The ordinary area is divided by n². More generally, suppose a scale strip of width Δt receives weight t^(s/2) Δt/t. Replace t by v = n²t. Then Δv/v = Δt/t, while the power of t contributes an extra factor n^(−s).

### The reason for the half

The square in the clock speed multiplies the exponent s/2 by two. This is how the choice on page 649 makes the lamp at n contribute a reciprocal power with exponent s.

For positive bases we use the usual real powers. The next chapter will develop the weighted integral carefully. We can already prove the case s = 2 using ordinary area.

## An exact area for one lamp

At s = 2 the strip weight becomes t Δt/t = Δt. For the first lamp the brightness is e^(−πt). Its derivative is −π times itself, so its area from zero to T is

> [1 − e^(−πT)] / π.

As T increases without bound, the area approaches 1/π. Running the same calculation with πn² in place of π gives area 1/(πn²) for lamp n.

### Start with a finite row

Let R(N,t) be the sum of the first N positive lamp heights. Its total area for t from zero to infinity is

> (1/π) [1 + 1/4 + 1/9 + … + 1/N²].

We may add these areas because the row is finite. The tail bound on page 336 shows that the reciprocal squares have a finite sum. We denote it by ζ(2).

The areas of the finite rows therefore approach ζ(2)/π. To finish, we must check that this limit really is the area under R(t).

Pointwise agreement alone was insufficient when we met the Dirac delta. Here we can control both ends of the scale and everything in between.

## The area of all the histories

The missing height R(t) − R(N,t) is nonnegative and at most R(t). Split the positive scale axis at d and T, with 0 < d < 1 < T.

### Near zero

Page 647 bounds the area of the entire stack of positive lamps here by 4√d. Make this less than one third of a chosen tolerance by taking d small.

### Beyond T

Page 644 gives R(t) ≤ 3e^(−πt)/2. Its integral from T to infinity is at most 3e^(−πT)/(2π). Make that less than a second third by taking T large.

### Between the cuts

Fix those endpoints. Write q = e^(−πd). Every omitted term is at most q^n because t ≥ d and n² ≥ n. The missing height is at most q^(N + 1)/(1 − q) uniformly. Multiply by T − d to bound the missing area. Choose N to put it below the last third.

The same uniform estimate on every closed middle interval gives continuity of R there by page 591. The two end estimates give a convergent improper integral. We have proved

> Area under R over all positive scales = ζ(2)/π.

Each lamp shines at every positive scale. The area under its fading brightness gives the reciprocal square, with the same factor 1/π for every lamp.

## Workshop • the scale mirror

### 1   A quarter of the width

Choose t so that the bell has one quarter of the standard width. Express the sum at the reciprocal scale in terms of the sum at t. Which side would you compute first?

### 2   Remove the lamp carefully

Write R(1/9) in terms of R(9). Bound its distance from one without adding any of the terms at the crowded scale.

### 3   Find the balancing power

Suppose multiplying Θ(t) by t^p makes it invariant under t becoming 1/t for all positive t. Show that p is forced. Which fact allows you to cancel the theta factor?

### 4   Two independent directions

Use a bell with parameter t horizontally and 1/t vertically. Prove that the planar sum is unchanged on replacing t by its reciprocal. Explain this first by exchanging coordinates and then by multiplying the two transformation formulas.

### 5   The lamps with even addresses

Keep only positive even addresses in R(t). What fraction of the total area over all scales remains? Can you see the answer from the change of speed alone?

## Solutions • width and balance

### 1   A quarter of the width

The width factor is 1/√t. Set it equal to 1/4 to find t = 16. The reciprocal sum is Θ(1/16) = 4Θ(16). Compute the narrow bell first. Its two nearest neighbors already have height e^(−16π) each.

### 2   Remove the lamp carefully

Page 646 gives R(1/9) = 3R(9) + 1. The excess above one is positive and less than (9/2)e^(−9π) by page 644. In particular it is less than five billionths, since 9π > 27 and e³ > 10.

### 3   Find the balancing power

After the exchange the proposed equality reads

> t^p Θ(t) = t^(−p) Θ(1/t).

Replace Θ(1/t) by √t Θ(t). The sum is at least one, so we may cancel it. We get t^p = t^(1/2 − p) at every positive t. Taking t = e gives p = 1/2 − p because the exponential is strictly increasing.

Thus p = 1/4. Page 648 verifies that the power actually works. The value at t = 1 alone would have told us nothing about p.

## Solutions • directions and addresses

### 4   Two independent directions

The sum separates as Θ(t) Θ(1/t). Swapping the coordinate names exchanges the factors. The product is unchanged.

Alternatively apply page 641 to both factors. Their multipliers are 1/√t and √t. These cancel and the two sums exchange places. The associated standard grid has side lengths √t and 1/√t, so its cell area is one.

### 5   The lamps with even addresses

Replacing n by 2n multiplies n² by four. The even-address sum at scale t is therefore R(4t). The same profile runs four times as fast and has a quarter of the area. To justify the stretch, apply it between positive finite endpoints, then send the endpoints to zero and infinity using page 653.

The odd positive addresses supply the remaining three quarters. This is exactly the split of the reciprocal squares into even and odd addresses.

### A question to carry forward

At s = 2 the scale measurement required only ordinary area. What happens when we give each strip the weight t^(s/2) Δt/t? Which real values of s make the measurement finite at both ends, and what common factor multiplies the resulting sum of reciprocal powers?
