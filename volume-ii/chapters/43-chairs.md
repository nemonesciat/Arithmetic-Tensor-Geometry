# How many copies do we need?

## Five lamps and six chairs

How much can we learn about the number of copies with the scores still covered? Fetch the corner and four neighbors from Chapter 39, page 846. The pyramid had 2222 lit. Here it is dark. At first sight we seem to have one chair too many.

![The five addresses P, A, B, C and D. P has four ones. Each other address has a single one.](figures/chairs43.svg)

Give every lamp score one. We have six chairs in a row. Seat P twice and each of the others once. Every switch now sees three ones and three twos. We can join unlike digits in pairs all the way down the drawing.

Leave the wires on the table for a moment. How did the lamps tell us to bring six chairs? And when we have carried all six into the room, can we be sure we have brought enough?

Chapter 42 promises that some drawing will speak if the board survives. Can we stop at six?

## Count the ones that P supplies

Suppose a single term of a drawing on d copies contributes. Let p count the copies of P and let a, b, c and e count the copies of A, B, C and D. We use e to keep d free for the total.

At the first switch only P and A supply a 1. They must fill exactly half the seats. At the second switch only P and B can do it. Continue across the board.

> p + a = p + b = p + c = p + e = d/2.

The four smaller counts are equal. Call their common value q. Counting all the seats gives d = p + 4q. Counting twice the ones at the first switch gives d = 2p + 2q. Subtract.

> p = 2q,       d = 6q.

![One group of six and two groups of six.](figures/pack43.svg)

We learned more than a minimum. Eight chairs will be just as useless as four. So will ten. No matter how we connect them, every term will contain a zero.

## Read the bill off the hull

Put the sign vectors back in place. The origin has a unique description as a center of mass on these five corners. We did the calculation on page 910. Divide each count by d.

![The four equal shares collected into a single point Q. The origin lies one third of the way from Q to P.](figures/line43.svg)

There is a short way to see the geometry. Average A, B, C and D. In each coordinate we average one plus sign and three minus signs. The resulting point Q is minus half of P.

The distance from Q to the origin is half the distance from the origin to P. We therefore need twice as much mass at Q as at P. Split the mass at Q equally among its four makers.

> P gets 1/3.       Each other lamp gets 1/6.

That little fraction is what sent us for the sixth chair. The distance from the origin to the hull is zero. The position of the origin among the corners still has arithmetic to tell us.

## A ruler with a limited set of marks

Divide a unit of mass into d equal pieces. We may give a corner as many pieces as we like, including none. With four pieces we can put a quarter or a half on P. We cannot put a third there.

![Quarter marks miss both required shares. Sixth marks reach both.](figures/rulers43.svg)

For a list of rational shares written in lowest terms, the first ruler that reaches them all has as many divisions as the least common multiple of their denominators.

Here there is only one list. For a larger support there may be a whole family of lists. We must ask whether any one of them fits our ruler.

### A name for the first count

Write b for the least positive number of copies that can balance the occupied addresses in the chosen axes. If there is no such number we write infinity. By Chapter 39, page 840, this is exactly the first size at which some drawing has a nonzero term.

The word term is doing some work. We have yet to add.

## A second count

Write w for the least positive number of copies on which a whole closed drawing reads nonzero. Again write infinity if there is no such drawing. A sum that survives must have a term that survives. Thus

> b ≤ w.

The first count uses only the addresses. The second sees the scores. The first can change when we change axes. Every individual drawing is invariant, so the second count stays fixed under our allowed moves.

![For the two lamps of Chapter 42 the first term occurs at two copies. A full reading first survives at four.](figures/counts43.svg)

The two lamps at 111 and 222 already warn us against equating these numbers. They balance with one copy each. The only two-copy wiring cancels in pairs. Four copies work by [page 889 (Chapter 42)](42-wires.md).

For the corner and four neighbors we have b = 6. We also know that w, if finite, must be a multiple of six. How shall we decide between six and twelve without expanding every drawing?

## Look at two digits together

Group the first two switches. Give both of them the very same pairing of chairs. What can sit at opposite ends of one such double connection?

![The first two digits and last two digits of each address, grouped in pairs.](figures/blocks43.svg)

At the first two switches P presents 11. Its partner must present 22. Either C or D will do. A presents 12 and must meet B, which presents 21.

Now use a second pairing for the last two switches. This time P must meet A or B, while C and D must meet each other.

### The sign comes free

On a double connection 11 meeting 22 gives two like signs. Their product is positive. When 12 meets 21 the signs are unlike. Their product is negative. Reversing both arrows changes neither answer.

We can settle the sign of every contributing term before deciding where anybody sits.

## Two minus signs we cannot avoid

In the first pairing both P lamps need partners. Between them they use C and D. This leaves A facing B. The three double connections therefore contribute

> (+1)(+1)(-1) = -1.

In the second pairing the two copies of P take A and B. This time C faces D. We collect another minus sign.

![The first pairing gives one negative connection. The second pairing gives another.](figures/signs43.svg)

All the scores are one. Every seating that works contributes plus one. There is no longer any danger of cancellation.

It remains to make a single seating work. We could seat the lamps first and draw the two pairings afterwards. Try it. Then keep the wires fixed, take the names off all the chairs and see how many ways you can put them back.

## Take a walk around six chairs

Number the chairs clockwise from the rightmost chair. Use alternate edges for the first pairing and the remaining edges for the second. Each edge stands for two wires.

![Clockwise from chair one the lamps are P, C, D, P, A, B. Teal edges join the first pair of switches and rust edges the last pair.](figures/ring43.svg)

Start with P. Cross a first-pair edge to C. The second pairing now demands D. The first pairing takes us back to a copy of P. The next two chairs receive A and B, and the last edge returns us safely to the start.

Straighten the ring into copy order 1 through 6 if you wish. The first pairing is 12, 34, 56. The second is 16, 23, 45. Neither row needs a crossing.

We already have our answer. Six copies suffice. But we can get the exact reading for very little extra work.

## How many times did we walk the ring?

From either P follow its first-pair edge. We meet C or D, then the other, then P. So the two copies of P must be opposite. There are three choices of opposite chairs.

![The three possible pairs of opposite chairs occupied by P.](figures/opposite43.svg)

Choose one of those pairs. Starting at the lower numbered P and following its first-pair edge fixes the two places for C and D. We may put them in either order. The remaining two places take A and B in either order.

There are 3 x 2 x 2 = 12 seatings. We do not multiply by two for the two copies of P. Exchanging identical addresses produces exactly the same term.

Write h for the score at P and r, s, t and u for the scores at A, B, C and D in order. Every surviving term uses the same product. On this support the ring reads

> 12 h²rstu.

As long as all five lamps are lit, even a change of signs cannot spoil this reading. We have proved b = w = 6 for the entire family.

## Where did the denominator live?

We found the shares by looking at a line segment. What if the corners do not arrange themselves quite so obligingly?

Use a zero for digit 2 and a one for digit 1. The center we want is now the point with every coordinate one half. The four small lamps are the four unit columns. P is the column of all ones.

![The five columns in zero and one coordinates with the row of totals appended.](figures/matrix43.svg)

The last row asks for total mass one. Subtract the four unit columns from the last column. Its top four entries become zero and its last entry becomes -3. The absolute determinant is three.

Yet we needed six chairs. Where did the factor of two go?

The determinant measured the columns. We have forgotten to look at the point we asked them to reach.

## Pay for the target as well

Double the target column. Its entries are now whole numbers. Solving with this doubled target gives twice the desired shares. By the determinant rule each of those answers has denominator dividing three.

So six times each original share is an integer. In this example we needed the full six. In others a common factor can come out.

### A bound before we know the shares

Suppose the hull in n switches contains the origin. By the elimination on [page 839 (Chapter 39)](39-origin.md) we can keep r independent columns after appending the row of ones. Changing from signs to zero and one coordinates preserves that independence.

Select r rows giving a nonsingular square matrix. Call the absolute determinant D. The selected equations already determine the shares. Double their target, apply the determinant rule and divide back by two.

### Result 43.1    A denominator bound for a surviving term

> b ≤ 2D.

This is a bound for a term. It gives no guarantee that adding the terms will preserve it. Nor need the chosen columns give the cheapest balance available on the board.

## The same square twice

Return to the four addresses 1111, 1212, 2121 and 2222. Draw their sign vectors. Put 1111 and 1212 across the top, 2121 and 2222 across the bottom. They have the form (x, y, x, y), with x and y independently equal to plus or minus one.

![Identical squares of occupied addresses. The score at 2222 changes sign.](figures/square43.svg)

Opposite corners already balance, so b is two in both pictures. On the left the two opposite products add to two. On the right they add to zero.

The two-copy drawing reads twice that sum. Reversing any wires merely changes the overall sign. No two-copy drawing can rescue the board on the right.

On [page 815 (Chapter 38)](38-wires.md) we found that ABBA reads twice the sum of the squares of the two products. On the right this gives four. Thus the first whole readings occur at two and four copies respectively.

Cover the signs again. We have the same hull, the same shares and even the same Gram tables at every switch. The two-copy reading sees the sign change. The four-copy reading misses it. Why was it useful to be blind to that sign?

## Can a change of axes help us count?

On a two-switch board put a one in every place. Two opposite lamps balance. Subtract the first row from the second. Now every occupied address has first digit 1. No number of copies can balance that switch.

![One board before and after a determinant-one row subtraction.](figures/axes43.svg)

The first count has jumped from two to infinity. Since w is unchanged, the second picture proves that the first board had no successful drawing at any degree.

More generally, to rule out a proposed size d we are free to choose the most convenient axes. If one frame has no balanced list of size d, no invariant drawing of that size can work in any frame.

There is a small advantage in keeping the whole list of possible sizes. A frame requiring multiples of six rules out eight, even though eight exceeds its first count. Another frame might rule out a different set of sizes. A successful drawing must pass every one of these tests.

## Send for more chairs

Give P a 1 at every one of n switches. For each switch add one lamp having its only 1 there. Take n at least three. Suppose there are p copies of P and q copies of each other lamp. The switch equations again force those other counts to be equal.

> d = p + nq = 2p + 2q.

Hence p = (n - 2)q. The least possible positive q is one, giving

> b = 2(n - 1).

![The number of lamps, the copies of P and the minimum term size for three through seven switches.](figures/grow43.svg)

There is one loose end. If these larger boards could disappear, the large lower bounds might be telling us very little. Can we light all the lamps in such a way that the boards are certain to survive?

The seating arrangement itself suggests the scores. We have been counting copies. What quantity did we use for mass when we studied balance?

## Turn the counts into light

Give P score √(n - 2). Give every other lamp score one. Each box below stands for one unit of squared light. The squared scores are precisely the counts in the shortest balanced list.

At any switch the first slice contains P and one small lamp. Its squared length is n - 1. The other slice contains the remaining n - 1 small lamps and has the same squared length.

![With five switches P has squared score three. The two slices at the first switch each carry mass four.](figures/light43.svg)

Could the slices have a nonzero dot product? That would require two lit addresses differing at just this switch. Two small lamps differ in two places. P differs from a small lamp in n - 1 places. Neither is one.

Every slot is balanced. [Pages 877-878 (Chapter 41)](41-survival.md) show that no allowed move can shorten this board. Its capacity is exactly 2(n - 1). By Chapter 42 some drawing must read nonzero.

We have produced genuine survivors for which no fixed supply of chairs will always do as the number of switches grows.

## A coincidence worth checking

For the boards we just lit, the capacity and the least number of copies in a term have the same numerical value. Have we discovered another formula for capacity?

Double every score. The capacity quadruples. The occupied corners stay put. A reading on d copies picks up a factor of two for each copy, so its being zero or nonzero does not change either.

![For the weighted four-switch board, doubling all scores changes capacity from six to twenty-four. Both copy counts stay at six.](figures/double43.svg)

Run the construction backwards. Divide each squared score by the total squared length, as on [page 708 (Chapter 33)](33-balance.md). We get the shares of the pin again. On doubling the scores both top and bottom pick up a four. The shares survive.

The hull supplied the proportions. The Gram tables asked one question more. Why were the slices perpendicular? Look for two lit addresses differing in just one place.

## Workshop    /    Counting before drawing

### 1    A misleading ruler

At the four corners of the square on page 920 put shares 1/6, 1/3, 1/3 and 1/6 in the printed address order. Check the center. Does the denominator six force six copies? Describe all possible shares.

### 2    Two triangles in a square

Use all four binary addresses in two slots. Choose the triangle with zero and one columns (0, 0), (1, 0) and (0, 1). Append the row of ones. What are D and the shares? Now take the triangle with columns (1, 1), (1, 0) and (0, 1). Does the answer for b change?

### 3    The extra factor

For the family on page 922 use the n unit columns followed by the column of ones. Append the total row. Compute the absolute determinant for general n. Compare the bound on page 919 with the exact count.

### 4    A large but finite ruler

Each of the r columns in the selected square on page 919 has length at most √r. Use the volume of a parallelepiped to obtain a bound depending only on the number of switches for the first nonzero term whenever one exists.

## Workshop    /    After the signs are added

### 5    One lamp goes dark

On page 917 extinguish C and leave the other scores alone. The ring now reads zero. Can a different drawing succeed? Give a reason that applies to every number of copies.

### 6    A ring with a twist

Reverse just one wire of the six-chair drawing. Then reverse the other wire on the same edge as well. For scores h = 2, a = -1, b = 3, c = 1 and e = 1, find the original reading and the two successive readings.

### 7    A capacity we left unpaid

Give the corner and four neighbors on page 909 unit scores again. At every switch multiply digit 1 by t and digit 2 by 1/t. Find a positive t that makes the squared score at P twice the squared score at each small lamp. Obtain the exact capacity.

### 8    When does the square go silent?

At the addresses on page 920 give the four lamps arbitrary nonzero real scores a, b, c and e in address order. Describe exactly where the two-copy test fails. Could all four-copy tests fail there? Can a board with this support have first successful size six?

## Worked solutions    /    Counting before drawing

### 1    A misleading ruler

In address order write the shares as a, b, c and e. We need a + b = a + c = 1/2. Thus b and c both equal 1/2 - a. The total gives e = a. Any a from zero to one half works. The proposed list takes a = 1/6. Either endpoint gives a list on two copies. We need only one list that fits.

### 2    Two triangles in a square

Both absolute determinants are one. In the first triangle the last two columns need half each to reach the two target coordinates. In the second, subtract each coordinate equation from the total equation. Again the last two shares are half each. The first share is zero both times. A single address cannot balance even one switch, so b = 2.

### 3    The extra factor

Subtract all n unit columns from the last column. The last entry becomes 1 - n and every other entry there vanishes. The absolute determinant is n - 1. The doubled target gives the bound 2(n - 1), exactly the number required.

### 4    A large but finite ruler

Volume is base times perpendicular height at each stage. Each height is at most the corresponding length. Hence D is at most the product of the lengths, at most r^(r/2). Since r is at most n + 1, we may use twice (n + 1) raised to the power (n + 1)/2. This estimate says nothing about cancellation.

## Worked solutions    /    After the signs are added

### 5    One lamp goes dark

The count of C is zero. Page 910 forces every small count to equal that one and then forces the count of P to be zero too. There is no positive balanced list. Every drawing vanishes. Chapter 42 therefore gives capacity zero.

### 6    A ring with a twist

The score product is -12. Twelve copies of this product give -144. Reversing one wire changes the sign of every term, giving 144. Reversing its partner changes the sign back to -144.

### 7    A capacity we left unpaid

P acquires the score t^4. A small lamp acquires t divided by the cube of t, hence 1/t². The ratio of squared scores is t^(12). Choose t to be the positive twelfth root of two.

Each small squared score is now the reciprocal of the cube root of two. The new board is a common multiple of the balanced board on page 923. It therefore has the least squared length on the orbit. Adding the six units of mass gives

> cap(T) = 6 / cube root of 2.

### 8    When does the square go silent?

The failure condition is ae + bc = 0. The ABBA reading becomes four times the square of ae, strictly positive. Thus the first successful size is four on that locus and two everywhere else on the stated support. Six is never first here.

## What the chairs counted

A chair began as a place to put a copy. It became a unit of mass. The little fraction 1/6 in a description of the origin gave us a lower bound that survived every possible choice of wires.

![For the original five unit lamps the first term and first reading both need six copies, but capacity is less than five.](figures/final43.svg)

The ring settled the question the fractions left open. The two minus signs were forced. No seating could cancel another. On the square a single change of sign defeated the shortest test without moving any of the corners.

### Notes and sources    /    Project argument, unrefereed

[44] P. Bürgisser, M. L. Dogan, V. Makam, M. Walter and A. Wigderson, Polynomial time algorithms in invariant theory for torus actions. The nonnegative integer solutions here describe invariant monomials for the diagonal switches. The additional sign tests come from the full determinant-one action.

We have let the number of switches grow. Hold it fixed instead. Can we put a finite supply of chairs in the room, once and for all, that will suffice for every surviving board of that format?
