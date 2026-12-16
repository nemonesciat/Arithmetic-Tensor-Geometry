# Can we recover the height from the area?

## Two ways to make a spike disappear

The last spike on page 472 was one unit tall. Its base had width 1/n. Its area was 1/(2n). We could make the area smaller than any positive budget without moving the peak a hair.

![Three triangles have the same height and successively narrower bases. Their areas are one half, one quarter and one eighth.](figures/spikes26.svg)

Suppose the only instrument in the room measures area. Could we use it to learn the height at the center?

For a triangle of known base we can double the area and divide by the base. That answer relies on knowing the shape. Imagine that someone has drawn a curve behind a screen. We know only that the curve is continuous.

### One more control

Give the instrument a sliding edge. At each position x it reports all the signed area from the left end up to x. We can read it as often as we like.

The whole strip still gives just one number. Moving the edge gives us a function. What can we recover from it?

## A meter with a memory

Take the interval from 0 to 1. Write f(t) for the hidden height at position t. Below the axis, area counts negatively. Call the reading at the sliding edge A(x).

> A(x) = ∫₀ˣ f(t) dt.

The letter t moves through the sum. The letter x tells us where to stop. When x changes, the meter keeps everything already accumulated up to the earlier edge and adds or removes a strip.

![Two readings of the same area meter. The second includes one additional narrow strip.](figures/meter26.svg)

### Subtract the readings

Let h be positive for now. The two readings share the entire region to the left of x. Additivity from page 462 gives

> A(x + h) − A(x) = ∫ₓˣ⁺ʰ f(t) dt.

The difference isolates the new strip. A narrow strip usually has very little area. To ask a question about height we must account for its width.

## The rectangle with the same area

A strip of width h has signed area 3/10. If h = 1/10, a level strip with the same area would have height 3. If h = 1/5, it would have height 3/2.

In general the height of the matching rectangle is

> Q(h) = [A(x + h) − A(x)] / h.

![A rising straight segment and a horizontal line at its mean. Two congruent triangles trade places, preserving area.](figures/level26.svg)

For the ramp f(t) = t, the height rises from x to x + h. Cut off the little triangle above the middle height and turn it into the empty corner. The matching height is x + h/2.

### What can a single strip tell us?

With a straight roof we can draw the matching rectangle exactly. For a curved roof we may have no formula. Even then, if every height lies between m and M, the signed area lies between mh and Mh.

> m ≤ Q(h) ≤ M.

The average height cannot escape the range bounded by the floor and ceiling. That is the only estimate needed for the main theorem.

## Approach from the other side

Fix the edge at x = 1/2 on the ramp. Ask the instrument to move a tenth of a unit to the left. It loses the area between 2/5 and 1/2. The lost strip has average height 9/20 and width 1/10.

> Change in reading = −9/200.     Change in position = −1/10.

The quotient is positive, 9/20. We divided one negative change by another.

![Left and right strip averages for a ramp at one half. Both approach one half as the step shrinks.](figures/sides26.svg)

### A signed step

For h < 0, the change in reading is the negative of the signed area from x + h to x. The step h is the negative of the width. The two minus signs cancel, even when the graph dips below zero.

Thus Q(h) is always the average over the piece between the edges. For the ramp, Q(h) = x + h/2 works on both sides.

At h = 0 the quotient is undefined. We want to know what the nearby quotients approach.

## What does nearby mean?

A printer promises that a shade of gray at x varies continuously with position. We choose the tolerance. The printer must find a distance within which every shade meets it.

The tolerance is traditionally called ε, pronounced epsilon. The distance is δ, pronounced delta. For a function f, continuity at x means that for every ε > 0 there is a δ > 0 such that

> |t − x| < δ   implies   |f(t) − f(x)| < ε.

Here t must be in the domain. The required distance can depend on the tolerance and on x.

![A curve remains inside a horizontal tolerance band throughout a narrow vertical window.](figures/band26.svg)

### Try a steep line

For f(t) = 7t the height error is seven times the distance. If we want the error below 1/100, a distance below 1/700 will do. For any positive ε take δ = ε/7.

To say Q(h) tends to L as h tends to zero, use the same test with 0 < |h| < δ and |Q(h) − L| < ε. The missing center is deliberate.

## The height is forced

Let f be Riemann integrable on the unit interval and continuous at an interior point x. Keep the meter A from page 474. Choose any desired accuracy ε > 0.

Use continuity with tolerance ε/2. There is a δ > 0 such that throughout the part of the domain within distance δ of x, every height is between

> f(x) − ε/2     and     f(x) + ε/2.

Take any nonzero step h of magnitude less than δ that stays in the interval. Every point between the edges is within the permitted distance. By pages 475 and 476 the average lies between the same two bounds.

> |Q(h) − f(x)| ≤ ε/2 < ε.

That proves the limit. The argument allowed steps of either sign and used continuity only at the point being measured.

### The fundamental theorem of calculus, first part

We call the limit of the change in A divided by the change in position its derivative at x. We write A′(x), pronounced A prime at x. We have proved

> A′(x) = f(x).

At 0 only a right step is available. At 1 only a left step is available. The proof gives the corresponding one-sided conclusion at each endpoint where f is continuous.

## Draw the meter itself

Return to the ramp. Its reading at x is the area of a triangle of base x and height x. Thus A(x) = x²/2. Draw a new graph with position along the bottom and the reading on the vertical axis.

![The ramp and its accumulated area. At the marked position the height on the left equals the slope of the tangent on the right.](figures/pair26.svg)

Join two points on the second graph. The slope of this secant line is its rise divided by its horizontal run. For points at x and x + h that is exactly Q(h).

> [(x + h)²/2 − x²/2] / h = x + h/2.

As h tends to zero, the secant slopes tend to x. The line through the marked point with this limiting slope is called the tangent line there.

### Two readings at one position

At x = 1/2 the meter reads 1/8. Its slope there is 1/2. The first number gives the total accumulated so far. The second recovers the present height. Confusing these is like confusing a distance traveled with a speed.

## A definition that can stand alone

Someone hands us a graph F with no story about how it was made. We can still draw a secant. At an interior point we define F′(x) to be the finite limit, if it exists, of

> [F(x + h) − F(x)] / h    as h tends to 0.

A function with such a limit is differentiable at x. A graph may admit a derivative at some points and fail to admit one at others.

### Why a tangent is useful

If the limiting slope is L, write the actual secant slope as L + r(h). The error r(h) tends to zero. Multiply by h and rearrange.

> F(x + h) = F(x) + Lh + h r(h).

The straight-line prediction uses the first two terms. The remaining error divided by the size of the step tends to zero in magnitude. This is what it means for the line to fit to first order.

It also proves continuity. As h tends to zero, both Lh and h r(h) tend to zero. So F(x + h) tends to F(x).

### Is the line unique?

If two slopes made errors that small, both would be limits of the same secant slopes. A real limit is unique. The derivative, when it exists, is forced.

## The price of a finite step

Use the ramp meter once more. At x = 1/2 the tangent predicts a reading of 1/8 + h/2 after a step h. The actual reading exceeds the prediction by h²/2.

![Halving the step divides the error in the predicted reading by four and the error in the slope by two.](figures/price26.svg)

The two errors have different units. The error in the new reading is an area. Divide it by the width to obtain the magnitude of the error in the recovered height.

### A guarantee without a formula

Suppose every height a distance d from x differs from f(x) by at most Cd. This is the local version of the Lipschitz bound on page 423.

Over the strip the height error is at most C|h|. The average obeys the same bound. We can improve it by drawing the two sloping lines that enclose the graph.

The largest possible excess or shortage of area is a triangle of width |h| and height C|h|. Dividing by the width gives

> |Q(h) − f(x)| ≤ C|h|/2.

The ramp attains this bound with C = 1. No smaller universal factor can work.

## When the two sides disagree

Behind the screen put height 1 to the left of 1/2 and height 3 to the right. Give the middle point any finite height. A single point changes no area, as we saw on page 466.

![A step from one to three gives an accumulated graph with a corner. The left and right slopes are one and three.](figures/jump26.svg)

At the join the meter reads 1/2. It is continuous there. Moving left or right a distance d changes the reading by at most 3d.

Every left strip has average 1. Every right strip has average 3. There is no common limiting slope, so A′(1/2) does not exist.

### A tempting repair

Center a strip on the jump. Half of it sees height 1 and half sees height 3. Every centered average is 2, whatever its width within the domain.

Setting the middle height to 2 makes the centered answer look perfect. It does nothing to reconcile the two one-sided measurements. Requiring a limit for all small steps is stronger than checking a symmetric experiment.

## Can the meter be reversed?

Imagine two continuous profiles f and g giving identical readings at every edge position. Their difference quotients agree at every allowed step. Taking limits recovers identical heights, using one-sided limits at the ends.

So the entire record determines a continuous profile uniquely. Knowing only the final reading cannot do this. The ramp and a constant height of 1/2 both give a total of 1/2.

### Let the profile have a defect

Change the ramp at just one point, replacing its value at 1/2 by 9. Every reading stays x²/2. The derivative of the meter still exists at the altered point and still reports 1/2.

Here the derivative exists and gives the wrong height. On page 482 the derivative failed to exist. The two failures are different.

### What about the other direction?

Start with a meter graph and record its slopes. Raise the whole graph by 7. In every difference the added sevens cancel. No record of slopes can detect that shift.

An initial reading would detect it. Is that one extra number enough to recover a whole graph from its derivative? We will need a proof that a graph with zero derivative throughout an interval must be constant.

## The spike returns

Take the triangle centered at 1/2 from page 473. Fix n and move right from the peak by h, where 0 < h ≤ 1/(2n). The height drops linearly from 1 to 1 − 2nh. The strip average is 1 − nh.

![A narrow strip inside the spike sees almost its full height. A fixed wide strip eventually contains only a small triangle.](figures/order26.svg)

### First sharpen the instrument

Hold the triangle fixed. As h shrinks to zero, the average tends to 1. This is true for every n. Letting n grow afterwards leaves the answer at 1.

### First narrow the triangle

Hold a positive h fixed within the right half of the domain. For large enough n the strip contains the entire right half of the triangle. Its area is 1/(4n). The average is 1/(4nh), which tends to zero. Shrinking h afterwards leaves zero.

The same family of experiments has produced two answers. We reversed the order of two limits. The distance needed to resolve the peak depends on n. No single fixed strip works for every triangle.

## How precise must the readings be?

Suppose the meter rounds each area reading with error at most η, the Greek letter eta. In a difference the errors might oppose each other, so we can lose as much as 2η. Division by h can amplify that error.

For a profile satisfying the bound on page 481, the total error in the estimated height is at most

> C|h|/2 + 2η/|h|.

The first part improves as we shrink the strip. The second grows. Exact recovery in a limit and reliable recovery from rounded data are separate questions.

![A table compares the two contributions to the error for three widths when C is one and each reading has error at most one ten-thousandth.](figures/noise26.svg)

### Choose a width with geometry

Use C = 1 and η = 1/10000. The two positive terms have product η for every width. For positive numbers u and v, expanding (√u − √v)² ≥ 0 gives u + v ≥ 2√(uv), with equality when u = v.

The bound is smallest when the terms match. Here |h| = 1/50 gives a bound of 1/50, provided that step fits. We optimized a guarantee using a square we already knew.

## A changing rectangle

At time t a rectangle has side lengths 2 + t and 3 + t. Its area is the product of two measurements. Start at time zero. After a positive step h the rectangle gains two strips and a small corner.

![A two by three rectangle gains strips of areas two h and three h and a square of area h squared.](figures/corner26.svg)

> Change in area = 2h + 3h + h².

Divide by h. The secant slope is 5 + h. The same expansion works for small negative steps. The derivative at zero is 5.

### Where did the corner go?

It was present at every nonzero step. Dividing its area by h left h, which tends to zero. Each strip still contributes a full side length after division.

On page 444 we multiplied two lists and kept every pair of entries. What if both lists move? The two strips suggest two contributions to the derivative of an outer product. The corner tells us exactly which term we will have to control.

## Workshop • read the hidden height

### 1   Two readings and a promise

The meter gives 0.120 at x = 0.40 and 0.145 at x = 0.45. Find the average height. If the profile satisfies the bound on page 481 with C = 2 and the readings are exact, give an interval guaranteed to contain f(0.40).

### 2   A signed area

Take f(t) = 2t − 1 on the unit interval. Use triangles to find A(1/2) and A(1). Find A′ at those positions, using the available side at the endpoint. Explain how a zero reading can coexist with a positive slope.

### 3   The corner test

Let F(x) = |x| on the interval from −1 to 1. Find both one-sided slopes at zero. Then compute the slope between −h and h. What would a test using only centered pairs miss?

### 4   Two changes at once

For the spike on page 484 choose h = 1/(4n). Find the average as n grows. Can you choose a different sequence of shrinking steps giving an average of 1/2?

### 5   A better meter

Keep C = 1 and reduce η on page 485 by a factor of four. What happens to the best width and the smallest bound? Assume there is room for the step.

## Solutions • read the hidden height

### 1   Two readings and a promise

The change is 0.025 over a width of 0.05, so the average is 0.5. The error is at most 2 × 0.05/2 = 0.05. The height lies between 0.45 and 0.55. Without the promise the two readings determine only the average on that strip.

### 2   A signed area

The first triangle lies below the axis. Its signed area is −1/4. The second contributes 1/4, leaving A(1) = 0. The slope at 1/2 is the current height 0. At 1 the left derivative is 1. Earlier losses cancel later gains in the total even while the meter is rising.

### 3   The corner test

The quotient |h|/h is −1 for negative h and 1 for positive h. The centered slope is zero since the endpoint heights agree. It conceals the corner.

### 4   Two changes at once

The average 1 − nh is always 3/4 for h = 1/(4n). Taking h = 1/(2n) instead gives 1/2. Both steps shrink to zero. The profile changes with the step, so the theorem for a fixed profile is safe.

### 5   A better meter

The balancing width is 2√η and so is the smallest bound when C = 1. Both halve to 1/100. Four times the precision in area buys a factor of two in this guarantee for height.

### A question to carry forward

Two meters have identical slopes everywhere on an interval. They agree at one position. Could their readings ever drift apart?
