# Can a wave find a point?

## Two drawings, one set of readings

On page 597 we left two continuous curves on a ring. One was made by stacking pieces of a bell. The other was made by adding waves. Every Fourier reading agreed.

Imagine laying the two drawings on top of each other. Suppose a sliver of daylight shows between them at a point a. Could every one of our measurements have missed it?

![Two continuous profiles separate at a marked position. A narrow shaded interval contains a gap of the same sign.](figures/gap33.svg)

Continuity gives the gap some room. If the upper curve is higher at a, it must stay higher for a short distance on either side. But elsewhere the curves could trade places. An integral over the whole ring might easily give zero.

### The instrument we need

Can we combine finitely many of our readings into a weighted average that pays almost all its attention to that short interval?

Each wave goes all the way around the ring. Somehow the waves must select a neighborhood together.

## Four hands on a clock

Write E(u) for the unit arrow after u turns. Place four hands at the same starting position. Leave the first still. Let the other three make one, two and three turns while u goes from zero to one.

> S(4,u) = 1 + E(u) + E(2u) + E(3u).

![Four arrows at zero, one eighth and one quarter of a turn are added tip to tail. They begin in a straight line and end in a closed square.](figures/hands33.svg)

At zero the hands point together and the sum has length four. At one quarter they point east, north, west and south. Their sum vanishes.

### A reading that cannot be negative

Take the squared length of the sum and divide by four.

> K(4,u) = |S(4,u)|² / 4.

This gives four at zero and zero at one quarter. At one half the arrows alternate between east and west, so the reading is again zero.

Why square the length? Why divide by four? One multiplication will answer both questions.

## A table of differences

For a complex arrow z, multiplying z by its mirror image across the real axis gives |z|². The mirror of E(ku) is E(−ku). Thus in the squared length every hand meets every reflected hand.

> E(ju) E(−ku) = E((j − k)u).

![A four by four table of differences j minus k. The main diagonal contains four zeros. Equal differences lie on parallel diagonals.](figures/diff33.svg)

Each entry d stands for the entire wave E(du). A zero in this table stands for the constant wave of height one. Replace every entry d by E(du) and the table becomes an outer product of the list of hands with its complex conjugate.

### Count the diagonals

There are four copies of the constant, three copies of each wave with index ±1, two with each index ±2 and one with each index ±3.

Over one full period every nonconstant wave integrates to zero. Only the four diagonal entries contribute to the area. Dividing by four makes the area exactly one.

Squaring has given us both a nonnegative weight and a way to compute its area by counting.

## The Fejér kernel

Let N be any positive integer. Add the N hands E(ju) with j from 0 through N − 1. Call the sum S(N,u). The function

> K(N,u) = |S(N,u)|² / N

is the Fejér kernel. A kernel here is a function we use to weight the values of another function. We will move its center to whichever position we want to examine.

### What each frequency receives

For a difference d ≥ 0 we need j = k + d. If d < N, the possible k run from 0 through N − 1 − d. That gives N − d pairs. Exchanging j and k handles negative differences.

Write w(N,d) = 1 − |d|/N for |d| < N and zero otherwise. The table gives the finite expansion

> K(N,u) = Σ w(N,d) E(du).

Here the sum runs over integers d with |d| < N. Its constant coefficient is one. Thus the integral over a period is one for every N.

At u = 0 all hands align, giving K(N,0) = N²/N = N. No larger value is possible since the sum of N unit arrows has length at most N.

A taller peak of fixed total area is promising. Does the area actually gather where we want it?

## Watch the area move

Cut the ring opposite the point we want to examine. The red lines mark −1/8 and 1/8. Draw one period from −1/2 to 1/2, so the point of alignment is in the middle.

![Three Fejér kernels for four, eight and sixteen hands on identical horizontal and vertical scales. Each curve has area one.](figures/peaks33.svg)

The central peak gets narrower. There are also little hills on either side. More hands create more hills. Counting the zeros or measuring the central peak alone will not tell us their combined area.

### A test with a fixed neighborhood

Put two marks at −1/8 and 1/8. Leave them there while N grows. We want the total area outside the two marks to tend to zero.

Eventually we will want the same conclusion for any two marks at equal positive distances from zero, however close together. The marks go down first. Then we choose how many hands to use.

To control all those small hills together, return to the arrows before we squared their length.

## Cancel the middle of a row

Set z = E(u). Our sum is 1 + z + … + z^(N − 1). Multiply by z. Every entry moves one place.

![The powers of z in a sum and its shifted copy. Subtraction cancels every interior power, leaving one and the negative of the last power.](figures/shift33.svg)

Subtract the shifted row from the original.

> (1 − z) S(N,u) = 1 − z^N.

Both 1 and z^N lie on the unit circle. The distance between them is at most two. Away from integer u the factor 1 − z is nonzero, so

> |S(N,u)| ≤ 2 / |1 − E(u)|.

### What disappeared?

The right side makes no mention of the number of hands. At a fixed noninteger u we may add a million more hands and the same ceiling still holds.

At an integer, division would have been illegal. That is exactly where all the hands align. We must keep a little distance from that point if we want one ceiling for many positions.

## A fence around the peak

Choose a distance r with 0 < r < 1/2. On our cut ring the outside region consists of positions with r ≤ |u| ≤ 1/2.

![On a unit circle the near arc lies between two marked positions. The shortest chord from the starting point to the remaining arc ends at a mark.](figures/chord33.svg)

Let D be the distance from 1 to E(r). The chord from 1 to E(u) has length at least D throughout the outside region. Indeed its squared length is 2 − 2 cos(2πu). Cosine decreases over the first half turn and reflection handles the other half.

### Square and divide

On this region page 606 gives |S(N,u)| ≤ 2/D. Consequently

> K(N,u) ≤ 4 / (N D²).

The outside region has total width at most one. Its entire area under the kernel is therefore at most 4 / (N D²). For fixed r this tends to zero.

The estimate includes every side hill, even though their number grows. Since the total area is one, the area inside the fence tends to one.

## How many hands are enough?

Suppose the two marks are a quarter turn from the center. Their arrows point straight up and straight down. The chord to either from the starting arrow is the diagonal of a unit square. Thus D² = 2.

The outside area is at most 2/N. Two hundred hands guarantee at least 99 percent of the area inside that half of the ring.

![A table compares sufficient numbers of hands to retain at least 99 percent of the area within three fixed radii.](figures/cost33.svg)

### What the guarantee costs

At r = 1/6 the chord is one side of a regular hexagon inscribed in a unit circle. Its length is one. Four hundred hands suffice.

At r = 1/12 the squared chord is 2 − √3. The sufficient count rises to 1,493. These are upper bounds on the number needed. We made the estimate generous by using the full width of the ring.

### Turn the question around

Suppose we care about the height of a curve at a. We can choose the fence to keep the curve close to that height inside. What keeps the little weight left outside from spoiling the reading?

## Move the center to a

Let f be a continuous function of period one. Its values may be real numbers or complex arrows. Fix a position a. Think of u as a displacement from that position.

> A(N,a) = ∫₀¹ f(a − u) K(N,u) du.

We use a minus sign so that the Fourier calculation on page 611 will have the same signs as our earlier formulas. Positive and negative displacements have equal weight because reflecting all the hands preserves the length of their sum.

![A kernel centered near the right end of a unit interval. The part crossing the seam reappears at the left end.](figures/wrap33.svg)

### Which interval should we use?

Any continuous periodic integrand of period one gives the same integral over every interval of length one. For a start between zero and one, cut at one and slide the overhanging piece back by one. Integer shifts handle all other starts.

We may therefore take u from −1/2 to 1/2. The middle then corresponds to f(a), even when a lies right on the seam. The weights are nonnegative and have total area one. This really is a weighted average.

## The average recovers the height

We want A(N,a) to come as close as we please to f(a). Since the integral of K is one, subtracting f(a) is the same as replacing f(a − u) in the integral by

> f(a − u) − f(a).

Take any positive tolerance. Continuity at a lets us choose a fence of radius r so that the difference has length below half the tolerance whenever |u| < r.

### Inside the fence

The weight is nonnegative and the area we use is at most one. This part of the error costs at most half the tolerance.

### Outside the fence

The continuous real function |f| has a maximum M on one closed period by pages 492–493. Periodicity makes that bound valid everywhere. The difference of any two values has length at most 2M.

Multiply by the outside area estimate from page 607. The remaining error costs at most

> 8M / (N D²).

The fence is fixed, so D is fixed and positive. Choose N large enough to make this cost less than the other half of the tolerance. Every larger N works too.

We have proved that A(N,a) tends to f(a) at every position a.

## Can we build it from readings?

The average on page 609 seems to require the very curve we are trying to recover. Suppose we have only its Fourier readings

> c(k) = ∫₀¹ f(x) E(−kx) dx.

Replace the kernel in the average by its finite expansion on page 604. Distribute the integral over the sum. For one index k we need the integral of f(a − u) E(ku) over a period.

### Turn the strip around

Put x = a − u. As u goes from zero to one, x travels from a to a − 1. Each strip retains its width. Reading them in reverse order gives an ordinary integral from a − 1 to a.

> E(ku) = E(ka − kx) = E(ka) E(−kx).

The first factor stays fixed. The remaining integral is c(k) because the integrand has period one. Restore the weights.

> A(N,a) = Σ w(N,k) c(k) E(ka).

Only the indices |k| < N occur. We can compute the entire average from 2N − 1 readings. By increasing N we can recover the height at any chosen position.

The same instrument now has two descriptions. In position it averages nearby heights. In frequency it weights a finite list of waves.

## Why average the partial sums?

There is another way to obtain those weights. Let T(j,a) be the ordinary reconstruction using every index from −j to j with full weight. Make the first four such reconstructions and take their arithmetic mean.

![Rows for four symmetric partial sums. Each column counts how often its frequency occurs. Their means give triangular weights.](figures/mean33.svg)

The constant enters all four rows. The waves at ±1 enter three rows. The outermost waves enter only one. We have met these counts before in the difference table on page 603.

For N rows numbered 0 through N − 1, index k occurs in N − |k| rows when |k| < N. Dividing by N gives exactly w(N,k).

### Fejér’s theorem

For a continuous periodic function the arithmetic means of its first N symmetric Fourier partial sums converge to the function at every point. Pages 610–611 prove this statement for period one.

A sequence and its averages can behave differently. The list 1, −1, 1, −1, … never settles down. Its averages tend to zero. Our proof gives a conclusion about the averages. We have made no assumption that the ordinary partial sums converge.

## A point made from waves

For each N our kernel is an ordinary continuous curve. Away from the center it tends to zero by page 607. At the center its height is N. Yet every curve has area one.

Where does that area go? Ask what the kernel does to a continuous test function. Page 610 gives the answer. The weighted integral tends to the value of the test function at the center.

### The Dirac delta

The sets we agree to weigh are called measurable. We include the whole ring and allow complements and countable unions. A measure assigns nonnegative masses that add over countably many disjoint pieces. The Dirac delta δₐ is a point mass. Every subset has mass one if it contains a and zero otherwise.

> ∫ f(x) dδₐ(x) = f(a).

Here the integral is over the ring. With all the mass at a, only one value enters. Compare this with the result on page 610 for continuous f as N grows.

> ∫₀¹ f(x) K(N,a − x) dx tends to f(a).

A height bounded by M at one point and zero elsewhere has absolute integral at most Mw for every enclosing width w. Its integral is zero.

Each finite kernel spreads its mass over a region. The point mass is the limiting rule for taking measurements. That distinction lets us talk precisely about a point made from waves.

## What kind of limit is this?

Move the kernel to a. The density at x is K(N,a − x). Its integral against f over one period is exactly A(N,a), by the change of position on page 611.

![A narrow kernel near a marked point is paired with three test profiles. The limiting outputs are the values of the profiles at the point.](figures/tests33.svg)

In the picture a = 1/4. The dots show the values selected from the three test curves. The gray trace shows the same kernel in each panel, rescaled to fit.

When the integrals against every continuous test function converge to the corresponding integrals against a limiting mass, we say the measures converge weakly. On our ring this says the measures with densities K(N,a − x) converge weakly to δₐ.

### One test that fails

Let f take value one at a and its integer translates, and zero elsewhere. Each finite kernel gives an integral of zero. The point mass gives one.

This test function is discontinuous. Weak convergence makes no promise for every such test. It also does not let us take the pointwise limit of the kernel first and integrate afterwards.

A family of averaging kernels that recovers the input in the limit is called an approximate identity. Here the identity is the operation of returning the original function.

## Every reading agrees

We can now answer the question on page 601. Suppose f and h are continuous functions of period one with identical Fourier coefficients at every integer.

Choose any position a. For each N the formula on page 611 uses just the coefficients and the position. It must produce the same number for both functions.

> ∫₀¹ f(x) K(N,a − x) dx = ∫₀¹ h(x) K(N,a − x) dx.

Take limits. The left side tends to f(a) and the right side tends to h(a). A sequence cannot have two different limits, so f(a) = h(a). The choice of a was free.

### Fourier uniqueness

Two continuous functions of period one with the same Fourier coefficients agree everywhere.

The sliver of daylight from the opening page cannot survive every test. If there were a gap at a, we could approximate each height to within one third of that gap. The two approximations would still have to differ.

### How much information did we use?

Each approximation uses finitely many readings. The theorem allows us to ask for more as the required accuracy increases. A single fixed list cannot distinguish every continuous profile. A wave with an index outside the list has zero reading at every index in it.

## The stack and the waves agree

Return to Chapter 32. For a fixed t > 0 we built P by stacking all integer translates of b(x) = e^(−πtx²). We built Q by adding the waves with coefficients

> c(k) = (1/√t) e^(−πk²/t).

Both profiles are continuous and periodic. Page 595 computed the readings of P by unfolding the stack. Page 597 computed those of Q by integrating the wave sum. They agree at every integer.

Fourier uniqueness now gives the identity

> Σ b(x + n) = Σ c(k) E(kx).

The left sum runs over all integers n. The right sum runs over all integers k. This is the periodization formula for the Gaussian.

### Why the right side has full weights

We used weighted averages to prove uniqueness. The final wave sum has no taper. How did the weights disappear?

Before using uniqueness we had already proved absolute convergence of the wave sum on page 597. It defines an actual continuous curve Q. The averages let us identify that curve with P. We never inferred ordinary convergence from convergence of averages.

## An error we can now certify

At t = 1 the first three waves give the profile from page 596.

> H(x) = 1 + 2e^(−π) cos(2πx).

The remaining terms come in pairs with indices ±2, ±3 and so on. Each omitted arrow at index k has length e^(−πk²). We can bound their combined effect at every x.

### Keep the square a little longer

For positive k starting at 2, consecutive squares increase by 2k + 1, at least five. Each next length is therefore at most e^(−5π) times the previous length. The first omitted length is e^(−4π).

Include both signs and sum the geometric bound.

> |P(x) − H(x)| ≤ 2e^(−4π) / (1 − e^(−5π)).

This is less than 0.000007 everywhere. Three waves recover the entire stack to within seven millionths.

### A check at the seam

At x = 0 every wave points right, so every omitted term adds a positive amount. The error there is at least 2e^(−4π), just under seven millionths. The upper bound left very little room.

What does the full identity on page 616 become at this one position when t is free to vary?

## Workshop • a point made from waves

### 1   A kernel by hand

Take N = 2. Expand the square and show that K(2,u) = 1 + cos(2πu). Find its maximum, minimum and area over a period.

### 2   A frequency arrives late

For f(x) = E(3x), find A(N,a) when N is 3, 4 and 12. How large must N be for the error to be at most 1/100 at every point?

### 3   A fence for a real measurement

Suppose |f| ≤ 2. Whenever |u| < 1/6, the value f(a − u) differs from f(a) by less than 0.01. Use page 610 to guarantee total error below 0.02. Give a sufficient integer N.

### 4   Can a finite instrument be fooled?

Build two different nonnegative continuous profiles with the same Fourier readings at all indices from −10 through 10. Make both have area one.

### 5   A jump at the seam

On a period from −1/2 to 1/2, take f equal to one on the positive open half and zero on the negative open half. Give the endpoints and zero any finite values consistent with periodicity. Find A(N,0) for every N. Compare the answer with evaluation by δ₀.

## Solutions • frequency and accuracy

### 1   A kernel by hand

Multiply 1 + E(u) by 1 + E(−u). The two constant terms add to two. The other two arrows are reflections, so their sum is 2 cos(2πu). Divide by two.

The maximum is two at an integer and the minimum is zero at a half integer. The cosine integrates to zero over one turn, leaving area one.

### 2   A frequency arrives late

Only the coefficient at k = 3 is nonzero, and it equals one. For N = 3 the frequency falls outside the list, so the average is zero. At N = 4 it is E(3a)/4. At N = 12 it is 3E(3a)/4.

For N > 3 the error is exactly 3/N because the wave has length one. Thus 300 is the smallest sufficient N.

### 3   A fence for a real measurement

The near contribution costs at most 0.01. With r = 1/6 the chord has length one. The far contribution costs at most 8 × 2/N = 16/N.

Choose N = 1,601 to make this strictly less than 0.01. A more careful estimate might need fewer hands. The question asked for a guarantee.

## Solutions • what escapes detection?

### 4   Can a finite instrument be fooled?

Take the constant one and the profile 1 + cos(22πx). The latter ranges from zero to two. The extra cosine is half the sum of the waves with indices 11 and −11. It contributes nothing to any of the requested readings, including the area at index zero.

This works against any prescribed finite list. Choose an integer larger than every absolute index on the list.

### 5   A jump at the seam

At a = 0 we integrate f(−u) against the kernel. Only the negative open half contributes. The two halves have equal weight by reflection. Together they have area one. Changing finitely many values leaves every one of these ordinary integrals unchanged.

Thus A(N,0) = 1/2 for every N. Evaluation by the point mass gives whatever value we chose for f(0). The two answers agree only if we assigned the midpoint value.

### A question to carry forward

At the center of the Gaussian stack all the correcting turns disappear. What remains is a sum over a lattice on one side and a sum over its dual on the other. If we double the spacing of the original lattice, how must the spacing and the weight on the other side change?
