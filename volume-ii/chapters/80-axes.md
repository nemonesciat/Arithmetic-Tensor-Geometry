# Whose coordinates?

## One drawer for ever

Divide the arrow at the end of Chapter 79 by two. Its coordinates are (√3/2,1/2). Use these very numbers as the first row of a board. For the second row take (−1/2,√3/2).

![A unit vector thirty degrees above the first axis rotates to the first axis without changing its length.](figures/turn80.svg)

The first reading is one and the second is zero. The rows are perpendicular unit arrows. The determinant is one. Repeat this same change in each of n copies. The entire tensor now sits at a single address.

The old entropy was about 0.811278 bits. The new entropy is zero. We have used a perfectly reversible move. Which promise of Chapter 78 did we leave behind?

## The direction in the instructions

We kept the coordinate system fixed there. Here the first row was chosen after looking at the arrow. If our desk will always receive repetitions of that particular arrow, both parties can agree upon the move once.

Now promise to accept any unit arrow in a plane. Fix our favorite turn and announce that we will keep only the first reading. An adversary sends the second row as an upright arrow. Its retained reading is zero.

![Two experiments with the same instrument.](figures/ledger80x2.svg)

| Input | First reading | Second reading |
| --- | --- | --- |
| First row upright | 1 | 0 |
| Second row upright | 0 | 1 |

Even if we may choose which reading to keep, a unit arrow halfway between the two rows loses half its squared length. A change that saves everything for one source may be a bad choice for another.

Can we measure the disagreement between two sources by an angle?

## Put a probability on paper

Take any finite distribution p. Draw the arrow a with coordinates √p_i. Since the shares sum to one, a has length one. Every such distribution gives exactly one unit arrow in the nonnegative part of the sphere.

For a second distribution q draw b. Their dot product is

> c = sum of √p_i √q_i.

![The two reversed shares three quarters and one quarter give arrows thirty degrees apart in the first quadrant.](figures/arc80.svg)

For the reversed shares (3/4,1/4) and (1/4,3/4) we get √3/2. The first arrow makes thirty degrees with the horizontal. The other makes sixty.

By Cauchy’s inequality c is at most one, with equality only for identical distributions. Since each term is nonnegative, zero means they have no occupied address in common.

## Wait for a right angle

Repeat each experiment n times. Taking the square root of a product gives the product of the positive square roots. The new arrows are the tensor powers of a and b. Their dot product factors.

### Result 80.1    The angle of repeated observations

> cos θ_n = c^n.

![Repeated reversed shares. The dot product falls to zero.](figures/ledger80x4.svg)

| Copies | Cosine | Squared cosine |
| --- | --- | --- |
| 1 | 0.866025 | 0.750000 |
| 2 | 0.750000 | 0.562500 |
| 4 | 0.562500 | 0.316406 |
| 16 | 0.100113 | 0.010023 |

Every pair of distinct fixed distributions approaches a right angle in this representation. This is a statement about a sequence of larger rooms. Within any one room a common orthogonal turn preserves the angle.

What would a visitor who sees just one long address be able to do with this right angle?

## Guess which desk sent it

Choose either desk with probability one half. Draw a word from the chosen distribution. At the observed word compare the two shares P and Q and choose the larger, breaking ties either way.

The error contribution of that word, including the chance of picking its source, is half the smaller share. No other decision at that word does better. For nonnegative numbers the smaller is at most the geometric mean.

> Best average error = (sum of min(P,Q))/2 ≤ c^n/2.

For one visit to the reversed desks the error is one quarter. The angle gives an upper bound of about 0.433. It need not be exact. But at sixteen visits the upper bound itself is close to five percent.

The same product which made two arrows perpendicular has furnished a decision rule with vanishing error. We have used only the shares. What did the square roots forget?

## Two different sorts of arrow

Put the scores (1,1)/√2 and (1,−1)/√2 on two boards. They are perpendicular. Square them and the resulting distributions agree at every address. Their positive square-root arrows coincide.

![The signed arrows are perpendicular. Their positive square-root representatives lie on the same ray.](figures/sign80.svg)

Thus a device that reports only squared coordinates cannot distinguish these inputs even in a million repetitions. A different device can separate them in one visit. Use the original two arrows as the two rows of an orthogonal board.

The phrase “how distinguishable” requires the specification of a measurement. And we have so far allowed one observer to handle the entire arrow. Suppose a second observer controls a different switch. Can they still make the whole drawing fit into one drawer?

## An angle we can count

Let the two desks send unit arrows (1,0) and (4/5,3/5). Ask how much of the second message lies along the first. Repeat the experiment with the same desk supplying every visit.

The only word the first desk can send is the unbroken string of first letters. The second desk sends amplitude (4/5)^n there. Everything else stands perpendicular to the first message.

![The projection and the retained square fall at different rates.](figures/trial1461.svg)

| Visits | 1 | 2 | 5 | 10 |
| --- | --- | --- | --- | --- |
| Cosine | 0.800 | 0.640 | 0.328 | 0.107 |
| Squared share | 0.640 | 0.410 | 0.107 | 0.012 |

By five visits the projection is about a third. By ten the projection itself equals the old squared share at five. How much more repetition would put the squared share below one hundredth?

Ten just misses. Multiply once more by 16/25 and we are below. A question about a very wide board has been answered by watching a single address.

Turn both original arrows by the same angle. The privileged address disappears. Why can we still trust every number in the table?

## Workshop    /    Two nearby desks

### 1    The opening turn

Apply the opening board to (1/2,√3/2). Compute the shares of the result. What happened to the smaller coordinate?

### 2    Twenty visits

For the two reversed desks find the least n for which the bound of [page 1475 (Chapter 80)](80-axes.md) guarantees error at most one percent.

### 3    Chord and overlap

Prove that half the squared chord between the two positive square-root arrows is 1 − c. Compute it for (1,0) and (1/2,1/2).

### 4    The wrong direction

Two desks have shares (1,0) and (3/4,1/4). Compute the exact average decision error for n visits and compare its exponent with the angle bound.

## Workshop    /    A small departure

### 5    A moving partner

Compare equal halves with (1/2 + t,1/2 − t). Find the limit of (1 − c)/t² as t tends to zero. Compare the interlude after Chapter 68 in natural units.

### 6    A changing experiment

Let t = a/√n in problem 5 for fixed a. Find the limiting overlap of n copies. Why does the right angle conclusion need care?

### 7    No solution printed    /    A shared shelf

Two unit arrows a,b have nonnegative dot product c. Show that the greatest possible smaller squared projection onto a common line is (1 + c)/2. Try their sum.

### 8    Investigation    /    Several observers

Make three probability distributions on three letters. Can every symmetric three by three board of proposed overlaps between zero and one with unit diagonal be realized? Look first for an impossible triangle.

## Worked solutions    /    Two nearby desks

### 1    The opening turn

The readings are √3/2 and 1/2. We have turned sixty degrees into thirty. The smaller magnitude remains one half but has moved to the other address. In this case the entropy is unchanged.

### 2    Twenty visits

Require (√3/2)^n ≤ 1/50. Taking logarithms gives n at least log 50 divided by log(2/√3), about 27.20. The first sufficient integer is 28. Twenty visits are insufficient for this particular guarantee.

### 3    Chord and overlap

Expand the squared difference. It is 1 + 1 − 2c. For the given pair c = 1/√2, giving 1 − 1/√2.

### 4    The wrong direction

The second letter identifies the second desk immediately. At the all-first word the first desk is more likely. The only errors therefore come from the second desk producing that word. Error equals (3/4)^n / 2. The angle bound gives (√3/2)^n / 2. The exact exponential decay rate is twice the rate in the bound.

## Worked solutions    /    A small departure

### 5    A moving partner

Here c is half the sum of √(1 + 2t) and √(1 − 2t). Squaring gives c² = (1 + √(1 − 4t²))/2. Rationalize the numerator in 1 − c² and then divide by 1 + c.

We obtain (1 − c)/t² = 2/[(1 + √(1 − 4t²))(1 + c)]. The limit is one half. Relative entropy in the interlude began with 2t². These two local costs differ by a factor of four to leading order.

### 6    A changing experiment

For large n both shares are positive. The preceding limit gives n(1 − c) tending to a²/2. Since the natural logarithm of c divided by c − 1 tends to one, n times that logarithm tends to −a²/2. Thus the overlap tends to exp(−a²/2), including one when a = 0.

We brought the desks closer as we repeated the test. Their growing similarity can keep pace with the increasing number of observations.

## The hand that turns the paper

If one observer owns every coordinate, the first row can be made to point along the message. Two observers with separate switches may have no such row available. Their joint first row has to be a product of two arrows.

Take a square with a one at each end of its main diagonal. Where would the two observers have to stand to collect both ones in a single reading?

### Notes and sources    /    Classical

The overlap of the positive square-root arrows is the Bhattacharyya coefficient. With the convention of problem 3 the half squared chord is squared Hellinger distance. The equal-prior decision argument proves the bound we used without assumptions on zero probabilities.

In Chapter 70 we folded a list of four entries into a square. Fold this list. What restriction have we just put on our hands?
