# What forces the quadratic exponent?

## The arrow and its shadow

A point moves on the unit circle. Freeze the picture when its position is (3/5, 4/5). Someone suggests a velocity of (−4, 3). Someone else suggests (−3, 4). Both arrows have length five. Which could belong to the motion?

![Two equal speed arrows at the same point of a circle. The first follows the tangent. The second has an outward component.](figures/arrows29.svg)

Write v = (x,y) for the position and v′ = (x′,y′) for the velocity. We assume the two coordinates are differentiable functions of time. The constraint x² + y² = 1 holds throughout the motion. Apply the product rule of page 507 to each square.

> 2xx′ + 2yy′ = 0.

Divide by two. The dot product of position and velocity must vanish. The first candidate gives −12/5 + 12/5 = 0. The second gives −9/5 + 16/5 = 7/5. It would increase the squared radius at rate 14/5.

The circle has ruled out one suggestion. Has it told us how the point moves?

## A direction without a speed

Turn the position arrow through a quarter turn counterclockwise. Call this operation J. It is a familiar two-by-two matrix in disguise.

> J(x,y) = (−y,x).

For a unit position v the arrows v and Jv are perpendicular unit vectors. They form a basis of the plane. Any velocity can be resolved along these two directions.

> v′ = (v · v′)v + (Jv · v′)Jv.

The first coefficient is zero on the circle. Call the other coefficient ω, the Greek letter omega. We have reduced two unknown coordinates of velocity to one signed speed.

![At the same position a short forward velocity, a longer forward velocity and a reversed velocity are all tangent.](figures/speed29.svg)

Positive ω means counterclockwise motion. Negative ω reverses it. Zero is allowed. At rest there is no velocity direction to which we can assign an angle.

On page 525 the first proposed velocity is 5Jv. The circle alone did not choose the five.

## Can every tangent be realized?

A candidate can pass a necessary test and still be impossible. On page 510 we had to build a rank-one path. Here too we can construct a path.

Start with any perpendicular unit arrows v and w. For a real parameter s set

> a = (1 − s²)/(1 + s²),     b = 2s/(1 + s²).

Form the point av + bw. Its squared length is a² + b². Expand the numerator to check that

> (1 − s²)² + 4s² = (1 + s²)².

So the point stays on the unit circle. At s = 0 it is v.

### Set the starting speed

For a time step h choose s = kh/2. The coefficient of v in the change quotient is (a − 1)/h = −k²h/[2(1 + s²)]. It tends to zero. The coefficient of w is b/h = k/(1 + s²). It tends to k.

Thus the starting velocity is kw. Every signed tangential speed occurs. This calculation includes the case k = 0.

The parameter gives us exactly the speed requested at the starting instant. We have made no promise that the speed remains constant later.

## One instant or an entire journey?

Start at (1,0) and travel straight up. At time zero the velocity (0,1) is tangent. At time h the squared distance from the origin is 1 + h².

![The tangent line and unit circle separate after the point of contact. A chord to the point on the line forms a right triangle.](figures/depart29.svg)

The first-order measurement at zero misses the h². The missing corner on page 510 behaved in precisely this way.

### Make the test at every time

Let v be any differentiable path in a real coordinate space on an open time interval. Write S for the sum of the squares of its coordinates. The same calculation in any finite dimension gives

> S′ = 2 v · v′.

If the length stays fixed, v · v′ vanishes. Conversely, if that dot product vanishes everywhere, then S′ is zero everywhere. Apply page 497 between any two times. The squared length is constant, so the length is constant too.

The converse uses an interval of time. One successful test at departure gave us much less.

## The inward part of acceleration

Assume the motion on the unit sphere has a second derivative. The velocity need not be constant. The dot product v · v′, however, is constantly zero.

Differentiate it one coordinate at a time.

> v′ · v′ + v · v″ = 0.

The radial component of the acceleration v″ is therefore −‖v′‖²v. At speed five this component is −25v, even if the point is speeding up or slowing down.

![An acceleration arrow is decomposed into an inward part and a part along the tangent.](figures/inward29.svg)

### What remains free?

In the plane write v′ = ωJv as on page 526. The operation J merely interchanges coordinates and changes a sign, so (Jv)′ = Jv′. Two quarter turns give J(Jv) = −v. The product rule gives

> v″ = ω′Jv − ω²v.

The first term changes the signed speed. The second bends the path. If ω is constant, only the second term remains.

We have extracted part of the acceleration from the geometry before specifying a force law.

## A trap in the question

We seem to keep rediscovering the square. But page 525 began with a circle described by a sum of squares. Could that calculation possibly explain why we chose that sum?

Try a different ruler. Let the fourth power of the measured size of (x,y) be x⁴ + y⁴. Along a motion with constant reading the product rule gives

> x³x′ + y³y′ = 0.

At the point (1,2) try the ordinary perpendicular direction (−2,1). The dot product with (1,2) is zero. The dot product with (1,8) is six.

![The Euclidean circle and a fourth-power level curve through the same marked point have different tangent directions there.](figures/rulers29.svg)

The fourth-power ruler has its own tangent test. Its tangent here is perpendicular to (1,8), while the circle’s is perpendicular to (1,2).

### Two ways forward

First keep ordinary perpendicularity and ask which rulers respect it. Then put the picture away. We shall ask how much can be deduced from reordering a list, multiplying two lists and mixing a pair of readings.

## A ruler that respects every tangent

Let N be a norm on a real coordinate space of finite dimension at least two. Assume it is differentiable away from zero. Here that means that at x there is a linear rule L giving the change to first order.

> N(x + u) = N(x) + L(u) + error.

The error divided by the Euclidean length of u tends to zero as u tends to zero through nonzero vectors. For each x the rule L may be different.

Suppose L(w) = 0 whenever x · w = 0. Does this force N to be a multiple of Euclidean length?

### From arrows to paths

At a point x on a differentiable path of velocity w, a step h changes position by u = hw + h r(h), with r(h) tending to zero by page 480 applied to each coordinate.

Divide the displayed equation by h after subtracting N(x). The linear part gives L(w) + L(r(h)). The last term here tends to zero since a linear rule on a finite list is a fixed weighted sum.

The remaining error divided by h tends to zero too. Its magnitude is bounded by an arbitrarily small multiple of ‖u‖/|h|, and this ratio stays bounded because u/h tends to w. A zero displacement gives zero error directly.

Thus the derivative of the reading along the path is L(w). We have proved the particular chain rule we need.

## Walk around the sphere

Take two unit vectors v and z. Can we travel from one to the other by a differentiable path of unit vectors? The construction on page 527 supplies almost the whole trip.

If z is neither v nor −v, write z = av + bw, where a = v · z and w is the unit arrow along z − av. Then b = ‖z − av‖ is positive and a² + b² = 1.

![The component along v and its perpendicular remainder locate z. The opposite point can be reached in two arcs.](figures/trip29.svg)

In the formulas on page 527 take s = b/(1 + a). Substitution gives precisely a and b. Let the parameter run from zero to that value. These rational functions are differentiable since their denominator never vanishes. A direct difference quotient verifies this in Exercise 1.

The opposite point −v can be reached in two trips, using a perpendicular unit vector as a stop. If z = v there is nothing to prove.

### One reading on every unit arrow

Each path has perpendicular velocity by page 528. The hypothesis on page 531 makes the derivative of N along it zero. Page 497 makes N constant on each trip. Call the common reading c. Scaling any unit vector now gives N(x) = c‖x‖, including zero by inspection.

## A test with no derivative

Put a straight track through x in direction w. Slide the end of the arrow along it. Can the reading ever fall below its starting value?

In a real normed space we say x is Birkhoff–James orthogonal to w when

> N(x + tw) ≥ N(x)    for every real t.

For Euclidean length, expand the square. If x · w = 0, only the nonnegative term t²‖w‖² is added. If x · w is nonzero, choose t = −(x · w)/‖w‖² to get a strictly smaller value.

### A published comparison

Chmieliński records a general result in Corollary 2.3 of [22]. If every pair orthogonal in this sense for one norm remains orthogonal for a second norm on the same space, the second norm is a positive multiple of the first. Differentiability is unnecessary.

Why does the hypothesis on page 531 imply this track test? If a step toward some point lowered N by d > 0, moving a fraction r of that step, with 0 < r < 1, would lower N by at least rd. This follows by writing the new point as a weighted average of the two endpoints and using the triangle inequality.

The rate along that displacement could not be zero. So a zero first-order change forces a minimum on the track. This supplies a second route to page 532.

## Remove the angles

Imagine an instrument that accepts a finite list of real numbers and reports its size. We know that on each list length it measures a norm. The label that tells us which norm has worn away.

A norm is positive on every nonzero list, gives zero on the zero list, scales by the absolute value of a scalar and obeys the triangle inequality. Write N(x) for the reading.

### Two promises about the instrument

Reordering the entries and inserting extra zeros never change the reading. In particular we may compare lists of different lengths by padding the shorter ones.

When two lists are combined by forming every pairwise product, their readings multiply.

> N(x ⊗ y) = N(x) N(y).

![Two lists containing one and two, and three and four, produce a two by two table with entries three, four, six and eight.](figures/lists29.svg)

For the one-entry list (1), multiplication by itself gives the same list. A positive number equal to its square must be one. So N(1) = 1 and N(1,0) = 1.

We have fixed the unit. How much freedom remains in the shape of the ruler?

## A classification we can use

Aubrun and Nechita answer this question in Theorem 1.1 of [21]. We use the finite-set formulation in that paper (p. 639).

Under the two promises on page 534, one common exponent p works for all finite list lengths. For 1 ≤ p < ∞ the reading is the pth root of the sum of the absolute pth powers. The other possibility, written p = ∞, is the largest absolute entry.

### Check the easy direction

Take the four entries 3, 4, 6 and 8 from page 534. Their sum of squares is 125. The input sums of squares are 5 and 25. The same factorization works for every finite p.

> Σ |x(i)y(j)|^p = (Σ |x(i)|^p)(Σ |y(j)|^p).

The left sum runs over all pairs (i,j). The largest absolute product is also the product of the two largest magnitudes. So none of these rulers is eliminated by composition.

### Where the real work lies

Checking a proposed ruler is easier than ruling out every other one. We will first apply the published classification. Then we will prove the conclusion needed here directly, to see how a restriction on two entries can reach a list of a million.

## Two lamps with the label rubbed off

On page 459 we divided by √2 before doing the experiment. This time leave the gain unknown. Feed two real readings into the raw sum-and-difference device

> H(a,b) = (a + b, a − b).

Make one extra assumption. There is a fixed k > 0 such that N(Hx) = k N(x) for every two-entry list x.

![Two passes through the same device take one and zero to one and one and then two and zero. The gains multiply.](figures/passes29.svg)

Apply H twice. The middle terms cancel and H(Hx) = 2x. The norm therefore doubles in two passes. It also changes by the factor k². Any nonzero input gives k = √2.

### Read the exponent

One pass turns (1,0) into (1,1). Thus N(1,1) = √2. The maximum norm gives 1. Every finite p gives the pth root of 2. Only p = 2 gives the required reading.

Finally (a + b)² + (a − b)² = 2(a² + b²). The Euclidean ruler really does have fixed gain on every input. This proves both necessity and sufficiency, using [21] for the classification.

## Could the mixer do it alone?

Try an instrument on pairs only. Write S(a,b) = |a| + |b|. Take one reading before the mixer and one after it. Define

> M(x) = S(x) + S(Hx)/√2.

This is a norm. Both terms scale correctly and obey the triangle inequality because H is linear. The first term already detects every nonzero input.

Apply the mixer. Since H(Hx) = 2x, we get

> M(Hx) = S(Hx) + √2 S(x) = √2 M(x).

![An octagonal unit ball for the rival norm and a circle through its axial points. The two boundaries separate between vertices.](figures/octagon29.svg)

Yet M(1,0) = 1 + √2, while M(3/5,4/5) = 7/5 + 8/(5√2). These are unequal although both lists have Euclidean length one.

To see the octagon, take a ≥ b ≥ 0. Here S(Hx) = 2a, so its boundary is the straight segment (1 + √2)a + b = 1. Swapping the coordinates and changing signs leave M unchanged. These symmetries give eight sides.\n\nBy page 536 this ruler cannot extend to all lists under the promises on page 534.

## The question left by two lamps

From now on take only the two promises on page 534 and the single calibration N(1,1) = √2. We shall prove that every finite list has its Euclidean length. The argument uses the tensor powers central to [21]. We will count groups of equal entries.

### First recover the signs

How can we know that changing a single sign leaves a reading unchanged? We only assumed permission to reorder entries.

Combine the list with (1,−1). Each original entry now occurs together with its negative. Changing any of the original signs simply rearranges this longer list.

![A sign flip in the input only exchanges a pair of places in the list multiplied by one and minus one.](figures/signs29.svg)

By multiplicativity, both original readings were multiplied by the same positive number N(1,−1). Cancel it. Any choice of signs gives the same reading.

### Now erase entries

Average the original list with a copy in which the unwanted signs have been flipped. The unwanted entries become zero. The triangle inequality shows that the new reading is at most the old one.

A selected block of entries can never cost more than the whole list.

## From two ones to any number of ones

Write A(m) for the reading on m ones, where m is a positive integer. Erasure and zero padding show that A is nondecreasing. Tensor multiplication gives A(mn) = A(m)A(n).

Since A(2) = √2, repeated doubling gives the square root of the number of ones whenever that number is a power of two.

### Trap three ones between powers of two

We know 8 ≤ 9 < 16. The nine ones can be arranged as two tensor copies of three ones. Thus √8 ≤ A(3)² ≤ √16. More copies will narrow the uncertainty after taking roots.

![Tensor copies of three ones give lengths three, nine, twenty-seven and eighty-one bracketed by neighboring powers of two.](figures/powers29.svg)

For any m and n choose consecutive powers of two bracketing m^n. The lower one exceeds m^n/2 and the upper one is at most 2m^n. Apply A and divide by (√m)^n.

> 1/√2 ≤ [A(m)/√m]^n ≤ √2.

A positive number whose powers stay between these fixed bounds must equal 1. Above 1 its powers grow without bound, and below 1 its reciprocal has that property. Hence A(m) = √m.

## Count addresses, then forget their order

Take x = (1,2). Make three tensor copies. Each entry is the product of three choices. There are eight addresses, yet only four possible values.

![The eight products of three copies of one and two grouped into one one, three twos, three fours and one eight.](figures/groups29.svg)

Take just the block of three fours. By erasure, padding and scaling we know its reading exactly. It is 4√3. Its Euclidean length is the same. This agreement holds on every constant block by page 539.

### How many blocks can appear?

Let x have d entries. Take n tensor copies and call the long list X. Each address records n choices among d positions. The product only depends on how often each position was chosen, since real multiplication commutes.

Each count is between zero and n. So there are at most (n + 1)^d count patterns. Group addresses with the same pattern. Distinct patterns giving the same product may stay separate.

For fixed d, the number of blocks grows at most polynomially with n, even though there are d^n addresses. That difference in growth will remove our remaining uncertainty.

## Squeeze the two rulers together

Write E for Euclidean length. Fix a nonzero list x of length d. In its nth tensor power X, let B be the largest reading among the constant blocks on page 540. Both rulers give the same B, and B is positive.

Each ruler can erase all but the largest block. Each can also add up the separate blocks using the triangle inequality. With K blocks this gives

> B ≤ N(X) ≤ KB,       B ≤ E(X) ≤ KB.

Both rulers multiply under tensor products. Divide the bounds to get

> 1/K ≤ [N(x)/E(x)]^n ≤ K.

### Why a small disagreement cannot survive

Suppose the ratio, or its reciprocal, equals 1 + r for some r > 0. Its nth power is bounded above by (n + 1)^d. Expand the product of n copies of 1 + r. Keep just the terms where we selected r exactly d + 1 times.

Choose the positions in order. The first has n possibilities, the next has n − 1, and the last has n − d. Divide by (d + 1)! because every set appears in all possible orders. For n ≥ 2(d + 1), each numerator factor is at least n/2. So our terms alone contribute at least

> (nr/2)^(d+1) / (d + 1)!.

This eventually exceeds (2n)^d, since it contains one extra factor of n. That contradicts the upper bound. Thus N(x) = E(x). The zero list agrees automatically.

## What actually forced the square?

The two lamps led us to the same conclusion by two routes.

![Two routes from a pair measurement to all real lists. One uses the classification and one uses constant blocks in tensor powers.](figures/routes29.svg)

The second proof used the mixer only to establish N(1,1) = √2.

### What was assumed?

The tangent argument started with ordinary perpendicularity. The list argument started with a norm on every finite real list, invariance under reordering and zero padding, and multiplication of readings on tensor products. The extra mixer condition could then be phrased with addition and subtraction alone.

The tensor promises without the extra calibration admit many exponents. The mixer on pairs alone admits the octagon on page 537. We have exhibited a sufficient combination. We have not proved it is the weakest possible one.

### What is being measured?

N measures a list of entries. A tensor network may instead be priced by the cheapest way to produce its output. Such a price needs its own tests. No conclusion about that price follows merely because the output is a tensor.

## Back to motion

At the beginning we knew the radius. Now prescribe a second rule, v′ = Jv. The velocity is exactly the quarter turn of the position. Such a rule relating a function to its derivative is a differential equation.

Could two solutions start at the same point and then follow different paths?

### Compare the two motions

Write v and w for two solutions on the same interval. Put z = v − w. Linearity of differentiation and of the quarter turn gives

> z′ = Jv − Jw = Jz.

A quarter turn makes z · Jz zero, even if z is the zero vector. Thus the squared distance between the two motions has derivative zero. By page 497 it is constant.

If the motions start together their distance stays zero. We have proved uniqueness. The same argument works if both velocities are multiplied by the same prescribed real function of time.

### Have we constructed a single solution?

The path on page 527 gave us control over the initial speed. That falls short of prescribing the velocity at every instant. Uniqueness leaves open the possibility that no motion obeys the rule at all.

To finish the job we will have to build a motion and verify its derivative. The next chapter begins there.

## Workshop • which ruler survives?

### 1   A quotient without a new rule

For A(s) = P(s)/Q(s), assume P and Q are differentiable and Q(s) is nonzero. Subtract A(s) from A(s + h) over a common denominator. Find A′(s). Explain why this justifies the arcs on page 532.

### 2   Find the hidden clock

For the two coefficients a and b on page 527 find their derivatives with respect to s. Show that the velocity of (a,b) is a multiple of (−b,a). Is that multiple constant?

### 3   A different sum

Use S(x,y) = |x| + |y|. Compare the gains S(Hu)/S(u) for u = (1,0) and u = (1,1). Which promise on page 534 fails, if either?

### 4   The price of a group

Take four copies of (1,2). How many entries equal 4? Give their block reading under the calibrated promises. Check the squared Euclidean length of the entire list by counting all five blocks.

### 5   One more missing measurement

A moving point has unit length for all time and starts at (1,0). Does that determine its position one time unit later? Answer using two explicit paths from this chapter. What changes if the velocity rule on page 543 is also prescribed?

## Solutions • which ruler survives?

### 1   A quotient without a new rule

Write ΔP and ΔQ for the changes during h. The numerator after subtraction is Q ΔP − P ΔQ. The denominator is Q(s + h) Q(s). Divide the numerator by h. The denominator tends to Q(s)² by continuity and stays nonzero near s.

> A′ = (QP′ − PQ′)/Q².

The arcs have denominator 1 + s², always positive. Their numerators and denominator are differentiable polynomials.

### 2   Find the hidden clock

The quotient calculation gives a′ = −4s/(1 + s²)² and b′ = 2(1 − s²)/(1 + s²)². Thus (a′,b′) is 2/(1 + s²) times (−b,a). The factor is 2 at zero and 1 at one. The same circle permits different clocks.

### 3   A different sum

The first input becomes (1,1) so the gain is 2. The second becomes (2,0) so the gain is 1. Both promises on page 534 hold. The extra fixed-gain condition fails.

### 4   The price of a group

Choose two of the four positions for the twos. The six entries contribute a block reading of 4√6. The values 1, 2, 4, 8 and 16 occur 1, 4, 6, 4 and 1 times. Their squared contributions add to 1 + 16 + 96 + 256 + 256 = 625, agreeing with 5⁴.

## Solutions • one more measurement

### 5   One more missing measurement

Stay at (1,0) throughout, or take the path on page 527 with s equal to time, v = (1,0) and w = (0,1). Both start at the requested point. At time one the second reaches (0,1).

If we also prescribe v′ = Jv, page 543 proves that at most one motion fits the initial reading. Neither of the two examples satisfies this rule throughout. The stationary point never moves, and the other starts at twice the required speed.

### Reading the sources

[21] Guillaume Aubrun and Ion Nechita, The multiplicative property characterizes lp and Lp norms, Confluentes Mathematici 3 (2011), 637–647. See Theorem 1.1 and the finite-set formulation on page 639 of the paper. The theorem classifies norms before the extra lamp experiment. The proof on pages 538–541 treats only the calibrated case.

[22] Jacek Chmieliński, Remarks on orthogonality preserving mappings in normed spaces and some stability problems, Banach Journal of Mathematical Analysis 1 (2007), 117–124. See the definition on page 117 and Corollary 2.3 on page 119 of the paper. The relation need only be preserved in one direction.

### A question to carry forward

Suppose a tiny step moves a point along its tangent, then the next step uses the new tangent. Each step adds a little squared length. If we take twice as many steps of half the size, what happens to the total excess?
