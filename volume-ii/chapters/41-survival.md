# What refuses to disappear?

## Two boards on the same switches

What becomes of our straight line when the pin is already at the origin? Its length is zero. It has lost its direction.

Light the four corners of a square with score one. Make a second board and change the last score to minus one.

![Two boards differing only at the lower right lamp.](figures/twins41.svg)

Cover the signs. Put equal masses at the four corners. On each board the pin drops at the center.

Give both boards the same diagonal stretches. Compare the squared lengths. Can you make the two readings disagree?

One board can disappear. The other cannot.

Before turning the page, try subtracting the top row from the bottom row on each board. What becomes of the last lamp?

## The price of changing a sign

The subtraction costs us nothing in determinant. On the first board it puts out a whole row. On the second it doubles the magnitude of the one score by which the boards differed.

![The same subtraction leaves a zero row on A and a score of negative two on B.](figures/after41.svg)

Multiply the top row by t and the bottom row by 1/t. On A we pay nothing for stretching the empty row. The squared length is twice the square of t. Let t decrease to zero.

On B there is a bill to pay. We could keep trying other moves. Instead, read the determinant. It was minus two at the start. It is minus two now. It will still be minus two after any number of allowed moves.

Four scores tending to zero cannot keep producing a determinant of minus two. Can we say exactly how much squared length must remain?

## A bill we can settle exactly

Write a, b above c, d. Try to turn the first row through a right angle and lay it on the second. For the turn taking (a, b) to (b, -a), the squared miss is

> a² + b² + c² + d² + 2(ad - bc)

> = (a + d)² + (b - c)².

Read the equality from right to left. The two little squares measure the failure of the rows to fit. On B the determinant is fixed at minus two. Every unit of squared miss costs us one unit above four.

Try the turn on the original rows. They fit exactly. We had a shortest board before we made a single move.

### Two readings of the same board

The determinant is conserved. Is the least squared length conserved too? Start from any moved board. We can undo the move, so precisely the same boards are within reach. The infimum of their squared lengths, four, is the capacity of B.

Can we always find a conserved polynomial that explains why the capacity is positive, even if it fails to tell us the exact price?

## Where did the two products come from?

Cover the subtraction on page 869. Allow only the diagonal switches again. Which pairs of lamps can we multiply together without having to watch either switch?

![The two diagonals shown separately. Each pair visits each row and column once.](figures/pairs41.svg)

If we take a, we have used the first row and the first column. We owe a visit to the second row and the second column. Only d will do. Starting at b forces c.

Write the row multipliers as r and 1/r and the column multipliers as s and 1/s. The first product acquires the factor

> (rs)(1/(rs)) = 1.

The second acquires (r/s)(s/r), also one. The two diagonals of the square in Chapter 39 have supplied two conservation laws. Why did we subtract one from the other?

## Make the unwanted terms agree

Add u times the top row to the bottom row. Watch the two products separately.

![Each product picks up the same extra term.](figures/shear41.svg)

The unwanted terms are identical. We can remove them for every u by taking the difference. In fact a combination p times ad plus q times bc picks up

> (p + q)uab.

Set a and b to one and let u vary. We have no choice. The two coefficients must be opposites. A column addition gives the same test with ac in place of ab.

On A both products are one. Every combination that passes the test vanishes there. On B the products are minus one and one. Their difference survives.

The hull found the products. The row addition decided how they had to be assembled. Neither calculation alone gave us the answer.

## A necklace of addresses

Return to any number of binary switches. Suppose the pin lies at the origin of the occupied hull. Can we still manufacture a product?

Choose a smallest collection of occupied corners whose hull contains the origin. Give them positive masses summing to one with center at the origin.

These masses are unique. If there were two lists, move from one along their difference until a mass first reaches zero. The total and center stay fixed. We would have used fewer corners.

The equations have integer entries. Row reduction therefore gives rational masses. Clear their denominators. We have whole numbers of copies of each address.

![The four addresses 111, 122, 212 and 221 use each digit twice in each slot.](figures/copies41.svg)

Multiply the corresponding scores, with repetitions. Every switch sees as many first digits as second digits. Its two multipliers cancel in the product.

## Could the products all fail us?

Our product is nonzero on the original array. It is conserved under diagonal moves. A row addition may spoil it. On A even the two good products together could give us no useful difference.

Now suppose we know that no sequence of allowed moves can make the tensor disappear. Can all our attempts at assembly still fail, at every degree?

### The null cone theorem for our moves

Let T be a real tensor of any finite format. In each slot allow every real change of determinant one. Then

> cap(T) > 0

holds precisely when some homogeneous invariant polynomial F of positive degree has F(T) different from zero. We can even require integer coefficients.

Here homogeneous means that every term uses the same number of scores, counting repeats. That number is the degree. We require a positive degree to exclude the constant reading one.

One direction fits in a sentence. If gT tends to zero, continuity carries the unchanging reading F(T) to F(0), which is zero. We shall spend the next few pages going the other way.

## A board we may never reach

Choose moves whose squared lengths approach the capacity. The resulting arrays stay bounded. In a finite list of coordinates we can pass to a subsequence on which all the entries converge. Call the limiting array L.

> ‖L‖² = cap(T).

We are assuming positive capacity, so L has at least one light. We have made no claim that a single allowed move takes T to L.

![A sequence of squared lengths tends to a positive floor.](figures/floor41.svg)

Try an allowed move h on L. If it lowered the squared length, it would do the same job well enough on a late member of our sequence to beat the infimum. Thus L is already as short as it can be under real moves.

On [page 852 (Chapter 40)](40-speed.md) we drew a shortest line to a hull of addresses. Here we have drawn one to the closure of a collection of boards. Can we still use the argument that gave us a perpendicular? Two boards on the journey need not have a reachable midpoint. Which straight lines can we actually walk?

## Listen to two slices

Choose a slot of L and lay its slices out as rows. Call two of them U and V. Add t times V to U. The change in squared length is

> 2t(U · V) + t²‖V‖².

Here we do have a whole straight line of boards. Its nearest point occurs at t = 0. Either sign of a nonzero dot product would let us shorten L by choosing a small t of the opposite sign. Thus U and V are perpendicular. The change is exactly the square of the step. What if we could move only forwards? Keep that question for [page 1020 (Chapter 49)](49-foot.md).

Next multiply U by exp(t) and V by exp(-t). At zero the slope of the squared length is

> 2‖U‖² - 2‖V‖².

This too must vanish. Every pair of rows has equal length. The argument works at every slot.

### The Gram table again

Collect the dot products in a square table. For a slot with m positions the diagonal entries are all ‖L‖²/m. The other entries are zero. We have recovered balance from the inability to shorten L.

Keep this table. It will let us borrow a theorem about complex numbers without changing the question about real tensors.

## What if the switches are complex?

For a complex score use the square of its absolute value. In a dot product conjugate the second entry of each pair. A change preserving these lengths is called unitary.

Apply a unitary change at one slot. At any other slot we have made the same length-preserving change inside each row. All their inner products survive. At the chosen slot the table changes from D to UDU*, where the star means conjugate transpose.

Our table is a multiple of the identity. Since UU* is the identity, even this table stays put.

### Take apart the switches

By singular value decomposition each complex determinant-one move consists of a unitary turn, a positive diagonal stretch and another unitary turn. The stretch factors in each slot multiply to one, since their product is the absolute determinant.

The first turns leave us balanced. The last turns cannot alter the length. Could the stretches in the middle work together to win?

## Add the logarithms first

Write each stretch factor as exp(x). In each slot the x values sum to zero. At an address add the x values selected by its digits and call the result s. Let w be the squared magnitude there after the first turns.

The new contribution is w exp(2s). The tangent line to the exponential gives

> w exp(2s) ≥ w + 2ws.

![The exponential curve lies above its tangent at zero.](figures/tangent41.svg)

Sum over addresses. What multiplier does one particular x receive in the sum of ws? Exactly the total weight in its slice. Within a slot these totals are equal by balance. So the contribution of that slot is a common weight times the sum of its x values. It vanishes.

All that remains on the right is the old squared length. Even complex moves cannot squeeze L to zero.

## A polynomial that tells two sets apart

We need one result from algebraic geometry. Here is the precise form we borrow for our complex determinant-one moves.

### The orbit closure theorem

Take all the arrays obtainable from L by complex moves. The set of limits of these arrays, including the arrays themselves, is the common zero set of a family of complex polynomials in the entries.

This is the step that turns a question about distances into one about polynomials. An arbitrary closed set need not have this property. On a real line a polynomial vanishing on a whole interval vanishes everywhere.

Our closed set misses zero. At least one defining polynomial P must therefore be nonzero at zero. Divide it by P(0) and subtract the result from one. The resulting polynomial Q has the readings

> Q(0) = 0,      Q(gL) = 1.

There is a catch. We know how Q behaves on this orbit and at zero. An invariant has to give equal readings on every orbit. How do we teach Q to do that?

## Average the readings

Imagine first that there are just six allowed turns. Read Q after each turn and take the mean. Starting with an extra turn merely permutes the six readings, provided the turns form a group.

![Six readings in two orders with the same average.](figures/mean41.svg)

For all determinant-one unitary turns we use the continuous version of this mean. The group is compact. Its uniform probability measure, called Haar measure, is unchanged by an extra turn on either side.

Call the average of Q(kX) over these turns F(X). There are only finitely many monomials up to the degree of Q. We average their coefficients, so F is still a polynomial.

At zero every reading is zero. At L every reading is one. Neither value is lost. And F now survives all the turns.

We have deliberately averaged over a smaller group. There is no uniform probability distribution over arbitrarily large stretches. Why should our mean survive those too?

## Turn a phase into a stretch

Choose two positions in a slot. Multiply them by z and 1/z. For z on the complex unit circle this is a determinant-one unitary turn. The reading of F stays fixed.

Hold the input array X still. Subtract F(X) from the new reading. The difference is a finite sum of powers of z, some possibly negative. Multiply by a sufficiently high power of z to clear them.

We have an ordinary polynomial vanishing at every point of the unit circle. A nonzero polynomial has only finitely many roots. Our difference must vanish for every nonzero z.

In particular it vanishes for every positive stretch paired with its reciprocal. Such pairs build any positive diagonal of product one. Set each position in turn against the last.

In the singular value decomposition on page 877 the two unitary determinants multiply to one. Multiply the first unitary matrix by a unit scalar making its determinant one and the other by the reciprocal scalar. The scalars cancel.

So F survives every complex move. Since F is constant along the real sequence tending to L, we have F(T) = F(L) = 1.

## Where the integers enter

Separate F into pieces by degree. Apply invariance to tX and compare coefficients of t. Each piece is invariant on its own. The constant is zero and some positive degree piece is nonzero at T.

Fix that degree. Leave a blank for the coefficient of each possible monomial. Require that adding u times one row to another leave the polynomial unchanged. Compare coefficients of all powers of u and all products of scores, just as on page 872.

These are homogeneous linear equations in the blanks. Their entries are integers from expanding powers. Include every ordered pair in every slot. Row additions generate the determinant-one groups by elimination.

Row reduction gives a rational basis of solutions, also a basis over the complex numbers. If every basis polynomial vanished at T, so would the piece we just found. Choose one that survives and clear denominators.

### Result 41.1    An integral lower bound for capacity

For integral T its absolute reading is at least one. If C is the sum of absolute coefficients and d the degree, Chapter 37 now gives

> cap(T) ≥ (1/C)^(2/d).

We have proved that some certificate exists. We have yet to learn how far up the degrees we might have to look.

## Workshop    /    Two boards

### 1    A different last lamp

Replace the lower right score by x, leaving the other three at one. Which board can disappear? For which real x is the original squared length already twice the absolute determinant?

### 2    A better board

Take x = 3. Subtract the top row from the bottom row. Now use a column addition to obtain a diagonal board. Find a determinant-one stretch that brings its squared length down to four. Prove that four is best possible.

### 3    No missing products

Start with all quadratic monomials in a, b, c and d, including squares. Prove that a polynomial made of these monomials and conserved under both diagonal switches is a combination of ad and bc. Why can terms with the wrong multipliers not rescue each other?

### 4    Four addresses

Use the addresses on page 873. Prove that any balanced list of copies uses each of the four addresses equally often. Could a nonzero quadratic invariant detect an array supported on just these addresses?

## Workshop    /    From turns to stretches

### 5    A floor without a landing

Take two binary switches restricted to positive diagonal moves. Light addresses 11, 22 and 12 with score one. Show that the infimum of the squared length is two and that no such move attains it. Find a limiting board.

### 6    A finite circle

A polynomial reading has total degree at most three. We test the paired move of page 881 at seven distinct points of the unit circle, including one. If all seven readings equal the starting reading at a fixed input, prove that every positive paired stretch gives that reading at this input.

### 7    Build a stretch from additions

Multiply the three two-by-two matrices that add t times row two to row one, then -1/t times row one to row two, then t times row two to row one. Call the product J(t). What is J(t)J(-1)? Assume t is nonzero.

### 8    The cost of a certificate

For board B use the determinant and the coefficient sum from Chapter 37. What bound results? Find the best constant in the inequality |det X| ≤ C‖X‖² for real square boards of size two.

## Worked solutions    /    Two boards

### 1    A different last lamp

The determinant is x - 1. Only x = 1 permits disappearance, and page 869 supplies the moves. For x at most one, subtracting twice the absolute determinant from 3 + x² gives (x + 1)². For x at least one the difference is (x - 1)² + 4. Only x = -1 gives equality.

### 2    A better board

After the subtraction the rows are (1, 1) and (0, 2). Subtract column one from column two. The diagonal is now 1, 2. Multiply the first row by √2 and the second by its reciprocal. Both entries become √2. The sum of (a - d)² and (b + c)² is the squared length less twice the determinant, proving the lower bound.

### 3    No missing products

A diagonal move only multiplies each monomial by a scalar. Compare coefficients as polynomials in the four independent scores. Each monomial present must keep its own coefficient. Each must therefore use one score in each row and each column. Only ad and bc do so.

### 4    Four addresses

Write the multiplicities in the printed order as p, q, r, s. The three first-digit counts p + q, p + r and p + s must all equal half the total. Thus q = r = s and then p = q. Every surviving monomial has degree divisible by four. A quadratic invariant reads zero.

## Worked solutions    /    From turns to stretches

### 5    A floor without a landing

The scores at 11 and 22 have product one, so their squares sum to at least two. The third square stays positive. Take row factors t, 1/t and column factors 1/t, t. The diagonal stays fixed and the extra score is t². As t tends to zero we approach the identity board.

### 6    A finite circle

Each product uses at most three factors. Its powers of z lie between -3 and 3. After subtracting the starting reading and multiplying by the cube of z, the degree is at most six. Seven distinct roots force the zero polynomial. Divide back for any nonzero z.

### 7    Build a stretch from additions

On a column (a, b) the first step gives (a + tb, b). The second leaves the bottom entry at -a/t. The third gives (tb, -a/t). Applying J(-1) first therefore gives the combined output (ta, b/t). This also supplies the paired rescalings used during elimination. J(1) exchanges two rows with one sign change.

### 8    The cost of a certificate

The coefficient sum is two. With absolute reading two and degree two the bound is only one. The two sums of squares on page 870 and page 885 give the stronger constant one half for either sign. The identity board attains it. This constant recovers the full capacity four of B.

## What the pin could not tell us

Put the two original boards side by side again. The pin was right both times. Neither board could disappear using the two diagonal switches alone.

![The two original boards with their determinant readings.](figures/read41.svg)

On the left, a change of rows exposed an empty row. On the right, a difference of products ruled out every escape. For a larger array we may have no idea which products to try. We now know that if the array survives, some finite polynomial reading will account for it.

### Notes and sources    /    Derived here

[46] P. Bürgisser, A. Garg, R. Oliveira, M. Walter and A. Wigderson, Alternating minimization, scaling algorithms, and the null-cone problem from invariant theory. See the discussion of capacity and the null cone for the complex setting.

The algebraic input on page 879 is the equality of ordinary and Zariski closures for complex algebraic group orbits. The averaging step uses Haar probability on the product of special unitary groups. Pages 875-878 explain the passage from real moves to complex ones here.

Can the wires of Chapter 38 produce a surviving reading whenever one exists?
