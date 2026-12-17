# Lattices and fundamental regions

## A sheet of paper with missing dots

Take the row (1, 2, −5). A list of integer weights (x, y, z) gives a zero reading precisely when

> x + 2y = 5z.

Try solving for z. Once you choose x and y, the only possible answer is (x + 2y)/5. Sometimes it is an integer. On a sheet of graph paper put a dot at each pair that works.

![In the integer grid from minus five to five, the highlighted dots are precisely the points with x plus twice y divisible by five.](figures/allowedpairs.svg)

At height y = 0, keep every fifth dot starting at the origin. At height y = 1, keep every fifth dot starting at x = −2. Each time you go up one row, the pattern slides two places to the left.

Each dot recovers a whole solution, including z. One caution from Chapter 12 matters here. Distance on the paper measures x and y alone. To check the height of a solution we must also check z.

Can we read the size of a small solution from the way the dots repeat?

## Two moves reach every dot

Start at the origin. A move of five steps to the right stays in the pattern. So does a move of two steps left and one up. Call these moves a and b.

> a = (5, 0)       b = (−2, 1).

Each move can also be made backward. To reach (1, 2), make one a move and two b moves. The order makes no difference.

![One move from the origin to (5,0), followed by two moves of (−2,1), reaches (1,2).](figures/reachpair.svg)

### Could there be dots we have missed?

Take any allowed pair (x, y). We know x + 2y = 5z for an integer z. Make z copies of a and y copies of b, interpreting a negative count as backward moves. The result is

> za + yb = (5z − 2y, y) = (x, y).

Conversely every integer combination works. Its first coordinate plus twice its second is a multiple of 5.

The two moves are independent. Every dot has just one address in these moves. We call them a lattice basis.

## Same arrows, different permissions

Take two independent arrows in a plane. Allow all real multiples and sums, and we can reach the whole plane. Allow only integer multiples and sums, and we get a lattice. Call our particular lattice L.

![Real combinations fill a parallelogram. Integer combinations give only the corners in a single closed basis cell.](figures/realandinteger.svg)

Consider the halfway point of the move a. It has coordinates (5/2, 0). It lies in the real span, but making half a move is forbidden in our lattice.

Even the integer point (1, 0) is missing. Its address uses one fifth of a and none of b. Being an integer point in the original grid and having an integer address in our basis are different requirements.

### Two meanings of basis

The pair of arrows 2a and b is still a basis of the real plane. But integer combinations of those moves can never reach a. In the original addresses the first count would have to be both even and equal to 1.

A pair of independent lattice arrows can therefore generate only part of the lattice. We will need a way to recognize when we have all of it.

## One cell and its neighbors

Draw the parallelogram whose corners are 0, a, b and a + b. Slide it by every lattice vector. The copies cover the plane like tiles.

![A parallelogram with sides (5,0) and (−2,1) highlighted among neighboring translates.](figures/cellneighbors.svg)

A point strictly inside one tile belongs to no other. On an edge we appear to have two owners. At a corner there are four. We want each point to have exactly one address, including those on the seams.

### Give each edge one owner

Keep the points sa + tb for which

> 0 ≤ s < 1       and       0 ≤ t < 1.

We include the edges where a coordinate is zero and exclude those where it is one. Only the corner at the origin survives. This is a half-open fundamental parallelogram.

A fundamental region gives one representative of each group of points that differ by lattice moves. The parallelogram is a particularly convenient choice. Let us prove that it really does the job.

## A remainder in two directions

Division by 5 leaves an integer remainder from 0 through 4. Our parallelogram gives a similar operation for every point of the plane, even a point with fractional coordinates.

Write a point as sa + tb. Split each coefficient into an integer and a remainder in the interval from 0 inclusive to 1 exclusive. For a negative coefficient take care to round down.

![The address (2.3, minus 0.4) splits into the integer address (2, minus 1) and the cell address (0.3, 0.6).](figures/celladdress.svg)

For instance, −0.4 is −1 + 0.6. Subtracting the integer moves leaves the point 0.3a + 0.6b inside our cell. Call the remaining point the cell remainder.

### Why is it unique?

If two points in the cell differ by a lattice move, their two address differences must be integers. But each difference lies strictly between −1 and 1. Both must be zero.

Every point therefore has exactly one remainder. Two points have the same remainder precisely when their difference belongs to L. This last sentence will do the work of the pigeonhole principle from Chapter 12.

## Why the number five appears twice

The determinant of the two moves a = (5, 0) and b = (−2, 1) is 5. The cell has area 5. We also kept one dot in every five on each horizontal grid line. Is the agreement accidental?

Take the ordinary integer grid and sort its points by the remainder of x + 2y upon division by 5.

![A five-color residue chart. Each horizontal row contains all five residues once. Moving one step up advances the residue by two.](figures/fiveresidues.svg)

Two integer points have the same color exactly when their difference lies in L. There are five classes, represented by (0, 0), (1, 0), (2, 0), (3, 0) and (4, 0). These are also precisely the integer points in our half-open cell. Indeed its vertical coordinate must be an integer from 0 inclusive to 1 exclusive.

The number of classes is called the index of L in the integer grid. Here we have computed both the index and the area directly. Before trusting the area as a measurement of the lattice, we must show that a different choice of moves cannot change it.

## A square that was there all along

The original moves made a rather flat cell. Try two different arrows between the same dots.

> u = (2, −1)       v = (1, 2).

Their dot product is 2 − 2 = 0. Each has squared length 5. They bound a square of side √5 and area 5.

![The original slanted parallelogram and the new rotated square are drawn on the same lattice at the same scale.](figures/equaltiles.svg)

### Check both directions

We have u = −b and v = a + 2b. So every new move is made of old moves. Conversely b = −u and a = v + 2u. Every old move is made of new ones. The coefficients in both directions are integers.

The new arrows give a basis of exactly the same lattice. Replacing a by 2a on page 199 failed this second check.

The square makes something immediately visible. A single step along either new edge has length √5. Can combining several steps produce a shorter nonzero arrow?

## The shortest arrow

An arbitrary lattice arrow is mu + nv for integers m and n. Since the two basis arrows are perpendicular, the mixed term in its squared length vanishes.

> |mu + nv|² = 5m² + 5n².

Here the bars denote Euclidean length. Unless both counts vanish, m² + n² is at least 1. So the shortest nonzero length is √5. It is attained by u, v and their negatives.

![Four nearest neighbors at distance square root of five around the origin. A smaller axis-aligned box contains no other lattice point.](figures/shortestfour.svg)

### What about our original three weights?

The arrow u = (2, −1) gives z = 0. The arrow v = (1, 2) gives z = 1. Both triples have height 2.

Could height 1 work? If |x| and |y| are at most 1, then x² + y² is at most 2. We just proved it must be at least 5 for a nonzero lattice pair. The pair (0, 0) forces z = 0 as well.

So the minimum nonzero height is 2. We used a Euclidean calculation to answer a question about the largest coordinate.

## Why every basis gives the same area

Put the arrows of a lattice basis into the columns of a matrix B. Let C be a second basis matrix for the same lattice. Every column of C has an integer address in B. Collect those addresses in a matrix U.

> C = BU.

We can also go back, so B = CV for an integer matrix V. Substitution gives B = BUV. Since B is invertible, UV is the identity.

### A small fact with large consequences

Let U have rows (a,b), (c,d) and V have rows (e,f), (g,h). Multiplying out UV and expanding shows (ae + bg)(cf + dh) − (af + bh)(ce + dg) = (ad − bc)(eh − fg). So det(UV) = det U × det V. Here UV leaves the unit square unchanged.

> det U × det V = 1.

Both determinants are integers. Either both are 1 or both are −1. A square integer matrix with determinant 1 or −1 is called unimodular.

Consequently the absolute determinants of B and C agree. This common area is called the covolume of the plane lattice. It measures the area of one fundamental cell.

For a quick contrast, replacing a by 2a doubles the area. No rearrangement of integer moves can make the resulting pair a basis of the original lattice.

We used ordinary two-by-two determinant rules throughout. In higher dimensions the same argument gives the volume of a full-dimensional basis cell.

## Which plane did we measure?

We drew dots at (x, y) and recovered z from the equation. The actual triples live in a tilted plane in three-dimensional space. Does lifting the dots back into that plane preserve the area 5?

Lift the square basis, keeping track of the last coordinate.

![Two projected vectors have squared lengths five and five. Their lifts have squared lengths five and six. Both dot products are zero.](figures/liftbasis.svg)

The lifted arrows still have dot product zero, since the extra contribution is 0 × 1. But the second arrow now has squared length 6. The square becomes a rectangle of area √30.

### Check with the Gram matrix

The matrix of pairings of the lifted arrows has diagonal entries 5 and 6 and two zero off-diagonal entries. Its determinant is 30. Page 65 introduced the geometry behind taking the square root of this number.

Every integer solution has a unique projected pair. The projection preserves addition and loses no information about which triple we mean. Yet the cell areas differ.

Both answers are useful. When comparing areas, make sure the region and its lattice cell are measured in the same plane.

## More area than one cell can hold

In Chapter 12 we put 16 lists into 15 integer positions. Now imagine trying to fit a sheet of area 6 into a cell of area 5. We are allowed to cut the sheet and slide the pieces. We cannot stretch them.

Take any bounded polygonal region in the plane. Cut it along the edges of the lattice tiles. Move each piece back to the original cell by subtracting the lattice vector that located its tile.

![A rectangle of width three and height two crosses tiles of width five and height one. Sliding its upper half by (2, minus 1) makes the pieces overlap inside a rectangular fundamental region.](figures/foldarea.svg)

For the picture we used a different fundamental region. Move vertically into the strip 0 ≤ y < 1 using whole b moves, then horizontally into 0 ≤ x < 5 using whole a moves. Each choice is unique. The resulting rectangle also has area 5.

In the picture the lower strip spans x from 0 to 3. The upper strip moves right by 2 as it comes down. It now spans 2 to 5. The overlap has width 1.

What does a point in that overlap tell us about the original sheet?

## The pigeonhole principle for area

Choose the point (2.5, 0.5) in the overlap on page 207. It came from two different points in the original rectangle.

> (2.5, 0.5)       and       (0.5, 1.5).

Subtract the second from the first. The answer is (2, −1), our lattice arrow u. Neither original point needed to have integer coordinates.

### Blichfeldt’s lemma in the plane

If a bounded polygonal region has area strictly greater than the covolume of a plane lattice, it contains two distinct points whose difference belongs to the lattice. [15]

Here is the proof. Only finitely many tiles meet the bounded region. To see why, express the region in basis coordinates. Its coordinates stay bounded, so only finitely many integer addresses occur.

Slide each piece to the original cell. Translations preserve area. If the pieces had no overlap, their total area could not exceed the cell area. The strict inequality forces overlap of positive area, so we can even avoid the cut edges.

Two pieces arriving at the same place came from different tiles. Undoing the two translations gives two distinct points that differ by a lattice vector.

### Why strictly greater?

The half-open cell itself has exactly the cell area. Page 201 proves that no two distinct points in it can differ by a lattice vector.

## A solution from area alone

Forget for a moment that we found a perpendicular basis. Suppose all we know is that the projected lattice has covolume 5.

Draw a square of side 5/2 with sides parallel to the axes. Its area is 25/4, greater than 5. Page 208 produces two distinct points inside it whose difference (x, y) belongs to the lattice.

![Two points of a square of side five halves. The horizontal and vertical components of their difference are bounded by that side length.](figures/differencebox.svg)

Each coordinate difference has magnitude at most 5/2. The difference is a lattice point, so each coordinate is an integer. That brings the bound down to 2.

Because z = (x + 2y)/5, its magnitude is at most (2 + 4)/5 = 6/5. It too is an integer, so its magnitude is at most 1.

We have proved the existence of a nonzero triple of height at most 2 using only the cell area and the equation.

### What did the proof leave out?

It did not tell us which two points overlapped. It did not exclude height 1. Page 204 gave both an example and a lower bound by using more of the geometry.

## Same area, different lengths

Compare our lattice with the one generated by (5, 0) and (0, 1). Both have covolume 5. The second lattice has a nonzero arrow of length 1. Our shortest length was √5.

![A rotated square and a rectangular cell at equal scale. The rectangular grid has much closer neighbors in the vertical direction.](figures/differentneighbors.svg)

An area guarantee can work for both lattices without determining the shortest length of either one.

### A subtle point about the sheet

Slide the square on page 209 a hundred units away. The argument still gives a small lattice difference. The two points move together, so their difference is unchanged. We never claimed the original sheet had to contain a lattice point.

For a striking example, take the open strip 0 < x < 1 in the rectangular lattice above. All lattice points have x a multiple of 5. A rectangle inside that strip can be as tall as we like and still miss every lattice point.

What additional shape conditions would force a nonzero lattice point inside the region itself? Keep this distinction in mind for the next chapter.

## Workshop • choose the right cell

### 1   Recover a dot

Take the pair (−3, 4). Find z. Write the pair in the basis a, b from page 198 and again in the perpendicular basis u, v. Check its squared length using the two perpendicular counts.

### 2   Whose tile is it?

A point has address (−1.2, 3) in the basis a, b. Find its integer moves and its cell remainder. Give the remaining point in ordinary coordinates. Why does the second remainder have to be zero?

### 3   Two promising arrows

Someone proposes u + v and u − v as a new basis. Both are lattice arrows. Compute their cell area. Can you reach u using whole numbers of these moves?

### 4   A sheet with no dots

For the lattice generated by (5, 0) and (0, 1), give a rectangle of area greater than 5 that contains no lattice point. Find two points inside it whose difference is a nonzero lattice vector.

### 5   A fresh equation

Take x + 3y = 7z. Find a basis of the projected lattice and its cell area. Use a square of side 8/3 to guarantee a nonzero solution of height at most 2. Then find one by hand.

## Solutions • track the addresses

### 1   The same dot twice

The numerator −3 + 2 × 4 is 5, so z = 1. The first address is (1, 4). Indeed a + 4b = (5 − 8, 4).

For the second address use a = v + 2u and b = −u. We obtain v − 2u. Its squared length is 5 × (1 + 4) = 25. The original coordinates give 9 + 16 = 25 as well.

### 2   A point on an edge

Write −1.2 = −2 + 0.8 and 3 = 3 + 0. The integer address is (−2, 3). The remainder is 0.8a + 0b = (4, 0). Taking 2 + 1 in the second coordinate would put the point on the excluded edge of the cell.

### 3   Twice the area

The new arrows are (3, 1) and (1, −3). Their determinant is −9 − 1 = −10. The area is 10, twice what we need.

To reach u we would want m(u + v) + n(u − v) = u. Comparing coefficients gives m + n = 1 and m − n = 0. This requires m = n = 1/2. Both arrows together can reach 2u, but they cannot reach u.

## Solutions • count by area

### 4   A rectangle between columns

Take 1 ≤ x ≤ 3 and 0 ≤ y ≤ 3. Its area is 6. It misses the lattice because x cannot be a multiple of 5. Yet the interior points (2, 2) and (2, 1) differ by (0, 1), a lattice arrow.

### 5   Seven units of area

Use the moves (7, 0) and (−3, 1). Every allowed point is z copies of the first plus y copies of the second. Conversely these moves preserve divisibility of x + 3y by 7. Their determinant is 7.

The square has area 64/9, just above 7. The difference given by page 208 has integer coordinates of magnitude at most 8/3, hence at most 2. The last coordinate has magnitude at most (2 + 6)/7 = 8/7. It is an integer, so at most 1 in magnitude. One solution is (1, 2, 1).

### Further reading

[15] N. Mascot, “Minkowski’s theorem on lattices,” section 7.3, Lemma 7.3.1. Compare the general volume argument with our cut-and-slide proof.

### A question to carry forward

Take a shape centered at the origin and shrink it by half in every direction. If two points lie in the smaller shape, when must their difference land in the original one?
