# The scale mirror and the central lamp

## A reflection we cannot yet make

Try placing a mirror at 1/2 on the number line. The label 2 faces −1. On page 672 our scale measurement at 2 gave the finite number ζ(2)/π. At −1 the very same measuring procedure collects infinite area near zero.

![On the real line the original integral works to the right of one. Reflection about one half moves two to minus one, outside the region of convergence.](figures/domain37.svg)

How could a reflection law ever connect these two readings?

### Return to the lamps

Write R(t) for the sum of the brightnesses e^(−πtn²) at positive integer addresses n. The full lattice sum is Θ(t) = 1 + 2R(t). The one belongs to the lamp at the origin.

The central lamp contributed no reciprocal power to the zeta series. We took it out. Now we will see exactly where it left its mark.

Our proof uses real labels s. The final pictures will look ahead to complex labels. We begin with s > 1, where every integral we plan to split is known to converge.

## Keep the part above one

We use the scale measurement from Chapter 36.

> Λ(s) = ∫₀∞ R(t) t^(s/2) dt/t.

Split the integral at t = 1. Give the upper part its own name.

> A(s) = ∫₁∞ R(t) t^(s/2) dt/t.

Above one, page 644 bounds R(t) by 3e^(−πt)/2. Even after multiplication by t^(s/2 − 1), that exponential gives a finite area by page 665. This argument works for every fixed real s.

### Why this particular cut?

Replacing a scale by its reciprocal exchanges the two sides of one. In logarithmic coordinates this simply reverses the sign of the coordinate.

![Three adjacent doubling intervals below one map in reverse order onto three doubling intervals above one.](figures/fold37.svg)

If we can express the lower part in terms of another upper part, we will have two measurements that work for any real label. The central lamp will require a separate calculation.

## Turn the lower scales over

For the moment stop at a positive lower endpoint d < 1. On the interval from d to one, substitute the exact identity from page 646.

> R(t) = R(1/t)/√t + (1/√t − 1)/2.

Leave the parenthesis aside. After multiplication by the weight t^(s/2), the first term becomes R(1/t) times t raised to the power (s − 1)/2.

### Follow one strip

Set v = 1/t. As t runs from d to one, v runs backwards from 1/d to one. The derivative of t = 1/v is −1/v². Dividing by t gives dt/t = −dv/v. Reversing the endpoints removes the minus sign.

The substitution rule on page 660 still works for a decreasing change. Its proof integrates a derivative between ordered endpoints. The negative derivative records the reversal.

The new power of v is (1 − s)/2. Write r = 1 − s. The first term has therefore contributed

> ∫₁ᴰ R(v) v^(r/2) dv/v,      D = 1/d.

As d decreases to zero, D grows without bound. We obtain A(1 − s). The reflected label has come from the square root and the reversal of the scale.

## What the missing lamp contributes

Return to the parenthesis. Multiply it by the weight t^(s/2). The result is half the difference of two powers.

> (t^p − t^q)/2,     p = (s − 1)/2,     q = s/2.

For s > 1 both exponents are positive. With relative width dt/t, the area under t^p from zero to one is 1/p by page 663. The analogous area for t^q is 1/q.

![The two weighted powers for s equal to two on a logarithmic scale. The shaded gap gives the difference of their areas before division by two.](figures/gap37.svg)

### Half of the shaded area

The correction is half of 1/p − 1/q. In terms of s this gives

> 1/(s − 1) − 1/s = 1/[s(s − 1)].

The numerator on the right is one because s − (s − 1) = 1. The two denominators remember the two different weights of the central lamp, one before reflection and one afterwards.

For s > 1 the correction is positive. That agrees with the original parenthesis since 1/√t exceeds one below the cut.

## A check with a finite window

Take s = 2. The weight t cancels the denominator in dt/t. Before passing to the limit, measure the correction only from 1/4 to one.

> Correction height = (1/√t − 1)/2.

An antiderivative is √t − t/2. Its value at one is 1/2. At 1/4 the value is 1/2 − 1/8 = 3/8. The contribution in this window is therefore 1/8.

![Cutoffs at one quarter, one sixteenth and one sixty-fourth. The retained correction grows toward one half.](figures/window37.svg)

### What is still missing?

At a general lower cutoff d the omitted correction is √d − d/2. For d = 1/4 the missing portion is three times as large as the portion we kept. A short interval can carry considerable area.

As d decreases to zero the missing amount vanishes. The full correction is 1/2, exactly what page 682 gave at s = 2.

The other term from the lower window runs from one to 1/d after inversion. At d = 1/4 it stops at four. This checks both endpoints of the substitution.

## A formula that can look both ways

We can now put the three pieces together. For real s > 1 we have proved

> Λ(s) = A(s) + A(1 − s) + 1/[s(s − 1)].

Recall that Λ(s) in this range equals π^(−s/2) Γ(s/2) ζ(s). Every step leading to the new expression has been an equality of convergent measurements.

### Give the new expression its own name

For every real s except zero and one define

> B(s) = A(s) + A(1 − s) + 1/[s(s − 1)].

The two upper integrals exist by page 680. Under reflection they exchange places. The denominator becomes (1 − s)(−s), which is s(s − 1) again. Thus

> B(1 − s) = B(s).

This gives a symmetric extension of our completed measurement along the real line, with two exceptions. In particular B(−1) = B(2) = ζ(2)/π.

### What changed at −1?

The original integral at −1 still diverges. Its replacement uses two rapidly fading tails and a rational number. Equality with the original integral was proved where that integral exists. The new expression can be evaluated on a larger domain.

## Does the upper part vary continuously?

We know that A(s) exists for each fixed label. To follow it as the label moves, we need a bound that works for many labels at once.

Fix a positive number M and allow s between −M and M. For t ≥ 1 the largest power t^(s/2) occurs at s = M. Thus every tail beyond T is at most the tail of A(M) beyond T.

### Fix the distant end first

Choose T so that this common bound is less than one third of our tolerance. This pays for the two discarded tails when comparing A(s) and A(r).

On the remaining interval from one to T, consider t^(s/2) as a function of s. Its derivative is

> (log t / 2) t^(s/2).

Its magnitude is at most C = (log T / 2) T^(M/2). By the mean value theorem, changing the label from r to s changes the power by at most C |s − r|.

Multiply by R(t) and integrate with relative width. The change over the finite window is at most C |s − r| A(0). Bringing the labels close enough pays for the final third.

Hence A is continuous throughout the chosen range. We can put any real label inside such a range.

## Two exceptional labels

Set J(s) = A(s) + A(1 − s). This is a continuous function on the whole real line. Away from zero and one we have

> B(s) = J(s) + 1/[s(s − 1)].

What happens if we multiply by the distance to an exceptional label, keeping track of the sign?

### Near one

Multiply by s − 1. The result is (s − 1)J(s) + 1/s. The first term tends to zero by continuity. The second tends to one.

### Near zero

Multiply instead by s. We obtain sJ(s) + 1/(s − 1). This time the limit is minus one.

![Signs and leading terms on the two sides of each exceptional label.](figures/signs37.svg)

The opposite signs of the two limits agree with reflection. A small positive step away from one becomes a small negative step away from zero.

The limits describe real behavior. Later, after we can approach a point from every complex direction, we will have the language to describe these singularities as complex poles.

## Remove both singularities at once

The product s(s − 1) vanishes at both exceptional labels. It also survives the reflection unchanged. Use it to clear the denominator and adopt the conventional factor of one half.

For s different from zero and one put

> ξ(s) = s(s − 1) B(s) / 2.

The lowercase Greek letter ξ is pronounced xi. Substitution gives a second formula.

> ξ(s) = 1/2 + s(s − 1) J(s) / 2.

### Which formula should define the endpoints?

The second expression makes sense at every real s. Use it to define ξ on the whole real line. Continuity of J immediately gives

> ξ(0) = ξ(1) = 1/2,      ξ(1 − s) = ξ(s).

We did not multiply zero by an infinite value. We simplified at ordinary points first and then used a continuous formula to fill the two gaps.

At s > 1 the new function is exactly the completed zeta product from page 672 multiplied by s(s − 1)/2. The next question is whether any real input makes this function zero.

## Could the middle dip to zero?

For s outside the interval from zero to one the product s(s − 1) is positive. The integrals making up J(s) are positive too. Thus ξ(s) is greater than 1/2 there.

Inside the interval the sign changes. We must estimate how much is subtracted from 1/2.

### Bound both integrals together

If 0 ≤ s ≤ 1 and t ≥ 1, then t^(s/2 − 1) ≤ 1. In ordinary width the integrand for A(s) is therefore at most R(t). Page 644 gives

> A(s) ≤ (3/2) ∫₁∞ e^(−πt) dt = 3e^(−π)/(2π).

The same estimate holds at 1 − s. Since π > 3 and e^(−π) < 1/10, we get J(s) < 1/10.

### Bound the multiplier too

The square (s − 1/2)² is nonnegative, so s(1 − s) ≤ 1/4. The decrease from 1/2 is strictly less than (1/2)(1/4)(1/10) = 1/80.

> ξ(s) > 39/80     for every real s.

We have excluded every real zero of the function just constructed. The argument used positivity of the integrands. That fact will change when the labels are allowed to rotate the arrows.

## A narrow band of possible heights

The estimates on page 688 give more than a sign. Between zero and one the entire graph of ξ lies in a band of height 1/80.

![A vertical enlargement of the permitted band between thirty-nine eightieths and one half, with the two known endpoint values marked.](figures/band37.svg)

The shading shows what the bounds permit. We have drawn no curve through it. The two marked endpoints are known exactly. The lower edge is excluded.

### At the center

At s = 1/2 the two upper measurements coincide, so J(1/2) = 2A(1/2). The formula simplifies to

> ξ(1/2) = 1/2 − A(1/2)/4.

The subtracted term is strictly positive. Thus the central value lies strictly below the endpoint values.

Is it the lowest point in the band? Reflection pairs every height with a matching height on the other side. That fact alone does not compare two different distances from the center.

We can settle the zero question on the real axis without settling every question about the shape of the graph.

## Estimate the old sum in a new way

At s = 2 our reflection formula says

> ζ(2)/π = 1/2 + A(2) + A(−1).

One of the upper measurements is particularly simple. At label two the width is ordinary area. Integrate the brightness of the nth lamp from one to infinity to get e^(−πn²)/(πn²).

We can add these integrals. The error from omitting lamps over this shorter interval is bounded by the error over all positive scales, which tends to zero by page 653. Therefore

> π A(2) = Σ e^(−πn²)/n²,     n ≥ 1.

### Put a fence around the answer

For t > 1 the weight at −1 is smaller than the weight at 2. Thus 0 < A(−1) < A(2). Let q = e^(−π). Keeping one lamp gives π A(2) ≥ q. Replacing n² by n in the exponent and dropping the denominator gives π A(2) ≤ q/(1 − q).

Combine these facts.

> π/2 + q < ζ(2) < π/2 + 2q/(1 − q).

The central lamp has supplied the term π/2 in a bound for a sum over positive addresses. The two remaining measurements account for the rest.

## Did symmetry choose the extension?

We have a continuous symmetric ξ on the real line. Suppose we had been told only its values for s > 1, its continuity everywhere and its reflection rule. Could we reconstruct the missing interval uniquely?

Define a small tent supported between zero and one.

> T(s) = max(0, 1 − 2|s − 1/2|).

![A symmetric tent has height one at the midpoint and height zero outside the interval from zero to one.](figures/tent37.svg)

The tent is continuous and unchanged by reflection. For any real constant c, the function ξ(s) + cT(s) agrees with ξ outside the interval. It also agrees at the two endpoints. Yet at the center we have changed the value by c.

### What has the calculation earned?

The integral formula gave us one definite extension. The example shows why a proof based only on continuity and reflection could not single it out.

To explain why the formula is the analytic continuation we need a stronger kind of agreement between neighboring values. That is our reason for introducing complex analysis.

## Two different mirrors

Imagine allowing a label to have two coordinates. Write s = x + iy, with x and y real. Before doing any complex analysis we can locate the images of a point by arithmetic.

> 1 − s = (1 − x) − iy.

![Four corners of a rectangle in the complex plane. Central reflection and conjugation send the first point to different corners.](figures/plane37.svg)

The map taking s to 1 − s sends a point across the center (1/2,0) by a half turn. Its only fixed point is 1/2. The whole vertical line x = 1/2 maps to itself, but a point above the real axis moves below it.

Complex conjugation sends x + iy to x − iy. Follow it by the half turn and the result is (1 − x) + iy. This combined map is reflection across the vertical line.

### Why make the distinction now?

A set can be preserved while its members trade places. A quarter turn of our original square permuted its four corners. When we discuss zeros, we will need to say exactly which transformations preserve a set and which points they fix.

## What becomes of a positive weight?

For positive t, the real weight t^(s/2) meant exp((s/2) log t). Chapter 30 taught us how to attach an imaginary part to an exponential. This suggests the following definition for s = x + iy.

> t^(s/2) = t^(x/2) exp(i y log t / 2).

The first factor sets a length. The second turns a unit arrow through y log t / 2 radians.

![At equally spaced positions on a logarithmic scale, unit arrows rotate by equal angles.](figures/turn37.svg)

The drawing uses y = π. The labels give log t. At x = 1/2 the length factor is t^(1/4), the balancing power from page 648. The arrow can now turn. The sum of the lengths still bounds the length of the sum, but it gives no positive lower bound when opposite directions can cancel.

### A task for the next chapter

The upper integral is still absolutely convergent at each complex label because the turning factor has length one. A separate question remains. As we move the label in the plane, do the resulting values have a single complex derivative independent of the direction of approach?

We will answer that question before using the word analytic for our extension.

## Workshop • two sides of one

### 1   A correction at three

Compute the missing-lamp correction at s = 3 by integrating the two powers separately. Check the result at the reflected label using the rational formula. Would the original power integrals converge there?

### 2   Which endpoints exchange?

At s = 2 keep only scales between 1/9 and one in the lower piece. Find the corresponding upper interval, its label and the exact amount contributed by the correction on the retained interval.

### 3   Equal heights

Use the formulas for ξ and the area identity on page 653 to express ξ(2) and ξ(−1) in terms of ζ(2). Which inequality on page 690 checks that both are greater than 1/2?

### 4   A false deduction about zeros

Choose the constant c in the tent construction so the modified function vanishes at the center. Which properties of the original function are preserved? Which estimate fails?

### 5   A point and its partners

Start at s = 1/4 + 3i. List the points obtained by conjugation, by the map s to 1 − s, and by their composition. Repeat with s = 1/2 + 3i. How many distinct positions are there in each case, including the starting point?

## Solutions • the missing lamp

### 1   A correction at three

The two powers with relative width have exponents one and 3/2. Their integrals from zero to one are one and 2/3. Halving the difference gives 1/6.

The reflected label is −2. Its rational correction is 1/[ (−2)(−3) ] = 1/6. The two powers there have exponents −3/2 and −1, so neither integral converges at zero.

That is why we evaluated the correction while s was still greater than one. Subtracting two divergent areas at the new label would give no justification for the result.

### 2   Which endpoints exchange?

The reciprocal scale runs from nine down to one. After reversing the endpoints we integrate on the interval from one to nine at label −1.

The omitted correction is √d − d/2 with d = 1/9. This is 1/3 − 1/18 = 5/18. Subtracting from the full 1/2 leaves 2/9.

### 3   Equal heights

At two the factor s(s − 1)/2 equals one. Hence ξ(2) = ζ(2)/π and by reflection ξ(−1) has the same value. Page 690 gives ζ(2) > π/2 + q with q positive, so division by π leaves more than 1/2.

## Solutions • a point and its partners

### 4   A false deduction about zeros

Take c = −ξ(1/2). Since T(1/2) = 1, the modified value is zero there. The new function is continuous and symmetric. It retains every value outside the open interval from zero to one.

The positive lower bound on page 688 fails. That bound depended on the actual integrals defining J. The modified function no longer has that formula. Nothing in this example asserts that the modified function is analytic.

### 5   A point and its partners

Conjugation sends 1/4 + 3i to 1/4 − 3i. The half turn sends it to 3/4 − 3i. Combining the two sends it to 3/4 + 3i. With the original point we have four distinct corners.

At 1/2 + 3i, conjugation and the half turn both give 1/2 − 3i. Combining them returns to the original point. There are only two distinct positions.

### A question to carry forward

An ordinary derivative tests a change along a line. A complex derivative allows the step to approach zero from every direction in a plane. What must happen to two perpendicular steps if one complex number is to describe the response to both?
