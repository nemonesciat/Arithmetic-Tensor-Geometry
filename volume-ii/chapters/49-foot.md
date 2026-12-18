# How much can a foot tell us?

## A ruler with no numbers

Lay a strip of paper across a table. Mark a point O off the strip. A visitor has a ruler we are forbidden to see. We may point to a stretch of the edge and ask the visitor to put a pin at a point nearest to O.

![On a short segment the nearest point is an end. Extending the edge exposes the foot.](figures/edge49.svg)

The first time, the pin lands at the left end. Slide the strip along its own edge. The pin follows the end for a while. Then it stops.

Continue sliding. The paper passes under the pin.

With our usual ruler we know just where to expect this little arrest. Drop a perpendicular from O. Could we recognize the ruler from where the pin stops, even if we never learn a single distance?

## Why the end was different

Put O at the origin. Let the pin be p and let w point along the edge into the paper's marked interval. Walk a fraction t of the way along w. The change in squared distance is

> 2t(p · w) + t²‖w‖².

Suppose the pin is at the left end. We may try a small positive t. If the dot product were negative, the first term would beat the second for a short while. Our visitor would have misplaced the pin.

![A step into the interval is available at the end. At the foot both steps are available.](figures/steps49.svg)

We have earned p · w ≥ 0. Put w = v - p. There is the inequality on [page 852 (Chapter 40)](40-speed.md).

At an interior point we can also take the opposite step. The very same argument now gives p · w ≤ 0.

We did nothing new to the ruler. We gave the walker a second direction.

## The part of the bill we can recover

Take p = (2, 1) and w = (-1, 2). Walk three steps. We land at (-1, 7).

![The sides from the origin to the pin and from the pin to the new point have squared lengths five and forty-five.](figures/walk49.svg)

The squared distance has risen from five to fifty. Our walk itself has squared length forty-five. Every unit of the increase has been accounted for.

Try instead p = (2, 1) and w = (1, 0). Again allow only forward steps. At three steps the new squared distance is twenty-six. The walk accounts for nine of the increase. Where did the other twelve come from?

At a nearest end the squared step gives a lower bound for the increase. At a nearest interior point it gives the whole increase.

## A straight line inside a tensor

Lay out the two slices U and V of one binary switch as long rows. Keep V fixed. Replace U by U + tV. Each real t is allowed. Assume V has a light.

What should we put in place of the pin?

![Three candidate rows along a shear. The fixed row supplies the direction of travel.](figures/shear49.svg)

Take U = (3, 1) and V = (1, 1). A step backwards gives (2, 0). A second gives (1, -1). A third gives (0, -2). We have passed the short row.

Write U as (1, -1) + 2V. The pieces meet at a right angle. The eight units of squared length we removed were sitting in the second piece all along.

The other row cost two before the operation and two afterwards. How much did the whole board cost at the pin?

## What one entry of the Gram table buys

Call the squared lengths of U and V respectively a and c. Put b = U · V. The new first row must have dot product zero with V at the pin. Thus b + tc = 0.

> t = -b/c.

The discarded piece is (b/c)V. Its squared length is b²/c. What remains of the first row costs

> a - b²/c = (ac - b²)/c.

![The original Gram table and the table after subtracting twice the second row.](figures/gram49.svg)

Our example had a = 10, b = 4 and c = 2. The whole board now costs four. The two remaining rows are even equal in length.

On a larger board the same operation may leave very unequal lengths. We have found the best point on one line. Which other line or curve might still buy us something?

## A curve through the same pin

Start with two perpendicular unit rows. Stretch one by r and the other by 1/r, with r positive. Each board has determinant one if we started with the identity.

> r² + 1/r² - 2 = (r - 1/r)².

Is the right side the squared distance we walked from the identity? Try r = 2.

![The hyperbola through the unit board and the chord to the board with diagonal two and one half.](figures/curve49.svg)

The bill rose by 9/4. The change of the entries cost only 1 + 1/4. The missing unit is twice the dot product of (1, 1) with (1, -1/2).

We could move either way along the curve. Why did we fail to get a right triangle?

## Which arrow is perpendicular?

Put r = 1 + h. The second entry changes by -h/(1 + h). Divide both changes by h and let h tend to zero. The limiting arrow is (1, -1). That arrow is perpendicular to (1, 1).

The chord to the board at r = 2 points somewhere else.

![Two chords divided by the change in the first entry approach the tangent direction.](figures/tangent49.svg)

At a shortest board the first change in squared length vanishes along any differentiable motion available on both sides. Indeed, differentiate the sum of the squares. We get twice the dot product of the board with its velocity.

On [page 876 (Chapter 41)](41-survival.md) the shear had a special advantage. Every chord was already pointing along the velocity. We got Pythagoras for the entire journey.

## Let the visitor try again

Take the line through (2, 1) with direction (-1, 2). Our ordinary pin stays at (2, 1). Give the visitor a meter that adds fourth powers and takes the fourth root.

At the old pin the sum of fourth powers is seventeen. A tenth of a step brings us to (1.9, 1.2).

![The squared and fourth-power readings at three nearby points.](figures/fourth49.svg)

The new sum is 15.1057. We have shortened the reading by walking along a Euclidean perpendicular.

To predict the direction of improvement, differentiate the sum of fourth powers at the old pin. We get four times the dot product of (8, 1) with (-1, 2). It is negative.

The pin has moved. Has our argument about being allowed to walk both ways failed?

## A different arrow does the listening

Write x, y for the coordinates at the new pin. The line has equation 2x + y = 5. We need

> -x³ + 2y³ = 0.

The ratio x/y is the cube root of two. With the ordinary ruler it was two. The line has kept its slope throughout.

![Both feet on the same line. A magnified scale below distinguishes their parameters.](figures/pins49.svg)

To check that we have a minimum, watch -x³ + 2y³ as we walk. The first coordinate decreases and the second increases. The expression increases strictly through zero.

The two-sided test survived perfectly. What changed was the arrow that entered the dot product. The ordinary ruler let the point itself do the work.

## Can the visitor fool us every time?

Suppose a norm N on the plane passes the following test. For every Euclidean unit arrow u, draw the line through its tip perpendicular to u. The visitor accepts u as a nearest point of that line to O. Ties are allowed.

We do supply the directions of the perpendiculars. We supply no prices along them. We make no assumption that the visitor's unit circle is smooth.

![Two radii and the intersection of the second ray with the tangent at the first tip.](figures/ray49.svg)

Choose a nearby unit arrow v making an angle t less than a right angle with u. How far must we extend v to hit the line we drew at u?

Its component along u is cos t. We must divide v by cos t.

## Two pins give a narrow interval

The visitor's rule gives N(u) ≤ N(v)/cos t. Interchange the two arrows. The visitor must accept the other pin too.

### Result 49.1    Two nearby directions bound the ratio

> cos t ≤ N(v)/N(u) ≤ 1/cos t.

A single comparison leaves room to cheat. Can we make that room smaller by asking more questions between the same two arrows?

![A quarter turn divided into two, four and eight equal steps.](figures/arcs49.svg)

Take a quarter turn in two steps. The lower factors multiply to one half. In four steps their product is already above seven tenths. In eight steps it exceeds eight tenths.

The endpoints have kept their prices. It is our knowledge of the ratio that is changing.

## Paying for a turn in installments

Let the full angle be A radians, at most half a revolution. Take n equal steps, each smaller than a right angle. Multiply the lower bounds. All the intermediate prices cancel.

> N(v)/N(u) ≥ cos(A/n)^n.

For a small angle s, the loss 1 - cos s is twice the square of sin(s/2), at most s²/2. If we lose a fraction e between zero and one at each step, the total loss is at most ne. Multiply out one more step to prove this by induction.

> N(v)/N(u) ≥ 1 - A²/(2n).

![The number of steps doubles while the bound on the total loss halves.](figures/loss49.svg)

Take as many steps as we please. The ratio is at least one. Travel back. Its reciprocal is at least one too.

We tried to hide a difference in price around a circle. The loss at each step was quadratic. The number of steps grew only linearly.

## What the pin has told us

The visitor charges the same amount for every Euclidean unit arrow. A norm scales with length. Fix the price of one unit arrow at one and the whole ruler is determined.

In higher dimensions put any two nonparallel unit arrows into their common plane. The same proof works there. Opposite arrows agree by the norm rule.

### What did we give away?

We knew where all the perpendiculars were. In Chapter 48 we supplied a machine for adding and subtracting pairs instead. Those are very different experimental privileges.

Try to repeat the shear on page 1022 with integer entries and only whole steps. That particular pin was easy to reach. Now replace (3, 1) by (3, 0), leaving (1, 1) alone.

The two best whole steps tie. Between them sits the board we really wanted. How much will we have to pay for the missing half step?

## Workshop    /    The foot and the edge

### 1    Recover the twelve

In the second walk on page 1021 find the mixed term. Give a direction with the same step length that would make this term zero.

### 2    A pin on a ray

Take p = (1, 2) and w = (2, -3). Find the nearest point of p + tw for t ≥ 0. Repeat after replacing w by its negative.

### 3    An empty second row

The rule on page 1023 divides by c. Describe all minimizing t when c is zero. Can the first row be shortened by that shear?

### 4    The whole walk

For U = (3, 0) and V = (1, 1) compare the best real and integer values of t. Find the excess in the total squared length. Check that both whole steps preserve the determinant.

## Workshop    /    How many questions?

### 5    The fourth-power pin

Express both coordinates on page 1027 using the cube root of two. Without decimals show that the new pin is reached by travelling forward.

### 6    A single false witness

Take N(x, y) = |x| + |y|. Show that the two positive coordinate tips pass the visitor's test. Find a tip in the first quadrant that fails.

### 7    A finite inspection

The prices of the two ends of a quarter turn differ by a factor of at least 1.01. Show that 128 equal steps must expose at least one failed pin test. You may use π² < 10.

### 8    An unknown price on a line

Suppose N is positive away from zero and scales by the absolute value of the multiplier. Drop the triangle inequality. Which step of the visitor argument needs repairing? What if only positive multipliers are allowed in the scaling rule and the plane is replaced by a line?

## Worked solutions    /    The foot and the edge

### 1    Recover the twelve

Twice the dot product of (2, 1) with (3, 0) is twelve. Take three steps along (-1, 2)/√5 instead. The displacement still has length three and its dot product with the pin vanishes.

### 2    A pin on a ray

The squared distance is 5 - 8t + 13t². Complete the square. The first pin is at t = 4/13, giving (21/13, 14/13). In reverse the two variable terms are both nonnegative. The pin stays at (1, 2).

### 3    An empty second row

The entire second row is zero. Every choice gives the same board. All real t minimize the cost and none improves it.

### 4    The whole walk

The foot is at -3/2. The nearest integers are -1 and -2. The real board costs 9/2 + 2. Each whole board costs 5 + 2. The excess is one half. The first rows become (2, -1) and (1, -2). Subtract the second entry from the first in each case to get determinant three.

## Worked solutions    /    How many questions?

### 5    The fourth-power pin

Put r = the cube root of two, so x = ry and y = 5/(2r + 1). Since r < 2, the denominator is below five. Thus y exceeds one. Every forward step increases y.

### 6    A single false witness

On x = 1 the least sum is one, and likewise on y = 1. At (4/5, 3/5) the tangent has equation 4x + 3y = 5. The point (5/4, 0) costs 5/4, less than 7/5.

### 7    A finite inspection

Travel from the dearer tip to the cheaper one. Their ratio in that order, final over initial, is at most 100/101. The lower bound for 128 steps is greater than 1 - 10/1024, which exceeds 100/101. The two demands cannot both hold.

### 8    An unknown price on a line

No step used the triangle inequality. In the plane even opposite directions can be joined by small turns. On a line there are no such turns. With positive scaling alone we can charge twice as much per unit on the negative half as on the positive half.

## What the paper concealed

The edge of the strip told us more than a single pin could. At an end we had an inequality. In the middle we had a right angle. With a whole family of edges we recovered a ruler.

One change still bothers us. Mark equally spaced dots along the edge. Allow the visitor to use only the dots. Now a pin can have neighbors on both sides without being perpendicular to the edge.

### Notes and sources    /    Derived here

For the nearest point on a convex hull return to [page 831 (Chapter 39)](39-origin.md). For the minimum under all the real moves see Chapters 33 and 41. The pin test here is proved directly by the small turns on pages 1028-1030. It uses the given Euclidean perpendiculars.

Two neighbors can be equally good because the foot falls between them. If we are free to choose a different edge as well, can the arithmetic still keep us away from a square?
