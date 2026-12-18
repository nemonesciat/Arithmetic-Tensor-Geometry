# A return to the mirror

## Four strips and four lamps

Lay the four strips of wood on the table again. Pin their corners and give each strip length one. Leave the bottom strip pointing east. Let the left side turn through an angle θ from the eastward direction. Write q for its tip as a complex number of magnitude one.

The four corners of the frame are 0, 1, q and 1 + q. Cover the frame. Leave a listener four lamps at the following addresses.

![The leaning frame and its four lamp scores. Only the lamp at six turns with the moving side.](figures/hinge97.svg)

> a(1) = 1,    a(2) = 1,    a(3) = 1,    a(6) = q.

Can the listener tell when we have made a square?

## A measurement that still misses

Let the clock read the polynomial with those four scores. The limiting second mean is four whatever we do to the frame. The four lengths told us just as much on the first page of Volume I.

The lifted polynomial is 1 + z + w + qzw. Suppose we could write it as a product of one strip for z and one strip for w. The opposite corner products of the coefficient board would agree. They are q and 1. Thus separation requires q = 1. At q = 1 the factors are 1 + z and 1 + w.

The frame has folded flat in that position. Fold it flat the other way. The area is still zero, yet q = −1 and the board has rank two. Even the area cannot decide this question.

## A meeting at six

Multiply the board by itself. Only one of the nine resulting positions receives contributions from two different unordered pairs of original lamps. Which one?

![Nine product addresses. The center at six receives the two orders of 1 times 6 and of 2 times 3.](figures/meet97.svg)

At six the four readings add to 2q + 2. The four corners of the new board have magnitude one. Each of the other four outside positions has magnitude two. Call the limiting fourth mean V.

> V = 4 + 16 + 4|1 + q|².

There on the right lies the very diagonal we covered. Its squared length is (V − 20)/4. The listener has measured a length with four moving lamps.

## Find the square

### Result 97.1    A conservation law for the two diagonals

The other diagonal joins 1 to q. The parallelogram identity gives the sum of the two diagonal squares as four. Hence

> V + 4|1 − q|² = 36.

The second term uses the squared magnitude of the determinant of our original coefficient board. A large fourth mean leaves less room for that determinant.

When V = 28 the two diagonals have equal squares. Expanding them shows that the real part of q vanishes. The frame is square. The two possible values i and −i put it on opposite sides of the bottom strip.

The loudest fourth mean, 36, belongs to the completely separable board. The square stands halfway between the two extremes. Why did the largest area fail to make the largest sound?

## Can the listener tell which way?

Reflect the frame across the bottom strip. Replace q by its conjugate. Every coefficient of every positive integer power of the lifted polynomial is conjugated too. Its squared magnitude stays fixed.

Consequently all the limiting even means agree for the two frames. We could give the listener an unlimited choice among these measurements and still hide the orientation.

Offer one more lamp, a reference at six with known score i. It adds to the old score there. The new second mean is

> 3 + |q + i|² = 5 + 2 Im(q).

The reflection has changed the answer unless the frame was flat. The visitor needed a direction against which to compare a direction. We had been supplying lengths.

![The two frames have the same diagonal but opposite signed heights.](figures/mirror97.svg)

## Rebuild the frame from two readings

Fold the frame out of sight. The first instrument reports a fourth mean of 148/5. After the reference lamp is added, the second instrument reports a second mean of 33/5.

From the first report the missing diagonal has square (36 − 148/5)/4 = 8/5. Since |q| = 1, the same square is 2 − 2 Re(q). The horizontal position is 1/5. Can both instruments be telling the truth?

![One report passes its own range test but the two reports disagree.](figures/trial1633.svg)

| Fourth mean | Real part | Imaginary part | Squared radius |
| --- | --- | --- | --- |
| 148/5 | 0.2 | 0.8 | 0.68 |
| 164/5 | 0.6 | 0.8 | 1 |

The second report puts the height at (33/5 − 5)/2 = 4/5. A stick reaching (1/5,4/5) is too short. Each reading was possible by itself. Together they accuse the instruments.

Check the first dial again. It reads 164/5. Now the missing diagonal has square 4/5. The tip is (3/5,4/5). The old right triangle has returned, with the sign of its height supplied by the extra lamp.

Could we have detected the first error if we had asked only for the fourth mean? Give the tip both possible heights at horizontal position 1/5.

## Two mirrors

One mirror reverses the frame and leaves all these even means unchanged. Another appeared when the reciprocal lattice exchanged a long scale with a short one in Volume I. Both mirrors ask us to specify what we have reflected.

For a final test put two independent column arrows u and v in an oriented plane. Give them oriented area one. Let J be a positive quarter turn. Then −Jv has readings 1 and 0 against u and v. The arrow Ju has readings 0 and 1.

So the reciprocal lattice is the quarter turn of the original lattice. The two new generators are the old rotated ones, exchanged with one sign reversed. Their squared lengths, counted over all integer combinations, form the same list.

This assertion holds even for a very long thin frame of area one. Equality of the lists leaves us free to move the hinge.

## A final test of the reflection

For a lattice L of area one in the plane, add exp(−πt times the squared length) over all its points, including the origin. Call the answer Θ(t). The Gaussian exchange proved in the closing workshop of Volume I gives

> Θ(t) = Θ(1/t)/t.

It applies here because the reciprocal list agrees with the original one. Put t = exp(u) and multiply by exp(u/2). The new reading is even in u. Its values at u and −u agree, however far the hinge has moved, provided we restore unit area.

For the unit square the two integer sums separate. After a shear a mixed term can prevent separation in the chosen coordinates. The mirror survives. Can we find a quantity that sees the shear while the mirror remains intact?

## Workshop

### 1    The first diagonal

The fourth mean is 32. Find both squared diagonal lengths and the real part of the moving tip.

### 2    The area

Recover the unsigned area of this frame. Which sign has the measurement lost?

### 3    The hidden determinant

Compute the determinant magnitude from V = 24. Can the two strips separate?

### 4    The reference

With V = 28, the new second mean after adding the reference is three. Which way does the frame point?

## Workshop    /    A longer look

### 5    A laboratory check

A listener reports fourth mean V and reference mean W. Find one equation testing whether the pair can come from our ideal frame. Prove sufficiency as well as necessity.

### 6    A shear that can be heard

Compare the square lattice with the lattice generated by (1,0) and (1/2,1). Count the points of squared length one. Why does the reciprocal mirror survive this difference?

### 7    Solution in the Part X guide    /    A slower echo

Use the two counts in Problem 6 to distinguish the Gaussian sums for large t. Give a bound on the remaining terms after removing the origin and the shortest arrows.

### 8    Investigation    /    An exchange rate

Take the two boards with q = 1 and q = −1. Which can be obtained from the other by separate linear maps on the two slots? How many copies change the answer? State which maps you allow.

## Worked solutions

### 1    The first diagonal

The first square is (32 − 20)/4 = 3. The other is one. Since the first is 2 + 2 Re(q), the real part is one half.

### 2    The area

The squared height is 1 − 1/4 = 3/4. The area is √3/2. Reflection reverses the signed height while preserving both diagonals.

### 3    The hidden determinant

Its square is (36 − 24)/4 = 3. The determinant is nonzero, so the board cannot separate.

### 4    The reference

The imaginary part is (3 − 5)/2 = −1. Thus q = −i. The frame lies below the bottom side.

## Worked solutions    /    A longer look

### 5    A laboratory check

The real part is (V − 28)/8 and the imaginary part is (W − 5)/2. The sum of their squares must be one. Conversely if this holds, these two numbers define a unit tip q and substitution gives both reported means. The possible reports lie on an ellipse. In particular V alone lies from 20 through 36.

### 6    A shear that can be heard

For the second lattice the square is (m + n/2)² + n². At n = 0 the choices are m = 1 and −1. At n = 1 or −1 a half integer cannot vanish. Larger absolute n already costs too much. There are two points against four for the square. Both determinants are one. The reciprocal exchange relates each lattice to itself and does not equate different lattices.

### One last pair of tests

For 7. Remove the origin and the shortest arrows. For the remaining squared lengths r, factor exp(−πt) out of each term. At t at least one the remaining terms are bounded by the summable list exp(−π(r − 1)). Separate a finite head from its tail.

For 8. Use the rank of the two by two board. Separate linear maps can erase a direction. A reversible move cannot. On taking copies, compare the ranks of the grouped boards before making a promise to the other visitor.

## The frame on the table

Open the cover. The frame has been standing there throughout the experiment. We measured a diagonal without once laying the ruler across it. We could even tell which side faced the window, once we had agreed on the direction of the last lamp.

Now hand the listener the whole apparatus. Give a second person a different board. Let them agree on what each may do at a single wire. Offer the first person a hundred copies of the frame and ask for a hundred copies of the other board.

If the bargain fails, would a thousand copies help? If it succeeds, can the second person offer the same bargain in return?

### Notes and sources    /    Project argument, unrefereed

The four-lamp reconstruction is a project argument, unrefereed.

The hinge opens Volume I. Its reciprocal calculation closes the workshop in Chapter 45 of that volume. The four lamp experiment uses the finite fourth mean on [page 1621 (Chapter 92)](92-fourth.md). Test the proposed bargain against Result 85.3 on [page 1548 (Chapter 85)](85-rate.md). Which reading gives the tightest limit?

Leave the frame with the two visitors. They will need to decide what one copy is worth.
