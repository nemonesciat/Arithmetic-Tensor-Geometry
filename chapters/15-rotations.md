# The arithmetic of rotations

## The arrow we already had

On page 224 we found a lattice point (−3, 2) of squared length 13. Look back at the answer to a different problem on page 13. There we drew two arrows to make a square of area 13.

> u = (2, 3)       v = (−3, 2).

One of them is our point. Does the other belong to the same lattice? The membership test from page 223 is that the first coordinate minus five times the second must be divisible by 13.

![The arrows (2,3) and (−3,2) form adjacent sides of a square. Its opposite corner is (−1,5).](figures/oldsquare.svg)

For u the test gives 2 − 15 = −13. For v it gives −3 − 10 = −13. Both pass.

### Try a walk

The original lattice was built from the long step (13, 0) and the slanted step (5, 1). Can we reach both using only whole copies of u and v, forward or backward?

Start with the shorter target. What happens when you subtract one side of our square from the other?

## Two old steps from two new ones

Subtracting v from u gives (2 + 3, 3 − 2) = (5, 1). That gets us the shorter step. To travel horizontally we must make the vertical parts cancel. Two copies of u go up six units. Three backward copies of v go down six.

> 2u − 3v = (4, 6) − (−9, 6) = (13, 0).

![The first path takes u and then minus v. The second takes two u steps and three backward v steps to reach (13,0).](figures/twowalks.svg)

Every old walk can now be translated into the new steps. Replace each (13, 0) by 2u − 3v and each (5, 1) by u − v. Reverse the replacements for backward steps.

The other direction is already settled. Both u and v pass the membership test, and adding or subtracting multiples of 13 preserves divisibility by 13.

So the two systems reach exactly the same dots. Since u and v are perpendicular and nonzero, their addresses are unique. They form a lattice basis.

We have answered the question for 13. Did our luck depend on spotting two convenient arrows on page 13?

## A turn that respects divisibility

Write J for a counterclockwise quarter turn about the origin.

> J(x, y) = (−y, x).

Fix a prime p and an integer r with r² ≡ −1 modulo p. Page 227 supplied r for primes of the form 4k + 1.

Let L consist of the integer points with x ≡ ry modulo p. For the quarter turn to belong to L we need −y ≡ rx. Multiply by r.

> rx ≡ r²y ≡ −y    (mod p).

Every dot lands on a dot. Every dot can be reached too, since three more turns undo the first.

![Starting at (2,3), four quarter turns pass through (−3,2), (−2,−3) and (3,−2), then return to (2,3).](figures/turnorbit.svg)

### Where did the minus sign come from?

Two quarter turns reverse an arrow. Multiplying twice by r reverses a remainder. In each case the second step gives the negative of the starting value.

## A square inside the lattice

Chapter 14 gives us an arrow u = (x, y) in L with x² + y² = p. The previous page gives a second arrow v = Ju = (−y, x) in L.

Put the arrows into the columns of a matrix C. Pair every column with every column, as on page 63.

![The matrix C has columns (x,y) and (−y,x). Its Gram matrix has diagonal entries p and off-diagonal entries zero.](figures/gramturn.svg)

The mixed pairing is x(−y) + yx = 0. Each self-pairing is p. The Gram determinant is therefore p². Taking its positive square root gives the area of the square.

> area = √(p²) = p.

We can also read the signed area straight from C. Its determinant is x² + y² = p, positive because we turned counterclockwise.

### One gap remains

The integer combinations of these arrows form a lattice inside L. Such a lattice is called a sublattice. Its cell has area p. The original cell has area p as well.

On page 205 we proved that two bases of the same lattice give equal areas. Here we want to reason backward. What extra fact makes that possible?

## Why equal areas are enough here

One grid fits inside the other. That is the extra fact.

Let B have the old basis columns (p, 0) and (r, 1). Since both columns of C are in L, each has an integer address in B. Put the two addresses into the columns of U. Then

> C = BU.

The determinants of C and B are both p. Taking determinants gives p = p det U. Hence det U = 1.

### Undo an integer change of address

For a two-by-two matrix with determinant 1, the inverse is particularly simple.

![The inverse of the determinant-one matrix with rows a,b and c,d has rows d,−b and −c,a.](figures/unimodinverse.svg)

Multiply the two displayed matrices. The diagonal entries become ad − bc = 1 and the other two entries vanish. Every entry of the inverse is an integer.

We can therefore undo the address change using whole steps. Multiplying C on the right by the inverse of U recovers B. Both old basis arrows are integer combinations of the new ones.

So a single arrow of squared length p in L and its quarter turn generate all of L.

## An address for any destination

A proof that we can reach every dot is useful. A formula that tells us how to get there is better still.

Take a destination w = (X, Y) in L. We want m and n with w = mu + nv. Dot both sides with u. The v term drops out and the u term contributes mp. Repeat with v.

> m = (xX + yY)/p       n = (−yX + xY)/p.

These are the projection formulas from Chapter 3. We can also read m by dotting w with the single arrow u/p. Why are both readings whole numbers?

### Check the numerators directly

Both arrows satisfy the same congruence. Substitute x ≡ ry and X ≡ rY into the numerators, working modulo p.

> xX + yY ≡ (r² + 1)yY ≡ 0.

> −yX + xY ≡ −yrY + ryY ≡ 0.

This gives a second proof that the square basis works. The two perpendicular directions span the real plane. The congruences guarantee integer projection coefficients for every destination in L.

### A test drive

For p = 13 and u = (2, 3), take w = (7, 4). Its membership reading is 7 − 20 = −13. The formulas give m = 26/13 = 2 and n = −13/13 = −1. Indeed 2u − v = (7, 4).

## Equal area, different dots

On page 224 the point (3, 2) had squared length 13 but failed our membership test. There is a second square lattice waiting for it.

Replace the rule X ≡ 5Y by X ≡ −5Y modulo 13. The new rule accepts (3, 2), since 3 + 10 = 13. It rejects (−3, 2), since −3 + 10 = 7.

![Two grids of cell area thirteen. The first highlights (−3,2) and the second highlights (3,2). Reflecting across the vertical axis exchanges the grids.](figures/twothirteens.svg)

Reflecting the first grid across the vertical axis changes the sign of X. This takes the first rule into the second and preserves the area.

### What the determinant could not decide

Both square cells have area 13. Neither grid contains the other. The integer address matrix on page 236 was available only because we had checked membership first.

Now look back at the little matrix on page 5. Which sign of the rule for 5 will its columns obey?

## The matrix on page five

Read the columns of matrix B from Chapter 1. We will keep its original name on this page.

![Matrix B has rows 1,−2 and 2,1. Its columns give a square with corners at the origin, (1,2), (−2,1) and (−1,3).](figures/page3again.svg)

For the first column the expression X + 2Y gives 1 + 4 = 5. For the second it gives −2 + 2 = 0. The lattice rule is X ≡ −2Y modulo 5. The choice r = −2 works since its square is 4, one less than 5.

We have met this exact lattice before. On page 197 we called its rule X + 2Y = 5z. On page 203 we found the perpendicular basis (2, −1) and (1, 2).

Start instead at (1, 2) and turn it. The result is (−2, 1), the negative of that earlier first arrow. We have simply changed which edge of the same square we start from.

### Three readings of one matrix

Its columns give a maximum-area frame for their lengths. Its determinant tells us which prime makes them dependent after reduction. Its integer combinations now give every solution of a divisibility condition.

## What normalization changes

Write M(a, b) for the matrix with columns (a, b) and (−b, a). Applied to (s, t) it gives

> (as − bt, bs + at).

Expand the squared length. The mixed terms cancel.

> (as − bt)² + (bs + at)² = (a² + b²)(s² + t²).

For (a, b) nonzero, divide M by √(a² + b²). The result preserves length and orientation. It is a rotation.

![Under M(1,2) the horizontal unit vector goes to (1,2). After normalization its tip is on the unit circle along the same ray.](figures/normalizedray.svg)

### Which grid survives?

The normalized map sends (1, 0) to (1/√5, 2/√5) in this example. That point is off the integer grid. The unnormalized matrix sends the integer grid onto the lattice of page 239.

A quarter turn J preserves length, the ordinary grid and every lattice on page 234. Other rotations can preserve length while missing both grids.

## How many shortest arrows?

Return to the prime lattice L. Every point is mu + nv for integers m and n. Its squared length is

> p(m² + n²).

The smallest positive possibility is p. To attain it we need m² + n² = 1. There are just four addresses, obtained by putting a single 1 or −1 in one position and a zero in the other.

![The four shortest arrows end at u, v, −u and −v. In basis coordinates they are the four ordinary unit directions.](figures/fouraddresses.svg)

Thus every shortest arrow in L is a quarter turn, a half turn or a three-quarter turn of our first arrow, or the arrow itself.

### Could a longer arrow also generate the grid?

Try the arrow u + v. Its quarter turn is v − u. Both belong to L. Each has squared length 2p, so their square has twice the required area.

Their combinations have addresses (m − n, m + n) in our original square basis. Both entries have the same parity. The address (1, 0) is out of reach. A perfectly good square can miss half the dots.

## Did we find every representation?

Let p be an odd prime leaving remainder 1 modulo 4. Keep the root r of −1 from Chapter 14. Suppose someone gives us any integer pair (X, Y) with X² + Y² = p.

Work modulo p. We know r² ≡ −1, so

> (X − rY)(X + rY) ≡ X² + Y² ≡ 0.

A prime dividing a product divides at least one factor. Our pair belongs to one of the two lattices with rules X ≡ rY and X ≡ −rY.

Could it belong to both? Then p divides 2rY. Our prime is odd and cannot divide r, so p divides Y. The rule forces p to divide X as well. Then p² divides X² + Y², impossible when the sum is p.

### Count the points

The first lattice has exactly four points of squared length p by page 241. Reflecting across the vertical axis changes X to −X, taking those four points to the second lattice and back. The second lattice therefore has exactly four as well. There is no overlap at this length, and the factorization missed no solutions.

So an odd prime of this kind has exactly eight ordered, signed representations as a sum of two squares. They are the four turns of one arrow and the four turns of its reflection.

If we ignore signs and the order of the coordinates, just one representation remains.

## Eight points on a circle

Take p = 13. Mark every point of squared length 13. Color by the two rules on page 238.

![The circle of squared radius thirteen has eight integer points. The two sets of four are exchanged by reflection and each is preserved by quarter turns.](figures/eightcircle.svg)

Start at (2, 3). Its quarter turns visit (−3, 2), (−2, −3) and (3, −2). Reflect those four points across the vertical axis to obtain the other four.

The circle admits every rotation about its center. The colored dots place much stronger restrictions on a turn. To keep a particular color, the image of (2, 3) must be one of the four points of that color. Those four choices determine four possible rotations. All four work.

### Why we excluded 2

Modulo 2 the signs +1 and −1 give the same remainder. There is only one of our two grids. The equation X² + Y² = 2 has four ordered, signed solutions, with each coordinate equal to 1 or −1. The step where we cancelled a factor of 2 on page 242 would fail here.

## Put two squares to work

Use the matrix from page 239 and the matrix whose columns are (2, 3) and (−3, 2). Apply the second matrix first and then the first one. Recall that the rightmost factor acts first.

![The product of the matrices M(1,2) and M(2,3) is M(−4,7). Their determinants are five, thirteen and sixty-five.](figures/squareproduct.svg)

Check the first column. The horizontal coordinate is 1 × 2 − 2 × 3 = −4. The vertical coordinate is 2 × 2 + 1 × 3 = 7. The second column is the quarter turn of the first.

Taking determinants gives

> 5 × 13 = (−4)² + 7² = 65.

### Why does the pattern repeat?

For two arbitrary input pairs the same multiplication gives

> M(a, b) M(c, d) = M(ac − bd, ad + bc).

Taking determinants recovers the identity on page 240. Whenever two integers are sums of two squares, their product is a sum of two squares too. The matrix product supplies the actual coordinates.

But the product 65 has another representation. How might we find it by changing a sign?

## The second face of sixty-five

Reflect (2, 3) across the horizontal axis before using it in the product. The new input is (2, −3). Its squared length is still 13. Acting on this input with M(1, 2) gives

> (2 + 6, 4 − 3) = (8, 1).

Now we have 65 = 4² + 7² = 8² + 1². Neither changing signs nor exchanging coordinates will turn one pair into the other.

### Where did the prime argument break?

Modulo 65 we can take r = 8, since 8² + 1 = 65. Try the pair (4, 7) in the argument of page 242.

![The factors 4 minus 56 and 4 plus 56 are minus 52 and 60. One carries a factor 13 and the other carries a factor 5.](figures/splitfactors.svg)

Neither −52 nor 60 is divisible by 65. Their product is divisible by 65 because the two prime factors can go to different places.

The identity of page 242 still holds modulo 65. The inference from a product to one of its factors is the step that required a prime. Changing just that assumption has changed the number of ways to write the answer.

## An arithmetic for arrows

The multiplication rule on page 244 lets us calculate with pairs directly. Add pairs by adding their coordinates. Multiply them using

> (a, b) × (c, d) = (ac − bd, ad + bc).

Why should this multiplication behave sensibly? Each pair corresponds to exactly one matrix M(a, b). Matrix addition and multiplication give the same rules. In particular the way we group three factors makes no difference. The displayed formula also shows that exchanging the two factors leaves the answer unchanged.

### Give the quarter turn a name

The pair (1, 0) acts as the number 1. Its matrix is the identity. The pair (0, 1) acts as J, our quarter turn. Multiply it by itself.

> (0, 1) × (0, 1) = (−1, 0).

Write i for (0, 1). We now have i² = −1. With an ordinary number a represented by (a, 0), we can write the pair (a, b) as a + bi.

We have just built the complex numbers from real pairs. When a and b are integers, these numbers are called Gaussian integers. Their addition and multiplication stay inside the integer grid.

How much of ordinary integer arithmetic can we carry over to this grid? Division will be the first real test.

## A norm that multiplies

Reflect a + bi across the horizontal axis. The result a − bi is called its conjugate. Multiply the two and the imaginary terms disappear.

> (a + bi)(a − bi) = a² + b².

For a Gaussian integer z = a + bi we write N(z) = a² + b². This is the Gaussian integer norm. It is the determinant of M(a, b), so the product rule becomes

> N(zw) = N(z)N(w).

### Two uses of the word norm

The Euclidean norm from Chapter 3 is the length √(a² + b²). The arithmetic norm here is its square. Doubling both coordinates doubles the length and multiplies N by four. The two measurements answer different questions.

### The lattice returns

Take z = 2 + 3i. Multiply it by every Gaussian integer m + ni. The coordinate pairs you obtain are

> m(2, 3) + n(−3, 2).

That is exactly the lattice on page 232. An entire lattice has become the set of multiples of a single number.

### Units and cancellation

A unit has an inverse in the grid. Its norm must divide 1, so the units are 1, −1, i and −i. Each has its conjugate as inverse. Nonzero factors have positive norms, so their product cannot vanish. Thus zx = zy with z nonzero forces x = y by factoring z(x − y).

## Workshop • one arrow, many jobs

### 1   A destination without a map

Work with the rule X ≡ 5Y modulo 13 and u = (2, 3). Does (−8, 1) belong to the lattice? Find its address in the basis u, Ju. Check its squared length in two ways.

### 2   What survives a turn?

Take the lattice generated by (5, 0) and (0, 1). Give an arrow in this lattice whose quarter turn leaves the lattice. What happens to its length? Which step of our proof for the prime lattice is unavailable?

### 3   A new prime

Take p = 17 and r = 4. Start with (4, 1). Give the square basis and recover the old horizontal move (17, 0) from it. Write down all eight signed, ordered solutions of X² + Y² = 17.

### 4   A product with two answers

Use 5 = 1² + 2² and 17 = 4² + 1². Multiply the pair (1, 2) first by (4, 1) and then, in a separate experiment, by (4, −1). Find two representations of 85.

### 5   Which arrows have inverses?

Find every Gaussian integer z for which there is a Gaussian integer w with zw = 1. Use the norm to limit the possibilities, then check them by multiplication.

## Solutions • recover the walk

### 1   A destination without a map

The test gives −8 − 5 = −13, so the point belongs. Its two dot products with (2, 3) and (−3, 2) are −16 + 3 = −13 and 24 + 2 = 26. Divide by 13 to get (−1, 2).

Walking gives −(2, 3) + 2(−3, 2) = (−8, 1). The squared length is 64 + 1 = 65 in ordinary coordinates. The square basis gives 13 times (1 + 4), again 65.

### 2   A turn that misses

The arrow (0, 1) is present. Its quarter turn (−1, 0) is missing because the first coordinate must be a multiple of 5. Both arrows have length 1.

The rule here is X ≡ 0 × Y modulo 5. The number r = 0 fails the condition r² ≡ −1. The calculation on page 234 cannot force the rotated point back into this grid.

### 3   A new prime

The square basis is u = (4, 1), v = (−1, 4). The horizontal move is 4u − v = (17, 0). The first four points are (4, 1), (−1, 4), (−4, −1) and (1, −4). The reflected four are (−4, 1), (1, 4), (4, −1) and (−1, −4).

## Solutions • multiplication and division

### 4   Two products

The first product is (4 − 2, 1 + 8) = (2, 9). Reversing the sign of the second input’s vertical coordinate gives (4 + 2, −1 + 8) = (6, 7).

> 2² + 9² = 4 + 81 = 85 = 36 + 49 = 6² + 7².

### 5   The reversible arrows

If zw = 1, then N(z)N(w) = 1. Both norms must be 1. The only integer arrows of squared length 1 are the four unit directions. They give 1, −1, i and −i.

The first two are their own inverses. The last two are inverses of each other because i(−i) = −i² = 1. An element with a multiplicative inverse in the same number system is called a unit.

Multiplying by a unit turns the grid through a multiple of a quarter turn. These are precisely the rotations about the origin that carry the ordinary integer grid onto itself. The image of (1, 0) has to be one of the four unit arrows.

### A question to carry forward

Ordinary division of 17 by 5 gives 3 with remainder 2. The remainder is smaller than the divisor. On the Gaussian integer grid, what should we do when the exact quotient falls between lattice points? Can choosing a nearby dot guarantee a remainder of smaller norm?
