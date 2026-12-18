# Where should the fifth visitor stand?

## One more ticket

On [page 1280 (Chapter 65)](65-net.md) a square turned through half a right angle. We lost the use of a lamp. A fifth visitor has offered to help. Give her the best seat we have, right in the center.

To keep the addresses integral, draw the square two units wide. Send each pin (x,y) to (x − y,x + y). This turns the paper and stretches every distance by √2. The lamps stay at the desk.

![The center follows the turn to the intersection of the two diagonals.](figures/center66.svg)

Each visitor still reports a + bx + cy + dxy. Before we light the lamps, which address will the fifth visitor have after the turn?

## The best view in the house

She starts at (1,1) and arrives at (0,2). Try the message x(y − 2). For the five visitors in order we find

![Every visitor misses the message.](figures/ledger66x2.svg)

| Pin | Before | After | x(y − 2) |
| --- | --- | --- | --- |
| A | (0, 0) | (0, 0) | 0 |
| B | (2, 0) | (2, 2) | 0 |
| C | (0, 2) | (−2, 2) | 0 |
| D | (2, 2) | (0, 4) | 0 |
| E | (1, 1) | (0, 2) | 0 |

The center belongs to both lines on which the message vanishes. We chose a seat where two different reasons for missing it agree.

Try the midpoint of the bottom edge instead. The visitor begins at (1,0). At (1,1) after the turn she reports minus one. Have we recovered every message, or merely caught this one?

## What the first three already know

Suppose the first three turned corners report zero. At A the constant a vanishes. At B and C the two equations left are

> 2b + 2c + 4d = 0,     −2b + 2c − 4d = 0.

Add them. Over the rationals we have c = 0. Then b = −2d. Every message invisible to these three is a multiple of the one we just tried.

![Two crossing lines contain all four turned corners. The new visitor lies off both.](figures/lines66.svg)

D gives us no further condition. At the new E the value is −d. If this too is zero, all four scores vanish. Subtract any two proposed messages with the same reports. Our argument proves that they agree.

Keep the midpoint. We have bought five answers to four questions. Which answer did we buy twice?

## A relation moves

Use A through E for the numerical reports. Before the turn, a walk from A to B keeps y at zero. The message along that edge is linear. At its midpoint we have

> A + B − 2E = 0.

After the turn add the reports at B and C. The horizontal terms cancel and so do the mixed terms. Their sum is 2a + 4c. We can obtain this another way.

> A − B − C + D = 0.

![The five coefficients before and after the turn, with a zero in the new fifth position.](figures/relation66.svg)

The fifth visitor has disappeared from the second relation. That is precisely why she must stay. If the relation involved her with a nonzero coefficient, the other four reports would determine hers.

What can we read from the length of a relation?

## Five ways to leave somebody out

Write one row (1,x,y,xy) on a board M for each pin. Strike one row at a time and take the determinant of the four left, keeping the order. Attach alternating signs beginning with plus.

![Signed minors for the bottom midpoint arrangement.](figures/ledger66x5.svg)

| Omitted | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Before | −8 | −8 | 0 | 0 | 16 |
| After | 8 | −8 | −8 | 8 | 0 |

Check the last entry before the turn. The mixed difference on [page 1275 (Chapter 65)](65-net.md) gives the square of the area, sixteen. After the turn check the entry at D. On rows A,B,C,E replace xy by xy − 2x. Only E contributes, with value −1. The other three rows give determinant eight on 1,x,y. Apply the alternating sign at D.

Why should all five entries line up with our two short equations? Append any one column of M to M. The square determinant is zero. Expand along the repeated column. The list we made is perpendicular to it.

## Two ways of reading the list

The four columns are independent. In five dimensions their common perpendicular is a line. Divide each list by the greatest common divisor of its entries. Up to sign the two primitive arrows are precisely those on [page 1289 (Chapter 66)](66-fifth.md).

![The same divisor and two different heights.](figures/ledger66x6.svg)

| Reading | Before | After |
| --- | --- | --- |
| Common divisor | 8 | 8 |
| Primitive squared length | 6 | 4 |
| Sum of squared minors | 384 | 256 |

Chapter 60 tells us to take the square root of the last line for the volume of the four columns. Chapter 8 tells us that the height of the missing line equals the height of the four-dimensional space of possible reports.

> 8√6 = 8 · √6,        16 = 8 · 2.

There are two prices here. Why did an eight appear in both experiments? Is it possible that the prime inspectors heard exactly the same thing?

## Ask the smaller minors

A unit entry gives the first divisor. In either drawing the rows A and E on the first two lamps have determinant one. At two there are only two different rows after reduction, so every three-row minor is even.

Before the turn take A,E,C on 1,x,y. The determinant is two. After the turn take A,E,B on 1,x,xy. The determinant is two again.

![The successive divisors and their quotients in both drawings.](figures/ledger66x7.svg)

| Order | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Minor gcd | 1 | 1 | 2 | 8 |
| Smith factor | 1 | 1 | 2 | 4 |

The prime inspectors received identical Smith lists. They can count all the congruences in Smith coordinates. They cannot tell us the ordinary length of the perpendicular relation.

We included a stretch in our turn. A pure turn gives the same rank test, since the stretch simply rescales the last three columns. The integer bills here belong to the displayed integral drawings.

## Eight missing tickets

Imagine all the integer lists satisfying the one primitive relation. Do they all come from integer scores? In Smith coordinates the possible rational reports occupy the first four positions. The fifth is zero.

![Inside the allowed integer grid, steps of two and four leave eight residue classes.](figures/cells66.svg)

For integer scores the first two entries are free. The third must be even and the fourth a multiple of four. The eight pairs of remainders tell us which translate of the image lattice we occupy. Exactly one pair belongs to the image itself.

### Result 66.1    One missing direction

For five integral reports on four independent columns, the four-volume is the index in the lattice of admissible integer reports times the length of the primitive relation. The determinant expansion on [page 1290 (Chapter 66)](66-fifth.md) and the Smith count prove it.

What if there are two relations? Which length will take the place of this one?

## Workshop    /    The fifth seat

### 1    A seat at random

A visitor starts at (u,v). Find the value of the hidden message after the integral turn. Which two lines in the original square provide useless seats?

### 2    Which corner can go?

For the midpoint experiment list every visitor who can be sent home without spoiling recovery over the rationals. Do this before and after the turn.

### 3    Wrong by one

After the turn one visitor adds one to a report. Which mistakes will be detected by the relation alone? Can we always identify the visitor?

### 4    One actual ticket

Before the turn try (0,0,0,1,0) in the order A through E. Does the list pass the relation? Find its rational scores. What is the smallest positive multiple coming from integer scores?

## Workshop    /    Measure the disagreement

### 5    The shortest repair

Before the turn the relation A + B − 2E reads six. Over the reals find the correction of least squared length to the five reports. Why does the answer involve the number six twice?

### 6    A corner twice

Place E at A before the turn. Compute the primitive relation, index and column volume. Would you trust a large column volume by itself to predict whether E will be useful after turning?

### 7    No solution printed    /    A longer edge

Make the side length 2h for a positive integer h. Keep E at the bottom midpoint. Find the Smith factors in both drawings as functions of h.

### 8    Worked return    /    A spare ticket

Can one extra visitor inside a square guarantee recovery through every angle of rotation? Keep the desk fixed and allow real addresses. Start by finding all angles at which the four old corners fail.

## Worked solutions    /    The fifth seat

### 1    A seat at random

The two coordinates become u − v and u + v. The report is (u − v)(u + v − 2). Both diagonals of the original square are forbidden. Every other point catches the missing multiple.

### 2    Which corner can go?

Exactly the positions with nonzero signed minor can go. Before the turn these are A,B,E. Afterwards they are A,B,C,D. In particular a redundant visitor can become indispensable.

### 3    Wrong by one

A or D increases the reading by one. B or C decreases it by one. E changes nothing. The sign narrows the field but cannot distinguish the two members of a pair. A false report at E is consistent with a different message.

### 4    One actual ticket

The first relation vanishes. The first three corners force a,b,c to vanish. At D we need 4d = 1. Thus d = 1/4. The smallest multiplier is four. Passing the linear test did not supply the missing divisibility.

## Worked solutions    /    Measure the disagreement

### 5    The shortest repair

Write z = (1,1,0,0,−2). Its squared length is six. A correction h must have inner product −6 with z. Its component along z is therefore −z. Adding any perpendicular component increases its squared length by the square of that component.

The shortest correction is (−1,−1,0,0,2). The first six was supplied by the faulty reports. The other belongs to the drawing. If the fault reads t, the least squared cost is t²/6.

### 6    A corner twice

The relation is A − E = 0 and has length √2. Exactly two of the four-row determinants survive, each of magnitude sixteen. The index is sixteen and the volume 16√2.

This exceeds the earlier 8√6. Yet E merely repeats A through every turn. A volume measures one experiment with its present lamps and positions. We were asking for insurance against a change of experiment.

## A seat for every turn

Fix the extra seat on the paper. Take the center as origin and choose units so the four corners have u and v equal to ±1. Translation and common rescaling preserve the span of 1, x, y, xy. Write c and s for the cosine and sine of the turn.

> x = cu − sv,     y = su + cv.

> xy = cs(u² − v²) + (c² − s²)uv.

![The diagonals exclude seats. The marked midpoint inside the right half works at every angle.](figures/seat66all.svg)

On the corners the first term vanishes. The columns 1, u, v, uv are perpendicular there. The linear pair merely turns. The fourth column disappears precisely when c² = s², a forty-five degree turn followed by any number of quarter turns.

At just those moments the new seat supplies ±(u² − v²)/2 in a column otherwise empty. The first three columns are still independent on the corners. Every interior seat off both diagonals works through every turn. Every seat on either line fails.

Move the seat very close to a diagonal. We still have uniqueness. Would we still want to work with a ruler marked only in tenths?

## The price of an extra answer

The visitor at the center failed even though we gave her two lines of sight. The visitor halfway along the edge succeeded. She gave us a report we could already have written down before the turn.

Look once more at the two short equations on [page 1289 (Chapter 66)](66-fifth.md). Each knows a fact about the geometry without knowing any score. Each can be read at every prime. We turned them into numbers by squaring their coefficients and adding.

### Notes and sources    /    Project argument, unrefereed

The all-angle test is a project argument, unrefereed.

For the integer grid use Chapters 24 and 25. The perpendicular calculation is the codimension-one instance of Chapter 8. The least repair uses the projection of Chapter 49. Chapter 65 fixes the four lamps throughout the turn.

So far all four columns have been independent. Let the report board forget one combination of the scores as well. We shall have a missing space at each end of the same measurement.
