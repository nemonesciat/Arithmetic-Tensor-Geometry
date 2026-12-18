# How fast can a tensor disappear?

## A race with two clocks

At noon three lamps shine with score one. An hour later each score has fallen to a half. Across the room another set has fallen to a quarter. Both operators used the same three switches on the same tensor W.

![One operator halves each score at every tick. The other runs the same mechanism twice as fast.](figures/clocks40.svg)

Look behind the boards. On each switch the first operator halves one coordinate and doubles the other. The second operator performs that very operation twice.

We could keep winning races this way. Before we compare two directions, we must agree on what counts as one step.

The agreement we shall make gives a familiar length a second job. The distance from the origin to a convex hull will tell us how quickly an entire array can fade.

## What counts as one step?

On a single switch multiply the first coordinate by exp(−a) and the second by exp(a). The product is one. We record a because two successive moves on the same axes add their records.

Collect the records of all switches in a list x. Give x the ordinary Euclidean length. We shall call this the cost of the squeeze. Three switches each moving one unit cost √3 together.

![A unit circle in the plane of two switches. Moving one switch by one and moving both by equal amounts of 1/√2 use the same budget.](figures/budget40.svg)

A direction u of length one lets us spend s units by taking x = su, with s positive. At an occupied address with sign vector v the score acquires the factor

> exp(−s u · v).

Digit 1 contributes a plus sign to v and digit 2 a minus sign, just as on [page 829 (Chapter 39)](39-origin.md). A positive reading u · v means decay.

The price is a choice. A different rule for paying the switches could reward a different direction.

## The last light we see

Suppose two lamps start with scores 100 and 1. The first loses a factor of four at each tick, the second a factor of two. Which lamp will eventually decide the size of the board?

![The larger lamp leads after six ticks. After seven ticks the smaller starting lamp has overtaken it.](figures/late40.svg)

Let m be the smallest reading u · v among occupied addresses. Choose a lamp with that reading and call its initial score a. Write L(s) for the Euclidean length of the whole array after spending s.

> |a| exp(−sm) ≤ L(s) ≤ L(0) exp(−sm).

The left side keeps just that lamp. For the right side square every score, use the common bound on its multiplier, add and take a square root.

Take logarithms and divide by −s. The two constant contributions tend to zero. Thus −log L(s) divided by s tends to m. We call m the decay rate. It can be negative.

Using squared length would double the rate. We shall measure length throughout.

## A ruler against a polygon

Stand at the origin O. Aim a unit arrow u and place a ruler perpendicular to it. Slide the ruler from far behind O in the direction of the arrow until it first touches the hull.

![Two parallel vertical lines through O and the first point of contact. The signed distance between them is the least horizontal reading.](figures/ruler40.svg)

The coordinate of first contact is the smallest projection u · v. Filling in the hull cannot lower that reading. Each new point gives an average of the original readings.

We want to turn the ruler until first contact occurs as far ahead as possible. Suppose O lies outside the hull. Put a pin at the nearest point p.

Whatever the angle, the ruler has to meet the hull by the time it reaches the projection of the pin. That projection is at most the length of Op. So every unit direction obeys

> m ≤ u · p ≤ ‖p‖.

Can a single direction make both inequalities equalities?

## The pin gives the best angle

Aim straight from O to p. The calculation on [page 831 (Chapter 39)](39-origin.md) gave p · v ≥ ‖p‖² for every point v in the hull. Divide by ‖p‖.

![A perpendicular support line through the nearest point p. The segment Op meets the line at a right angle. Every occupied point lies on or beyond the line.](figures/pin40.svg)

> (p / ‖p‖) · v ≥ ‖p‖.

The upper bound from the ruler and the lower bound from the pin meet. The greatest decay rate is exactly the distance to the hull.

### What is unique?

For another unit arrow to do as well, its projection of p would have to be the full length of p. Equality forces the arrow to point along p. This proves uniqueness for the chosen axes and price.

Even the pin is unique. If two different nearest points had the same length, the parallelogram identity would put their midpoint strictly closer to O. The midpoint belongs to the hull.

## When the pin is at the origin

The instruction to divide by ‖p‖ fails when O belongs to the hull. Consider a single switch with both lamps lit. The occupied weights are −1 and 1.

![The two unit directions give the same worst reading of minus one. Staying still gives zero.](figures/idle40.svg)

Either unit direction makes one lamp grow. Yet the distance to the interval is zero. To get a statement that works everywhere, allow a budget of at most one unit per tick. The zero vector is now available.

### The distance formula

For any nonempty finite set of occupied weights, the distance from O to their hull equals

> max over ‖u‖ ≤ 1 of min over v of u · v.

Outside the hull the winning arrow uses the whole budget. Inside or on the boundary, an average of the readings is zero, so the least reading is at most zero. Staying still gives zero.

Here a zero rate leaves room for the fifth lamp on [page 834 (Chapter 39)](39-origin.md) to fade while four others stay lit.

## Three lamps share the bill

For W the nearest point is (1/3, 1/3, 1/3). Its length is 1/√3. The winning unit direction therefore has all three entries equal to 1/√3.

![Equal speeds compared with speeds proportional to 2, 2, 1. The latter favor one lamp at the expense of two.](figures/race40.svg)

In the second row the cost is one since 4 + 4 + 1 = 9. At address 211 the reading is (−2 + 2 + 1)/3. At 112 it is (2 + 2 − 1)/3. We bought a rate of one for the last lamp by cutting the other two rates to a third.

### An independent check

Add the three readings for any u. Each switch occurs twice with a plus sign and once with a minus sign. Their sum is u₁ + u₂ + u₃, at most √3 by Cauchy–Schwarz. The smallest reading cannot exceed a third of that sum.

Equal speeds attain the bound. We have solved the race in these axes without timing a single run.

## The face that sets the pace

Light one more address, 111. All three signs there are positive. Has the fourth lamp spoiled the best rate?

![The old triangle lies at coordinate sum one. The fourth address lies at sum three. The figure plots the actual projections onto the optimal unit direction.](figures/face40.svg)

Any direction still has to serve the original three lamps. The equal direction still works, since its reading at 111 is √3. The new lamp fades three times as fast on the logarithmic scale.

More generally put d = ‖p‖ > 0. The points with reading d form the part of the hull touching the ruler, called an exposed face. Multiply the moving tensor by exp(sd) to compensate for the common decay.

Every score on that face returns to its starting value. All the other scores tend to zero. The compensation here is a way to inspect the result. It need not be an allowed determinant-one move.

The slowest lamps have drawn a face of the hull.

## From a length to whole numbers

Our winning arrow for W has irrational entries. The same path can be run with three integer speeds (1, 1, 1) by changing the clock. Does this always work with binary switches when O is outside?

Write p as an average of as few occupied points as possible. The argument on [page 839 (Chapter 39)](39-origin.md) shows that the differences from the first selected point a to the others are independent. Call those differences b₁, b₂ and so on.

Every selected point lies on the touching face. Indeed, their readings average to the minimum and each selected share is positive. So p is perpendicular to each difference.

> p = a + c₁b₁ + c₂b₂ + …

Take a dot product with each b in turn. The unknown coefficients now have a Gram matrix with integer entries. Its right side consists of the negatives of the dot products of a with the differences. Independence makes the matrix invertible. Elimination gives rational coefficients. If a alone suffices, p is already integral.

Clear denominators in p to obtain an integer arrow k. Divide out any common factor. The rate per unit cost is the smallest k · v divided by ‖k‖.

With t positive the switch factors are now integer powers of t and their reciprocals. Running t toward zero traces the same squeeze. Multiplying two parameter values composes their moves. This is a one-parameter subgroup.

## The board that hid a direction

The board of four ones has the origin in its square of weights. In these axes the best rate with a unit budget is zero. Turn both sets of axes as on [page 841 (Chapter 39)](39-origin.md).

![A full square of occupied signs becomes the single sign pair (1, 1) after the two turns. The second hull consists of one point.](figures/turn40.svg)

The new board has a single score 2 at address 11. Its hull lies √2 from the origin. No arrangement in two slots can beat √2 since every corner already has that length.

There is a catch. The winning turns were exact. A tiny error in both angles can light all four lamps again. Even a very faint lamp can decide the eventual rate.

Suppose an operator is allowed to change the axes at every attempt. Could a succession of increasingly accurate turns achieve a collapse that no fixed choice of axes can achieve?

## Take apart one move

Take any real two by two matrix A of determinant one. Follow the images of the two unit coordinate arrows as we turn the input frame. After a quarter turn their dot product has changed sign. At some angle it is zero.

![A unit square, a rectangle stretched in perpendicular directions and the same rectangle turned. The side lengths of the rectangle have product one.](figures/stages40.svg)

In that frame the image arrows are perpendicular. Their lengths have product one because their area is one. Write the lengths as exp(−x) and exp(x). A final turn carries the standard directions to the two image directions.

Thus A acts by an input turn, a diagonal squeeze and an output turn. The input turn expresses a vector in the chosen frame. This is the two-dimensional singular value decomposition.

Apply this argument separately at every switch. Output turns preserve the length of the entire tensor, since each turn preserves the sum of squares in every pair it touches.

All that can affect the final length is a choice of input turns followed by a list of squeeze amounts.

## Keep the turns that settle down

Suppose a succession of determinant-one moves sends a fixed nonzero tensor T toward zero. Each attempt starts from T. If we had a running sequence of operations, use the cumulative product at each stage.

Discard the output turns. The input turns have a convergent subsequence. To see why, record each turn by its cosine and sine. These finitely many numbers stay bounded, and the circle equations still hold at the limit.

![Three increasingly close choices of one input axis and a limiting axis. Squeeze sizes need not converge.](figures/limit40.svg)

Call the tensor after the limiting input turns B. It has the original length. Every score before squeezing along our subsequence converges to the corresponding score of B, since each is a finite sum of products of matrix entries and original scores.

Mark only the addresses lit in B. Eventually each marked score before squeezing has magnitude at least half its limiting magnitude. There are finitely many marks, so one stage works for all of them.

The squeeze amounts may run off to infinity. We have taken a limit only of the turns.

## One late attempt is enough

At every marked address the score after squeezing tends to zero. Before squeezing its magnitude stays above a positive floor. Its multiplier must therefore tend to zero.

![An illustrative late squeeze with the unmarked address 21 omitted. Every marked address has multiplier below one. An unmarked address may have a large multiplier.](figures/marked40.svg)

Choose one late attempt at which every marked multiplier is strictly below one. Save that squeeze. Return to T, make the limiting turns once, and repeat the saved squeeze.

The marked entries now decay geometrically. The unmarked ones start at exactly zero in B and remain zero forever.

### A real Hilbert–Mumford criterion

A real tensor with finitely many binary slots can be driven to zero by determinant-one moves exactly when some choice of input turns puts the origin outside its support hull.

One direction follows from the saved squeeze and [page 830 (Chapter 39)](39-origin.md). The reverse follows from the nearest point. Page 856 even lets us use integer speeds. To express the motion in the original frame, undo the input turns after each total squeeze. This conjugation preserves length and gives a one-parameter subgroup acting on T.

## Can changing axes win the race?

For each choice of input turns measure the distance to the resulting hull. Let D be the largest of these distances. A largest value exists. There are infinitely many turns but only finitely many subsets of the address cube. Take the largest distance among the subsets that actually occur.

Give a whole move the cost r = ‖x‖ from its decomposition on page 858. Swapping the two perpendicular stretches changes a sign in x and leaves the price alone. The stretch lengths are determined by A since they are the shortest and longest lengths of images of unit arrows.

### A bound that survives moving axes

Suppose we could find moves making the final length times exp(Dr) tend to zero. Take convergent input turns as before. For all late attempts every marked score before squeezing has magnitude at least some common c > 0.

If r > 0, apply the distance formula to the limiting support with arrow x/r. Some marked v has x · v ≤ Dr. For r = 0 any mark works. That lamp alone gives final length at least c exp(−Dr), a contradiction.

The mark may change at every attempt. The floor c works for all of them. Thus some positive constant C depending on T bounds every final length below by C exp(−Dr).

## A pair of parallel lines

Give the operator a budget s. Write M(s) for the smallest length achievable within that budget. The turns and the closed ball of squeeze lists form a compact set, so continuity gives a minimum.

### Result 40.1    The distance gives the decay exponent

If D is positive, choose winning axes and run their nearest-point direction. If D is zero, stay still. Together with the last page this gives

> C exp(−Ds) ≤ M(s) ≤ ‖T‖ exp(−Ds).

![On logarithmic axes for length, two parallel lines enclose the possible optimum. The vertical separation stays bounded as the budget grows.](figures/band40.svg)

The graph uses log length against ordinary cost. Both bounding lines have slope −D. Divide their heights by s and let s grow. The best possible long-run decay rate is exactly D.

This leaves room to improve a particular finite purchase. It also leaves open how to find winning axes efficiently. We have proved that one fixed frame and one straight squeeze attain the best exponential rate.

## Workshop    /    A fair race

### 1    The first crossing

At what real time do the two lamps on page 850 have equal scores? What is the decay rate per tick of their combined length, using natural logarithms?

### 2    An expensive switch

Light only 11. Change the price to √(4x² + y²). Find the largest reading x + y at price one. In what ratio should the switches move?

### 3    The spare lamp

Give all four lamps on page 855 unit scores. Use the winning direction shown there. Find the squared length after spending s. Compensate the scores for the common decay and find the limiting length.

### 4    A whole-number direction

Light 111, 122 and 212. Find the nearest point and a primitive integer direction. Check the rate per unit cost by computing all three readings.

## Workshop    /    Changing the axes

### 5    A direction along the boundary

Light 11, 12 and 22. Find a unit direction with least reading zero that dims exactly one lamp. Can the total length tend to zero in these axes?

### 6    A small error in the turn

Start with the single score 2 at 11. Turn each slot by the same small positive angle θ. Then squeeze with x = (s/√2, s/√2). When do the magnitudes at 11 and 22 become equal? Assume 0 < θ < π/4.

### 7    The determinant intervenes

A two by two board has nonzero determinant. Show that D = 0 without searching through the possible turns. How many positive values can D have for nonzero two by two boards?

### 8    The hidden constant

Suppose the best possible length at budget s lies between 2 exp(−3s) and 7 exp(−3s). How much error can there be in estimating the rate by −log M(s) divided by s? Why would an exact formula for M(s) tell us more?

## Worked solutions    /    A fair race

### 1    The first crossing

Divide the first score by the second. The ratio starts at 100 and halves at each tick. It reaches one when 2 raised to s equals 100. Thus s = log(100)/log(2), about 6.64. The slower lamp decides the rate log(2).

### 2    An expensive switch

Write x + y as the dot product of (2x, y) with (1/2, 1). The first vector has length one. The second has length √5/2. Equality occurs at (x, y) = (1, 4)/(2√5). The second switch moves four times as far as the first.

### 3    The spare lamp

The squared length is 3 exp(−2s/√3) + exp(−2√3 s). After compensating each score by exp(s/√3) the squared length tends to three. The length tends to √3.

### 4    A whole-number direction

The sign vectors are (1, 1, 1), (1, −1, −1) and (−1, 1, −1). Their average is p = (1, 1, −1)/3. Each has dot product 1/3 with p. Thus every point of the hull has projection ‖p‖ along p/‖p‖, proving minimality. The integer direction (1, 1, −1) has readings 1, 1, 1 and length √3.

## Worked solutions    /    Changing the axes

### 5    A direction along the boundary

Take (1, −1)/√2. The readings are 0, √2 and 0. The two diagonal weights are opposites. Their midpoint rules out collapse in these axes.

### 6    A small error in the turn

The two magnitudes are 2 cos²(θ) exp(−√2 s) and 2 sin²(θ) exp(√2 s). Equality gives exp(2√2 s) = cot²(θ), hence s = log(cot θ)/√2. Any fixed error eventually lets the growing corner catch up.

### 7    The determinant intervenes

The determinant is continuous and preserved by the allowed moves. A limit of zero would force the determinant to vanish. Thus D = 0. Every other nonzero board has rank one and can be turned to a single occupied corner by aligning its two factors with the first axes. Its D is √2, the only positive possibility.

### 8    The hidden constant

The estimate lies between 3 − log(7)/s and 3 − log(2)/s. Its error is at most log(7)/s for s > 0. The rate forgets the multiplier, which still matters at any finite budget.

## What the distance remembers

The nearest point began as an answer to a question about location. Its direction gave us a motion. Its length gave us a rate. The face through the point told us which entries would remain visible after compensating for that rate.

One distinction matters here. In a fixed frame outside the hull the winning unit arrow is unique. Our argument over all frames gives an optimal choice. It makes no assertion that a list of winning frames is unique.

### Notes and sources    /    Derived here

[45] G. R. Kempf, Instability in invariant theory. This transcription of an early manuscript gives historical context for optimal one-parameter subgroups. The general theory studies the structure shared by optimal choices.

For real group actions see also Richardson and Slodowy [42]. Pages 858–862 give a direct argument for the real binary-slot setting. The cost counts the logarithms of the larger singular values in quadrature, with turns free. It measures the final transformation, independent of how many operations produced it.

One question remains even when the best rate is zero. How can we tell whether a positive lower bound comes from a quantity that every allowed move preserves?
