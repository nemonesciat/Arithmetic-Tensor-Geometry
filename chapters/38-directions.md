# One derivative in every direction

## What one minus sign decides

On page 5 we drew two frames. Each began with an arrow one step right and two steps up. Each used a second arrow of the same length. One minus sign made the difference between them.

![The two frames from page 5. Both first arrows end at (1,2). The second arrow ends at (2,1) in A and at (−2,1) in B.](figures/frames38.svg)

Suppose these are pictures of what happens to a tiny square drawn around a point in the complex plane. We have magnified the results so we can see the two edges that started at the same corner.

Could a single complex number describe the change of both edges?

### Make a prediction

The first edge began as a step to the right. The second began as that very step turned through a quarter turn to the left.

If we turn the new first edge through the same quarter turn, where does its tip land? Keep the answer in mind. It will become a test for whether a complex derivative can exist.

## One quotient, many approaches

Let f take complex inputs to complex outputs. Fix a point z with room to take a small step in any direction. For every sufficiently small nonzero complex step h form the quotient

> Q(h) = [f(z + h) − f(z)] / h.

We say f has complex derivative D at z if Q(h) tends to D as h tends to zero. We write f′(z) = D.

![Steps toward zero along the real axis, the imaginary axis, a diagonal and a bending path are all subject to one common radius.](figures/disk38.svg)

### What the limit promises

Give me any positive tolerance. I must find one radius so that every nonzero h inside the disk of that radius satisfies |Q(h) − D| below the tolerance.

You may change direction as often as you please. You may even choose the direction after I announce the radius.

Along a real line we had to reconcile the two sides of a point. Here the same choice of radius has to serve an entire disk.

## What division by a step means

Write the proposed derivative as D = a + ib. If the quotient is close to D, then the change in f should be close to Dh. Multiplying the difference of the two quotients by h gives an exact error statement.

> |f(z + h) − f(z) − Dh| = |h| |Q(h) − D|.

The prediction error divided by the length of the input step must tend to zero. That is what we mean by a first-order approximation.

### Predict the two edges

Multiplying a horizontal unit by D gives a + ib. Multiplying a vertical unit by D gives iD = −b + ia. Place their coordinates in columns.

![The matrix of multiplication by a plus ib and the numerical example a equals one and b equals two.](figures/matrix38.svg)

The second column is the first turned through a positive quarter turn. Their dot product is zero. Both squared lengths are a² + b² and the determinant is a² + b² too.

With D = 1 + 2i we recover frame B. Frame A cannot be the first-order action of a complex derivative in these coordinates.

## A mirror passes the length test

Take the function that reflects every arrow across the real axis. It sends x + iy to x − iy. We call the result the complex conjugate and write it as conj(z).

The change in the output is conj(h) at every starting point. Thus Q(h) = conj(h)/h.

![A rightward step stays fixed under conjugation while an upward step becomes a downward step.](figures/mirror38.svg)

Take h = r for real r different from zero. The quotient is one. Take h = ir instead. The quotient is −1. Neither answer changes as we shrink r. There is no complex derivative anywhere.

### Which test did the mirror fail?

A reflection preserves lengths, right angles and unsigned areas. Its two output columns are perpendicular and equally long. But its second column is the first turned clockwise. The determinant is −1.

A nonzero complex multiplier preserves the direction of a quarter turn. This extra requirement distinguishes a rotation from a reflection even when every length agrees.

## A test that covers the disk

Consider f(z) = z². Expand before taking a limit.

> (z + h)² − z² = 2zh + h².

For h different from zero the quotient is 2z + h. Its distance from 2z is exactly |h|. Given any tolerance, choose the radius equal to that tolerance. Every smaller step works. Thus f′(z) = 2z.

### Look near one

At z = 1 a step h produces the change 2h + h². The predicted step is twice the original. The error has length |h|².

![Table of input lengths, prediction errors and errors divided by input length for the square function.](figures/errors38.svg)

### Look near zero

At z = 0 the derivative is zero. Every direction has zero first-order response, although squaring a nonzero arrow doubles its angle.

The rotation and scaling picture requires a nonzero derivative if we want to speak of a preserved angle. When the derivative vanishes, the next order of change can decide the geometry.

## A matrix before a multiplier

Regard f as an ordinary map between two real planes. Its input step h = r + it has coordinate column (r,t). Suppose a real matrix L predicts the output change with an error whose length divided by |h| tends to zero.

If such a matrix exists, we say the map is real differentiable at the point. The matrix of the derivative in our standard coordinates is called the Jacobian matrix.

### A question about order

Let J turn any arrow through a positive quarter turn. Does turning before applying L give the same result as turning afterwards?

> L(Jh) = J(Lh).

![Two routes from an input arrow to a final arrow. Turn first then apply the matrix, or apply the matrix first then turn.](figures/routes38.svg)

For multiplication by D the answer is yes, because Di = iD. Conversely, suppose the two orders always agree. If the first column of L is (a,b), the second must be J(a,b) = (−b,a). This is the matrix on page 699.

Thus a real derivative comes from one complex multiplier exactly when it commutes with the quarter turn. The error estimate needed for a complex derivative is already part of real differentiability.

## Two equations hidden in the columns

Write the output as f(x + iy) = u(x,y) + i v(x,y). The functions u and v are the horizontal and vertical output coordinates.

Use uₓ for the rate of change of u when x varies and y stays fixed. Use uᵧ when y varies instead. These are partial derivatives. The same notation applies to v.

![The two columns of the real derivative are compared with the matrix of a complex multiplier.](figures/partials38.svg)

### The Cauchy–Riemann equations

A step to the right reads the first column. A step upwards reads the second. Comparing entries with the multiplier gives

> uₓ = vᵧ,       uᵧ = −vₓ.

For example, squaring gives u = x² − y² and v = 2xy. The first column is (2x,2y). The second is (−2y,2x), precisely the required quarter turn. The multiplier is 2x + 2iy = 2z.

### A qualification

If we already have a real derivative, these equations settle the question. Computing four partial derivatives at a single point gives us only the changes on two lines. What happens in the space between the lines?

## Two directions can agree by accident

At the origin set f(0) = 0. Elsewhere let the output be the real number

> f(x + iy) = xy / √(x² + y²).

This function is continuous at zero. Indeed 2|xy| ≤ x² + y², so the output has length at most half the distance to the origin.

On either coordinate axis the numerator vanishes. All four partial derivatives at zero therefore exist and are zero. They satisfy the Cauchy–Riemann equations.

![The two axes give zero quotient. On the positive diagonal the quotient stays a fixed positive distance from zero.](figures/diagonal38.svg)

### Approach between the axes

Take h = r + ir with r positive. Then f(h) = r/√2. The quotient is

> Q(h) = 1 / [√2 (1 + i)].

Its length is 1/2 for every positive r. The axis tests predicted zero. No radius can make both predictions agree to within 1/4.

Would checking every straight line through the origin repair the test?

## Even every fixed line can miss a turn

We can build a continuous function whose quotient tends to zero along each fixed line and stays at 1/2 on a parabola.

Start by designing the quotient. Away from the origin put

> q(x,y) = x²y / (x⁴ + y²).

Define f(z) = z q(x,y) for z = x + iy different from zero, and set f(0) = 0. Since 2|x²y| ≤ x⁴ + y², the length of f(z) is at most |z|/2. The quotient at zero is exactly q.

![A parabola approaches the origin between straight paths. The quotient along the parabola is one half.](figures/parabola38.svg)

On the vertical axis q is zero. On the line y = mx with fixed nonzero m it is mx/(x² + m²), which tends to zero. On the horizontal axis it is zero as well.

But when y = x² both terms of the denominator equal x⁴. The quotient is 1/2 all the way in. A radius that works on one fixed line may be useless on the next. Page 698 requires a single radius for all steps.

## When the two equations suffice

Suppose the four partial derivatives exist throughout a disk around z and are continuous at z. We will prove that they give a genuine real derivative there. Then the two equations on page 703 suffice.

Walk from (x,y) to (x + r,y + t) in two legs. First move horizontally by r and then vertically by t.

![A step split into a horizontal and vertical leg. Both legs stay inside the disk whose radius is the length of the original step.](figures/legs38.svg)

### Pay for one coordinate at a time

By the real mean value theorem, the change in u on the first leg is r times uₓ somewhere on that leg. The second change is t times uᵧ somewhere on the second leg. A zero leg contributes zero.

Choose a disk so small that all four partials differ from their values at the start by less than ε. Replacing both rates by their starting values costs at most ε(|r| + |t|) in u. The same bound holds in v.

The total error length is at most the sum of these costs, hence at most 4ε|h|. Since ε can be arbitrarily small, the relative error tends to zero. The matrix really does predict the whole disk.

## One point is a very small victory

Consider the function that reports the squared distance from the origin.

> f(z) = |z|² = x² + y².

At zero the quotient has length |h|²/|h| = |h|, so the complex derivative exists and equals zero.

At other points the real output u has rates 2x and 2y. The imaginary output v is always zero. The Cauchy–Riemann equations require 2x = 0 and 2y = 0 simultaneously. Only the origin passes.

### A neighborhood of points

A set is open if every point of the set has a small disk around it contained in the set. The disk may have a different radius at each point.

A function is holomorphic on an open set if it has a complex derivative at every point of that set. We say it is holomorphic near a point if it is holomorphic on some open disk about that point.

The squared distance is complex differentiable at zero and holomorphic on no disk about zero. The square z² is holomorphic on the whole complex plane by page 701.

A function holomorphic on the entire plane is called entire. We will soon have an entire function built from infinitely many lamps.

## What does analytic mean?

A second way to describe a function near a point c is to give one convergent power series in the displacement h = z − c.

> f(c + h) = a(0) + a(1)h + a(2)h² + … .

The same coefficients must work for every h in some disk about zero. The notation a(j) means the coefficient of h raised to the integer power j. A function with such a representation near each point is complex analytic.

### A familiar finite series

At any center c the square function has coefficients c², 2c and one. All later coefficients vanish. One finite expression describes every approach to the center.

For a general infinite series, saying that it equals the function throughout a disk is a strong demand. It specifies values at points we have not visited using a single list of numbers.

### The bridge we will need

A fundamental theorem of complex analysis says that holomorphic and complex analytic functions on an open set are the same class. We have not proved that theorem here.

We will prove complex differentiability of our upper integral directly. Later we can construct power series for the particular functions we need and prove why agreement on a real interval determines their continuation. Keeping the steps separate lets us see which fact does each job.

## The exponential passes the test

For z = x + iy the exponential from page 564 is

> exp(z) = e^(x) (cos y + i sin y).

Write u = e^(x) cos y and v = e^(x) sin y. The derivatives in x are u and v. The derivatives in y are −v and u. All four are continuous, and the second column is the first turned through a positive quarter turn.

By page 706 the complex derivative exists everywhere. Reading the first column gives

> exp′(z) = exp(z).

### Along a moving point

Let z change with a real or complex parameter by Δz when the parameter changes by h. If Δz/h tends to v and f has complex derivative D at z, write Δf = DΔz + error. For small steps the error is at most ε|Δz|, even if Δz = 0. Since |Δz/h| stays bounded, the error divided by h tends to zero. The rate is Dv.

Along z = rw this gives w exp(rw).

Integrate both real coordinates from zero to one. We obtain

> exp(w) − 1 = ∫₀¹ w exp(rw) dr.

We need one more estimate before passing a derivative through the scale integral. It must cover every possible direction of w.

## How far can the tangent miss?

For 0 ≤ r ≤ 1 the length of exp(rw) is exp(r Re w), where Re w denotes the real coordinate of w. This is at most exp(|w|).

Use the integral on page 709, stopping at r instead of one. The length of the change is bounded by the length of the interval times the largest speed bound.

> |exp(rw) − 1| ≤ r |w| exp(|w|).

### Subtract the tangent

The constant w is the integral of w over an interval of length one. Subtract that integral from the identity on page 709.

> exp(w) − 1 − w = ∫₀¹ w [exp(rw) − 1] dr.

Bound the length by the integral of the lengths. The factor r from the first estimate has integral 1/2. Everything else in the bound is constant in r.

> |exp(w) − 1 − w| ≤ |w|² exp(|w|)/2.

For a tiny step the error contains two factors of its length. Dividing by one of them still leaves a factor tending to zero. Our next step will contain a logarithm that can grow without bound, so we must keep the exponential factor too.

## Return to the upper integral

For a complex label s define the weight at positive t by

> t^(s/2) = exp(s K),      K = (log t)/2.

Here K depends on t. On our upper interval t ≥ 1 it is nonnegative. Write x = Re s. The length of the weight is t^(x/2). Thus the integral

> A(s) = ∫₁∞ R(t) t^(s/2) dt/t

converges absolutely by the real estimate on page 680. We integrate the two real coordinates separately.

### Change the label by h

At a fixed scale the new weight is the old one multiplied by exp(hK). The expected derivative is K times the old weight. Page 710 gives, for 0 < |h| ≤ 1,

> |[exp(hK) − 1]/h − K| ≤ |h| K² exp(K)/2.

Indeed |hK| = |h|K and exp(|h|K) ≤ exp(K). The last exponential is simply √t.

We have a bound with a small factor |h|. Can we afford the other factors when we add contributions from every scale above one?

## One estimate for all directions

For t ≥ 1, log t is the integral of 1/v from one to t. The integrand never exceeds one, so log t ≤ t − 1. In particular 0 ≤ K ≤ t.

The proposed derivative has integrand R(t) K t^(s/2) with relative width dt/t. Its absolute integral is bounded by A(x + 2), since multiplying by t adds two to the real label. This is finite by page 680.

### Add the errors

Multiply the last estimate on page 711 by R(t) t^(x/2). The remaining factor K² exp(K) is at most t²√t. This raises the real label by five.

Therefore the distance between the difference quotient of A and the proposed derivative is at most

> (|h|/2) A(x + 5).

Here x is fixed while h shrinks. The bound tends to zero independently of direction. We have proved

> A′(s) = ∫₁∞ R(t) K t^(s/2) dt/t.

The upper integral is entire. The same real tail estimate that made the integral exist has absorbed the cost of taking a complex derivative.

## Assemble an entire function

Define S(s) = A(s) + A(1 − s) for complex s. The derivative of the second term is −A′(1 − s), since the step in its input is −h. Hence S is entire.

We can now reuse the formula from page 687 on the whole plane.

> ξ(s) = 1/2 + s(s − 1) S(s) / 2.

### Why the product rule still works

For two complex functions F and G, split the change of their product as

> F(s + h) ΔG + G(s) ΔF,

where each Δ means the new value minus the old one. Divide by h. Complex differentiability implies continuity by the error formula on page 699. Thus the two terms tend to F(s)G′(s) and G(s)F′(s).

This proves the product rule and shows that our formula defines an entire function. It agrees with the real function of Chapter 37. It also gives ξ(0) = ξ(1) = 1/2 directly.

The two terms of S exchange places under s becoming 1 − s. The polynomial factor is unchanged. We conclude for every complex s that

> ξ(1 − s) = ξ(s).

## Real values on the middle line

Conjugating the weight exp(sK) changes the sign of its angle and leaves its length unchanged, because K is real. The stack R(t) is real too. Conjugation passes through the integral by reversing the imaginary coordinate of every strip.

Consequently A(conj(s)) = conj(A(s)). All the remaining operations in the formula on page 713 respect conjugation.

> ξ(conj(s)) = conj(ξ(s)).

### Stand on the middle line

Choose s = 1/2 + iy for real y. At this position 1 − s is exactly conj(s). The two symmetries therefore give

> ξ(s) = ξ(1 − s) = conj(ξ(s)).

A complex number equal to its own conjugate is real. Our function gives a real reading all along this vertical line.

![A point on the middle line and its conjugate are matched by the half turn. Their common output lies on the real axis.](figures/line38.svg)

The output may be positive, negative or zero as far as this argument is concerned. Knowing the line produces real values says nothing yet about whether a zero can occur away from it.

## What have we continued?

The function on page 713 is entire and agrees with our real ξ. For real s > 1 it therefore agrees with the product

> s(s − 1) π^(−s/2) Γ(s/2) ζ(s) / 2.

The work so far has earned a complex function with two symmetries. We should check carefully how this connects to the original zeta series when s itself is complex.

### Two remaining questions

First, can a different entire function take exactly the same values for real s > 1? The tent on page 691 showed how easily this could happen under continuity alone. We need a uniqueness argument strong enough to rule out such alterations.

Second, in the region Re s > 1 we want to recover the original sum of complex powers n^(−s) and its Gamma factor. We must justify the limits there and account for any factors we divide out when discussing zeros.

### A useful distinction

Symmetry of the function we constructed follows by exchanging two terms. Identifying its relation to the complex zeta series takes further work. Locating all its zeros would require more still.

Our next task is to understand why a convergent power series cannot hide a change in its values from a whole interval of observations.

## Workshop • one disk of steps

### 1   A third frame

A real linear map sends the rightward unit to (3,4). Where must it send the upward unit to be complex multiplication? Find the determinant. Which other perpendicular arrow of the same length would reverse the orientation?

### 2   A broken quarter turn

The map F(x + iy) = 2x + 3iy stretches the axes by different amounts. Compute its difference quotient along the two axes at an arbitrary starting point. Is positive determinant enough?

### 3   A cubic

Prove directly from the quotient that z³ has complex derivative 3z². Give an error bound that works for all complex steps with |h| ≤ 1.

### 4   Any line you choose

For the function on page 705 take y = 2x². What is the quotient? More generally, what constant does the path y = cx² produce when c is real?

### 5   A real value from two turns

For s = 1/2 + iy show that S(s) is twice the real part of A(s). Compute s(s − 1) and express ξ(s) using only real quantities. What sign of the real part of A(s) would be necessary for a zero on this line?

## Solutions • what the arrows require

### 1   A third frame

A positive quarter turn sends (3,4) to (−4,3). The determinant is 9 + 16 = 25. The other perpendicular arrow of length five is (4,−3), which gives determinant −25. It turns the first column the wrong way.

### 2   A broken quarter turn

A horizontal step r gives the change 2r and hence quotient two. A vertical step ir gives the change 3ir and hence quotient three. These answers hold everywhere. The determinant is six, yet there is no complex derivative at any point.

A positive determinant checks orientation and noncollapse. It does not force equal scaling in every direction.

### 3   A cubic

For h different from zero, expand and divide.

> [(z + h)³ − z³]/h = 3z² + 3zh + h².

When |h| ≤ 1 the distance to 3z² is at most (3|z| + 1)|h|. For any tolerance choose a radius no larger than one and no larger than the tolerance divided by 3|z| + 1. This works over the entire punctured disk, meaning the disk with its center removed.

## Solutions • curves and the middle line

### 4   Any line you choose

With y = 2x² the numerator of q is 2x⁴ and the denominator is 5x⁴. The quotient is 2/5 for x different from zero.

The general substitution gives c/(1 + c²). Even though all the parabolas have the same horizontal tangent at zero, their quotients need not share a limit. The straight horizontal path is the special case c = 0.

### 5   A real value from two turns

The second term of S is A(conj(s)), the conjugate of the first. Adding the two gives twice the real part of A(s). Direct multiplication gives

> s(s − 1) = −1/4 − y².

Substituting into page 713 yields

> ξ(1/2 + iy) = 1/2 − (1/4 + y²) Re A(1/2 + iy).

For a zero, the real part of A must be positive and equal to 1 divided by 2(1/4 + y²). This is an exact condition on the line. We have not proved that the condition ever occurs.

### A question to carry forward

Suppose two convergent power series agree at infinitely many points approaching the center of their common disk. If any coefficient differs, what should happen when we divide their difference by the first power at which they disagree?
