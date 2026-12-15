# Vectors and rotations

## Which ruler survives a turn?

The reader who started this book made an observation. Of all the norms one might use to measure a vector, only Euclidean length seems to survive every rotation, apart from a change of units. Can we prove it?

A vector here is an ordered list of real numbers. For two numbers we can draw an arrow from the origin. Start with (5, 0). Turn the arrow until its tip reaches (3, 4).

![The straight path to (3, 4) has length 5 and the street path has length 7](figures/rulers.svg)

A pedestrian following a square street grid counts 3 blocks east and 4 north. A bird flies straight there. Both measured 5 before the turn. Afterward the pedestrian measures 7 and the bird still measures 5.

### A third ruler

Suppose you can move east and north simultaneously at speeds up to one block per minute in each direction. The longer leg determines the travel time. You reach (3, 4) in 4 minutes. This ruler changed too.

## Could another ruler work?

A norm is a rule for assigning a length to every vector. We ask three things of it. A length is positive except at zero, where it vanishes. Multiplying an arrow by a number scales its length by the absolute value of that number. Finally, a detour cannot shorten the direct distance. This last rule is the triangle inequality.

Imagine a mysterious norm N that gives the same answer after every rotation. You may use it just once. Which arrow should you measure?

![Three unit arrows on one circle and a longer arrow on the same ray](figures/calibration.svg)

### One reading is enough

Measure (1, 0) and call the result k. Every Euclidean unit arrow can be reached by rotating this one, so each must also read k. Take any nonzero arrow v of ordinary length r. Divide it by r to make a unit arrow. Then scale back up.

> N(v) = r × N(v/r) = r × k

That proves uniqueness up to the choice of unit. The zero vector works too. The same argument works in every dimension from two onward. We used only scaling and the freedom to turn one unit arrow into any other.

## How many turns are enough?

A square looks the same after a quarter turn. So does a street grid. Try rotating (3, 4) a quarter turn to (−4, 3). The street length is still 7. One successful experiment could easily fool us.

A useful way to picture a ruler is to mark every point it calls one unit from home. The boundary you trace is its unit circle, even when the drawing has corners.

![Unit boundaries for the street, Euclidean and simultaneous travel rules](figures/boundaries.svg)

On the left, the first-quadrant boundary obeys x + y = 1. In the middle it obeys x² + y² = 1. On the right, the larger of x and y is 1. Reflect each piece into the other quadrants to complete the picture.

### The quantifier matters

All three pictures survive a quarter turn. Only the middle one survives every angle. The word “every” in our proof let us reach an arbitrary direction from a single arrow.

## A turn that mixes two numbers

Return to the two sheets on page 11. Where did those fractions with a 5 in the denominator come from? Draw two perpendicular unit arrows. They form a coordinate frame. Now turn the whole frame.

![Unit axes before and after rotation to directions (3/5, 4/5) and (−4/5, 3/5)](figures/basis.svg)

The first arrow ends at (3/5, 4/5). Turn it another quarter turn to get the second, (−4/5, 3/5). Their squared lengths are both 1, and their dot product is zero. The frame has kept its shape.

### Follow the arrow, keeping the paper still

The arrow (x, y) takes x steps along the first axis and y along the second. Give it those same instructions using the turned arrows. Collect the horizontal steps, then the vertical ones.

> ((3x − 4y)/5, (4x + 3y)/5)

That is the formula from Chapter 1. For (2, −2), subtracting a negative gives the first coordinate (6 + 8)/5 = 2.8.

## Can cancellation erase a signal?

Put a microphone on each side of a room. At one instant the two readings are x = 3 and y = −3. Their average reads zero. What information did the average lose?

Keep a second recording of the difference. To compare squared sizes fairly, divide both the sum and the difference by the square root of two, written √2. Call the results s and d.

> s = (x + y)/√2       d = (x − y)/√2

![Equal and opposite readings have a zero sum channel and all squared size in the difference channel](figures/channels.svg)

Expand the squares. The mixed terms +2xy and −2xy cancel. Each input square appears twice, and the denominators remove that factor of two.

> s² + d² = x² + y²

The sum alone can hide a signal perfectly. Keeping both channels lets you reconstruct everything. Add s and d and divide by √2 to recover x. Subtract d from s and divide by √2 to recover y.

This transformation includes a reflection. Like a rotation, it preserves Euclidean lengths. The name for either kind of linear map is orthogonal.

## Two sheets become two channels

Try the same operation on the two sheets A and B. At each address take the sum and difference of the entries there, then divide each by √2. The difference sheet records exactly where A and B disagree.

![The original sheets A and B and their sum and difference before division by the square root of two](figures/sheets.svg)

### Count the squares

Before dividing, the sum sheet contributes 4 + 0 + 16 + 4 = 24. The difference sheet contributes 16. Dividing each entry by √2 halves each squared contribution. The two sheets now contribute 12 and 8, for a total of 20.

The original sheets contributed 10 each. So a measurement of just one sheet can change while the full squared size stays fixed.

### What made the argument work?

The same two-number identity holds at every address. Add those identities. Nothing in the argument depends on having four addresses. It works just as well for two photographs with a million pixels each.

## The grid has its own symmetries

The circle of radius 5 passes through (5, 0) and (3, 4). Both are integer points. A turn that takes the first to the second seems friendly to arithmetic. Try it on (1, 0) before drawing that conclusion.

![A unit circle on the integer grid with four integer points and the fractional point (3/5, 4/5)](figures/lattice.svg)

The image is (3/5, 4/5). To take every integer point to an integer point, a rotation must at least take (1, 0) to an integer point on the unit circle. What options does it have?

### A proof by counting

Integer squares are 0, 1, 4, 9 and so on. For two of them to add to 1, one must be 1 and the other 0. The four possible destinations are the four compass points. Each determines a rotation through a whole number of quarter turns, and each such rotation works on the entire grid.

So the plane lets us turn through any angle while keeping length. Requiring the whole integer grid to survive leaves just four rotations about the origin.

## Try to break the rule

### 1   A suspicious ruler

Someone proposes measuring an arrow by the square of its Euclidean length. It passes every rotation test. Which step in our one-reading proof fails? Try doubling (1, 0). Does the triangle inequality hold?

### 2   Two ways to vanish

Give a nonzero pair of readings whose sum channel vanishes. Can the difference channel vanish at the same time? Explain without solving simultaneous equations.

### 3   A different pair of sheets

Take the two sheets A and B from page 18 and change B so it equals A. Before calculating individual entries, predict the squared sizes of the two output sheets. Then check your prediction directly.

### 4   A challenge in three dimensions

A rigid turn about the origin in three dimensions preserves the whole integer grid. How many choices are there for the image of (1, 0, 0)? Once you choose it, how many choices remain for the image of (0, 1, 0)? How many rotations are there in total?

> A hint for the challenge. Keep the first two arrows perpendicular. The third arrow has two possible signs, but one would turn a right-handed frame into a left-handed one.

## Answers and a distinction

### 1   Rotation alone is insufficient

The reading jumps from 1 to 4 when you double the arrow. A norm would have doubled to 2. The direct trip to (2, 0) costs 4, while two unit steps cost 2 together. That violates the triangle inequality too. The rotation test alone misses both failures.

### 2   Both channels

Try (1, −1). If both outputs vanished, their total squared size would be zero. The identity on page 17 forces the input squares to sum to zero too. That only happens when both inputs are zero.

### 3   Identical sheets

The difference sheet vanishes. The full 20 must appear on the sum sheet. Indeed, each new entry equals twice the old one divided by √2, so each square doubles. The old total for A was 10.

### 4   The cubic grid

A unit integer arrow has exactly one nonzero coordinate, either 1 or −1. There are six choices. The second arrow can point either way on either remaining axis, giving four choices. The third is forced by orientation. Each choice gives a rotation carrying the grid to itself. There are 6 × 4 = 24 rotations.

### A question to keep

An orthogonal transformation can redistribute squared size between sheets. What happens if each site in a tensor may also discard information? To tackle that question we will need a precise picture of what the sites share.
