# What a fourth power remembers

## Put the eight units in motion

Give the old board its two independent dials. Let z and w go once round their circles and average over every pair of angles, using one full turn as unit measure on each.

> F = 1 + 2z + z² + w − z²w.

The mean of the squared magnitude is eight. We could have scattered the same five lit lamps over a much larger board and heard the same answer.

Ask instead for the mean of the fourth power of the magnitude. Before turning a dial, can we predict it?

![The squared board has three rows with square bills 70, 40 and 6.](figures/bill92.svg)

## Square first

For a complex reading u, the fourth power of its magnitude is the squared magnitude of u². Use the old measurement on a new board.

Multiply F² by its complex conjugate. A term from address (a,b) meeting one from (c,d) contributes a constant times z^(a−c) w^(b−d). The average of a nonzero integer power of one dial is zero. If either exponent differs, the meeting vanishes.

Only the squares of the magnitudes on the new board survive.

> mean of |F|⁴ = 70 + 40 + 6 = 116.

The square of the old second mean was 64. The mean square departure of |F|² from eight is therefore 116 − 64 = 52. We have measured a fluctuation without watching it happen.

## Tie all hands to a clock

For a finite list a(n) let

> D(t) = sum of a(n) exp(−it log n).

As time runs, the prime dials turn together at different speeds. They cannot choose their angles independently. Can their single journey still give the right answer?

Square D. The waves at j and k combine to the wave at jk because logarithms add. Thus D² has coefficient c(m) at m given by the drawer sum on [page 1588 (Chapter 89)](89-dials.md).

In the squared magnitude of D², two different drawers m and l leave a rotating factor exp(it log(l/m)). Integrating gives an endpoint difference of two unit arrows divided by i log(l/m). Divide again by T for the mean over 0 to T. Each distinct pair therefore fades.

## What the clock keeps

There are only finitely many pairs for this experiment. We can wait long enough for all the unequal ones. Each equal pair stays at one.

### Result 92.1    The fourth mean on the clock

> limiting mean of |D|⁴ = sum over m of |c(m)|².

Opening the drawers gives another description. Choose four addresses j,k,l,m with jk = lm. Multiply the coefficients of the first pair by the conjugates of the coefficients of the second. Sum over all such ordered quadruples.

With one lamp of score one at each integer through N we get E_N. Thus the limiting fourth mean has order N² log N. The second mean is N. Its square misses an entire logarithm.

We have taken a limit in time for each fixed N. We have yet to give a clock setting that works for a growing shelf.

![With only lamps one and two the fourth power has mean six.](figures/time92.svg)

## A clock with only two lamps

Start lamps one and two together, with score one each. Put u = t log 2. Their sum has squared magnitude 2 + 2 cos u. Square once more and replace twice the squared cosine by one plus the cosine of twice the angle.

> |D(t)|⁴ = 6 + 8 cos u + 2 cos(2u).

The drawers at one, two and four carry 1, 2 and 1. We recognize the six before the clock has completed a single turn.

![Direct time averages from zero separate the permanent six from the changing terms.](figures/trial1585.svg)

| Stop at u | π/2 | π | 2π |
| --- | --- | --- | --- |
| Last reading | 4 | 0 | 16 |
| Average | 6 + 16/π | 6 | 6 |

During the first quarter turn the average of cos u is 2/π. The second cosine already averages to zero. At half a turn both have averaged to zero although the lamps are now pointing in opposite directions.

Move the starting time. A half turn from π/2 to 3π/2 keeps the second cancellation but reverses the sign of the first cosine throughout the interval. Its average is −2/π. A full turn still works wherever we begin.

Add a lamp at three. A common whole turn would force a positive power of two to equal a positive power of three. How did the proof avoid having to find one?

## Workshop

### 1    One moving lamp

Find the second and fourth means for 3 exp(−it log 7).

### 2    Two lamps

Use the products of 1 and 2 with unit readings to find the fourth mean.

### 3    A complex score

Replace the second score by i. What is the fourth mean now?

### 4    Three lamps

Compare the fourth means at 1, 2, 3 and at 1, 2, 4 with all scores one.

## Workshop    /    A longer look

### 5    The variance

Let the second and fourth means of a finite polynomial be U and V. Show that V − U² is nonnegative. Can it vanish with two or more nonzero coefficients?

### 6    Another power

For unit scores on 1 and 2 compute the sixth mean. Interpret the answer using six integer addresses.

### 7    No solution printed    /    A disappearing sign

Change the sign of the lamp at 4 on the shelf 1, 2, 4. Predict the new fourth mean. Why did the two-lamp phase change in Problem 3 behave differently?

### 8    Investigation    /    Many dials

Prove for any finite list that independent prime dials give the same even moments as the long clock average. Identify the step that uses unique factorization.

## Worked solutions

### 1    One moving lamp

The magnitude is always three. The two means are 9 and 81.

### 2    Two lamps

The drawers at 1, 2, 4 give 1, 2, 1. Their squares total six.

### 3    A complex score

The drawers give 1, 2i, −1. Their squared magnitudes still give six.

### 4    Three lamps

The first shelf gives 15. The second has counts 1, 2, 3, 2, 1 and gives 19. Both second means are three.

## Worked solutions    /    A longer look

### 5    The variance

Average the square of the squared magnitude minus U, taking the difference before squaring. With at least two lamps the ratio of largest to smallest occupied address occurs just once at its extreme. Its coefficient in the centered function is nonzero. Group equal ratios and average the squared magnitude. That coefficient alone gives a positive contribution.

### 6    Another power

Cube the polynomial. Its readings are 1, 3, 3, 1, giving 20. Each square counts two ordered triples with equal product. The power of two counts the number of second letters in each triple.

### Find the mixed term

For 7. At four, the orders (1,4) and (4,1) meet (2,2). Compare the magnitudes of 2 + 1 and −2 + 1. At every other product the change is at most a common sign.

For 8. Raise the finite polynomial to the required half power first. Ask when two products have the same prime address, then ask when their logarithms agree.

## Two ways to forget

An independent average erases an unequal pair as soon as we finish a full turn of one disagreeing dial. A single clock only approaches that erasure. Two almost equal products may continue to sound together long after the separate dials would have finished the experiment.

### Notes and sources    /    Classical

Chapter 44 of Volume I proved the second mean by integrating individual waves. The fourth mean here is that same finite theorem applied to a square. No statement about an infinite series on the critical line follows by this argument.

How close together can two distinct product frequencies come?
