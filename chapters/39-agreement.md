# How far does agreement travel?

## A very short witness

Two functions are drawn on the complex plane. We can see their values only on a tiny stretch of the real axis, from 2 to 2.001. On that stretch they agree exactly.

Could one drawing change somewhere behind the screen?

![A short visible interval near two in a much larger plane. A magnified view shows many sample points approaching the midpoint.](figures/slit39.svg)

For continuous functions we know how to hide a change. Put the tent from page 691 somewhere else. For functions holomorphic on the whole plane, even this narrow opening reveals enough to rule out any change anywhere.

### Two questions to separate

First suppose both functions have convergent power series near every point. Why does agreement on the short interval spread?

Then suppose we are given only the complex derivative test of Chapter 38. Where do the power series come from?

The first question begins with division by a power. The second will take us back to our experiment with lamps on a ring.

## How much can the tail hide?

Write h for a displacement from a center c. Suppose a series

> a(0) + a(1)h + a(2)h² + …

converges for |h| < R. Choose a positive radius r strictly below R. At the real step h = r the series converges, so its individual terms tend to zero. Their lengths have some finite ceiling M.

> |a(n)| r^n ≤ M     for every n ≥ 0.

Now come closer to the center. Put q = |h|/r. When |h| < r we have q < 1 and the nth term has length at most M q^n.

### A geometric reserve

Adding the bounds for the terms after degree N gives

> Tail length ≤ M q^(N + 1) / (1 − q).

The estimate is valid in every direction. On any smaller closed disk of radius b < r we can use q = b/r as a common upper ratio. The tail then shrinks uniformly, just as the omitted waves did on page 597.

This also proves absolute convergence at every interior point. We can always choose the comparison radius between that point’s distance from c and the edge of the disk.

## The first place they disagree

Suppose two power series about c differ. Subtract them and call the coefficient differences d(n). Let m be the first index with d(m) different from zero.

For h different from zero, divide the difference of the functions by h^m. All earlier coefficients vanished. What remains begins

> d(m) + d(m + 1)h + d(m + 2)h² + … .

![Rows of matching coefficients cancel up to the first unequal pair. After division by the cube of the step the first difference occupies the constant position.](figures/first39.svg)

Here m = 3. Dividing by h³ leaves the constant 5.

### Why the later terms cannot rescue it

Apply page 720 to the difference series, with |d(n)| r^n ≤ M. The terms after d(m) in the divided expression have combined length at most

> (M/r^m) q / (1 − q),      q = |h|/r.

This tends to zero. For every sufficiently small nonzero h the tail has length less than half of |d(m)|. It cannot cancel the first difference.

So if the series differ at all, their values must disagree at every sufficiently close point except possibly the center itself.

## One sequence is enough

Imagine a sequence of distinct points approaching c. Suppose the two functions agree at each of them and both have convergent power series on a disk about c.

If there were a first coefficient difference, page 721 would forbid agreement at all sufficiently close points different from c. Our sequence supplies exactly those forbidden points.

Thus every coefficient agrees. The two functions have identical sums throughout the disk where both expansions hold.

### An accumulation point

A point c is an accumulation point of a set if every disk about c contains a member of the set other than c. We can choose a sequence approaching c by taking successively smaller disks.

The point must be inside the region where the power series are available. We need no information about the directions of approach.

### Read this as a statement about zeros

Compare an analytic function with the zero function. At a zero c there are two possibilities. Either the function vanishes on a whole disk about c, or some first coefficient is nonzero.

In the second case c is an isolated zero. Its order is the index m of that first nonzero coefficient. The function looks like h^m times a factor tending to a nonzero number.

## Can agreement stop at an edge?

Let U be an open region. Assume it is connected, meaning that it cannot be split into two disjoint nonempty pieces each open within U. A piece is open within U if every one of its points has a small neighborhood in U lying in the piece.

Suppose f and g are analytic on U. Mark a point green if the two functions agree throughout some disk around it. Leave every other point unmarked.

### The green part is open

Every point inside a green disk has room for a smaller disk. Thus the whole disk is green.

### The unmarked part is open too

Suppose an unmarked point c had green points arbitrarily close to it. Then f and g would agree at points accumulating at c. Page 722 would give agreement on a disk about c. That would make c green.

So every unmarked point has a neighborhood free of green points. The two pieces are open and disjoint. Connectedness forces one to be empty.

### The identity theorem

Two analytic functions on a connected open region that agree on a set with an accumulation point inside the region agree everywhere there.

By page 722 the accumulation point itself is green, so a first green disk exists. On page 719 the short interval supplies it. The argument above takes care of the rest of the plane.

## Travel by overlapping disks

There is a way to picture the last proof. Draw a route inside the region. At each point along it there is a disk on which the function is given by a power series. The radii can change.

![Overlapping disks follow a bent route around a missing point. The first disk contains the short interval of agreement.](figures/route39.svg)

When a new disk overlaps a disk of agreement, the overlap supplies infinitely many points of agreement inside the new disk. The identity theorem applied on the new disk gives agreement throughout it.

### Why disks and the plane are connected

Join two points by a straight segment. It stays inside a disk if both endpoints do, by the triangle inequality. Suppose the endpoints belonged to opposite pieces of an open separation.

Bisect the segment and keep a half with endpoints in opposite pieces. Repeating gives nested segments shrinking to a point. A neighborhood of that point belongs entirely to its own piece. Eventually both endpoints are in that neighborhood, a contradiction.

If the original region contains two disjoint disks and nothing between them, the conclusion can fail. Use the constant zero on both disks for one function. For the other use zero on the first disk and one on the second.

## Exact is a demanding word

Suppose a measuring instrument reports every value on the interval from −1/2 to 1/2 with an error of at most one millionth.

Compare the zero function with the polynomial z²⁰. On the entire interval the polynomial has length at most 1/2²⁰, less than one millionth. A display showing zero everywhere is compatible with both candidates.

![Values of the twentieth power at zero, one half, one and two show the growth outside the observation interval.](figures/precision39.svg)

At z = 2 the values differ by more than a million. Higher even powers can make the discrepancy inside still smaller and the discrepancy outside still larger.

### What the theorem buys

The identity theorem gives uniqueness from exact data within the stated class of functions. It gives no such general guarantee of accuracy when continuing noisy data.

Nor does it promise that an extension exists. The function 1/z has no continuous extension across zero. If a proposed entire extension agreed with it on an interval away from zero, multiplying by z would give an entire function equal to one there. Once we prove the identity theorem for holomorphic functions, evaluating at zero will expose the contradiction.

## Listen around a circle

Now for the second question. Suppose f is holomorphic on a disk of radius R about c. For the next few pages also suppose f′ is continuous. We will remove that additional assumption on pages 734–738.

Choose 0 < r < R. Walk around the circle by setting

> z = c + r E(u),      E(u) = exp(2πiu).

Let F(r,u) be the reading f(z). As u runs from zero to one this gives a continuous profile of period one. Measure its kth wave exactly as we did on page 593.

> C(k,r) = ∫₀¹ F(r,u) E(−ku) du.

![Two concentric circles sampled at the same angular positions. The same correcting wave is used on both circles.](figures/rings39.svg)

If f(c + h) were just h³, the profile would be r³ E(3u). Only the third reading would survive and it would grow like r³.

Can the derivative force each frequency to follow its own power of the radius before we know any power series exists?

## Two ways to leave a point

Stand on a circle at c + rE(u). Increase r while holding u still. The input velocity is E(u). Instead hold r still and increase u. The input velocity is 2πirE(u).

![At one point of a circle a radial velocity and an angular velocity meet at right angles. Multiplication by the derivative preserves their quarter turn and length ratio when the derivative is nonzero.](figures/radial39.svg)

Denote the rate of F in r by P and the rate in u by Q. Both input velocities are multiplied by the same complex number f′(z). This follows from the first-order estimate on page 699. The step in z divided by the change in the parameter tends to the input velocity.

> P = f′(z) E(u),     Q = f′(z) 2πir E(u).

Eliminating the common multiplier gives

> Q = 2πir P.

This equation remains true when the derivative is zero. We did no division by f′.

The geometry is the quarter turn of Chapter 38 with a length correction. One unit of u covers a full circumference. One unit of r covers a single radial unit.

## Move the circle a little

We want the derivative of C(k,r) with respect to r. The proposed answer is the reading of P against the same correcting wave. Why can we take that derivative inside the integral?

Choose a small closed interval of positive radii around r lying strictly below R. On the rectangle of these radii and 0 ≤ u ≤ 1, P is continuous because f′ is continuous.

### One step size for every angle

A continuous function on a closed bounded rectangle is uniformly continuous. Here is a short proof. If it failed, pairs of inputs could approach each other while their outputs stayed a fixed distance apart.

Quarter the rectangle repeatedly, each time retaining a closed piece containing infinitely many first members of the pairs. Choose successively later pairs from these pieces. Their first members approach the common point of the nested rectangles. Their second members approach it too. Continuity there contradicts the fixed output gap.

### Apply the guarantee

For a small real step b, the quotient of the change in F by b is the average of P between r and r + b by the fundamental theorem. For negative b both signs reverse. Uniform continuity makes this average arbitrarily close to P(r,u) simultaneously for all u.

Multiplying the error by E(−ku) preserves its length. The integration interval has width one. The same tolerance therefore bounds the error in the reading.

## The law of each frequency

Fix an integer k. For a few lines write C(r) for C(k,r). Page 728 gives C′(r) as the integral of P times the correcting wave. Multiply by 2πir and use the quarter-turn equation.

> 2πir C′(r) = ∫₀¹ Q(r,u) E(−ku) du.

Now differentiate the product F(r,u) E(−ku) in u. Its derivative is

> Q(r,u) E(−ku) − 2πik F(r,u) E(−ku).

The product has the same value at the two ends of the period, so the integral of this derivative is zero. The first term therefore integrates to 2πik C(r).

### A slope equation we can solve

Cancel the nonzero number 2πi.

> r C′(r) = k C(r).

Apply the product rule to C(r) r^(−k). Its derivative is r^(−k − 1) times [r C′(r) − k C(r)], which is zero. Its real and imaginary parts are constant on the interval of radii.

Call the constant a(k). We have proved

> C(k,r) = a(k) r^k.

The derivative has connected measurements on different circles without any assumption that a power series represents f.

## Where did the negative waves go?

Try the law with k = −2. Halving the radius would multiply the reading by four. Repeated halving would make any nonzero reading arbitrarily large.

![Relative sizes of three readings as the radius is halved twice. A negative index grows while a positive one fades.](figures/modes39.svg)

Near the center, continuity gives a bound on |f|, for example |f(c)| + 1. Each corrected integral has length at most that same bound. Thus a(k) must be zero for every negative k.

For k = 0 the reading is independent of radius. On small circles every value of f is as close as we please to f(c). The average must approach f(c). Being constant, it is exactly f(c) on every circle in the disk.

### A mean value property

The average of a holomorphic function around a circle equals the value at the center under our present assumptions. The whole enclosed disk matters.

On a region missing its center, 1/z supplies a warning. On a circle of radius r about zero its profile is E(−u)/r. The negative wave survives because there is no finite central value to restrain it.

## Measure outside, predict inside

Choose a comparison radius b < R. The function |f| has a finite maximum M around this circle by the closed interval result on page 493 applied to the angle.

For every integer k ≥ 0 the kth reading has length at most M. By page 729,

> |a(k)| b^k ≤ M.

At any smaller radius r, the length of the kth wave is at most M times (r/b)^k. This gives a uniformly convergent wave sum on that circle.

> S(u) = Σ a(k) r^k E(ku),      k ≥ 0.

### Compare the readings

A finite sum through index N has the predicted reading a(j) r^j at index j between zero and N. Every other reading vanishes. This is the orthogonality calculation from Chapter 24.

The geometric tail bound controls the change in each integral when we pass to the infinite sum. So S has exactly the readings of F(r,u), including the vanishing negative ones.

Both profiles are continuous. Fourier uniqueness on page 615 gives S(u) = F(r,u) at every angle. At last the instrument we made from rotating arrows is telling us the value of a complex function inside a disk.

## The powers emerge

Put h = r E(u). Then h^k = r^k E(ku). Substitute this into the reconstruction on page 731.

> f(c + h) = Σ a(k) h^k,      k ≥ 0.

The constants a(k) came from the law of each frequency on the whole interval of radii. They do not change when we select a different comparison circle.

Every point strictly inside the original disk lies inside some comparison circle. At the center the constant term is f(c) by page 730. Thus this one power series works on the full open disk.

### Even the coefficients are measurements

Choose any b between zero and R.

> a(k) = C(k,b) / b^k.

At k = 1 this gives the derivative at the center. Indeed subtract the constant term and divide by h. The remaining terms after a(1) tend to zero by the estimate on page 721.

A whole circle of values can therefore measure a derivative without taking a tiny numerical difference. The price is that the circle must surround a disk where our hypotheses hold.

One issue remains. We asked for a continuous derivative. Chapter 38 gave us a derivative at every point, with no separate promise about its continuity.

## A circle cannot see through a hole

Before removing that last assumption, try f(z) = 1/(1 − z). Away from one the difference quotient gives f′(z) = 1/(1 − z)², a continuous function there.

About zero the geometric series gives

> 1/(1 − z) = 1 + z + z² + …     for |z| < 1.

At z = −2 this series fails even the test that its terms tend to zero. The function itself is well defined there.

![Two disks about zero and minus one. Their boundaries meet the singularity at one. The second disk reaches minus two.](figures/hole39.svg)

### Change centers

About −1 put h = z + 1. Now 1 − z = 2 − h. Divide by two before using the geometric series.

> 1/(2 − h) = (1/2) Σ (h/2)^k,      k ≥ 0.

This series works for |h| < 2. At z = −2 the new displacement is −1, safely inside. It gives 1/3 as expected.

The identity theorem says the two descriptions must agree on their common region. It does not say the first series must converge as far as the function can travel.

## A detour around a triangle

We need a function whose derivative is continuous. Start with a holomorphic f. We know f itself is continuous. Can we build a new function G whose derivative is f?

First define the integral along the straight segment from a to b. Write z(t) = a + t(b − a) for 0 ≤ t ≤ 1. Our segment integral is

> I(a,b) = ∫₀¹ f(z(t)) (b − a) dt.

Every little strip includes the direction of motion. Reversing the segment reverses the sign, by replacing t by 1 − t. Splitting a straight segment adds the two integrals by a linear change of parameter.

### Two facts about a closed triangle

Sum the three segment integrals in order around its boundary. For a constant function the result is zero because the three edge arrows add to zero.

For the function z the integral on a single edge is (b² − a²)/2. Differentiate z(t)²/2 to check this. The three differences telescope.

Hence every function of the form A + Bz has zero boundary integral. Also, if |f| ≤ M on the boundary, the length of its boundary integral is at most M times the perimeter by the triangle inequality.

Can these two observations control a function that only looks linear at very small scales?

## Four smaller triangles

Take a closed triangle inside our open disk. Join the midpoints of its sides to make four smaller triangles. Walk around each small triangle counterclockwise.

![The four midpoint triangles share edges with opposite orientations. One of the four is retained and divided again.](figures/triangles39.svg)

Every interior edge is traversed twice in opposite directions. The four integrals add to the original boundary integral. If its length is B, at least one smaller integral has length at least B/4.

Keep such a triangle and repeat. At stage n the retained integral has length at least B/4^n. Meanwhile each side length has been halved at every stage.

### Where the triangles lead

Let P be the original perimeter and D the longest side. At stage n the perimeter is P/2^n and the longest side is D/2^n. No two points in a triangle are farther apart than its longest side, by convexity and the triangle inequality.

Choose a vertex from each retained triangle. They form a Cauchy sequence, convergent by page 861. Its limit p belongs to every triangle because each is closed. Now use differentiability at just that one point.

## A cancellation at the right scale

Given any positive ε, complex differentiability at p says that for z sufficiently close to p,

> |f(z) − f(p) − f′(p)(z − p)| ≤ ε |z − p|.

The large expression inside the length is the error after subtracting a constant and a linear term. By page 734, removing those terms leaves every triangle integral unchanged.

Take n large enough to fit the retained triangle into the chosen neighborhood. Every boundary point is within D/2^n of p. The error is at most ε D/2^n along a path of length P/2^n.

### The two factors of one half

Multiply these bounds. Compare with the lower bound on page 735.

> B/4^n ≤ ε D P / 4^n.

The same factor appears on each side. Cancel it. We have B ≤ ε D P for every positive ε. The only possible value of B is zero.

This is the triangle form of Goursat’s theorem. The proof never asked whether the derivative changes continuously. The first-order estimate at the limiting point was enough.

There is a geometric reason the argument balances. Halving the distances also halves the boundary length. Together they supply precisely the factor of four from the subdivision.

## Build a function one segment at a time

Choose the center c of the disk as a starting point. At every z in the disk put G(z) = I(c,z), using the segment integral of f from page 734.

![Two radial paths and one short connecting edge form a triangle. The difference of the long integrals equals the integral on the short edge.](figures/primitive39.svg)

For a small step h the triangle with vertices c, z and z + h stays inside the disk by convexity. Its boundary integral is zero, so

> G(z + h) − G(z) = I(z,z + h).

For collinear points the same identity follows by splitting or reversing the segments. Divide by h and use the definition of I.

> [G(z + h) − G(z)]/h = ∫₀¹ f(z + th) dt.

By continuity at z, every value in this average approaches f(z) uniformly as h shrinks. Indeed |th| ≤ |h|. Thus G′(z) = f(z).

Such a G is called a primitive of f. Its derivative is continuous because f is continuous. The circle argument now gives a power series for G. To recover f we must justify differentiating that series.

## Differentiate the series safely

Suppose G(c + h) is the sum of a(n) h^n over n ≥ 0 on an open disk. Fix an interior displacement h. Choose positive radii b and r with |h| < b < r inside the disk.

Take a small nonzero step w so |h + w| ≤ b. For n ≥ 1 factor the difference of nth powers and divide by w. The result is the sum of n products, each with n − 1 factors chosen from h + w and h.

> |[(h + w)^n − h^n]/w| ≤ n b^(n − 1).

By page 720 we have |a(n)| ≤ M/r^n. With q = b/r the weighted quotient is bounded by

> (M/r) n q^(n − 1).

These bounds have finite sum. The ratio of successive terms is q(1 + 1/n), eventually below the fixed number (1 + q)/2 < 1. A geometric tail pays for the rest.

### Take the limit

For each fixed n the quotient tends to n h^(n − 1). The same summable bounds control both tails. Make both small first, then take the limit in the finite beginning. The constant term contributes zero.

Thus the derivative is given by the sum of n a(n) h^(n − 1) over n ≥ 1. It is itself a power series on the disk. Applied to page 737, this is the series for f.

## The two descriptions agree

We can now close the gap left on page 708.

### From a series to a derivative

A function given locally by convergent power series is holomorphic. Page 738 proved that the difference quotient has a limit over a full disk of steps.

### From a derivative to a series

A holomorphic function f on a disk has a primitive G there by the triangle argument. Since G′ = f is continuous, the circular Fourier readings give a power series for G throughout the disk. Differentiation gives one for f.

Every point of an open set has a disk inside it. Thus holomorphic and complex analytic functions are the same class on open sets.

### Apply the identity theorem

On page 713 we built an entire function ξ. Suppose another entire function agrees with our completed product on the real interval from 2 to 2.001. Since ξ also agrees there, the identity theorem on page 723 makes the two functions equal on the entire plane.

The same conclusion follows from agreement just at 2 + 1/n for all positive integers n. Those points accumulate at two.

We have earned uniqueness of the entire extension of that real product. Identifying its factors at nonreal inputs is a separate task.

## What can the zeros do?

The value ξ(0) is 1/2 by page 713. The function cannot vanish identically. By pages 722–723 its zeros are isolated, each with a finite positive order.

Could infinitely many of them hide inside a closed rectangle? Quarter the rectangle repeatedly, each time keeping a closed piece containing infinitely many distinct zeros. The nested rectangles shrink to a point. Every disk about that point contains other zeros.

The identity theorem would make ξ zero everywhere. Thus any closed bounded rectangle contains only finitely many zeros.

### A consequence on the middle line

We know from page 714 that ξ(1/2 + iy) is real when y is real. It varies continuously with y. If two such readings have opposite signs, a zero must occur between them.

To see this, bisect the interval repeatedly, retaining endpoints of opposite sign unless a midpoint is already zero. The endpoints converge to the same position. Continuity forces the common limiting value to be both nonnegative and nonpositive.

This is a way to certify the existence of a zero from rigorous sign information. It does not count zeros that touch zero without changing sign. It also leaves open the possibility of zeros off the line.

## A boundary is a real restriction

One point of the identity theorem is easy to overlook. The accumulation point has to lie inside the common region.

Consider the punctured plane, all complex numbers except zero. Define

> F(z) = exp(2πi/z) − 1.

The reciprocal has complex derivative −1/z² away from zero, as the difference quotient shows. The chain rule follows by composing the first-order approximations on page 699. Together with page 709 this makes F holomorphic on the punctured plane.

### Infinitely many agreements

At z = 1/n for every positive integer n the exponential makes n complete turns. Thus F vanishes at each of these points. They accumulate at zero, precisely the point we removed.

At z = 2 the exponential makes only half a turn. The value of F is −2. The function is certainly not identically zero.

Compare this list with 2 + 1/n on page 739. Both lists become arbitrarily crowded. One crowds around an interior point of the region under discussion. The other crowds around a missing point.

When we compare our completed function with a complex series, we must first specify an open region on which both sides actually exist.

## Workshop • how much agreement?

### 1   A first difference

Two series about c agree through degree four. The first has coefficient 7 at degree five and the second has coefficient 2. What does their difference divided by h⁵ approach? Could the functions agree at every step h = i/n for all sufficiently large integers n?

### 2   A small display

Find a positive integer m for which the polynomial z^m has length below one billionth throughout the real interval from −1/2 to 1/2 but exceeds one billion at z = 2.

### 3   A circle of radius two

Suppose a function is holomorphic on a disk of radius three centered at zero. On the circle of radius two its absolute value is at most 12. Bound its third power series coefficient. Bound the error at z = 1 when the series is cut off after degree five.

### 4   What the hole permits

For f(z) = 1/z² find all the circular readings C(k,r) about zero. Why is their behavior compatible with the law on page 729?

### 5   A different subdivision

Cut each side of a triangle into three equal parts and use parallels to the sides to form nine similar triangles. What happens to the estimates in the proof on page 736?

## Solutions • powers and readings

### 1   A first difference

The first series minus the second begins with 5h⁵. After division the result tends to five, including along h = i/n. Agreement at all sufficiently late steps would give a quotient of zero there. That is impossible.

### 2   A small display

Choose m = 30. Since 2¹⁰ = 1024 > 1000, we have 2³⁰ greater than one billion. Its reciprocal is below one billionth. At the endpoints of the small interval the length is exactly this reciprocal, and everywhere between them it is no larger.

### 3   A circle of radius two

The third reading has length at most 12. Divide by 2³ to bound the third coefficient in length by 3/2.

At z = 1 the ratio to the comparison radius is 1/2. The first omitted degree is six. Page 720 gives an error at most

> 12 × (1/2)⁶ / (1 − 1/2) = 3/8.

This is a guarantee based only on the outer bound. The actual error could even be zero if the function is a polynomial of degree at most five.

## Solutions • holes and triangles

### 4   What the hole permits

At position r E(u) the reading is E(−2u)/r². Correcting by E(−ku) gives a stationary wave only when k = −2. That coefficient is 1/r². Every other one is zero.

The nonzero coefficient follows the power law with k = −2. The calculation giving that law used only circles near a fixed positive radius. It was the later argument excluding negative indices that needed control at the center.

### 5   A different subdivision

Each new perimeter and longest side is one third of the old one. Interior edges still cancel. At least one of the nine integrals has length at least one ninth of the old length.

After n subdivisions we have

> B/9^n ≤ ε D P / 9^n.

The two factors of three balance the nine small triangles. Cancel as before and let ε decrease to zero.

### A question to carry forward

The entire function ξ agrees with the completed zeta product on real inputs above one. For a complex input s, what controls the length of n^(−s)? If we can prove the series and the Gamma integral are holomorphic on the same open half-plane, how much of the comparison has this chapter already done for us?
