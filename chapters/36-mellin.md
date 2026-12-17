# Measuring all scales

## How long is a doubling?

A lamp fades as the scale t increases. In Chapter 35 we measured its total brightness by adding up ordinary strips of area. A strip from 10 to 20 had ten times the width of a strip from 1 to 2.

A photographer adjusting the exposure might count the same change in both cases. Each adjustment doubles the exposure time.

![Intervals from one to two, two to four and four to eight have different widths on a ruler and equal widths on a doubling scale.](figures/double36.svg)

Which width should we use if our experiment compares a bell with a stretched copy of itself?

### A question left by the lamps

Lamp n runs through the history of lamp one at n² times the speed. Ordinary area gave us the factor 1/n². We would like a family of measurements that can return 1/n, 1/n³ or even 1/n raised to a noninteger power.

We will first find a scale on which every doubling has the same length. Then we will put weights on that scale.

## Give a strip a relative width

A step of one unit is a large change at t = 2 and a small change at t = 200. To measure the step relative to the starting size, divide its width by t. For a short strip the result is Δt/t.

Imagine adding those relative widths from 1 to x. This is the area under the curve of height 1/t. For x > 0 define the natural logarithm by

> log x = ∫₁ˣ (1/t) dt.

When x is below one the integral runs backwards and the result is negative. At x = 1 it is zero. By the fundamental theorem its derivative is 1/x. The mean value theorem therefore makes log strictly increasing.

### Recover the earlier clock

Recall why rates multiply. For a change in u, multiply the change in log x per change in x by the change in x per change in u. The intermediate widths cancel. If the inner change is zero, use the outer derivative for the first factor. The product is still zero. As the step shrinks, the factors approach the two derivatives.

Put x = e^(u). The derivative of log(e^(u)) is the product of 1/e^(u) and e^(u), hence one. The function agrees with u at zero. By the result about two meters in Chapter 27,

> log(e^(u)) = u.

Taking u = log x gives log(e^(log x)) = log x. Since log is strictly increasing, the two inputs are equal. Thus e^(log x) = x.

We can now pass from scales to positions on a line and back.

## A stretch becomes a shift

Write a and t as exponentials of their logarithms. The exponential addition law gives

> log(at) = log a + log t.

In the new coordinate, multiplying every scale by a slides the entire line by log a. In particular the relative width from t to 2t is log(2t) − log t = log 2.

![Equal areas under the reciprocal curve on three successive doubling intervals. The strips grow wider as their heights shrink.](figures/log36.svg)

### Powers with real exponents

For positive t and real p put t^p = exp(p log t). Here exp(v) means e^(v). The addition law for log gives (at)^p = a^p t^p. Also (t^p)^m = t^(pm), since log(t^p) = p log t.

Differentiating the definition gives t^p times p/t. Thus

> The derivative of t^p is p t^(p − 1).

For p = 1/2 this agrees with our square root. The value is positive and its square is exp(log t) = t. We can now handle fractional and negative powers with the same rule.

## Why a change of variable works

A strip drawn at a new position may change width. We have used stretches and translations several times. We will soon need the curved change t = e^(u). Let us justify the width correction before using it.

Suppose t = h(u) increases from a to b as u runs from c to d. Assume h has a continuous derivative and the height f is continuous on the target interval.

![A nonlinear map carries equal steps on the lower ruler to unequal intervals on the upper ruler. Corresponding endpoints are joined.](figures/map36.svg)

### Follow the accumulated area

Let A(t) be the area under f from a to t. Then A′(t) = f(t). The chain rule says that the derivative of A(h(u)) is f(h(u))h′(u).

Integrate that derivative from c to d. The answer is A(b) − A(a), precisely the original area. Thus the new height must include h′(u), the rate at which the old coordinate advances.

For h(u) = e^(u) the correction is e^(u) itself. In the integral with width dt/t, it cancels the denominator exactly.

## The Mellin transform

Choose a continuous profile f on the positive scale axis and a real number p. Measure each height with relative width dt/t and weight t^p. The resulting number is the Mellin transform at p.

> M(f,p) = ∫₀∞ f(t) t^p dt/t.

The endpoints mean two separate limits. Split at one. The lower endpoint must approach zero and the upper endpoint must grow without bound. In this chapter we use the transform where the integral of the absolute value is finite.

### In the logarithmic coordinate

On a finite interval use t = e^(u). Page 660 changes dt/t to du and t^p to e^(pu). As the endpoints move out, the u interval expands to the whole line.

> M(f,p) = ∫ f(e^(u)) e^(pu) du.

The integral on this line runs over all real u. At p = 0 we count equal stretches equally. At p = 1 the factor t cancels the denominator, and we recover ordinary area in the original coordinate.

Positive p gives more weight to larger scales relative to smaller ones. Whether the measurement exists depends on how much height the profile has left at both ends.

## A test with one bright strip

Start with a profile equal to one between 1 and 2 and zero elsewhere. We may use this piecewise continuous example by integrating separately on its pieces. The measurement at p = 0 is log 2.

Compress the profile so it shines from 1/3 to 2/3. At p = 0 the reading is unchanged. At p = 1 its ordinary width has fallen to one third.

![Two unit-height pulses of widths one and one third. Each covers exactly one doubling.](figures/pulse36.svg)

### The stretch law

For any a > 0 call the compressed profile h(t) = f(at). Put v = at. Then dt/t becomes dv/v, while the weight t^p becomes v^p divided by a^p. The endpoints still tend to zero and infinity.

> M(h,p) = a^(−p) M(f,p).

The same substitution for absolute values verifies convergence whenever the original reading exists. If a is less than one the profile expands, and the formula still works.

At lamp n we will use a = n². Choosing p = s/2 makes the factor exactly n^(−s).

## A test for the ends

Before measuring a fading lamp, try the simpler height one. From a positive lower endpoint d to one, the weighted area for p different from zero is

> (1 − d^p)/p.

When p > 0 this approaches 1/p. When p < 0 the growing term in the numerator and the negative denominator give positive divergence. At p = 0 the answer is −log d, which also grows without bound.

### Now look to the right

From one to T the area is (T^p − 1)/p for p different from zero and log T at zero. This end is finite precisely when p < 0.

![Power test table. A constant height with relative width and a power weight is integrable at opposite ends for opposite signs.](figures/ends36.svg)

No single p works for the constant profile over all positive scales. A fading lamp can do better. Its height is close to one near zero but falls exponentially at infinity.

We will use the first row of the table twice. The second use will explain why an infinite row of lamps has a stricter entrance requirement than a single lamp.

## The Gamma function

Give the simplest fading lamp the history f(t) = e^(−t). Its Mellin transform has a name of its own. The capital Greek letter Γ is read gamma.

> Γ(p) = ∫₀∞ e^(−t) t^(p − 1) dt.

This is the same weight as on page 661 with the factor 1/t absorbed into the power.

![The Gamma integrands at p equal to one half, one and two. At the left end the first rises without bound, the second approaches one and the third approaches zero.](figures/gamma36.svg)

### Near zero

Between zero and one the exponential lies between 1/e and one. Thus the integral on that interval lies between fixed positive multiples of the power integral on page 663. It is finite precisely for p > 0.

At p = 1/2 the graph rises without bound near zero. There is still a finite amount of area there. At p = 1 the whole integral is the ordinary area under e^(−t), so Γ(1) = 1.

We owe a proof at the other end for every positive p. How can one exponential defeat even an enormous power?

## A ceiling for every fixed power

Choose a positive integer m larger than p. For t ≥ 1 we have t^(p − 1) ≤ t^m. It is enough to control the larger power.

Page 563 gave e^(v) ≥ 1 + v. Take v = t/(2m), so the exponential is at least t/(2m). Raise both sides to the integer power m.

> e^(t/2) ≥ t^m / (2m)^m.

Rearranging and multiplying by e^(−t) gives

> t^m e^(−t) ≤ (2m)^m e^(−t/2).

### Spend half the decay

One half of the exponential decay absorbs the power. The other half remains available for integration. Its area beyond T is 2e^(−T/2), before multiplication by the fixed constant.

The constant can be huge. It stays fixed while T grows. This proves convergence of Γ(p) for every p > 0. It also proves that t^p e^(−t) tends to zero at infinity, since t^p ≤ t^m for t ≥ 1.

This estimate works for any fixed real power at the upper end. Choose a positive integer above that power and repeat the argument.

## A staircase of values

For p > 0 consider the product t^p e^(−t). Its derivative has two contributions.

> p t^(p − 1) e^(−t) − t^p e^(−t).

Integrate from d to T, with 0 < d < T. The answer is the value of the product at T minus its value at d. This use of the product rule inside an integral is integration by parts.

The upper value tends to zero by page 665. The lower value tends to zero because p > 0. The two separate integrals converge. Therefore pΓ(p) − Γ(p + 1) = 0.

> Γ(p + 1) = p Γ(p).

![The steps from Gamma of one through Gamma of five, labeled with the successive multiplication factors.](figures/steps36.svg)

Starting at Γ(1) = 1 gives Γ(2) = 1, Γ(3) = 2 and Γ(4) = 6. In general Γ(n + 1) = n! for nonnegative integers n, with 0! = 1.

This recurrence also connects half integers. To begin their staircase we need one more value. The Gaussian supplies it.

## Why Gamma knows the Gaussian

At p = 1/2 the Gamma integral contains the factor 1/√t. Use t = x² with x positive. On a finite interval away from zero, the width correction is 2x. It cancels the denominator x and leaves a factor of two.

> Γ(1/2) = 2 ∫₀∞ e^(−x²) dx.

The substitution is justified on each finite interval by page 660. Both sides have limits as the endpoints move out. Twice the right half of the bell is the whole bell, whose area we computed on page 452.

> Γ(1/2) = √π.

### Climb by one

Apply the recurrence with p = 1/2 and then p = 3/2.

> Γ(3/2) = √π/2,     Γ(5/2) = 3√π/4.

The square root in the change of variable has a very concrete job. It converts the decay e^(−t) into a Gaussian, while the width correction removes the singular factor at the origin.

We can now measure the full history of any one of our lamps. Which of these Gamma values will enter depends on the weight we choose.

## The reading at a single address

Take a positive integer n. Its brightness at scale t is e^(−πn²t). This is the basic fading lamp with its clock sped up by πn².

Choose a real s > 0. Apply the stretch law on page 662 with p = s/2 and a = πn². The measurement of this lamp is

> ∫₀∞ e^(−πn²t) t^(s/2) dt/t = π^(−s/2) Γ(s/2) n^(−s).

### Separate the common factor

Every address shares the factor

> C(s) = π^(−s/2) Γ(s/2).

All the dependence on n has moved into one reciprocal power. For s = 2 the common factor is 1/π. For s = 1 it is Γ(1/2)/√π = 1.

![Table of the first three lamp readings at exponents one and two.](figures/lamps36.svg)

Each lamp therefore has a perfectly good reading at s = 1. Yet adding those readings would give the harmonic series. Where does the infinite row acquire a problem that none of its individual lamps has?

## Too much light near zero

Recall the positive stack R(t) from page 646. Its exact transformation is

> R(t) = R(1/t)/√t + (1/√t − 1)/2.

For 0 < t ≤ 1/4 we have 1/√t ≥ 2. Therefore 1/√t − 1 is at least half of 1/√t. Drop the positive first term for a lower bound. Page 647 supplies an upper bound.

> 1/(4√t) ≤ R(t) ≤ 2/√t.

### Apply the power test again

Multiply these bounds by t^(s/2) and use relative width dt/t. The weighted stack is squeezed between fixed positive multiples of the power

> t^p,     where p = (s − 1)/2.

The extra minus one came from the crowding factor 1/√t. By page 663 the lower end converges exactly when (s − 1)/2 is positive, or s > 1.

At s = 1 the stack contributes at least one quarter of the relative width of each small doubling interval. There are infinitely many of these below 1/4. The divergence is already visible on the scale axis, before we add a single harmonic series.

## Can we add the measurements?

For t ≥ 1, page 644 gives R(t) ≤ 3e^(−πt)/2. Since π > 1, this is at most 3e^(−t)/2. The argument on page 665 shows that multiplying by any fixed power still leaves a finite integral at this end.

We have now proved that the weighted measurement of R exists for real s exactly when s > 1.

### A finite row first

Fix such an s. Let R(N,t) be the first N positive lamps. Its measurement is the sum of the individual measurements by linearity.

> M(R(N,·),s/2) = C(s) [1 + 2^(−s) + … + N^(−s)].

The dot marks the position where the variable t belongs. As N grows the bracket tends to ζ(s), by the definition on page 338. But does the left side tend to the measurement of R?

The omitted height R(t) − R(N,t) is nonnegative and bounded by R(t). Near both ends of the scale we can use the integral of the whole weighted stack to pay for the missing area. In between, the geometric estimate from Chapter 35 still works.

## One cutoff for the whole middle

Choose any positive tolerance. Since the integral of the weighted stack converges at both ends, we can choose 0 < d < 1 < T so that the integral below d and the integral above T each cost less than one third of the tolerance.

![Three regions on the logarithmic scale axis. The central interval is fixed before the number of lamps is chosen.](figures/cuts36.svg)

On the fixed middle interval write q = e^(−πd). The omitted height is at most q^(N + 1)/(1 − q), just as on page 653. The weight t^(s/2) is at most T^(s/2) there, since s > 1.

The relative width of the entire middle is log(T/d). Thus the missing measurement on the middle is at most

> T^(s/2) log(T/d) q^(N + 1) / (1 − q).

Only the geometric factor in the numerator depends on N. Take N large enough to make the bound smaller than the last third.

The full error is below the tolerance. This proves that the limit of the finite measurements is the measurement of the full stack. No cancellation between distant lamps was needed.

## From theta to zeta

We have proved the following identity for every real s > 1.

> ∫₀∞ R(t) t^(s/2) dt/t = π^(−s/2) Γ(s/2) ζ(s).

Here R(t) = [Θ(t) − 1]/2. The left side measures a single curve over all positive scales. The right side records the contributions of all the positive integer addresses.

### Read the right side backwards

The zeta sum remembers the relative speed of each lamp. The Gamma factor measures the shape of one fading history. The power of π corrects for the clock speed in our chosen Gaussian.

At s = 2 the weight becomes ordinary width. The formula gives precisely the area ζ(2)/π from page 653.

### A name for the product

Write Λ(s) for the product on the right. The capital Greek letter Λ is pronounced lambda. This is one common normalization of the completed zeta function.

For now the name Λ(s) is attached only to values we have constructed, with real s > 1. The factor Γ(s/2) is positive there and ζ(s) is a sum of positive terms. The product cannot vanish anywhere in this range.

## A measurement at three

At s = 3 the relative weight t^(3/2) dt/t becomes √t dt. Later scales receive more emphasis than they did in ordinary area.

Page 667 gives Γ(3/2) = √π/2. After multiplication by π^(−3/2) the common factor becomes 1/(2π). Hence

> ∫₀∞ R(t) √t dt = ζ(3)/(2π).

### How much belongs to the first lamp?

The first lamp contributes 1/(2π). All later lamps together contribute that same factor times the sum of the reciprocal cubes starting at two.

For n ≥ 2 the area under x^(−3) from n − 1 to n is at least 1/n³ because the curve decreases. Adding these areas bounds the tail by the integral from one to infinity.

An antiderivative is −1/(2x²), so that integral is 1/2. In fact every strip has strictly more area than its rectangle. The first lamp accounts for more than two thirds of the entire measurement.

This estimate needed no decimal value of ζ(3). We changed the question about a weighted integral into a comparison of the contributions of individual addresses.

## How the measurement breaks down

The test on page 669 told us where convergence stops. We can say more about the rate at which the sum grows on approaching that boundary.

For s > 1 draw the decreasing curve x^(−s) from one to infinity. On every unit strip the rectangle at the left endpoint lies above the curve. The one at the right lies below.

![Left and right rectangles sandwich the area under a decreasing power curve. Their total areas differ by the first rectangle.](figures/sandwich36.svg)

Use the antiderivative x^(1 − s)/(1 − s). The integral from one to infinity is 1/(s − 1). The right rectangles sum to ζ(s) − 1. The left rectangles sum to ζ(s). Therefore

> 1 ≤ (s − 1) ζ(s) ≤ 1 + (s − 1).

As s decreases to one, the middle tends to one. This is a one-sided statement reached entirely from the convergent series.

It tells us exactly how large the leading divergence is. It gives no definition of ζ(s) on the other side of one.

## Where the mirror stops working

On page 649 the full theta weight at a reflected scale changed the label s to 1 − s. It is tempting to reflect the integral on page 672 and declare the answer unchanged.

Try s = 2. Its partner is −1. At s = 2 our integral is finite. At s = −1 the lower end diverges by page 669. An equality of these two ordinary integrals would be false.

### Two obstacles

The full theta sum keeps the central lamp. At large scales that lamp alone makes the full integral diverge for every s > 0. No real s rescues the full sum.

The positive stack R removes the lamp and cures that problem. But the exact formula on page 646 then carries the correction (1/√t − 1)/2. We cannot discard it when we reflect the scale.

### A place to cut

The scale t = 1 is the only positive scale fixed by the exchange. Split the integral there. The part above one already enjoys exponential decay. In the part below one, replace R(t) by its exact transformation.

The new bell term can be measured on scales above one after inversion. The correction is made of two powers we already know how to integrate. We will keep a separate account of all three terms in the next chapter.

## Workshop • weighing the lamps

### 1   Three equal changes

Find the relative widths of the intervals from 2 to 6, from 6 to 18 and from 18 to 54. Compare their ordinary widths.

### 2   A slower clock

A profile h(t) = f(t/5) runs more slowly than f. If M(f,2) = 7, what is M(h,2)? Check the direction of the change by considering a pulse on the interval from one to two.

### 3   Two staircases

Find Γ(5) and Γ(7/2). Then find the common factor C(4) for the fourth-power measurement.

### 4   The price of keeping even addresses

For real s > 1 show that the even positive lamps account for a fraction 2^(−s) of the total measurement. Work directly with a stretched profile and then check by summing the addresses.

### 5   Each lamp passes

Take s = 1/2. Does each positive lamp have a finite measurement? Does the whole stack? Prove the second answer by estimating the measurement between d and 1/4 as d decreases to zero.

## Solutions • clocks and staircases

### 1   Three equal changes

The ratios of the endpoints are all three. The relative widths are therefore all log 3. The ordinary widths are 4, 12 and 36. Each ordinary width is three times the previous width.

### 2   A slower clock

The stretch parameter a is 1/5. By page 662 the factor is (1/5)^(−2) = 25, so the answer is 175.

For the pulse the old interval is from one to two and the new one is from five to ten. The relative width stays log 2. Every corresponding height now receives 25 times its old weight because t² is evaluated at five times the old position.

### 3   Two staircases

Γ(5) = 4 × 3 × 2 × 1 = 24. Starting from the half integer on page 667 gives

> Γ(7/2) = (5/2)(3/2)(1/2)√π = 15√π/8.

At s = 4 the common factor is π^(−2) Γ(2) = 1/π². Thus the integral of tR(t) over the positive line is ζ(4)/π².

## Solutions • what the crowd costs

### 4   The price of keeping even addresses

The even lamps have profile R(4t) because doubling the address multiplies its square by four. The stretch law multiplies the measurement by 4^(−s/2), which equals 2^(−s).

In the series the even terms have the form (2n)^(−s). Pulling out 2^(−s) leaves the full series. The common Gamma and π factors are unchanged.

### 5   Each lamp passes

For a single lamp p = s/2 = 1/4 is positive. The Gamma integral exists and the reading is C(1/2)/√n.

For the full stack, page 669 gives a lower bound of one quarter of t^(−1/4) with relative width dt/t. In ordinary width the integrand is at least t^(−5/4)/4. An antiderivative of this lower bound is −t^(−1/4).

The measurement from d to 1/4 is therefore at least d^(−1/4) − √2. This grows without bound. The failure is caused by the increasing number of lamps contributing near zero.

### A question to carry forward

When we split at one and turn the small scales over, what exact expression is left by the missing central lamp? Does that expression recognize the same reflection as the two bell terms?
