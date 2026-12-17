# Building a rotating wave

## The compass that walks straight

Put a pencil at (1,0). At each tick, look at the arrow from the origin to the pencil. Turn that arrow a quarter turn counterclockwise, take a fraction h of it, and add the result to the position.

The pencil walks along a tangent. After each step it draws a new tangent to a slightly larger circle.

![Four coarse tangent steps and sixteen finer ones start at the same point. Both travel for the same nominal time.](figures/walk30.svg)

We wanted a circle. Why start with a machine that walks away from it?

On page 543 we proved that at most one motion starting at (1,0) can obey v′ = Jv. Here J means the quarter turn. The machine replaces a velocity by a short straight trip. It is easy to operate, so we can ask precisely what goes wrong.

First we will measure the outward drift. Then we will address a more subtle danger. Even a machine that gets the radius exactly right could finish at the wrong place on the circle.

## Keep a ledger of squared lengths

Call the current arrow v. Its next position is v + hJv. The two contributions are perpendicular and J preserves length. Pythagoras gives

> ‖v + hJv‖² = (1 + h²) ‖v‖².

Each tick multiplies the squared length by the same factor, even though the steps themselves grow a little. For a total time t split into n equal steps h = t/n, the final squared length is

> (1 + t²/n²)^n.

![Squared radii for total time one and increasing numbers of steps.](figures/drift30.svg)

### Pay for the accumulated error

Write z = t²/n². Expanding (1 + z)^n, the coefficient of z^j counts ways to choose j places out of n. It is at most n^j, since even ordered choices with repetitions number only n^j.

If nz < 1, the expansion is bounded by the geometric series with ratio nz. Thus the squared length lies between 1 and 1/(1 − t²/n). Both bounds tend to one for fixed t.

We have controlled the radius. We have yet to control the direction.

## Halving the step

The closing question on page 546 asked what happens when we double the number of steps. Compare one full tick with two half ticks.

> Full factor = 1 + h².

> Two half ticks give (1 + h²/4)².

The second expression expands to 1 + h²/2 + h⁴/16. For 0 < |h| ≤ 1 it is smaller than the full factor. Once n ≥ |t| every tick qualifies. Repeating the comparison for every tick proves that the final excess in squared length decreases.

### Is it exactly halved?

Take t = 1. One step gives excess 1. Two half steps give excess 9/16. The small extra term has survived.

For general fixed t different from zero, keep the first two terms of the expansion on page 554 for a lower bound. Subtract 1 from both bounds. Write D(n) for the excess after n steps.

> t²/n ≤ D(n) ≤ (t²/n)/(1 − t²/n),     n > t².

Divide through by t²/n. The two bounds tend to one. Thus D(n) divided by t²/n tends to one, and D(2n)/D(n) tends to 1/2.

The drift is roughly halved when the steps are already small. That word roughly now carries a precise limiting statement.

## A ruler for turning

Until now we have often measured turns by fractions of a revolution. A different unit makes the velocity calculation simpler. On a unit circle, measure a turn by the signed length of the arc traveled. This is the angle in radians.

![One quarter of a circle has arc length pi over two. A shorter arc of length one marks a turn of one radian.](figures/radian30.svg)

A full turn has length 2π. A quarter turn has length π/2. Positive angles run counterclockwise. Keep track of complete laps even when the point returns to its starting position.

Write C(t) for the unit arrow after turning through t radians from (1,0). Its coordinates are called cosine and sine.

> C(t) = (cos t, sin t) = E(t/(2π)).

The E on page 311 counts whole turns. The C here counts radians. A point tracing C covers one unit of arc per unit of time by definition.

Does that guarantee a velocity vector of length one pointing along the tangent? To answer, compare an arc with the straight displacement between its ends.

## A sector caught between triangles

Take a small positive angle h less than π/2. From the origin draw the two bounding rays. The first meets the unit circle at A = (1,0) and the second at B = C(h). Extend the second ray until it meets the tangent at A, at a point T.

![The inner triangle OAB lies in the sector and the sector lies in triangle OAT. The tangent at A is vertical.](figures/sector30.svg)

The sector occupies the fraction h/(2π) of the disk. Its area is h/2. For rational fractions of a turn this follows by cutting equal sectors. Trap any other fraction between rational fractions as close together as desired.

The inner triangle has base one and height sin h. The outer triangle has base one and height sin h divided by cos h, by similar triangles. Comparing areas gives

> sin h ≤ h ≤ sin h / cos h.

The cosine is positive here. Rearranging gives cos h ≤ (sin h)/h ≤ 1. As h shrinks the endpoint returns to A, so cos h tends to one. Reflection gives the same quotient for a negative step.

## The velocity at departure

The vertical part of the change quotient tends to one by page 557. What happens to the horizontal part?

The identity cos² h + sin² h = 1 gives

> 1 − cos h = sin² h / (1 + cos h).

For a small step the denominator is at least one. The numerator is at most h² by the sector comparison and reflection. Dividing the horizontal change by h therefore gives a number of magnitude at most |h|.

![A small turn produces a first-order vertical change and a much smaller horizontal retreat.](figures/retreat30.svg)

As h tends to zero the two coordinates of the change quotient tend to 0 and 1. We have proved

> C′(0) = (0,1).

### Why the choice of units matters

Had we measured time in full turns, a time step h would have meant an angle 2πh. Dividing the change by h instead of 2πh multiplies the velocity by 2π. That factor will reappear whenever we differentiate a Fourier wave.

## Turn the entire calculation

Let R be the rotation through a fixed angle t. Adding angles means that C(t + h) = R C(h), and C(t) = R C(0). Subtract and divide by h.

> [C(t + h) − C(t)]/h = R [C(h) − C(0)]/h.

The rotation stays fixed as h varies. Its two output coordinates are fixed linear combinations of the input coordinates. We can therefore pass the limit through R.

![A horizontal radius and its upward velocity rotate together to become the radius and tangent at a later point.](figures/turn30.svg)

At departure the velocity was (0,1). Turning that arrow through t gives the quarter turn of C(t). We have proved

> C′(t) = JC(t) = (−sin t, cos t).

This completes the existence argument promised on page 543. The geometric motion obeys the differential equation. The distance argument on that page proves uniqueness for the given start.

Read the two coordinates separately. The derivative of cosine is negative sine. The derivative of sine is cosine. Both rules came from the same turn.

## Compare a tick with the true turn

The pencil machine still needs a proof. Let P be its one-step operation, so Pv = v + hJv. Let R now denote the exact rotation through h.

At the starting unit arrow e = (1,0), the two endpoints are (1,h) and (cos h, sin h). The horizontal discrepancy is at most h² for |h| ≤ 1 by page 558.

The sector estimate gives 0 ≤ 1 − (sin h)/h ≤ 1 − cos h for a nonzero step of this size. Multiplying by |h| bounds the vertical discrepancy by |h|³.

> ‖Pe − Re‖ ≤ h² + |h|³ ≤ 2h².

We used the sum of the two coordinate errors as an upper bound on distance. Every unit arrow is a rotation of e. Both P and R commute with that rotation, since planar rotations commute and P adds a multiple of a quarter turn. Thus the bound works at every unit arrow.

### A possible objection

Our pencil leaves the unit circle after its very first tick. Why should a bound for unit arrows control the later errors?

We can arrange the comparison so that every replacement takes place on the true circle.

## Replace one step at a time

Make a row of n instructions. Begin with all pencil steps. Replace the first by a true turn, then the second, and keep going from left to right.

![Four rows of instructions show a true prefix growing one step at a time. One changing instruction is highlighted between adjacent rows.](figures/replace30.svg)

Compare two neighboring rows. They agree up to the changed instruction. Every step in this common beginning is exact, so the disputed step starts at a unit arrow. Its two answers differ by at most 2h².

The remaining instructions are the same pencil steps on both rows. Since P is linear, the difference of their outputs is P applied to the difference of their inputs. Each step multiplies its length by √(1 + h²).

For n large enough that t²/n ≤ 1/2 and |h| ≤ 1, page 554 bounds even the full growth factor in length by √2. The two final answers therefore differ by at most 2√2 h².

There are n replacements. By the triangle inequality the total distance between the pencil result and C(t) is at most

> 2√2 n h² = 2√2 t²/n.

At every fixed time the machine converges to the correct position. Both the radius and the clock are right.

## A second machine that grows

Replace the quarter turn by the instruction to move directly along the arrow itself. One step multiplies the position by 1 + h. After n equal steps of total duration t, starting at 1, the reading is

> (1 + t/n)^n.

At t = 1 this is the compounding sequence of page 451. That page also gives us the key to its general limit.

### Revisit the first strip

For h > 0 we bounded the first strip under the decreasing exponential of area one.

> h e^(−h) ≤ 1 − e^(−h) ≤ h.

Divide by h. Both outside bounds tend to one as h tends to zero from above. Multiplying the quotient by e^(h) shows that (e^(h) − 1)/h tends to one from the positive side of the domain.

For a negative step write h = −u with u positive. The quotient becomes (1 − e^(−u))/u, which has the same limit.

Finally e^(t+h) = e^(t) e^(h). Subtract e^(t) and divide by h. The fixed factor e^(t) passes through the limit.

> The derivative of e^(t) is e^(t).

## A clock that runs backwards

For h close to zero we can compare 1 + h with an exact exponential step. The inequality on page 562 gives, for h positive, 1 + h ≤ e^(h) after multiplication of its left side by e^(h). Its right side gives 1 − h ≤ e^(−h).

Together these say 1 + u ≤ e^(u) for every real u. For |u| < 1 apply the same inequality at −u and multiply by 1 + u.

> (1 − u²)e^(u) ≤ 1 + u ≤ e^(u).

Take u = t/n. All quantities are positive for sufficiently large n. Raise to the nth power.

> (1 − u²)^n e^(t) ≤ (1 + t/n)^n ≤ e^(t).

For 0 ≤ z ≤ 1, the bound (1 − z)^n ≥ 1 − nz follows by induction. Multiplying by 1 − z produces the next bound plus the nonnegative term nz². Thus our lower factor is at least 1 − t²/n.

The compounding sequence tends to e^(t) for every fixed real t, even for negative time.

### Two clocks

One machine repeatedly adds a small multiple of the current arrow. The other adds the same multiple of its quarter turn. We now know both limits. Complex multiplication lets us write the two instructions side by side.

## Why write a turn as an exponential?

Identify the arrow (x,y) with x + iy. Multiplying by i gives −y + ix, exactly the quarter turn J. Thus one pencil tick is multiplication by 1 + ih.

Starting at 1 and taking n ticks gives (1 + it/n)^n. We proved on page 561 that these products approach the unit arrow C(t).

![The factors one plus h and one plus ih give horizontal growth and a tangent step respectively.](figures/clocks30.svg)

Define the exponential of a purely imaginary input it by this compounding limit. In complex notation the result is Euler’s formula.

> e^(it) = cos t + i sin t.

For real a and b we now define e^(a+ib) = e^(a) C(b). This agrees with the real exponential on the real axis and the turn on the imaginary axis.

### Check the name

Multiplying two such numbers multiplies their positive scales and adds their angles. The real power law combines the scales. Thus adding the inputs multiplies the outputs. We have an exponential law and two concrete ways to read it.

## The wave from Chapter 24

One full turn requires 2π radians. Our old notation becomes

> E(t) = e^(2πit).

At frequency m the wave at position x is E(mx). Changing x by h changes the angle by 2πmh. For any fixed real k different from zero, divide a change in C(kx) by kh first, and then multiply by k.

> The derivative of C(kx) is k J C(kx).

For k = 0 both sides vanish. In complex notation the derivative of E(mx) is 2πim E(mx). The derivative of the correcting wave E(−mx) is −2πim E(−mx).

### A sign worth testing

At x = 0 the correcting arrow is 1. For positive m a small positive step turns it clockwise, so the initial velocity must point down. The negative sign gives exactly that.

### One measurement recovers a rate

The wave is a function that differentiation sends to a constant multiple of itself. This is the defining feature of an eigenvector of a linear map. Here our vectors are functions, so the word eigenfunction is customary.

Frequency has become a multiplier. This will let us exchange a derivative in one calculation for ordinary multiplication in another.

## The Gaussian learns to move

Recall the unit-area bell g(x) = e^(−πx²) from page 452. We can now compute its slope at every point. A step h changes the exponent by

> q = −π[(x + h)² − x²] = −2πxh − πh².

Factor out g(x). The change quotient becomes

> g(x) [(e^(q) − 1)/q] [q/h].

Give the middle factor the value 1 when q = 0. This is its limiting value by page 562, and the product still gives the correct change quotient for nonzero h. As h tends to zero, q tends to zero and q/h tends to −2πx.

> g′(x) = −2πx g(x).

![A Gaussian and its derivative with a positive lobe to the left and a negative lobe to the right.](figures/bells30.svg)

On the left the bell is climbing. At zero it levels out. On the right it falls. The slope is the original height multiplied by a signed measure of position.

Compare this with the wave on page 565. The same factor 2π occurs in both rules. We will soon put those rules into a single integral.

## A product on a finite window

Choose a real frequency m. Inside a window from −R to R, multiply the Gaussian by the correcting wave. Call the product P(x) = g(x)E(−mx).

Complex differentiation here means differentiating the two real coordinates with respect to the real variable x. The ordinary product rule follows by expanding complex multiplication into real products.

### Use both rules

The Gaussian contributes −2πx times the original product. The wave contributes −2πim times the original product. Add them.

> P′(x) = −2π(x + im) P(x).

Both contributions are continuous. Apply the fundamental theorem on page 499 to the real and imaginary coordinates. The integral of P′ over the window equals P(R) − P(−R).

Each endpoint arrow has length g(R). By the triangle inequality their difference has length at most 2g(R), which tends to zero as the window expands.

### What is still missing?

We have controlled the ends and integrated a derivative on a finite interval. To turn this into a proof about the Fourier transform we must control the separate integrals on the entire line. We will also need a derivative with respect to the frequency m.

Can a derivative pass inside an integral that extends without bound? The changing spikes on page 484 give us a reason to be careful.

## Workshop • clocks and waves

### 1   A crooked first lap

Start the pencil at (1,0). Use four steps of size 1/2. Find the endpoint by hand. Compare its squared length with the prediction from page 554.

### 2   How many replacements?

Use the bound on page 561 at time t = 1. Give a number of steps that guarantees a final distance below 1/100. Does the estimate tell you the smallest number that will actually work?

### 3   A different starting arrow

Start at (3,4) and obey v′ = Jv. Give the position at time π/2. Explain why the same clock works at radius five even though the speed is different.

### 4   A silent frequency

Take E(3x) and E(−3x). Differentiate their product by the product rule. Check the result by multiplying first. What changes if the second frequency is −2?

### 5   The steepest part of the bell

Use g′(x) = −2πxg(x) and the product rule to find g″(x). Locate the point on the positive half-line where the slope is most negative. Explain the sign change using the mean value theorem.

## Solutions • clocks and waves

### 1   A crooked first lap

Each step takes (x,y) to (x − y/2, y + x/2). The successive positions are

> (1, 1/2),    (3/4, 1),    (1/4, 11/8),    (−7/16, 3/2).

The squared length is 49/256 + 9/4 = 625/256. The predicted factor is (1 + 1/4)⁴ = 625/256. The total time is two radians, well short of a complete lap.

### 2   How many replacements?

Take 300 steps. The size condition and the growth condition both hold. The bound is 2√2/300, strictly below 3/300 = 1/100. The estimate guarantees success and may overstate the actual error.

### 3   A different starting arrow

Multiply the complex number 3 + 4i by C(t). Its derivative is i times the same product, so it obeys the rule and has the right start. Uniqueness on page 543 settles the matter.

At a quarter turn multiply by i to obtain −4 + 3i. The position is (−4,3). The angular rate stays one radian per unit time. The speed is five because J preserves the length of the position vector.

## Solutions • a wave and a bell

### 4   A silent frequency

The two contributions to the product derivative are 6πi and −6πi times the same product. They cancel. The angles add to zero, so the product is the constant 1 as expected.

With −2 in the second position, the product is E(x). The contributions have coefficients 6πi and −4πi. Their sum is 2πi, the multiplier for one turn.

### 5   The steepest part of the bell

Differentiate the product of −2πx and g(x). The two contributions give

> g″(x) = (4π²x² − 2π)g(x).

The bell is positive, so the sign depends only on the first factor. On the positive half-line this factor vanishes at x = 1/√(2π). It is negative before that point and positive afterwards.

Apply the mean value theorem to g′ on any closed interval wholly on either side. The slope g′ is decreasing on the first side and increasing on the second. By continuity its minimum occurs at the meeting point.

### A question to carry forward

At position x, a tiny change of frequency changes the angle of E(−mx) by an amount proportional to x. Far from the center even a small change of frequency can turn the arrow a long way.

How fast must the heights decay to keep the total change under control?
