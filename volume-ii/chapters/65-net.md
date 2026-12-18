# Four pins on a board

## A very careful failure

Choose four different horizontal addresses. Choose four different vertical addresses. In each direction insist on the consecutive integers 0, 1, 2 and 3. Chapter 63 approved of that choice at every prime.

Give the four visitors the addresses (0,0), (1,1), (2,2) and (3,3). Let the four lamps send

> a + bx + cy + dxy.

![Four different horizontal and four different vertical positions. The four pins lie on a single diagonal.](figures/diag65.svg)

The horizontal lamp and the vertical lamp give identical reports. Light one with score one and the other with score minus one. We have sent darkness.

None of the visitors coincide. Even at five all the horizontal gaps and all the vertical gaps are units. Where did our argument about pairs go?

## A square that works

Bring the four visitors much closer together. Use the corners of the unit square. Start at the bottom left. Walk the bottom edge. Now walk the opposite edge in the same direction. Which lamp can tell the two walks apart?

![Values at the four corners of a square with differences along both horizontal edges.](figures/corners65.svg)

The bottom edge measures b. The top measures b + d. Subtract the bottom change from the top change.

> d = f(1,1) − f(0,1) − f(1,0) + f(0,0).

For once the repeated horizontal addresses have helped. Two visitors can disagree about height while agreeing perfectly on position along the shelf.

The first three scores follow by reading the origin and the two edges leaving it. This board works over every modulus, even at two where four distinct horizontal addresses were out of the question.

## Two bills for one corner

Stretch the square to side lengths h and k, starting at the origin. The mixed difference now gives hkd. We can expose the whole board by subtracting the corner report along the two edges and taking the mixed difference.

![Four independent payments one, h, k and hk. The last is the product of the two edge payments.](figures/rectangle65.svg)

| Reading | First | Second | Third | Mixed |
| --- | --- | --- | --- | --- |
| Corner | 1 | 0 | 0 | 0 |
| Bottom change | 0 | h | 0 | 0 |
| Left change | 0 | 0 | k | 0 |
| Mixed change | 0 | 0 | 0 | hk |

The diagonal is 1, h, k, hk. The absolute determinant is the square of the area.

At h = 5 and k = 3 we lose one digit at five in the last score and one at three. The determinant has lost two at each prime. Notice that five does not divide three. Our diagonal was never promised to be a Smith list.

Each direction charges once for each setting in the other direction. Would the same arrangement work for a whole board of scores?

## The two combs

Put a rectangular array T of scores on the desk. Start the row and column numbers at zero. Entry i,j sends its score times x^i y^j. Choose as many horizontal addresses as rows and as many vertical addresses as columns. Use every crossing.

![First apply the horizontal evaluation board V down each column. Then apply the vertical board U across each resulting row.](figures/combs65.svg)

Read each column separately with the first board V. Each row of the result now holds the coefficients of a polynomial in y. Apply U to that row.

> Reports = V T U^T.

There is our tensor product. Each visitor uses a pair of measuring arrows. If both single boards are reversible we can undo the two passes in reverse order.

With m rows and n columns, the first pass acts independently on n lists. Its determinant is (det V)^n. The second contributes (det U)^m. Regrouping coordinates for the second pass reorders its input and output together, so the signs cancel.

## Can a cleverer reader save a digit?

### Result 65.1    The exact digit bill

For distinct integer addresses at a prime let the worst individual losses on the two shelves be e and g as in Chapter 63. Undo the two passes. With e + g extra digits every entry comes back to the requested precision.

Choose one worst visitor on each shelf. Give each the monic lamp vanishing at all the other visitors on that shelf. Multiply the two lamps.

![A column and a row select a single crossing. Their two losses accumulate at that crossing.](figures/cross65.svg)

Only one crossing can hear the product. Its value has exactly e + g factors of the prime. The highest mixed score is one. Multiply the whole message by p^(r−1) to hide that score at precision r from reports with one fewer extra digit.

The two losses add exactly. Our witness is itself a single tensor product. No search among general arrays was needed to defeat every cheaper recovery.

## Leave the grid

Come back to four pins and four lamps. Keep the first three diagonal pins of page 1273. Move just the last pin from (3,3) to (3,3 + u).

![Three pins stay on the diagonal. The fourth moves vertically by u. The message y minus x is visible there alone.](figures/lift65.svg)

Replace the y column by y − x. It reads zero, zero, zero, u. Expand the determinant down this column. What is left?

The other columns are 1, x and xy. On the three fixed pins they become 1, x and x². Their determinant is two by Chapter 59. The cofactor has a minus sign.

> det = −2u.

The old Vandermonde board was hiding inside the failed experiment. At five the change u = 1 repairs it. At two no integer u can make this board reversible. The first and third pins already agree there.

## A curve that swallows the message

Could four pins fail without lying on a line? Give the visitors horizontal addresses 1, 2, 3 and 4. Use their reciprocals for heights. Every pin reports xy = 1.

![Four points on a curved branch all silence the same message xy minus one.](figures/curve65.svg)

The constant lamp and the mixed lamp have become indistinguishable. A curve has done the work of the straight line on page 1273.

Over a field our four by four board fails exactly when there is a nonzero list of coefficients satisfying

> a + bx + cy + dxy = 0

at every pin. This is the kernel test. Where c + dx is nonzero it puts the pins on the graph of a ratio of two linear expressions. If the denominator vanishes, go back to the equation before dividing.

What can the ordinary distances between pins alone tell us about this obstruction?

## Turn the whole experiment

Keep the four unit-square pins and rotate the paper about the origin through half a right angle. Leave the measuring lamps fixed to the desk. Put t = 1/√2.

![Before and after rotation every pair distance agrees. The turned square has two pins on its vertical diagonal.](figures/turn65.svg)

The pins now sit at (0,0), (t,t), (−t,t) and (0,2t). All six distances survive. Test the message

> x(y − t).

Every report is zero. The square that worked at every prime in its original integer position has become singular over the reals after an ordinary rotation.

Why? A rotated product of the two coordinates can involve x² and y². We never installed those lamps. We rotated the visitors and left their list of questions behind.

## Workshop    /    A second direction

### 1    The mixed score

At (0,0), (2,0), (0,3) and (2,3) the reports are 1, 5, 10 and 38. Recover all four scores. For the same locations what is the absolute determinant?

### 2    A larger grid

Take three consecutive addresses horizontally and four vertically, both starting at zero. Compute the absolute determinant of the twelve-report board. Find the exact extra digit bills at two and three.

### 3    Hide the corner

In problem 2 request the scores modulo eight. Construct an integer message invisible modulo sixteen with a highest mixed coefficient nonzero modulo eight.

### 4    Any fourth pin

Keep the first three pins of page 1278. Put the last at (u,v). Determine every place where the real experiment fails. How does the answer change over the field of two elements?

## Workshop    /    What a turn can cost

### 5    A broken curve

Factor 6 − 3x − 2y + xy. Find four invisible pins for this message with no three on one line. Why is it dangerous to divide by the coefficient of y here?

### 6    The missing lamps

Supply the two square lamps. Show that all polynomials of total degree at most two remain in the new list under any rotation of coordinates. Do four pins now suffice to recover six scores? Find six integer pins that work over the rationals.

### 7    No solution printed    /    A rectangular failure

Find four integer pins with four distinct horizontal and four distinct vertical addresses whose board fails over the rationals. Require that no three be on a line.

### 8    Investigation    /    A turning square

Turn the unit square continuously about the origin and keep all four lamps fixed. Find the determinant as a function of the angle. How many times does the experiment fail during a full turn?

## Worked solutions    /    A second direction

### 1    The mixed score

The first lamp has score one. The two edge changes give 2b = 4 and 3c = 9. The mixed change is 38 − 10 − 5 + 1 = 24. Divide by six. The scores are 1, 2, 3 and 4. The area is six and its square is 36.

### 2    A larger grid

The separate determinants have sizes two and twelve. The two passes give

> 2⁴ · 12³ = 27648.

At two the worst losses are the exponents in 2! and 3!, both one. At three they are zero and one. We need two extra binary digits and one extra ternary digit.

### 3    Hide the corner

Send 4x(x − 1)y(y − 1)(y − 2). Only (2,3) hears anything. Its report is 4 · 2 · 6 = 48. This is zero at sixteen. The top score four survives at eight. At thirty-two the last visitor notices.

### 4    Any fourth pin

Replace the third column by y − x as before. The determinant is −2(v − u). Over the reals the forbidden set is the diagonal. At two every last pin fails.

## Worked solutions    /    What a turn can cost

### 5    A broken curve

The message is (x − 2)(y − 3). Take (2,0), (2,1), (0,3) and (1,3). Any three contain a pair on one of our lines and a point outside it. At x = 2 division would have lost a whole line of solutions.

### 6    The missing lamps

Substitute two linear expressions into each monomial. No term of higher degree can appear. The inverse rotation gives the reverse inclusion. Four readings leave a kernel of dimension at least two.

Use the origin and positions one and two on each positive axis. The two univariate quadratics share the constant term. These five reports recover all but the mixed score. The pin (1,1) supplies it by subtraction.

## The drawing we turned

The square on page 1280 has followed us a long way. In Chapter 52 two perpendicular arrows lost their area at a prime. Here the arrows kept their lengths, their right angle and their area. We lost a measurement anyway.

Place a lamp at every monomial of degree at most two as in the last problem. We have repaired the list of questions under rotation. We have also made the list longer. Two more visitors are needed.

### Notes and sources    /    Project argument, unrefereed

The two passes on page 1276 give tensor product interpolation. For the cost of an individual visitor see Chapter 63, page 1247. The arguments on pages 1278–1280 use the four specified lamps throughout. A rotation of a complete polynomial space is a different experiment.

We began by measuring how far apart the visitors were. We ended by turning a square without altering a single distance. Which questions must travel with a drawing if we want to recognize it after the turn?
