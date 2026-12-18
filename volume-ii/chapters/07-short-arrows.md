# Short arrows in a rational plane

## The hundred extra steps

Here are the two integer arrows we left on page 135.

> U = (1,0,2)          W = (100,1,203).

Imagine someone has erased the history of the second arrow. We know the plane and the two arrows. We have no record of how many copies of U were added.

![Three possible replacements of W have the same signed areas. Their squared lengths are twenty-seven, ten and three.](figures/start7.svg)

Subtracting 100 copies gives (0,1,3), the familiar arrow V. Yet subtracting 101 copies gives (−1,1,1), which is shorter still.

### How would we know when to stop?

The three signed areas of the original frame are 1, 3 and −2. These small numbers survived a very long shear. We will use them to answer two questions. How short can the first arrow be? How short can we make a second arrow that leaves the line of the first?

## Two meanings of spanning

Take a plane P through the origin in ordinary coordinate space. Suppose it has two independent rational vectors. Clearing denominators gives two independent integer vectors. We want to understand all the integer points of P.

Write L for this collection. We can add its points and take negatives. Inside any bounded region only finitely many of them occur, since every coordinate has only finitely many possible integer values.

![The same square grid shown twice. Steps of length two along the horizontal direction miss every other column. Unit steps reach every point.](figures/skip7.svg)

On the ordinary coordinate plane, (2,0) and (0,1) span the plane when arbitrary real coefficients are allowed. Using only integer coefficients we cannot reach (1,0).

A lattice basis of L is a pair of independent arrows in L from which every member of L can be reached using integer coefficients. We will prove such a pair exists and then find one as short as possible.

## Which grid did we draw?

In our running example every point in the plane satisfies

> z = 2x + 3y.

Choose any integers x and y. The last coordinate is automatically an integer. Conversely, an integer point must have integer x and y. We obtain every point of L exactly once as xU + yV.

![A square of floor addresses and its tilted image. The same three marked addresses have matching labels in both drawings.](figures/grid7.svg)

Even the long pair U,W is a lattice basis because W = V + 100U and V = W − 100U. Each pair can make the other using integer coefficients.

### A warning about the drawing

The floor is a convenient address book. It does not give the lengths we seek. The floor step (1,0) has length 1 downstairs, but its lifted arrow U has length √5. We will measure lengths in the original space, using the ordinary Euclidean norm.

## When both arrows look primitive

Try A = U + V and B = U − V. In floor coordinates these are the steps (1,1) and (1,−1). Each arrow separately is primitive. No integer greater than 1 divides all its entries.

![A checkerboard of floor addresses. The diagonal steps reach exactly the points whose coordinates have the same parity.](figures/parity7.svg)

A walk of m steps along A and n along B reaches (m + n,m − n) on the floor. The two coordinates have the same parity. Conversely, if x and y have the same parity, their half-sum and half-difference are integers, and these give the required m and n.

We have missed half the grid. The missing point U is (A + B)/2. Neither arrow could be divided by 2 on its own. Their sum could.

### Where did the two go?

The three signed areas of A,B are −2, −6 and 4. A common factor has appeared in the list of areas, even though neither row has one.

## A prime shared by every shadow

Let A,B be any independent integer arrows in P. Form the list of all their two-column minors as in Chapter 6. Suppose a prime p divides every entry of this list.

If every coordinate of A is divisible by p, replace A by A/p. The plane stays fixed and every area is divided by p.

Otherwise choose a coordinate i where A has a nonzero remainder modulo p. There is a multiplier t such that B and tA agree at i modulo p. This uses the reciprocal of a nonzero remainder from page 75.

### Why one coordinate is enough

For any other coordinate j, the corresponding determinant vanishes modulo p. In words, the i entry of A times the j entry of B agrees with the j entry of A times the i entry of B.

Replace the i entry of B by t times the i entry of A in that congruence. Cancel the invertible i entry of A. The j entries of B and tA agree too.

Thus (B − tA)/p is an integer arrow. Replacing B by it divides every minor by p. We have found a smaller cell inside the same plane.

## Find the missing step

Try the rule on A = (1,1,5) and B = (1,−1,−1) from page 139. Every minor is even. The first coordinates agree modulo 2, so take t = 1.

> (B − A)/2 = (0,−1,−3) = −V.

![A diagonal cell on the floor is shown beside a smaller cell. Replacing one diagonal step by a vertical step gives a parallelogram of half the area.](figures/halve7.svg)

The diagram measures floor areas. Both actual areas are larger by the same factor √14. The new pair A,−V reaches U by addition and V by negation. It reaches the whole lattice.

### How long can this continue?

For a general pair take the greatest common divisor g of the absolute minors, ignoring zeros. Independence guarantees at least one nonzero minor. Each step on page 140 divides g by a prime factor.

A positive integer cannot keep decreasing forever. We arrive at a pair whose minors have greatest common divisor 1. We call the list primitive. There is still a proof to supply. Why does this guarantee that every integer point is reachable?

## No missing points

Let A,B have primitive minors. Take any integer point X of their plane. There are unique real numbers s and t with X = sA + tB.

Wedge with B. Since B ∧ B vanishes, we have

> X ∧ B = s(A ∧ B).

The left side has integer entries. Each minor of A,B becomes an integer when multiplied by s. Taking just one nonzero minor shows that s is rational.

### The denominator has nowhere to go

Write s in lowest terms. Its denominator must divide every minor, by the argument on page 87. Their common divisor is 1. So s is an integer. Using A ∧ X = t(A ∧ B) proves the same for t.

This proves existence of a lattice basis. It proves the converse test as well. If a prime divides every minor, page 140 supplies an integer point having a coefficient 1/p on one of the old arrows. Uniqueness of the real coefficients rules out an integer expression in that pair.

### Result 7.1    The primitive grid criterion

An integer frame reaches the full lattice exactly when its minors are primitive.

## Height becomes area

Tile P by translating the parallelogram of a lattice basis along its two edges. In basis coordinates this is the usual tiling by unit squares. The ordinary area of one tile, measured inside P, is called the covolume of L. Denote it by Δ.

![Two tilings of one lattice by sheared cells with equal area. A highlighted cell in each has one lattice point per tile when boundaries are assigned consistently.](figures/tile7.svg)

By page 142 any lattice basis has primitive minors. Their list is unique up to an overall sign, since all frames of P give the same projective point. By page 118 the Euclidean length of this list equals the area of the frame.

### Two heights, two rulers

Write E(P) for the Euclidean height and H(P) for the maximum height. On the primitive list they are its Euclidean length and its largest absolute entry. We have proved

> Δ = E(P).

In particular the tile area is independent of the chosen lattice basis. For the running plane, Δ = √14 and H(P) = 3.

## How much can one shadow tell us?

A plane in n coordinates has N = n(n − 1)/2 coordinate shadows. This counts the unordered pairs of axes. If the largest absolute entry in the primitive list is H, one square contributes H² and none contributes more.

> H ≤ Δ ≤ √N × H.

![The three absolute areas one three and two have squares one nine and four. Their sum fourteen lies between nine and twenty-seven.](figures/compare7.svg)

In three coordinates, knowing only H = 3 bounds the area between 3 and 3√3. Reading all three entries gives the sharper value √14.

### What about a frame with gaps?

If the original list had common divisor g, its Euclidean length would be gΔ. The area of any independent integer pair is therefore at least Δ, with equality exactly for a lattice basis.

A long thin parallelogram can have small area. To control the two side lengths we need to prevent the arrows from becoming nearly parallel.

## Slide the tip along a row

Start with a lattice basis A,B. Keep the shorter arrow A fixed. Replace B by B − kA, where k may be any integer. This preserves the lattice because we can add kA back. It preserves the wedge as well.

![Possible tips of the second arrow form a row. The point nearest the perpendicular from the origin gives the shortest replacement.](figures/slide7.svg)

All the tips lie on a line parallel to A, equally far apart. Drop a perpendicular to this line from the origin. The nearest tip to its foot gives the shortest replacement, by Pythagoras.

### Measure in copies of A

The component of B along A is tA. The perpendicular remainder satisfies (B − tA) · A = 0. Solving gives

> t = (A · B)/(A · A).

Choose k to be a nearest integer to t. After the slide, the part along A is at most half a copy of A in either direction. At a tie either nearest tip is equally good.

## Why 101 beats 100

For U = (1,0,2) and W = (100,1,203) the dot product is 100 + 406 = 506. The squared length of U is 5. Their projection coefficient is

> t = 506/5 = 101 + 1/5.

![The projection lies one fifth of a step past 101. The tips corresponding to 100 and 102 are farther away.](figures/round7.svg)

Subtract 101 copies of U. Write C = W − 101U = (−1,1,1). Its squared length is 3. The arrow we kept fixed has squared length 5. The newcomer is now shorter.

### Exchange roles

Fix C and reconsider U. Their dot product is −1 + 0 + 2 = 1. The new coefficient is 1/3. Zero is already its nearest integer. No further slide helps.

We are left with C,U. Their squared lengths are 3 and 5 and the squared area is 3 × 5 − 1² = 14. The long frame has become a short one. Could an entirely different choice do better?

## A stopping rule

Order the arrows so that A is no longer than B. If the component of B along A is at most half a copy in absolute value, stop. Otherwise make the nearest-integer slide from page 145. Order the resulting arrows again and repeat.

![Starting with a lattice basis, order the arrows and test the projection. A failed test leads to a strictly shorter second arrow and another ordering.](figures/loop7.svg)

When a slide is required, the absolute coefficient was greater than 1/2 and becomes at most 1/2. The perpendicular component stays fixed. The squared length of the sliding arrow strictly decreases.

Both squared lengths are integers. Their sum decreases at every slide, and exchanging the arrows leaves it unchanged. The process must stop.

### A reduced basis

This is two-dimensional Lagrange–Gauss reduction. Write a and b for the Euclidean lengths of the final arrows A,B. The stopping conditions are

> a ≤ b          and          2|A · B| ≤ a².

We still need to know what these two inequalities buy us.

## The altitude cannot disappear

Draw the reduced basis with A horizontal. Write h for the altitude of B above the line through A, using a positive distance. The horizontal component of B has length at most a/2. Since a ≤ b, it is also at most b/2.

![A right triangle shows the altitude, the horizontal projection bounded by half the base, and the sloping second arrow.](figures/alt7.svg)

Pythagoras gives

> h² ≥ b² − b²/4 = 3b²/4.

The area is base times altitude, so Δ = ah. Since h cannot exceed b, we have trapped the product of the two lengths.

> Δ ≤ ab ≤ 2Δ/√3.

The constant comes from the right triangle left over when the horizontal component takes up half the sloping side. We will see an integer plane that attains it exactly.

## Could a remote row do better?

Every lattice point is mA + nB for integers m,n. Fix n and vary m. The points form a row parallel to A. Its distance from the central line is |n|h.

![Five parallel rows labeled by the second coefficient. The circle of radius b reaches the neighboring rows but misses all more distant rows.](figures/rows7.svg)

On row zero the shortest nonzero choices are A and −A. On row one our final B is already as close to the origin as any tip on that row. This is precisely the nearest-integer test. Negation gives the same conclusion on row minus one.

On every remaining row, perpendicular distance alone is at least 2h. By page 148 this is at least √3 times b, which exceeds b.

We have exhausted the whole lattice. A is a shortest nonzero arrow. B is a shortest arrow independent of A. No distant combination can improve either choice.

## Two circles and a theorem

Grow a disk in the plane starting at the origin. Its first nonzero lattice contact occurs at radius λ₁. Keep growing until the captured arrows span the plane. Call this radius λ₂. These are the successive minima for the Euclidean disk.

![Two concentric circles around the origin. The smaller reaches a first pair of opposite points, the larger reaches an independent pair.](figures/disks7.svg)

Page 149 shows that λ₁ = a and λ₂ = b. In particular any two independent integer arrows, ordered by length, have lengths at least a and b respectively. At least one must leave the line of A.

### Short arrows in a rational plane

For every rational plane P, one lattice basis attains both minima simultaneously, and

> E(P) ≤ λ₁ λ₂ ≤ 2E(P)/√3.

For the running plane the product is √15. It lies between √14 and 2√14/√3. The same two arrows reach every integer point of the plane.

## What the height guarantees

Since λ₁ ≤ λ₂, the square of the first minimum cannot exceed the product. Since a nonzero integer vector has length at least 1, the second minimum cannot exceed the product either.

> λ₁² ≤ 2Δ/√3          λ₂ ≤ 2Δ/√3.

If only the maximum height H is available, replace Δ on the right by √N times H from page 144. In three ambient coordinates there are three shadows. The square roots cancel and we obtain

> λ₁² ≤ 2H          λ₂ ≤ 2H.

### Read this on the original frame

With H = 3, some first arrow has squared length at most 6. There is a second independent arrow of length at most 6. Our actual squared lengths were 3 and 5.

The two guarantees have different scales. One length is bounded by a square root of the height, the other by a multiple of the height. Is this difference a weakness in our proof?

## A long wait for the second arrow

Consider the plane in three coordinates spanned by

> A = (1,0,0)          B = (0,1,M)

for a positive integer M. Its integer points are exactly (x,y,My) for integers x,y. Its primitive areas are (1,M,0), so H = M and Δ = √(1 + M²).

![A rectangular lattice with unit horizontal spacing and rows separated by a long vertical gap. A disk can capture many points on one line before reaching a second direction.](figures/thin7.svg)

The drawing uses M = 4. The first arrow has length 1. Every point off its line has a nonzero integer y and therefore squared length at least 1 + M². The vector B attains that value.

As M grows, the second minimum grows at least as fast as M. A fixed constant times √M cannot control both lengths in every plane, even in three coordinates. The height controls their product much more naturally.

## Equal heights, different minima

Can two planes agree on both heights and still require different arrow lengths? In four coordinates take the following pairs.

![The first lattice has perpendicular spacings one and five. The second has perpendicular spacings square root of five in both directions. Both cells have area five.](figures/twins7.svg)

For the first plane use (1,0,0,0) and (0,3,4,0). Its nonzero minors are 3 and 4. For the second use (1,0,2,0) and (0,1,0,2). Its minors in the order of page 120 are (1,0,2,−2,0,4).

Both lists are primitive. Both maximum heights are 4. Both Euclidean heights are 5. Each pair is perpendicular and therefore reduced.

The first pair has lengths 1 and 5. The second has lengths √5 and √5. Even the two heights together leave room for different shapes. A single area measurement cannot tell us how the available length is shared.

## Where the constant is attained

Take the plane x + y + z = 0. Two arrows in it are

> A = (1,−1,0)          B = (1,0,−1).

Their minors are (1,−1,1). The list is primitive. The squared lengths are both 2 and the dot product is 1. The projection lands exactly at the halfway mark.

![A triangular lattice with six equally short neighbors. Two adjacent arrows form a sixty-degree angle and the perpendicular bisects the base.](figures/hex7.svg)

The pair is reduced, so both successive minima equal √2. The area is √3. Consequently

> λ₁ λ₂ = 2 = 2Δ/√3.

The upper constant is sharp even for planes cut out by a single integer equation in ordinary three-dimensional space. Perpendicular bases on page 153 show the lower constant is sharp too.

## Read an equation as a plane

Suppose we are given a single equation rather than two arrows.

> 2x + 3y + 5z = 0.

The coefficient triple is primitive. By page 111 a normal vector to the plane is obtained from its three areas by reversing their order and changing the middle sign. Reversing that operation gives the primitive list (5,−3,2), up to sign.

Thus H = 5 and Δ = √38. Page 151 guarantees a nonzero integer solution of squared length at most 10. Can we beat that by inspection?

### Begin with a small relation

Since 2 + 3 = 5, try A = (1,1,−1). For another solution set z = 0 and use B = (3,−2,0). Their minors are (−5,3,−2), so they reach all integer solutions.

Their squared lengths are 3 and 13. The dot product is 1. The pair is already reduced. We know the shortest solution and the shortest independent companion without searching a box of triples.

## A tensor with two different costs

Form the tensor A ⊗ B from two integer arrows. The Frobenius norm of its table is the product of their Euclidean lengths. Indeed, summing the squares of all products multiplies the two sums of squares.

The wedge A ∧ B measures area. For a lattice basis the Euclidean length of its minor list stays fixed at Δ. The ordinary tensor remembers how long the individual arrows were.

![The long frame U and W, the original frame U and V, and the reduced frame C and U share squared area fourteen. Their squared tensor norms are 256050, 50 and 15.](figures/cost7.svg)

### What reduction achieved

Among all lattice bases of this plane, the least possible Frobenius norm of the product table is λ₁ λ₂. The theorem on page 150 places that minimum between Δ and 2Δ/√3.

Changing the basis usually changes the tensor A ⊗ B itself. We optimized over different product tables subject to a common lattice condition. Compare this with the next question. What happens when the tensor itself must stay fixed?

## Workshop · find the full lattice

### 1   A hidden third

Use A = (1,0,2) and B = (1,3,11). Compute the three minors. Find an integer point missed by the pair and replace one arrow so the pair reaches the full lattice.

### 2   A different prime

The arrows are A = (2,1,0) and B = (1,3,5). Find a prime dividing every minor. Choose t between 0 and 4 so that (B − tA)/5 has integer coordinates. Verify that the replacement finishes the job.

### 3   A tempting shortcut

A student divides each row by its own greatest common divisor and declares the resulting pair a lattice basis. Find a counterexample in two coordinates. Explain how a minor detects the problem.

### 4   The cost of a shear

In the plane from page 136 let W = V + kU for an arbitrary integer k. Find the squared length of W in terms of k. Show by completing the square that the best k is −1. Why does that agree with subtracting 101 copies on page 146?

## Workshop · prove the lengths

### 5   Reduce the frame

Start with the integer arrows (2,1,0) and (7,4,1). Check that they reach the full lattice of their plane. Carry out the slides and exchanges. Find the two minima and verify both product bounds.

### 6   The halfway choice

Use the plane x + y + z = 0 on page 154. Find all six shortest nonzero arrows. Show that both nearest-integer choices at a halfway projection give the same second length.

### 7   An equation with a common factor

Find the maximum and Euclidean heights of the plane 6x − 8y + 10z = 0. Why is the length of the displayed coefficient vector too large? Give a bound on the squared length of a first arrow from the maximum height alone. Exhibit a solution meeting that bound or improving it.

### 8   Equal heights revisited

For the two planes on page 153 count the nonzero lattice points inside or on a disk of radius 2 centered at the origin. What happens to each count when the radius grows to √5? Explain why the area of a fundamental cell does not settle either count.

## Worked solutions    /    the missing points

### 1   Divide a difference

The minors are (3,9,−6). The point (B − A)/3 = (0,1,3) has coefficient 1/3 on B, so the old pair misses it. Taking this point in place of B gives (1,3,−2) as the new minors. They are primitive.

### 2   Cancel modulo five

The minors are (5,10,5). The second coordinate gives t = 3. Indeed B − 3A = (−5,0,5). With the new arrow (−1,0,1) the minors are (1,2,1). Their common divisor is 1.

### 3   Each row passes separately

Take (1,1) and (1,−1). Each row is primitive. Their determinant is −2. Both coordinates of any integer combination have the same parity, so the point (1,0) is missing.

### 4   Complete the square

The squared length is k² + 1 + (3 + 2k)². Rewriting gives

> 5k² + 12k + 10 = 5(k + 6/5)² + 14/5.

The nearest integer to −6/5 is −1. The starting coefficient on page 146 was 100. To finish at −1 we must subtract 101.

## Worked solutions    /    two shortest directions

### 5   Two slides to a right angle

The minors are (1,2,1). The projection coefficient is 18/5, so subtract four copies of (2,1,0). The result is (−1,0,1). Put this shorter arrow first. Its squared length is 2 and its dot product with the other arrow is −2. Add it to the other arrow to get (1,1,1). The pair is now perpendicular. The lengths are √2 and √3, giving product √6 = Δ, within both bounds.

### 6   Six neighbors

Squared length 1 is impossible since a single nonzero coordinate cannot sum to zero. Squared length 2 requires two entries of magnitude 1 with opposite signs. The six permutations of (1,−1,0) work. Both B and B − A have squared length 2.

### 7   Remove the common factor

The primitive normal is (3,−4,5). Thus H = 5 and Δ = √50. The old normal is twice as long. The bound is 10. The solution (1,2,1) has squared length 6.

### 8   Count the rows

The first lattice has four points other than zero at radius at most 2. They are the first two steps in either direction along its short axis. The count stays four at √5. The second lattice has none at radius 2 and four at √5, one step in each direction along either axis.

## A plane of solutions

A plane described by one equation and a plane described by two arrows gave us the same arithmetic object. The equation made it easy to test a proposed point. A lattice basis made it easy to write down every integer point.

What if we impose several equations at once? Their coefficient rows span a space of their own. The solution vectors are perpendicular to every row. We now have two spaces, with their own dimensions, their own lattices and their own lists of minors.

In three coordinates we passed between a plane and its normal by rearranging three numbers and changing a sign. Is there a similar rule when both spaces have dimension greater than one?

### Notes and sources    /    Classical

[11] Anthony Poëls and Damien Roy, Simultaneous rational approximation to successive powers of a real number, §2, formula (2.1). Their H denotes the Euclidean height written E here. Compare their covolume definition with page 143.

[12] Ravi Kannan, Algorithmic Geometry of Numbers, §2.5. Compare the discussion of two-dimensional reduction with pages 145–150. The proof here uses the rows of the lattice to explain why both shortest lengths are attained.
