# What can all the rulers miss?

## Take the pins out of the drawer

Four strips of wood, four pins. Make the square that opened Volume I. Hold the bottom strip still and push the top one sideways.

![A square and a leaning rhombus have four unit sides. The heights are one and three fifths.](figures/hinges44.svg)

Our first ruler went round the rim. Four units before the push, four afterwards. Give a second reader the job of measuring the upright height. This time the two reports disagree.

Suppose we keep a ruler only when it can tell us something that every ruler in the drawer has missed. How many will we keep?

That depends on what we are trying to find out. For the moment ask just one question about the frame.

Can the two strips meeting at the bottom left have folded onto the same line?

## The measurement that vanishes

Make the two strips into columns u and v. Their lengths are one. Turn the entire frame on the table. The four entries of the resulting board may change. The square of the area stays put.

![Three positions of the second strip with its horizontal and vertical components.](figures/area44.svg)

In the leaning frame the foot of the perpendicular from the top left pin falls four fifths along the first. We can read the same right triangle without drawing the altitude. Check by expanding.

> det[u  v]² + (u · v)² = ‖u‖² ‖v‖².

For unit strips the two legs are the absolute dot product and the absolute determinant. Try four fifths and three fifths. Now let the strips have different lengths. Where did the mixed products go? One square supplied just what the other canceled.

A zero determinant detects a fold. Could the determinant alone tell us which way we pushed the frame?

## How much do we want to know?

Take the columns off the frame. Allow all our usual determinant-one row and column moves. These moves need no longer respect the lengths of the strips.

The determinant survives. If it vanishes, the two columns lie on one line or both are zero. Turn that line onto the horizontal axis. Shorten the first row and let the empty row stretch. The board can disappear.

If the determinant is nonzero, a board tending to zero could never keep that reading. So the single test still decides the new question.

![Two boards with equal determinants and very different squared lengths.](figures/one44.svg)

In the language of Chapter 38 the two-copy drawing for a square board reads twice its determinant. One drawing settles the matter for every board of this format.

Now put four binary switches on the table. How many tests shall we keep? We must choose them before anyone brings us a board.

## A board that asks for another test

Set out three boards from earlier chapters. On the first put unit scores at 1111 and 2222. On the second use the signed square of [page 920 (Chapter 43)](43-chairs.md). On the third use the corner and four neighbors of Chapter 43, page 909, with unit scores.

![The first successful sizes for the three boards are two, four and six.](figures/three44.svg)

Start with an empty drawer. The opposite-pair drawing reads two on the first board. Keep it. The second board escapes this test but ABBA reads four. Keep ABBA.

The third board escapes both. We already know that every two-copy and every four-copy reading vanishes there. The ring on [page 916 (Chapter 43)](43-chairs.md) reads twelve. Into the drawer it goes.

We have earned three tests. We have yet to show that we can ever stop. There are infinitely many real boards to bring to the table, even with four switches.

What would have to happen for us to keep earning new tests forever?

## A record of the escapes

Imagine keeping a record. Whenever we put a new drawing in the drawer, write beside it a board that escaped all the earlier readings and was caught by this one.

![Each new board gives zero on the older drawings and a nonzero entry on its own drawing. Later readings on old boards are immaterial.](figures/record44.svg)

A dot in the table means we did not ask. What matters is the string of zeros to the left of each new reading.

Each drawing is a polynomial in the scores. Call the readings F, G, H in the order we kept them. We may multiply F by any polynomial in the scores and subtract the result from G. What happens on the second board?

Nothing. F already vanishes there. On the third board both readings are zero, so the new G is still zero there as well.

We have a remarkable amount of freedom to change the arithmetic on our scratch paper while leaving the important part of the record untouched.

## Spend a zero

Try the idea with just two scores x and y. Suppose our first test is F and a proposed second test is G.

> F = x² - y,       G = x³ - xy + y².

Put x = 2 and y = 4. The first test reads zero. The second reads sixteen. Now subtract x times the first test from the second.

> G - xF = y².

![On the curve y equals x squared, the second reading agrees with the much shorter expression y squared.](figures/spend44.svg)

We have thrown away the largest power of x without changing a single answer on the boards that concern us. The entire curve where F is zero is still available for testing.

Away from that curve the two reports can disagree. At (1, 0) they do. We can afford the disagreement because the first test has already caught that point.

How can we arrange to throw away the largest term systematically when there are sixteen scores or a thousand?

## Put a product on squared paper

Write x²y as the point (2, 1). Move one step to the right to multiply by x. Move one step up to multiply by y.

![A shaded corner starts at the exponent pair (2, 1). A second point at (1, 3) lies outside it.](figures/corner44.svg)

Starting at (2, 1) we can reach (5, 2) by multiplying by x³y. We cannot reach (1, 3) by multiplying by any ordinary monomial. That journey would have to give back an x.

Every product we can reach lies in the corner extending to the right and upwards, including both edges. A product lies there exactly when it is divisible by the product at the tip.

The coordinates on this page count uses of scores. On [page 911 (Chapter 43)](43-chairs.md) the coordinates recorded the digits at an address. Here a single address gets a whole axis of its own.

## Which term comes first?

Call the product of highest total degree the leader. In a tie prefer the one using more of the first score. If necessary go on to the second score and so forth, using one fixed order throughout. Combine like terms and discard zero coefficients before choosing.

![Four products ranked first by total degree and then by the exponent of x.](figures/order44.svg)

Multiply an entire polynomial by the same product. Every exponent list gets the same addition. Neither the comparison of totals nor the first place where two lists disagree can change. The old leader multiplied by the new product still leads.

Suppose a leader on our scratch paper lies in the corner of an earlier leader. Multiply the earlier polynomial by the missing factors and adjust its numerical coefficient to match. Subtract.

The two leading terms cancel. All the other terms involved stand lower in the order. Nothing higher can arrive to take their place.

## What the next board protects

When a new drawing earns its place, copy its polynomial onto the scratch paper. As long as its leader lies in the corner of any earlier scratch leader, carry out the subtraction on page 937.

The degree cannot go up. With a fixed finite number of scores there are only finitely many products up to that degree. Each subtraction lowers the leader. We must stop.

Could we finish with a blank sheet?

The board that earned us this drawing says no. Every earlier scratch polynomial vanishes on that board. This holds for the first polynomial. Each later one was obtained from an original reading by subtracting multiples of still earlier ones, all zero there.

Our new reading keeps its nonzero value at every subtraction. We finish with a leader outside every earlier corner.

### Keep the two records separate

In the drawer keep the original invariant drawings. On the paper keep the reduced polynomials. A multiplier on the paper need have no invariance at all. Its only duty was to multiply a zero on the boards still waiting.

## How many corners can we add?

Here is one possible beginning in two coordinates. At each step put a new point outside all the corners already shaded.

![Four successive tips at (4, 0), (2, 2), (1, 4) and (0, 5). Their upper corners leave a finite staircase of unshaded lattice points.](figures/stairs44.svg)

We could have started much farther to the right. We could have left an entire strip unshaded by keeping the first coordinate positive. A picture of one staircase will scarcely settle all the possible games.

Suppose somebody claims to have written an infinite list of legal moves. We shall not try to predict where the next tip goes. Instead take a pencil and underline some of the entries of the list.

Can we underline infinitely many so that the first coordinate never goes down?

## An infinite supply of underlines

Read just the first coordinate. We have an infinite list of whole numbers starting at zero or above.

If one number occurs infinitely often, underline all its occurrences. Otherwise every number occurs only finitely often. Pick a term. Only finitely many later terms can be as small as that term or smaller, because only finitely many values are in that range.

We can therefore go farther along and pick a larger one. Repeat. In either case we have the underlined list we wanted.

![Selecting positions in an illustrative finite list first by the upper row and then by the lower row.](figures/select44.svg)

Within that infinite list do the same thing for the second coordinate. We may lose many underlines but we cannot spoil the order of the first coordinate.

Repeat once for every score. There are only finitely many scores. We still have an infinite list, now with no coordinate ever decreasing.

Its second tip lies in the corner of its first. That was forbidden.

## The drawer closes

Fix a positive number of binary switches. List all the closed drawings on positive even numbers of copies in order of size. At each size there are only finitely many pairings to list.

Keep a drawing precisely when some real board escapes every drawing kept so far and gives this one a nonzero reading. We are describing a mathematical selection. Deciding whether such a board exists could itself be hard work.

If we kept infinitely many drawings, page 938 would give us infinitely many tips and page 940 would rule them out. So we keep only finitely many.

A rejected drawing read zero on every board then still waiting. It certainly reads zero on every board left at the end. By Chapter 42 those final boards are exactly the ones that can disappear.

### One supply for the whole format

Take the largest number of copies among the drawings kept. If the drawer is empty take zero. Every surviving board of this format has a successful drawing within that supply.

We chose the supply before seeing the board. The argument has given us no numerical value for it.

## A day when nothing happens

Can we simply stop at the first size that gives no new information?

Imagine testing the corner and four neighbors of [page 909 (Chapter 43)](43-chairs.md). Two copies give nothing. Four copies give nothing. Six give twelve. This warns us about one board. Our selection rule on page 941 concerns all boards at once.

Here is a small experiment that makes the distinction precise. Read, in order, the following polynomials in two real scores.

> x²,       x^4,       y^6.

![The entire vertical axis survives the first two tests. Only the origin survives the third.](figures/pause44.svg)

At the second test there is no new information anywhere. At the third the point (0, 1) suddenly matters. By inserting more powers of x we can make the quiet interval as long as we like.

These are ordinary polynomial tests. We have made no claim about how long a gap actually occurs among all the drawings of a particular format. The experiment shows why eventual finiteness alone cannot justify a stopping rule.

## Put every reading on one scale

Suppose we have a sufficient drawer. Must we keep moving the chairs between tests? Put the drawings on disjoint groups of copies. The choices in one group do not affect the others, so the readings multiply.

For example, imagine three readings F, G and H using two, four and six copies. Give each twelve chairs.

![Six pairs, three groups of four and two groups of six all fill twelve places.](figures/common44.svg)

On the first row we read the sixth power of F. On the second we read the cube of G. On the last we read the square of H. Any nonzero original reading stays nonzero.

For any nonempty finite drawer take the least common multiple of its sizes. Every survivor can now be detected at that one size, though different boards may still require different drawings.

If we want one polynomial answer as well, square the new readings and add them. Over the reals that sum vanishes precisely when they all vanish. We know neither the smallest common size nor the cheapest sum.

## The cut we could not make

We have spent a long time proving that a finite drawer exists. Suppose our immediate concern is the old arithmetic question. How small can a surviving integer board become?

Must we wait until we know what is in the drawer?

On [page 903 (Chapter 42)](42-wires.md) we split a drawing into two sides and read a dot product. [Page 907 (Chapter 42)](42-wires.md) supplied a drawing that refused to split. With the three pairings A, B and C on four copies every copy is joined to every other.

![The six connections among four copies. The three connections of a triangle already prevent a division into two sides.](figures/knot44.svg)

Put copy 1 on the left. Copies 2, 3 and 4 must stand on the right. Yet 2 and 3 require opposite sides. Our single cut fails.

Take just copies 1 and 2 instead. Settle all the wires between them. Leave the other ends free. What kind of object have we made?

## A board with loose ends

Fix the digits at the free ends of the first piece. Its entries along the wires to be settled form a list u. Do the same on the second piece to get a list v.

A digit at one end of each wire forces the opposite digit at the other. Reorder v accordingly and attach the prescribed signs. Its length stays fixed. The entry on our joined board is a dot product, so its square is at most

> ‖u‖² ‖v‖².

![Two pieces connected by two wires. Each external choice on the left can be combined with each external choice on the right.](figures/join44.svg)

Sum over all choices at the free ends. On the right every first list meets every second list. The sum factors into the sum of the first squared lengths times the sum of the second squared lengths. Those two sums use every entry of their respective boards once.

Thus the length of the joined board is at most the product of the two original lengths. The turn hidden in a wire was only a rearrangement and a choice of signs.

## Keep joining

Join two pieces along all the wires between them. This last instruction matters. If we left one such wire for later it would have both ends on a single piece, and our proof on page 945 used two separate lists of free choices.

![Joining copies one and two leaves two wires to copy three and two to copy four. The last join settles three wires.](figures/merge44.svg)

### Result 44.1    A norm bound for a closed contraction

Continue until the drawing is closed. Disconnected components simply give numbers to multiply. Every original copy contributed its length once. For any drawing W on d copies we have proved

> |W(T)| ≤ ‖T‖^d.

The final number has no loose ends. Its length is its absolute value.

We never needed a division of the original copies into two sides. We needed only the elementary inequality for two lists, used each time two pieces met.

Now suppose every score is an integer. Can the left side lie strictly between zero and one?

## The size of the drawer drops out

Take a surviving real board T with integer scores and binary switches. Chapter 42 gives some closed drawing with nonzero reading. Each term in that reading is an integer. Apply the estimate to any allowed move g.

> 1 ≤ |W(T)| = |W(gT)| ≤ ‖gT‖^d.

The unknown degree is positive. A length less than one would stay less than one on raising it to that power. We conclude

> cap(T) ≥ 1.

For rational scores with positive common denominator q, apply this to qT and divide the squared length by q².

![The forbidden open interval for the capacity of surviving boards with denominators cleared by one, two and three.](figures/gap44.svg)

There were two questions hiding in the drawer. How many tests do we need to recognize every survivor? Finitely many for each format. How many of their degrees must we know to exclude a squared length below one for integer survivors?

None. For that purpose we could have come straight here from Chapter 42.

## Workshop    /    What can go in the drawer?

### 1    The other diagonal

For the frame on page 930 use u = (1, 0) and v = (4/5, 3/5). Find the squared lengths of both diagonals. Recover the dot product and the absolute area from these numbers and the known unit lengths. Which part of the answer would change in a mirror?

### 2    A different second test

Keep F = x² - y. A visitor offers G = x³ + x² - xy - y. Reduce G using F until nothing more can be done. Will any point justify keeping G after F?

### 3    A vacant place

For the four tips on page 939 list all the unshaded lattice points in the first quadrant, including its axes. How many more tips could we add at most? Can we attain the maximum?

### 4    The order matters

Take the three tests x², xy and y². Process them in that order. Then start again with xy, x² and y². Which tests are kept in each case? Which set of points escapes at the end? Does our argument find a smallest drawer?

## Workshop    /    Loose ends and whole numbers

### 5    Twelve chairs

Suppose a sufficient drawer has drawings F, G and H of degrees two, four and six. Write a single homogeneous polynomial of degree twenty-four that detects real survivors. Would the argument that a sum of squares detects a nonzero list work over the complex numbers?

### 6    The wire we left behind

Let a two by two board have rows (0, 1) and (-1, 0). Join its two slots to each other by one directed wire, first slot to second. Compare the absolute reading with the length of the board. Why does this cause no trouble on page 946?

### 7    The missing exponent

Give the corner and four neighbors of Chapter 43 unit scores. Use the ring reading twelve and page 946 to obtain a lower bound for capacity. Compare it with one and with the exact answer on [page 928 (Chapter 43)](43-chairs.md). What if all five scores are divided by three?

### 8    Two meanings of zero

Put a one at each diagonal entry of a square board and zero elsewhere. Read the two-copy drawing over the integers. Reduce its answer modulo two. Reduce the board itself modulo two and measure its determinant. Has the board lost rank? Locate the factor that fooled the drawing.

## Worked solutions    /    What can go in the drawer?

### 1    The other diagonal

The squared lengths of u + v and u - v are 18/5 and 2/5. Subtract and divide by four to get 4/5. Since both strips are unit strips, the squared area is 1 - 16/25 = 9/25. The absolute area is 3/5. A mirror reverses the oriented area while preserving both lengths and the dot product.

### 2    A different second test

Subtract xF. This leaves x² - y, which is F itself. Subtract once more to leave zero. In fact G = (x + 1)F. A point where F vanishes cannot earn G a place.

### 3    A vacant place

At first coordinate zero the available heights are 0 through 4. At one they are 0 through 3. At two and three they are 0 and 1. There is no room farther right. The total is 5 + 4 + 2 + 2 = 13. Take these points in decreasing order of coordinate sum. No earlier distinct point can lie below a later one in both coordinates, allowing equality in either.

### 4    The order matters

The first order keeps x², skips xy because x is already zero, and keeps y². In the second order xy leaves both axes. The first square catches (1, 0) and the second catches (0, 1). We keep all three although both orders leave only the origin. A smallest drawer is not guaranteed.

## Worked solutions    /    Loose ends and whole numbers

### 5    Twelve chairs

Use the sum of the twelfth power of F, the sixth power of G and the fourth power of H. These are the squares of the readings on page 943. Over the complex numbers the squares of 1 and i add to zero. That step used the order on the real line.

### 6    The wire we left behind

The wire reads the upper right entry less the lower left entry, giving two. The board has length √2. The two ends belong to the same board. The estimate on page 945 is for joining two separate pieces. Settling every connection between them at once keeps us from creating just such a loop.

### 7    The missing exponent

The sixth power of the length is the cube of the squared length. Thus the capacity is at least the cube root of twelve, about 2.29. The exact value is about 4.76. The integer bound one needed no calculation of the ring reading. Dividing all scores by three divides each capacity bound and the exact capacity by nine.

### 8    Two meanings of zero

The two orders of the diagonal lamps each contribute one. The total two vanishes modulo two. The determinant is one, even after reduction. The factor of two came from the two orders. The board has kept both independent columns.

## A strip, a wire and a prime

We began by asking whether the strips had folded together. The determinant answered. We could equally well have doubled the answer. For a real frame, zero and twice zero tell exactly the same story.

![The unit square gives area one and a two-copy reading of two. The two measurements part company modulo two.](figures/prime44.svg)

In the last problem that harmless doubling cost us the very distinction we wanted to make. We kept the frame still and changed the arithmetic.

### Notes and sources    /    Derived here

[48] Algebra and Computation, lecture 18. See the discussion of leading terms, Dickson's lemma and the Hilbert basis theorem. Pages 934-941 use the corner argument directly on a sequence of separating tests.

The finite drawer decides a common zero set. We have made no assertion that all invariant polynomials can be written as polynomials in the drawings we kept.

Before we blame the board for disappearing at a prime, how can we tell whether the measuring instrument itself has gone silent?
