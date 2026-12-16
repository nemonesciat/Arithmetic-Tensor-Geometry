# How can a wave recognize a lattice?

## A clock at every dot

Imagine five identical clocks in a row, one at each of the positions 0, 1, 2, 3 and 4. All the hands start pointing up. Walk along the row. Leave the first hand up. Set each later hand a quarter turn farther around than the previous one.

![Five clock hands point up, left, down, right and up. Four equal steps return the hand to its starting direction.](figures/clocks19.svg)

We take positive turns counterclockwise, as in our drawings of rotations. A quarter turn from the top therefore takes us to the left.

### Two questions with different answers

How far must you walk to see another hand pointing up? Four steps. Now draw just the first four hands as arrows on a single sheet of paper. Add them. What is left?

The up and down arrows cancel. So do the left and right arrows. The sum is zero. If you include the fifth clock you get one upward arrow left over.

> One full cycle uses four hands. The fifth begins the next cycle.

On page 309 we used half turns. Try a whole turn per step instead. Predict the sum of the first four arrows before you turn the page.

## How much of a turn can we see?

A whole turn at each step leaves every hand pointing up. Four of those arrows add to an upward arrow of length four. A pattern can repeat perfectly and give a large sum.

To describe any turn, let E(t) be the unit arrow obtained by turning the rightward arrow through t full turns. We moved the starting hand from twelve to three so that the starting arrow is the number 1 on the complex plane.

![One cycle begins on the right at 1, then goes through i, minus one and minus i before returning to 1.](figures/units19.svg)

Rotating the entire picture by a quarter turn changes where the sum points. A zero sum stays zero.

### The part that survives

The arrow E(5/4) equals E(1/4). So does E(−3/4). The final direction, called the phase here, remembers a turn count only up to a whole number of turns.

> E(s) = E(t) exactly when s − t is an integer.

For a quick check, compare −1/5 and 4/5. Which way did each hand travel? Where did it finish?

## A wave made of arrows

Let x slide along a number line. Give the hand at x a turn count of x/4. The tip goes around once while x travels four units. Follow only the height of the tip. A wave appears.

![A smooth wave of period four passes through the heights zero, one, zero, minus one and zero at five integer positions.](figures/height19.svg)

The height rises to 1, falls through zero to −1, then returns to zero. The arrow itself carries more information. At positions 0 and 2 the height is zero both times. The arrows point in opposite directions.

### The rate of turning

Write E(kx) for a hand that makes k turns per unit distance. We call k the spatial frequency, measured here in turns per unit. For k positive the wavelength is the distance needed to gain one full turn.

> k × wavelength = 1.

What happens when k = 5/4? The wavelength is 4/5 of a unit. Between the first two integer positions this hand makes a whole turn and a quarter. Sketch the arrows at positions 0 through 4. Keep the sketch.

## Two waves, one photograph

Imagine a row of sensors one unit apart measuring the height of a vibrating string at one instant. Between sensors the string could take either of the shapes below.

![A wave making one turn and a wave making five turns over four units pass through the same five marked sensor readings.](figures/alias19.svg)

At each integer n the two turn counts differ by exactly n.

> 5n/4 − n/4 = n.

Even a sensor recording the whole arrow at each integer would give identical samples. This ambiguity is called aliasing.

### Move one sensor

At x = 1/2 the two turn counts are 1/8 and 5/8. The arrows point in opposite directions. One extra measurement at the right place separates these two possibilities.

The snapshot tells us what the sensors can distinguish. Predicting transmission requires a physical model of the material.

## Change the spacing

Move the sensors to the even integers. Let the slow hand make 1/4 turn per unit and the fast one 3/4 turn per unit. At position 2 the hands have traveled 1/2 and 3/2 turns. Both point left.

![A row of sensors at zero, two, four and six sees the same alternating signs for frequencies one quarter and three quarters.](figures/even19.svg)

If two frequencies differ by h, the difference in turns at the first positive sensor is 2h. Agreement requires 2h to be an integer. Is that enough to guarantee agreement everywhere?

At position 2n the difference is n times 2h, again an integer. So every multiple of 1/2 works, including negative multiples.

### The other grid

For spacing a greater than zero the same reasoning gives

> allowed frequency differences = m/a, for integer m.

Double the spacing of the sensors and the spacing of the possible frequency differences halves. This is the reciprocal geometry of Chapter 18 on a line.

Which frequencies give exactly the same arrows as frequency zero when the sensors are three units apart?

## Give the wave a direction

In the plane we choose a frequency arrow t. At a position w we turn the hand through t · w turns. We write the wave as E(t · w). Its starting value at the origin is 1.

Return to the lattice L from page 296. Take t = (1/10, 1/5), the arrow from the last exercise in Chapter 18.

> t · a = 1/2       t · b = 0.

![Lattice dots in each slanted column carry the same arrow. Neighboring columns alternate right and left.](figures/grid19.svg)

For w = ma + nb, the reading is m/2. All points with even m give 1. All points with odd m give −1. Moving by b never changes a hand.

### What if we double t?

The new arrow is (1/5, 2/5). It reads m whole turns. Every hand points right. We have met this frequency before. It was the first dual basis arrow on page 299.

On the preceding page the answer was every integer multiple of 1/3. In each example a dual lattice describes the frequencies that reproduce the starting arrow everywhere on the grid.

## Which waves agree on the grid?

Let L be a full-rank lattice. Choose two frequencies t and s. Imagine drawing both hands at every point w of L. When do the two drawings agree everywhere?

The first step uses the clock rule on page 311. At a particular point the hands agree exactly when the difference of their turn counts is an integer. Use the dot product to collect the difference.

> t · w − s · w = (t − s) · w.

Now require this to be an integer for every w in L. That is precisely the definition of the dual lattice on page 300.

> The drawings agree exactly when t − s belongs to L*.

### A second way to read the result

Take s = 0. If t belongs to L*, every arrow on the grid equals 1. Something stronger follows. Start at any point x of the plane, even between dots, and travel by a lattice move w.

> t · (x + w) = t · x + t · w.

The extra term is a whole number of turns. The wave repeats under every lattice move. Conversely, if every such move preserves the wave, start at the origin to see that t belongs to L*.

We have answered a question about agreement. What would it take for a sum of hands to vanish?

## Add the arrows at one point

Imagine several rotating hands drawn with their tails at the same point. Each has length one. Add their horizontal components and then their vertical components. This is a simple model of interference.

![Four rightward arrows placed end to end reach length four. Four successive quarter turns trace a closed square.](figures/sums19.svg)

Perfect alignment gives the largest possible length, by the triangle inequality. A closed walk gives zero. Both pictures use four arrows of exactly the same length.

### Try a harder case

Start at 1 and advance by one fifth of a turn each time. Keep five hands, including the first. Can they cancel? There is no opposite partner for the first arrow.

Instead of looking for pairs, turn the entire collection by one fifth of a turn. The second arrow replaces the first, the third replaces the second, and so on around the circle. The collection is unchanged.

What does this tell us about the direction of the sum? Try to draw a nonzero arrow that would survive that rotation.

## The sum that cannot point anywhere

Call the sum of the five arrows S. Rotating a sum gives the sum of the rotated arrows. One way to see this is to draw the arrows tip to tail and rotate the entire walk about its starting point. The endpoint rotates with it.

![Five equally spaced arrows rotate into the same set. Placed tip to tail they trace a closed pentagon.](figures/pentagon19.svg)

Our rotation merely rearranges the five arrows. Addition gives the same answer in any order. The endpoint must therefore stay put.

A rotation through one fifth of a turn about the origin moves every point of the plane except the origin. So S is zero.

### Why the plane matters

An axis in three dimensions can stay fixed under a rotation. Here all our arrows and their sum lie in one plane, even if we use them to measure positions in a space with many dimensions.

Keep the argument in mind. To prove cancellation we found a rotation that preserved the collection while moving every possible nonzero sum.

## Roots of unity

Regard an arrow as a complex number. Recall the multiplication rule from Chapter 15. Multiplying by a unit arrow rotates a second arrow through the angle of the first. The lengths stay unchanged. In turns this says

> E(s) E(t) = E(s + t).

Choose a positive integer q and write z = E(1/q). Multiplying by z makes one step around a clock with q positions. After q steps we return to 1. We write this as z^q = 1.

![The six sixth roots of unity lie at equal angular intervals. The square of the first step visits only three of them.](figures/roots19.svg)

A complex number whose qth power is 1 is called a qth root of unity. Its length must be one, since its length raised to the qth power is one. If its turn count is t, then qt must be a whole number. So the q positions on our clock give all the possibilities.

For q = 6 try stepping by two positions. We return after three steps. Will six arrows still cancel if some appear more than once?

## When a shorter cycle repeats

Take six hands, starting at 1. Step by two sixths of a turn. The turn counts, reduced by whole turns, are

> 0,   1/3,   2/3,   0,   1/3,   2/3.

There are two complete trips around a triangle. Each triangle contributes zero. The repetition matters because we must count every hand, including repeated ones.

![Six slots show two trips around a triangle, three trips between opposite points and six visits to one point.](figures/cycles19.svg)

### Which step escapes cancellation?

Three sixths gives three pairs of opposite hands. Six sixths leaves every hand at 1. The sum is then 6. What happens with eight sixths?

Removing one whole turn leaves two sixths, so we recover the first row. The outcome depends only on the remainder of the step number after division by six.

The same two outcomes occur for every positive number of slots q. We can prove this without working out the length of the shorter cycle.

## A test for divisibility

Choose a positive integer q and any integer n. Put r = E(n/q). Start at 1, turn by n/q each time, and keep exactly q arrows.

> S = 1 + r + r² + … + r^(q − 1).

For q = 1 there is just the first term. In every case r^q = E(n) = 1. Turn the entire sum by multiplying by r.

> rS = r + r² + … + r^q.

The last term is the 1 we lost at the start. Therefore rS = S, even when some arrows occur several times.

### Two possibilities

If q divides n, then r = 1. All q arrows equal 1 and S = q.

Otherwise r differs from 1. The equality (r − 1)S = 0 forces S = 0. This is the rotation argument on page 318 written as a multiplication.

Divide the sum by q and call the result F(q, n).

> F(q, n) = 1 if q divides n, and 0 otherwise.

This average is often called a roots of unity filter. It turns a question about an integer into a sum of rotations.

## Use the test to draw a lattice

On page 197 we kept the integer dots for which x + 2y was divisible by five. For each dot calculate the average

> F(5, x + 2y).

If the result is 1, mark the dot. Otherwise leave it blank. At (1, 2) the reading x + 2y is 5. The five arrows all point right. At (0, 1) the reading is 2. Five steps of two fifths return us to the start and the five arrows cancel.

![A square patch of integer points is marked in five residue classes. Keeping only class zero leaves the slanted lattice.](figures/filter19.svg)

### Where are the waves?

Let u = (1/5, 2/5) as on page 299. At the point w = (x, y) our five arrows have frequencies

> 0,   u,   2u,   3u,   4u.

Indeed the jth frequency gives j(x + 2y)/5 turns, counting from j = 0. Every frequency in the list belongs to the dual of the slanted lattice. On that lattice the waves agree. On every other integer dot their average is zero.

## Why we specified integer dots

Try the same five waves halfway between (0, 0) and (1, 0). Here x + 2y = 1/2. The turn counts are

> 0,   1/10,   2/10,   3/10,   4/10.

![Five arrows at increments of a tenth of a turn all lie on or above the horizontal axis.](figures/half19.svg)

Four arrows have positive height. The first has height zero. Their average cannot vanish. Nor can it be the rightward arrow 1.

On page 321 our final step returned to the starting arrow because n was an integer. Here the next step reaches 1/2 turn. The proof fails exactly where the picture says it should.

### Two different jobs

Chapter 18 gave a test for every point of the plane. Check that both address readings are integers. On the ordinary integer grid the second reading y already passes. That left us just one divisibility test to perform with five waves.

Before using a cancellation formula, ask which points it was proved to recognize. A drawing of a few successful cases can hide this distinction.

## Workshop • make a wave count

### 1   A misleading height

At every integer n, the hands E(n/2) and E(0) have the same height. Do they give the same arrows? Does this contradict page 316?

### 2   Move the sensors

Sensors sit at all integer multiples of 3. Give two different positive frequencies that agree there with frequency 1/6. Can you find a position where all three arrows are different?

### 3   Count the repeats

Take twelve hands, starting at 1, with a step of eight twelfths of a turn. How many distinct directions occur? How many times each? Find the sum. What happens if you keep a thirteenth hand?

### 4   Shift the dots

Change the rule on page 322. Keep the integer dots where x + 2y leaves remainder 3 upon division by 5. Write one filter that does this. On the row y = 1, find all the surviving x coordinates.

### 5   Count a whole patch

Let x and y each run from 0 through 9. How many dots survive the original filter on page 322? Give a count by rows. Then add the five waves separately over the patch. Which one supplies the total after averaging?

## Solutions • which observations agree?

### 1   A misleading height

When n is odd, E(n/2) points left and E(0) points right. Both heights are zero. The theorem on page 316 compares the whole arrows. Keeping only height throws away the horizontal component.

### 2   Move the sensors

Add 1/3 and 2/3 to the original frequency. This gives 1/2 and 5/6. At a sensor 3m the differences from the original turn count are m and 2m. Both are integers. At position 1 the turn counts 1/6, 1/2 and 5/6 give three different arrows.

### 3   Count the repeats

Eight twelfths is two thirds. The first three turns, after removing whole turns, are 0, 2/3 and 1/3. The fourth hand starts the pattern again. Each direction appears four times. The sum is zero, either by the triangle argument or because 12 does not divide 8.

The thirteenth hand is 1. Including it makes the sum 1. One extra term can spoil exact cancellation.

### 4   Shift the dots

Subtract the desired remainder before testing divisibility. The filter is F(5, x + 2y − 3). At y = 1 it tests x − 1. The surviving values are x = 1 + 5m for every integer m, including negative m.

## Solutions • why one wave survives

### 5   Count a whole patch

In each row, five consecutive x values give every remainder exactly once, since increasing x by one increases x + 2y by one. Ten values give two successes. Ten rows therefore give 20 dots.

Now change the order of addition. Instead of adding five arrows at each dot first, follow one frequency at a time across the entire patch. All these sums are finite, so rearranging them is safe.

The zero frequency gives 1 at all 100 dots. For a frequency ju with j equal to 1, 2, 3 or 4, moving right one step adds j/5 turns. Any five consecutive arrows sum to zero by page 321. Starting the row at a different phase just rotates a zero sum.

Each row has two complete groups of five. All four moving waves therefore contribute zero. Divide the combined total by five.

> (100 + 0 + 0 + 0 + 0)/5 = 20.

The same count came from inspecting individual dots and from following whole waves.

### A question to carry forward

On page 288 we gave a nonzero integer dot (x, y) weight 1/(x² + y²)². The square borders kept the total finite. What if we change the final exponent? How far can we lower it before distant dots overwhelm the sum?

This time we have infinitely many dots. We will need to justify every change in the order of addition.
