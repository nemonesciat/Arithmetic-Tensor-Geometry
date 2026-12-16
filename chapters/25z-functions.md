# When functions become vectors

## A new cut in an old strip

A strip of length one has brightness 2 on its first quarter and 4 on the rest. Two observers record it. One changes the record only where the brightness changes. The other marks every quarter.

> (2, 4)          (2, 4, 4, 4)

![The same strip cut at the first quarter and then at every quarter. The last three quarters all have the same brightness.](figures/cutsIII.svg)

The squared lengths of these lists are 20 and 52. Did a stroke of the pencil really change the signal?

Multiply each squared height by the width it represents. The first observer gets 4/4 + 3 × 16/4 = 13. The second gets 4/4 + 16/4 + 16/4 + 16/4 = 13 as well.

### Two questions about a rule

We found a rule that survives every extra cut through a constant piece. That proves existence. To prove necessity we must show that every rule meeting our requirements has the stated property.

Does surviving the extra cut force us to square?

## A rival survives

Try taking absolute values. The two observers obtain the same total, 2/4 + 3 × 4/4 = 7/2. Try fourth powers. They agree again.

![Totals for powers one, two and four under both partitions. Each pair of totals agrees.](figures/powersIII.svg)

Here is why the pencil cannot decide. Let F(a) be the cost per unit width at height a. When a piece of width w is split into widths u and v, the new cost is

> u F(a) + v F(a) = w F(a).

The calculation never asked how F was defined. Even a rule that counts only the width on which brightness exceeds 3 passes this test.

### Restore the original units

For a power p ≥ 1, we can take the pth root of the weighted total of absolute pth powers. Doubling every height then doubles the answer. All three rows survive that test too.

We need a question on which the rows disagree.

## Mix two measurements

Take two readings a and b of equal weight. Use the two-lamp Fourier table of Chapter 23 with its length normalization. One output measures agreement. The other measures contrast.

> (a, b)  becomes  ((a + b)/√2, (a − b)/√2).

![A unit input is split into two equal positive coordinates. The Euclidean lengths before and after are one.](figures/mixIII.svg)

Feed in (1,0). The output has two entries of size 1/√2. If the sum of absolute pth powers is to survive, we need

> 2 (1/√2)^p = 1.

Since (√2)² = 2 and powers of √2 increase strictly, p must be 2. One input rules out every other exponent in this family.

### Does the survivor work?

Expand the two squares. The mixed terms are 2ab and −2ab. They cancel, and division by two leaves a² + b² for every real input.

The first calculation gave necessity. The second gave sufficiency. We specified the mixer in advance. We have proved no such uniqueness for arbitrary rules or arbitrary mixers.

## Who pays for the width?

We have chosen squared length. Now we want ordinary vector coordinates. Let a piece of width w and height a supply a coordinate r(w)a, with r(w) positive. What factor should we use?

Comparing two heights a and b on the same piece should contribute wab to their weighted dot product. Using the same coordinate rule for each list gives

> [r(w)a] [r(w)b] = r(w)² ab.

Setting a = b = 1 forces r(w)² = w. The positive choice is √w. Substitution proves that it works for every pair.

![Two measurements on a quarter-width piece are each multiplied by one half. Their product receives one quarter of the weight.](figures/shareIII.svg)

### What did the work?

If we allowed different rules for the two lists, we could attach the whole width to the first and leave the second alone. Requiring the same encoding on both sides is what forces the equal split.

For the original strip the two coordinates are 1 and 2√3. Their squared lengths add to 13, just as they should.

## The pieces become small

Let f and g be bounded real Riemann integrable functions on the unit interval. Pick a point t in each piece of a partition. Give the two lists matching entries √w f(t) and √w g(t), where w is that piece’s width.

Their dot product is the sum of w f(t)g(t). We would like to let the widest piece shrink to zero. First we need to know that the product has an integral.

### How far can a product move?

Suppose both functions have absolute value at most M. To compare the products at x and y, stop halfway at f(x)g(y). Change one factor at a time.

> |ab − cd| ≤ |a| |b − d| + |d| |a − c|.

On each piece the range of the product, meaning its ceiling minus its floor, is at most M times the sum of the two individual ranges. Multiply by widths and add.

Choose cuts making the upper and lower sums close for f. Do the same for g. Combine the cuts as on page 422. Neither gap increases. The product gap can therefore be made arbitrarily small.

Taking g = f gives the same guarantee for the square. The absolute value also works because taking absolute values never increases a difference in magnitude.

## From sums to a comparison

For each of f², g² and fg choose a partition on which its upper and lower sums differ by less than 1/N. We can combine their cuts, then add the cuts at multiples of 1/N.

Each sampled sum is trapped within 1/N of its own integral. This particular sequence suffices. We never need to choose a single list containing infinitely many entries.

Add functions and multiply them by scalars point by point, just as we did coordinate by coordinate for lists. These are the vector operations.

Write ∫ for the integral from 0 to 1 on these pages. Define

> ⟨f,g⟩ = ∫ fg,       ‖f‖² = ∫ f².

### Three laws carried by the rectangles

Adding heights adds the sampled sums. Multiplying every height by a constant multiplies the sum by that constant. These equalities survive the limit on common partitions.

If one height never exceeds another, the same order holds for their sums and hence their integrals. In particular, bounding f above by |f| and below by −|f| gives

> |∫ f| ≤ ∫ |f|.

Cutting an interval in two also adds the areas. Include the cut in the partition and group the rectangles on either side. This last law will let us isolate a single thin strip in Chapter 26.

## An old inequality crosses over

Apply Cauchy–Schwarz from page 28 to each pair of weighted lists. The square of their dot product is at most the product of their squared lengths.

For the partitions on page 462 all three quantities converge. An inequality between converging real numbers survives the limit. Thus

> |∫ fg|² ≤ (∫ f²)(∫ g²).

### Try it on a ramp

Take f(x) = x and g(x) = 1. The area of the ramp is 1/2. On page 425 we found that the area under its square is 1/3. The inequality reads 1/4 ≤ 1/3.

![The ramp and a horizontal line at one half. Two equal triangles show where the ramp differs from its mean.](figures/rampIII.svg)

The difference between these numbers is 1/12. It measures something we can draw. Replace the ramp by a level strip of height 1/2. Square the error at every point and integrate.

> ∫ (x − 1/2)² = 1/3 − 1/2 + 1/4 = 1/12.

Could another level strip make this error smaller?

## The best horizontal line

Allow any real height c. Subtract it from the ramp in two steps.

> x − c = (x − 1/2) + (1/2 − c).

When we square and integrate, the mixed term vanishes. Its constant factor multiplies the integral of x − 1/2, which is zero. That cancellation leaves

> ∫ (x − c)² = 1/12 + (1/2 − c)².

The first term is unavoidable. The second is the exact price of choosing the wrong level. It vanishes only for c = 1/2.

![The squared error as a function of the chosen level has its unique minimum at one half.](figures/errorIII.svg)

### From a ramp to any signal

For any real f on our unit interval with the stated integrability, set m = ∫ f. Then ∫ (f − m) = 0. Repeating the calculation shows that the mean m is the unique best constant for squared error.

This is the Pythagorean theorem. The remainder f − m is perpendicular to every constant function under our integral comparison.

## Listen for a single wave

For complex functions use the convention of page 402. Conjugate the first entry. Write u* for the pointwise complex conjugate of u.

> ⟨u,f⟩ = ∫ u* f,       ‖f‖² = ∫ |f|².

Take functions with Riemann integrable real and imaginary parts. Expanding into real products justifies these integrals. Suppose ‖u‖ = 1. Set c = ⟨u,f⟩ and r = f − cu. Then

> ⟨u,r⟩ = ⟨u,f⟩ − c⟨u,u⟩ = 0.

For any complex number b, write f − bu = r + (c − b)u. In the squared length the cross terms contain ⟨u,r⟩ and its conjugate. Both vanish.

> ‖f − bu‖² = ‖r‖² + |c − b|².

### What the Fourier coefficient buys

Take u(x) = E(mx) for an integer m. Its magnitude is one everywhere. Its conjugate is E(−mx). The coefficient on page 431 is precisely c.

We call cu the orthogonal projection of f onto the line through u. Among all multiples of this wave, cu is the unique choice minimizing the integrated squared error. The wave detector has been solving a best approximation problem all along.

## A point that weighs nothing

Let z be zero everywhere. Let p be zero except at 1/2, where its value is 5. Can our new ruler distinguish them?

![A horizontal zero function and a function differing at a single marked point. A narrow interval surrounds the exceptional point.](figures/pointIII.svg)

Enclose the exceptional point strictly inside an interval of width w. The lower sum of p² is zero and the upper sum is at most 25w. Since w can be arbitrarily small, ‖p − z‖ = 0. Yet p and z give different answers at 1/2.

### Two honest repairs

We can restrict ourselves to continuous functions. A nonzero value then forces a whole interval on which the magnitude exceeds half that value in absolute size. Its squared integral is positive, even if the interval has to be one-sided at an endpoint.

Or we can treat functions at distance zero as representatives of the same vector. Their comparisons with every other function agree by Cauchy–Schwarz, applied to the difference. For complex functions apply the real inequality to the individual components.

A point evaluation cannot be a measurement of that second kind of vector. It depends on which representative we choose.

## Is the space finished?

Use continuous functions and the integral length. We use the fact that every continuous function on a closed bounded interval is Riemann integrable. Try to approach a step that is zero to the left of 1/2 and one to the right. Replace its jump by a straight ramp across a centered interval of width 1/n.

![Three continuous ramps with progressively narrower transitions approximate a single step in mean square.](figures/limitIII.svg)

Outside that interval the approximation is exact. Inside it the error is at most one. The squared distance to the step is therefore at most 1/n.

Two late ramps differ only inside the wider of their two transition intervals, again by at most one. Their distance tends to zero as both indices grow. Such a sequence is called a Cauchy sequence.

### Where could it land?

If a continuous function were a limit in this distance, it would have to equal zero at every point strictly left of the jump. Any exception would give a fixed interval of positive error for all sufficiently late ramps. Likewise it would equal one on the right. Continuity at the center is impossible.

A Hilbert space is an inner product space in which every Cauchy sequence has a limit in the space. Completing this space gives L² on the unit interval. The construction of that completion is a further theorem.

## Could another bell have worked?

On page 444 a product of two line profiles gave a surface that could be rotated freely. Start again with an unknown continuous positive profile F. Set F(0) = 1 and suppose F(x) tends to zero as x goes to positive infinity.

Require that the height F(x)F(y) be unchanged by every ordinary rotation of the plane. Rotate (x,y) onto the positive horizontal axis. The new position is (√(x² + y²), 0). Hence

> F(x)F(y) = F(√(x² + y²)).

![Two points at the same distance from the origin, one at three and four and the other at five and zero, must have equal product heights.](figures/turnIII.svg)

Putting y = 0 gives F(x) = F(|x|). Now use the squared-radius ruler of page 446. Define H(s) = F(√s) for s ≥ 0. For any nonnegative s and t take x = √s and y = √t.

> H(s + t) = H(s)H(t).

The geometry has reduced the question to one about ordinary addition.

## One value fixes the profile

Write q = H(1). Repeated addition gives H(n) = q^n for every positive integer n. What happens between the integers?

Add 1/n to itself n times. We obtain H(1/n)^n = q. Positivity leaves exactly one possible root. Adding m copies gives

> H(m/n) = q^(m/n).

For any real s ≥ 0, take its successive decimal truncations. Each is a nonnegative rational. They tend to s. Continuity of H and of real powers carries the equality to the limit.

> H(s) = q^s,       F(x) = q^(x²).

Because the profile decays, 0 < q < 1. Conversely every such q gives a positive continuous profile with the required decay and symmetry, by the power laws.

### What was unique?

The hypotheses forced a family. They left the width free. Chapter 25 measured that width by area. Writing q = e^(−a), the area is √(π/a). If we also require area one, we force a = π.

The Gaussian of page 452 now has two introductions. We built it, then we discovered what would have compelled us to build it.

## Let one requirement go

Keep a circular surface. At squared radius s give it height 1/(1 + s). Its horizontal profile is F(x) = 1/(1 + x²).

At (1,1) the surface has height 1/3. Multiplying the two profile values would give 1/4. Rotation alone permits a surface that fails the product test.

![Two arrays of heights at zero and one. The circular example has a nonzero determinant and the separated example has determinant zero.](figures/minorIII.svg)

Now keep the product. Take F(x) = 2^(−|x|). The surface F(x)F(y) has height 1/32 at (5,0) and 1/128 at (3,4). Rotation changes it. The tables below use 0 and 1 on each axis.

### The two-by-two test returns

A product surface sampled on a rectangular grid gives an outer product. Every two-by-two determinant vanishes. The first array above has determinant 1/3 − 1/4 = 1/12. Four measurements already rule out separation.

The second array passes the determinant test. To detect its broken symmetry we needed a different comparison. Which test we choose depends on what we want to know.

## Workshop • what is forced?

### 1   Undo the cut

Express the height 4 on a piece of width 3/4 as a single weighted coordinate. Split the piece into widths 1/4 and 1/2. Find the new pair and check the squared length. Can every pair with that length represent the same constant height?

### 2   Change the price of error

A signal is zero on three quarters of the unit interval and 4 on the remaining quarter. Find the best constant for integrated squared error. Then compare the integrated absolute errors for that constant and for zero.

### 3   Recover one coefficient

Take f(x) = 2 + E(x) + E(−x). Approximate it by b E(x). Find the optimal b and the minimum squared error. How much extra does the choice b = 3 cost?

### 4   A single circle

A proposed product profile has F(0) = 1, F(3) = 1/4, F(4) = 1/8 and F(5) = 1/32. Does it pass the rotation test at (3,4)? Does it pass every rotation test if it is positive, continuous and decays?

### 5   A disappearing spike

Draw a continuous triangular spike centered at 1/2 with height 1 and base width 1/n, zero elsewhere. Show that its integral length tends to zero. What happens to its value at the center?

## Solutions • what is forced?

### 1   Undo the cut

The old coordinate is 4√(3/4) = 2√3. The new pair is (2, 2√2). Its squared length is 4 + 8 = 12. The pair (2√3, 0) has the same length but represents height zero on the second piece. To recover each height divide by its own square root of width.

### 2   Change the price of error

The mean is 1, so page 464 gives the squared-error answer. With absolute error the constant 1 costs 3/4 + 3/4 = 3/2. Zero costs 1. In fact for a candidate c between 0 and 4 the cost is 1 + c/2. Going past either endpoint increases both errors. Zero wins.

### 3   Recover one coefficient

Against E(x) the constant and the backwards wave cancel on integration. The coefficient is 1. Removing that wave leaves 2 + E(−x). Its squared length is 4 + 1 = 5 by orthogonality. The choice 3 adds |3 − 1|² = 4.

### 4   A single circle

The product is 1/32 as required. But a Gaussian would have F(3)^16 = F(4)^9 since both would equal q^144. The proposed powers are 2^(−32) and 2^(−27). One successful test cannot certify every rotation.

### 5   A disappearing spike

The squared height is at most one on a width of 1/n and zero elsewhere. The length is at most 1/√n, while every central value is 1. Can we recover a continuous height from the areas of successively narrower strips?
