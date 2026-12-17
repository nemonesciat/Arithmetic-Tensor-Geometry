# How much area lies under the Gaussian?

## The last rectangle

The left end supplies the ceiling. Walk to the right from 1 and the bell falls all the way. At first this seems to settle the question on page 439. Then we try to draw the last rectangle.

There is no last rectangle.

![The falling right half of a bell lies below rectangles whose heights come from their left edges.](figures/stepsbell25.svg)

Keep the bell from page 386. Write G(x) = q^(x²), where q is fixed between 0 and 1. At an integer n the height is exactly the weight of the dot n in Chapter 22.

### Two ways to count

Take q = 1/2. The dot at 1 weighs 1/2. The strip from 1 to 2 has width one, yet its area is strictly less than 1/2. Most of its roof is lower.

We shall use the dots to control the area. Then we shall find the area exactly, by moving into a second dimension.

## First put up two walls

Choose R > 0. Cut the bell at −R and R. Call the area between the cuts A(R). Our definition of the integral on the unit interval works here too. The widths now add to 2R.

### Why does this integral exist?

Divide the right half into N equal pieces of width h = R/N. On each piece the difference between ceiling and floor is the drop in height. The successive drops add to the entire drop.

> Upper sum − lower sum = h [G(0) − G(R)].

The gap is at most h. Reflect the pieces to the left and the gap for the whole window is at most 2h. We can make this as small as we please with R held fixed.

![Successive vertical drops on the curve are placed end to end to recover the entire drop.](figures/dropsbell25.svg)

The reasoning works for any bounded decreasing function on a finite interval. It makes no demand on how steeply the graph descends.

There are now two decisions. How finely should we divide the window? How far out should we place its walls?

## An area beyond every window

Let M and N be integers with M > N ≥ 1. Between N and M we have finitely many unit strips. The strip beginning at n has area at most q^(n²). Since n² ≥ n, even the taller ceiling q^n will do.

> A(M) − A(N) ≤ 2 q^N / (1 − q).

The factor 2 pays for both sides. We extended the geometric sum beginning at N to infinity. This bounds every finite enlargement, however distant the new walls.

### A number for the whole line

The areas increase with the window. They are bounded above by A(1) plus the bound just found at N = 1. A noninteger window also fits inside some integer window.

Call the least upper bound A. A window comes within any prescribed positive error of A, since otherwise a smaller number would still be an upper bound. Every wider window stays that close.

This limit is the improper integral of G over the real line. Taking the least upper bound over M in our estimate gives

> 0 ≤ A − A(N) ≤ 2 q^N / (1 − q).

Each side separately has a finite area by the same argument. We could let the two walls recede at quite different speeds and get the same answer.

## How much is hiding past 3?

Set q = 1/2. The easy bound at N = 3 gives 1/2. Yet the first missing strip starts at height 1/512. We threw away a great deal when we replaced n² by n.

![The heights at positions three, four and five have successive exponents nine, sixteen and twenty-five.](figures/tinybell25.svg)

The jump from n² to (n + 1)² is 2n + 1. From n = 3 onward every jump is at least seven. Each new ceiling is at most 1/128 of the preceding one.

> A − A(3) ≤ 2 (1/512) / (1 − 1/128) = 1/254.

### Choose a budget

Suppose an error below 1/100 will do. Take the lower sum inside the window with width 1/400. By page 441 the missing area inside is at most 1/200. Outside it is at most 1/254. Together these are less than 1/100.

We have a way to obtain the answer to any desired accuracy. Is there a way to recognize the number itself?

## A second copy of the line

Suppose our strip had just three pieces, each of width h, with heights 1, 2 and 1. Its area would be 4h. Square that number by multiplying every contribution by every other one.

![A three by three array of pairwise products of one, two and one. The nine entries sum to sixteen.](figures/outerbell25.svg)

Each entry is a height on a tile of area h². The resulting volume is 16h². This is the outer product of a list with itself. Any two rows are proportional.

### Now replace the three numbers

Take a partition of the window from page 441. Use the same cuts along both axes. Above position (x,y) put the height

> H(x,y) = G(x) G(y) = q^(x²+y²).

One description tells us how to multiply two lists. The other says that we could turn the entire surface around its center without changing it. Why should these two descriptions agree so well?

## What the square measures

On one interval let the bell lie between a and b. On a second interval let it lie between c and d. All four numbers are nonnegative. On the tile made from these intervals the height lies between ac and bd.

If the interval widths are u and v, the lower box contributes (au)(cv). Sum over all pairs. Distributing the products gives exactly the square of the lower sum on the line.

> L² ≤ volume over the square ≤ U².

![A square of tiles with a highlighted tile and its two intervals projected onto the axes.](figures/tilebell25.svg)

The gap is (U − L)(U + L). With the walls fixed, neither sum exceeds 2R because the bell is at most one. So this gap tends to zero as the cuts become fine.

This constructs the volume by the same squeezing argument as for area. Write S(R) for the volume above the square with both coordinates between −R and R. We have proved

> S(R) = A(R)².

## A more convenient ruler

At (3,4) and (0,5) the height is the same. Both points have squared distance 25 from the origin. The variable we need is s = x² + y².

![Four rings bounded at squared radii one through four each have area pi. A second disk is divided at equal radii.](figures/radii25.svg)

### Cut at equal steps of s

A disk whose squared radius is s has area πs. Increase s by h and the new area is π(s + h). The ring between the two circles therefore has area πh, wherever we start.

The first four cuts for h = 1 have radii 1, √2, √3 and 2. The rings get thinner as we move out. The extra circumference makes up exactly for the lost thickness in this calculation.

Equal steps in radius give quite different areas. With radii 1, 2, 3 and 4 the successive areas are π, 3π, 5π and 7π.

For once the curved pieces make the arithmetic easier than the square tiles did.

## Can a curved floor hold a box?

We have used rectangular bases to define volume. Before using rings we owe ourselves a reason that the two measurements can be compared.

Enclose a disk of radius R in a grid of small squares of side w. Keep one copy of all squares entirely inside. In a second copy also keep every square that touches the boundary.

![Inside tiles and boundary tiles bracket the disk. Refining the grid leaves a thinner band of uncertain area.](figures/boundbell25.svg)

A boundary tile has diagonal d = √2 w. Every point in it is within d of a point on the circle. For d < R the uncertain tiles all lie in a band of area

> π(R + d)² − π(R − d)² = 4πRd.

This tends to zero. For a ring use a band at each boundary circle. At height at most one, the uncertain volume is at most the uncertain area.

Thus for any fixed finite collection of rings we can make the total boundary error arbitrarily small. A constant height on a ring contributes that height times the ring area, just as it does on a rectangle.

## Unroll the rings

Write D(R) for the volume over a disk of radius R. Divide the interval from 0 to R² into equal pieces of width h. A piece from s to s + h corresponds to a ring of area πh.

![Three successive rings correspond to three adjacent intervals of squared radius. The falling exponential has a ceiling and a floor on each.](figures/unroll25.svg)

The ring’s highest point has height q^s and its lowest has height q^(s+h). Its contribution is caught between these heights multiplied by πh.

### The second dimension disappears

Add the bounds. They are exactly π times the lower and upper sums of the decreasing function q^s on the interval from 0 to R². By page 441 their gap is at most πh.

Let B(T) be the area under q^s from 0 to T. Taking finer rings proves

> D(R) = π B(R²).

The curved surface has left us with an ordinary area under a decreasing exponential. Its exponent is now linear.

## Do the corners matter?

The two calculations cover different floors. A square with corners (±R, ±R) sticks out beyond the disk of radius R. But the distance to any corner is only √2 R.

![A disk lies inside a square which lies inside a second disk through the corners.](figures/fitbell25.svg)

The height is nonnegative, so containment gives

> π B(R²) ≤ A(R)² ≤ π B(2R²).

The area B(T) has a finite limit B. Indeed, on each unit interval starting at a nonnegative integer n the height is at most q^n. The sum of these ceilings is 1/(1 − q).

As R grows, both outside expressions tend to πB. Their common limit forces the middle one to agree.

> A² = πB.

This is the continuous relative of the square-grid calculation in Chapter 22. There we counted the points on a circle. Here we measured the area added by a ring.

## Which base gives area one?

Begin with the familiar curve (1/2)^s on the positive half-line. Call its total area C. We know 0 < C ≤ 2. We can adjust its width without changing its starting height.

### The effect of a horizontal squeeze

Replace s by as for a positive number a. A rectangle that used to have width w now has width w/a and keeps its height. This holds for both upper and lower rectangles. A window ending at T now ends at T/a.

Passing first to the area and then to the whole half-line divides the total by a. Choose a = C. The new area is exactly one.

> (1/2)^(Cs) = (2^(C))^(−s).

Call the number 2^(C) by its usual name e. The area under e^(−s) for s ≥ 0 is one. We shall check this choice against a familiar sequence on the next page.

### The power laws in use

We use the ordinary continuous real powers of a positive base. For example, 2^(1/3) is the positive cube root of 2. Continuity means that for every positive tolerance, all inputs sufficiently close to a given input give outputs within that tolerance of its value. See page 477. We assume these power laws and continuity.

## A check on the name e

Take the curve of area one and slide a copy of it a distance h to the right. Starting at h, the original curve is the shifted copy multiplied by e^(−h). Its tail therefore has area e^(−h).

![The initial strip of a decreasing exponential is bounded by rectangles of heights one and the height at h.](figures/ebell25.svg)

The first strip has area 1 − e^(−h). Bound it by rectangles of width h.

> h e^(−h) ≤ 1 − e^(−h) ≤ h.

Take h = 1/n for a positive integer n. Multiply the left inequality by e^(h). It becomes 1 + 1/n ≤ e^(1/n), so (1 + 1/n)^n ≤ e. With h = 1/(n + 1) the right inequality gives e^(−h) ≥ n/(n + 1), so e ≤ (1 + 1/n)^(n + 1).

The two bounds differ by the single factor 1 + 1/n, which tends to one. Hence

> (1 + 1/n)^n tends to e.

The same number arises when a deposit of one earns 100 percent annual interest compounded n times in one year. Here it arose by choosing a unit of area.

## A bell with unit area

For a > 0 the area under e^(−as) on the positive half-line is 1/a by the width argument on page 450. Return to the surface with q = e^(−a). Our identity on page 449 gives

> A² = π/a,     so     A = √(π/a).

We take the positive root because the bell encloses positive area. For a = 1 the area is √π. For a = π it is exactly one.

![Two bells with the same peak. The narrower one has area one and the wider one has area the square root of pi.](figures/normalbell25.svg)

### Why put π in the exponent?

Write g(x) = e^(−πx²). Its height at zero and its area over the line are both one. The π in the exponent pays exactly for the π that came from measuring disks.

For the original bell with q = 1/2 we have 2 = e^(1/C). Its area is √(πC). Our first example is still here.

## What changes when we sample?

Compress the unit-area bell horizontally by a factor of two. Its width halves and the peak stays at one. The area becomes 1/2. Double every height to restore the original area.

> g(x)     and     2g(2x).

![Two equal-area curves of heights one and two sampled at the integers. The narrower curve concentrates its area near the central sample.](figures/samplebell25.svg)

Does the sum of the integer samples also stay fixed? The taller curve already contributes 2 at the origin.

For the first curve put q = e^(−π). We know e ≥ 2 from the first two terms of the binomial expansion of (1 + 1/n)^n and its limit. Since π > 3 we have q < 1/8.

The central sample contributes 1. By the geometric ceiling from page 377 all other samples together contribute at most 2q/(1 − q) < 2/7.

So one sample total is below 9/7 and the other is at least 2. Equal continuous area leaves room for very different arithmetic.

## Workshop • a bell and its shadows

### 1   A smaller window

For q = 1/2 use the improved estimate of page 443 at N = 2. What bound do you get for the two tails? Does that estimate certify an error below 1/100?

### 2   An unexpected ring

The inner radius of a ring is 3. Find the outer radius that gives it the same area as the disk of radius 2. What bounds does this give for the volume above the ring at height q^(x²+y²)?

### 3   A broken symmetry

Put the height g(x)g(2y) above the plane. Compare (1,0) and (0,1). Can we still multiply two line areas to get the total volume? Find that volume.

### 4   The diagonal

Take the surface g(x)g(y). Along y = x it has height g(x)². Integrate that height using horizontal widths dx. Now use distances measured along the diagonal. Do the two answers agree?

### 5   A wave at rest

Multiply g(x) by the unit arrow E(−tx) from Chapter 24. What is the total at t = 0? For any real t, what happens to the vertical components at opposite positions? Work first inside a symmetric window.

## Solutions • windows and rings

### 1   A smaller window

The first ceiling is 1/16. The jumps in the squared exponent are at least five, so the ratio between successive ceilings is at most 1/32. Both tails together cost at most

> 2 (1/16) / (1 − 1/32) = 4/31.

This exceeds 1/100. The estimate alone cannot certify that tolerance. An upper bound greater than the budget does not by itself prove that the actual error exceeds the budget.

### 2   An unexpected ring

We want π times the change in squared radius to be 4π. Add 4 to 9 to obtain 13. The outer radius is √13.

> 4π q^13 ≤ volume ≤ 4π q^9.

The smaller height belongs to the larger radius because q lies between zero and one.

### 3   A broken symmetry

At (1,0) the height is e^(−π). At (0,1) it is e^(−4π). A quarter turn changes the height.

The box products on page 445 still work with different lists on the two axes. The first line has area 1, the second has area 1/2. Their product is 1/2. Separation of the variables survived the stretch.

## Solutions • two ways to walk

### 4   The diagonal

The squared height g(x)² is e^(−2πx²). By page 452 its area in horizontal widths is 1/√2.

Each horizontal step of width w takes a diagonal step of length √2 w. Multiply every rectangle width by √2. The new area is exactly one.

We could have predicted this. Rotate the horizontal axis through an eighth of a turn. The surface has the same height at the same distance from the origin. When the ruler turns with us, the profile is unchanged.

### 5   A wave at rest

At t = 0 every arrow points right. The total is the area of g, namely one. For any t, the arrows at x and −x are mirror images across the horizontal axis with equal weights. Their vertical components cancel in pairs.

### A question to carry forward

As t increases, arrows away from the center turn faster. How much of the horizontal total survives?

To make that question precise we must justify integrating the weighted arrows and control the error when the window grows. We already have a promising bound. Turning an arrow never changes its length.
