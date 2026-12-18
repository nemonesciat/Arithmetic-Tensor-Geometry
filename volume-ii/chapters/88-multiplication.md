# What multiplication does to length

## A forbidden diagonal

Draw a square of four lamps. Light the two off the main diagonal equally and leave the others dark. The middle drawer in Chapter 86 has attained its ceiling.

![The two off-diagonal lamps cannot be the whole support of a product board.](figures/corners88.svg)

Now promise that each lamp receives the product of a row reading and a column reading. To light both lamps we need both rows and both columns. That lights the entire square.

We were free to put a single tree on a diagonal on [page 1548 (Chapter 85)](85-rate.md). Two independent hands have stopped us again. How close to the ceiling can they come?

## The best two hands can do

Keep the letters a, b and c, d from Chapter 86. The original bill E is (a² + b²)(c² + d²). The three reported squares give E + 2abcd.

Both (a − b)² and (a + b)² are nonnegative. Hence twice the magnitude of ab is at most a² + b². Apply the same argument to c and d.

### Result 88.1    Sharp bounds for two hands

> E/2 ≤ F ≤ 3E/2.

The bills two and six on the opening page of this part were the two extreme cases for E = 4. Our first experiment had already found the sharp answers.

At either extreme for a nonzero product the two entries in each hand agree in magnitude. The relative signs decide which extreme we reach.

![With the first hand at forty-five degrees the bill oscillates twice in one turn.](figures/swing88.svg)

## A dial for each hand

Keep both hands at unit length. Let the first point at angle u and the second at angle v. Their entries are cosine and sine. The old bill stays at one. The change in the bill is twice the product of the four entries.

> F − 1 = sin(2u) sin(2v) / 2.

Stop the first hand halfway between its axes. Turn the second by eighths of a circle. Before calculating, predict how many times the bill will be exactly one.

![The same unit inputs give a crest and a trough during a half turn.](figures/trial1546.svg)

| Second angle | 0° | 45° | 90° | 135° | 180° |
| --- | --- | --- | --- | --- | --- |
| Bill | 1 | 1.5 | 1 | 0.5 | 1 |

At a quarter turn one entry is zero. The clerk has two slips in the middle drawer, but one is blank. At three eighths the two middle readings cancel. Even then the outer readings must pay half the original bill.

Now let the first hand lie on an axis. Turn the other through a whole circle. The meter stays fixed. The filing rule has not changed. We have removed the only possible meeting by our choice of input.

## Move the second row

Write a list b on a strip and slide it one space to the right for every new entry of a. Fill missing positions with zeros. Multiply each shifted copy by the corresponding entry of a. Add down the columns.

> c_k = sum over i of a_i b_(k−i).

A negative address or one beyond the end of b contributes zero. This rule is called convolution. Our two hands have multiplied polynomials by sliding a strip.

A shift preserves Euclidean length. The triangle inequality gives

> ‖c‖ ≤ (sum of magnitudes of a_i) ‖b‖.

If a has r occupied positions, Cauchy–Schwarz bounds the first factor by √r ‖a‖. We can exchange the two hands. The shorter support supplies the smaller ceiling.

## When the ceiling comes close

Take a strip of r ones and another of s ones with s at least r. The sums climb from one to r, stay at r for s − r + 1 places including the first r, then descend to one.

![The sums of a strip of three ones and a strip of eight ones.](figures/ramp88.svg)

Their squares total (s − r + 1)r² plus twice the sum of the squares from 1 through r − 1. The original bill is rs. Hold r fixed and let s grow. The quotient approaches r.

Two hands missed the ceiling by a quarter on our little square. The same obstruction at the ends can become negligible on a long board. We must say which dimensions are growing.

## Workshop

### 1    Two hands

Take (1,2) and (2,−1). Find E, F and their ratio.

### 2    One delay

Slide (2,1,−1) against (1,−1). List all four outputs.

### 3    A plateau

For r = 3 and s = 8 find the exact ratio.

### 4    A gap in the strip

Does inserting a hundred zeros between two ones change the bound from the triangle inequality?

## Workshop    /    A longer look

### 5    An almost silent product

Take a strip (1,−1) and s ones. Explain why the lower estimate for two hands of length two cannot hold with the same constant for arbitrary lengths.

### 6    Two growing sides

Set r = s. Show that the gain divided by r tends to 2/3. You may sum consecutive cubes by differences to obtain the sum of squares.

### 7    No solution printed    /    A circle of positions

Wrap the long strip on a wheel so the shifts are cyclic. Can a nonzero pair now have zero product? Find a pair attaining the upper ceiling.

### 8    Investigation    /    A phase choice

For complex entries of prescribed magnitudes, prove that replacing all entries by their magnitudes maximizes the output bill. Find other choices attaining the same answer.

## Worked solutions

### 1    Two hands

E = 25. The drawers read 2, 3, −2. Thus F = 17, giving 17/25.

### 2    One delay

Subtract the delayed strip from the first strip. The result is 2, −1, −2, 1. The squares give 10.

### 3    A plateau

The six threes give 54. The two ramps give 10. Divide 64 by 24 to get 8/3.

### 4    A gap in the strip

There are still two unit shifts to add. The squared gain is at most two. If the shifted copies are disjoint, the squared gain is exactly one.

## Worked solutions    /    A longer look

### 5    An almost silent product

Only the first and last entries survive. Their squares give 2, whereas E = 2s. The quotient 1/s can be arbitrarily small. The product remains nonzero because its first coefficient is one.

### 6    Two growing sides

The square bill is r² + 2(r − 1)r(2r − 1)/6 = (2r³ + r)/3. Divide by r³. The extra term 1/(3r²) vanishes. The formula for the sum of squares follows by adding (j + 1)³ − j³ = 3j² + 3j + 1 and using the triangular sum.

### Before adding down the columns

For 7. On the wheel, a constant strip is unchanged by one step. What does subtraction of the one-step shift do to it? Addition of several copies gives the other extreme.

For 8. For each drawer draw its contributions tip to tail. When are all the arrows pointing the same way? Try turning entry j in each of the two strips through j times one fixed angle.

## An integer comes back

The drawers of polynomial multiplication are labeled by sums. In Volume I a prime had a dial of its own. Two turns of the dial for 2 and one of the dial for 3 described the integer 12.

If we multiply the two integers 12 and 18, the two hands add their counts of twos and add their counts of threes. Each strip has become a board. The rule for a slide is unchanged in each direction.

### Notes and sources    /    Derived here

The strip bound is the finite case of Young’s convolution inequality with one sum of magnitudes and one Euclidean norm. Chapter 54 uses a wheel. Here we have left the ends of the strip apart.

What number should we write on the drawer when all the prime counts have been added?
