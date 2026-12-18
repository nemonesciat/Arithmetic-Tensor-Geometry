# How many short solutions?

## Six arrows on one sheet

A machine accepts four integers and returns a single number.

> (x,y,z,w)   gives   x + y + z + 3w.

We want inputs that return zero. Four slots and one equation leave room for three independent solutions. Here are six of the shortest nonzero inputs. Each tip stands for one input. O is the all-zero input.

![Six short vectors in the solution plane w = 0. Opposite tips represent opposite inputs.](figures/ring9.svg)

Two tips are A = (1,-1,0,0) and B = (0,1,-1,0). Add them to get C = (1,0,-1,0). The other three are their negatives.

All six have length √2. None can take us off the sheet w = 0, even if we add them as often as we please.

How far must we reach for a third independent solution?

## A third step out of the sheet

Within the solution space, w = 0 leaves x + y + z = 0. Every point on this sheet is a combination of A and B. Indeed,

> (x,y,z,0) = xA - zB.

So any third independent solution must have w different from zero. Set w equal to 1. The other entries must sum to -3. Sharing the sum evenly suggests D = (-1,-1,-1,1).

![Three parallel layers of the solution lattice. D connects the origin to the middle of the layer above it.](figures/layers9.svg)

The hexagon on page 185 is now seen almost edge-on. All three sheets lie inside the solution space. Each step by D raises w by one.

D has length 2. Could a shorter arrow escape? Below squared length 4 every entry is 0, 1 or -1. With one unit spent on w, at most two units remain. They cannot supply a sum of magnitude 3.

No unit input works because every coefficient is nonzero. Our three lengths are √2, √2 and 2.

## Change one coefficient

Replace 3 by 3m, where m is a positive integer. The six arrows in the first sheet stay put. The new step to w = 1 is

> D = (-m,-m,-m,1).

Its dot products with A and B are zero. For any integer solution X, subtract wD. The last entry becomes zero, so what remains lies on the first sheet. We have split X into perpendicular parts.

> ‖X‖² = ‖X - wD‖² + w²(3m² + 1).

![Two edge-on views of parallel layers at m equal to one and two. The spacing within a layer is unchanged.](figures/gap9.svg)

Every escape has length at least √(3m² + 1), and D reaches that bound. We can make the third length as large as we wish while keeping the first two fixed.

### What else grows?

The primitive normal is (1,1,1,3m). Its length is √(3 + 9m²). By Chapter 8 this is also the Euclidean height of the solution space. Compare it with the product of our three lengths. Their ratio stays fixed.

## The moments when the span grows

Inside a lattice of dimension r, expand a closed ball about the origin. Record the smallest radius at which the enclosed arrows span at least j dimensions. This is the j-th successive minimum. We write λ(j) for it, so λ(1) is the λ₁ of Chapter 7.

![The dimension of the span jumps from zero to two at square root of two, then to three at two.](figures/jump9.svg)

The first two records coincide on page 185. One radius can supply several new independent directions.

### Choose arrows in order

Pick a shortest nonzero arrow. Next pick a shortest arrow outside the line it spans. Continue by always choosing a shortest arrow outside the span already obtained. In a bounded ball the coefficients in a fixed lattice basis are bounded too. Only finitely many integer lists fit, so a shortest eligible arrow exists.

Why does step j give exactly λ(j)? By that radius there are j independent arrows, so at least one escapes the previous span. Conversely, the lengths we choose never decrease as the forbidden span grows. At step j the chosen arrows themselves witness j independent directions within the current radius.

## Which cell measures the space?

Let V be an r-dimensional rational subspace of ordinary n-dimensional space. Our lattice L consists of all integer points in V. We will need the volume of a cell that tiles V by translations from L.

Start with r independent rational rows spanning V. Clear denominators. The resulting integer rows generate a grid, but there can be points of L between its cells.

![A coarse grid from two diagonal steps and the finer grid obtained by inserting a missing point.](figures/index9.svg)

In Chapter 7 we repaired this problem for a plane. The same repair works in every dimension. Put the rows in a matrix B. Keep any r columns at a time and take the determinant. Let g be the positive greatest common divisor of all these maximal minors.

### The test

The rows generate all of L by integer combinations exactly when g = 1. In the drawing the two diagonal steps (1,1) and (1,-1) have determinant -2. Their half-sum is the missing step (1,0).

How could a common prime divisor tell us which combination to divide?

## Dividing a combination

Suppose a prime p divides g. Reduce the entries of B modulo p. Every maximal minor becomes zero. If elimination could find r pivots, those pivot columns would form an invertible square table, which is impossible. The rows therefore have a nontrivial dependence modulo p.

Lift its coefficients to integers between 0 and p - 1. Every coordinate of the resulting combination is divisible by p. Dividing by p gives an integer point of V. At least one coefficient in the original basis is now a noninteger, so this point was missing.

### Repair one row

Choose a nonzero coefficient and multiply the modular dependence by its inverse modulo p before lifting. The chosen coefficient is now 1. Replace that row by the divided combination.

Every maximal minor is divided by p. In the determinant expansion, all contributions from other rows vanish by repetition. The old row can also be recovered by multiplying the new row by p and subtracting the other terms. The grid grows and g decreases until it reaches 1.

### Why we can stop

Write an integer point of V in the new rows. In any nonsingular selection of columns, Cramer's rule expresses each coefficient as an integer divided by that minor. Its reduced denominator divides every nonzero minor. With gcd 1 all coefficients are integers. We have a lattice basis.

## The volume hidden in the list

Use the lattice basis just obtained. Its cell volume is the covolume of L. As in Chapter 7, measure volume inside V, even when V sits in a larger space.

The squared volume of the cell is det(BB^T). To see this, use perpendicular unit axes inside V. The rows now have a square coordinate table R. Dot products have not changed, so BB^T = RR^T. Taking determinants gives (det R)².

### Why all the squares add

Call the columns of B the arrows b(1) through b(n). Column j of BB^T is a sum of the columns b(i), each multiplied by the entry in row j, column i of B. Expand the determinant one column at a time.

A repeated column choice contributes zero. Group the surviving choices according to the set I of r different columns they use. In increasing order these columns give the minor M(I). Each other ordering changes it by the sign of the permutation.

Each product picks one entry from each row and each selected column. Their signed sum is exactly the determinant of B in those columns. This supplies a second copy of M(I).

### Result 9.1    Squared volume from maximal minors

> det(BB^T) = sum of M(I)² over all I.

This is the Gram case of the Cauchy-Binet formula. The list is primitive, so the cell volume equals E(V), the Euclidean height. Write E for this number.

## A floor under the product

Take any r independent lattice arrows. Use the lattice basis from page 190 to express them as rows of a square integer matrix T. Its determinant is a nonzero integer.

The new cell has volume |det T| times E. Thus every such volume is a positive integer multiple of E.

![A slanted parallelepiped with its perpendicular height and a rectangular box with the same edge lengths.](figures/cells9.svg)

On the other hand the volume cannot exceed the product of the edge lengths. Build the cell one edge at a time. Only the component perpendicular to the previous span contributes to the next height, and that component is at most the full length.

Let P be the product of the lengths chosen on page 188.

> E ≤ |det T| E ≤ P.

This is the easy direction. Can P be many times larger than E? To get an upper bound we need a region that is large precisely when P is large.

## An empty region has a limit

Recall the argument behind Minkowski's first theorem in Volume I. Let K be a bounded open convex region centered symmetrically about zero in our r-dimensional space. Assume its only lattice point is zero.

Shrink K by a factor of two about the origin. If two distinct points u and v in the smaller region differ by a lattice arrow, then 2u and -2v lie in K. By convexity their midpoint u - v lies in K. That contradicts our assumption.

![Two points in the half region give opposite doubled points in the full region, with their midpoint highlighted.](figures/mid9.svg)

Cut the half-sized region along the lattice cells. Translate each piece into one fixed cell, using half-open cells so boundaries are assigned once. The pieces cannot overlap. An overlap would give the forbidden pair u and v.

The pieces fit in volume E. Halving every dimension divided volume by 2^r. We have proved

> volume of K ≤ 2^r E.

An open ball of radius λ(1) works. Its volume only tells us about the first minimum. How can we give each minimum its own axis?

## Turn the axes, keep the spans

Return to the sequence of chosen arrows. The first gives a line, the first two give a plane, and so on. We can attach perpendicular unit axes to this growing sequence of spaces.

![An oblique second arrow with its projection removed, leaving a perpendicular unit direction.](figures/axes9.svg)

Normalize the first arrow to get e₁. From the second subtract its projection onto e₁ and normalize the remainder to get e₂. At each later step subtract the projections onto all earlier unit axes. Independence keeps the remainder nonzero.

### What survives this change?

For every j the first j new axes span exactly the space of the first j chosen arrows. Indeed, at step j we only subtract a member of the previous span and rescale by a nonzero number. Both operations can be undone.

The new axes need not be lattice arrows. They are a measuring device. We keep the original lattice fixed and measure where its points fall relative to these perpendicular directions.

## An ellipsoid fitted to the minima

Along the first new axis mark a distance λ(1) on each side of zero. Along the second mark λ(2). Continue until every axis has its own length. Stretch the open unit ball along these axes by the indicated factors.

![A cutaway of the ellipsoid for the running example with its circular equator and taller third axis.](figures/egg9.svg)

For the example on page 185 the first two semiaxes have length √2 and the third has length 2. In the perpendicular coordinates (a,b,c) the interior is given by

> a²/2 + b²/2 + c²/4 < 1.

The equator excludes every nonzero lattice point of the first sheet. Outside that sheet every lattice arrow has length at least 2. The entire open ellipsoid lies inside the ball of radius 2.

For many unequal axes there are more intermediate cases. One choice of coordinate handles them all.

## The last nonzero coordinate

Take a nonzero lattice point X. Write its coordinates along the new perpendicular axes and find the last nonzero one. Call its position j.

![A coordinate list whose last nonzero entry is third. The later entries vanish.](figures/last9.svg)

X lies outside the span of the first j - 1 chosen arrows. At step j it was eligible to be chosen. Since we chose a shortest eligible arrow,

> ‖X‖ ≥ λ(j).

Now suppose X were inside the ellipsoid. Divide each coordinate by its own semiaxis. The squares of the resulting numbers sum to less than 1.

Only the first j slots contribute, and each of their semiaxes is at most λ(j). Replacing every contributing denominator by λ(j) can only decrease the sum or leave it unchanged. We would have

> ‖X‖² / λ(j)² < 1.

The two inequalities contradict each other. The open ellipsoid contains no nonzero lattice point. Equal successive minima cause no difficulty because the strict inequality came from being inside the ellipsoid.

## Minkowski's second theorem

Let b(r) be the volume of the r-dimensional Euclidean unit ball. Each stretch on page 195 multiplies volume by the length of one semiaxis. Together they multiply it by P.

The open ellipsoid has volume b(r)P. By page 196 it passes the empty-region test of page 193. Combine the result with page 192.

> E ≤ P ≤ (2^r / b(r)) E.

The upper estimate is the Euclidean ball case of Minkowski's second theorem. The lower estimate here comes from the integer determinant and the volume bound for a parallelepiped.

![Unit ball volumes and product bounds in dimensions one through three.](figures/bounds9.svg)

In the plane the upper factor is 4/π, about 1.273. Chapter 7 gave the smaller factor 2/√3, about 1.155. Its more detailed analysis of adjacent rows paid for the improvement.

### The number to watch

In three dimensions the factor is 6/π, about 1.910. Before turning the page, compare this number with the possible values of |det T| on page 192. What has become impossible?

## Less than two cells

Take three independent lattice arrows attaining the successive minima of a three-dimensional lattice. With T as on page 192, divide the volume estimates by E.

> 1 ≤ |det T| ≤ P / E ≤ 6/π < 2.

There is only one integer in that interval. The determinant is 1 or -1. The cofactor formula for the inverse now divides integer entries by a unit, so the inverse has integer entries too. Every old basis arrow is an integer combination of the three chosen arrows.

![The allowed interval for the determinant magnitude stops just before the integer two.](figures/interval9.svg)

### A basis for free

In dimension three, any independent triple attaining the minima is a lattice basis. This follows even for lattices with no rational coordinates. Once a lattice basis is given, the change of rows still has integer entries and the volume argument uses only Euclidean lengths.

For our machine, A, B and D generate every integer solution. We already checked that by subtraction on page 187. The volume proof explains why the same conclusion holds without a conveniently placed perpendicular step.

## Five dimensions can hide a point

In five coordinates take the lattice of all integer lists whose entries are either all even or all odd. Adding or subtracting two such lists stays in the lattice. It contains the five doubled coordinate arrows and is discrete.

![Five doubled axis steps and a sixth row of ones compared coordinate by coordinate.](figures/odd9.svg)

Each doubled coordinate arrow has length 2. A nonzero even list cannot be shorter. Every odd list has squared length at least 5, so it is strictly longer.

All five minima equal 2. Yet integer combinations of the five shortest independent arrows have only even entries. They miss (1,1,1,1,1).

### What changed?

This example concerns a general lattice. The full integer grid in the same ambient space would also contain the unit arrows. We have deliberately specified a smaller lattice.

The five doubled arrows span the whole space over the reals. To reach the missing point we would use coefficient 1/2 on each. The requirement that coefficients be integers is exactly where the two meanings of basis separate.

## Read the bound from the equations

Suppose a system of homogeneous rational equations in n variables has k independent rows, with 0 < k < n. Discard redundant rows. Clear denominators, form the maximal minors and divide out their common divisor. Call the Euclidean length of this primitive list E.

The row space has height E. By Chapter 8 so does the solution space. By page 191 the lattice of integer solutions therefore has covolume E.

![The row space and perpendicular space have matching heights. The solution lattice yields a product of lengths.](figures/bridge9.svg)

### A Euclidean form of Siegel's lemma

Put r = n - k. There exist r independent integer solutions whose Euclidean lengths have product at most

> (2^r / b(r)) E.

Indeed, choose the arrows on page 188 and apply page 197. At least one of these lengths is at most the r-th root of the displayed bound. Otherwise their product would exceed it.

A change of rational row basis leaves the primitive list unchanged up to sign. The guarantee survives every such rewriting of the equations.

## How much can one arrow cost?

For x + y + z + 3w = 0 the equation height is √12. The theorem bounds the product by 6√12 / π, about 6.62. The actual product is √2 × √2 × 2 = 4.

Suppose we already found A and B. Since the first two minima are √2, the third is at most 3√12 / π, about 3.31. Squared integer lengths are integers, so a search for a third arrow need only go through squared length 10.

### Beware the average

The cube root of 6.62 is less than 1.88. Our third arrow must have length at least 2. A bound on the geometric mean cannot be imposed on every member of the family.

### The choice of ruler

A deeper theorem of Bombieri and Vaaler gives a related result for integer equations. Measure each solution by its largest absolute coordinate. One can choose r independent integer solutions whose product of these sizes is at most E.

That last assertion is a theorem quoted for comparison. Our ellipsoid argument gives the factor on page 200. Replacing Euclidean length by a smaller measurement alone would retain that factor. Removing it requires more information.

## Finding the missing step

### 1    Six and only six

List all solutions of squared length 2 for the machine on page 185. Explain why none uses the fourth coordinate. Why do these six points form a regular hexagon in their sheet?

### 2    A taller stack

Use m = 2 on page 187. Find the three minima, the primitive height E and the ratio P / E. Explain why the ratio would be the same with m = 100.

### 3    Repair a grid

In three coordinates start with (1,1,0), (1,-1,0) and (0,0,3). Find the determinant. Apply the repair on page 190 first at 2 and then at 3. Show that your final arrows reach (0,1,0).

### 4    A volume in four coordinates

Take A, B and D from the opening example with m = 1. Form their three-by-three table of dot products. Compute the squared cell volume. Then compute the four maximal minors in column order 123, 124, 134, 234 and check that their squares give the same number.

## Testing the boundaries

### 5    A point in the wrong ball

In perpendicular coordinates take an ellipsoid with semiaxes 1, 2 and 5. Test (0,3,0) against the ball of radius 5 and against the open ellipsoid. Which radius does the last nonzero coordinate select? Why is that radius more useful here?

### 6    The fourth dimension

The four-dimensional unit ball has volume π²/2. Use this value to calculate the upper factor on page 197. Can the integer argument on page 198 still force determinant magnitude 1? Next try the parity construction on page 199 with four coordinates. What happens to the length of the all-ones arrow?

### 7    One odd row

In the five-dimensional parity lattice keep the first four doubled coordinate arrows and replace the fifth by the all-ones arrow. Prove that this is a lattice basis. Compute its volume and compare it with the volume of the cell from the five shortest independent arrows.

### 8    A redundant equation

Add 7x + 7y + 7z + 21w = 0 to the opening machine. What goes wrong if we take all two-column minors of the two rows? Repair the calculation and recover the product bound.

## Worked solutions    /    1 through 4

### 1    Six and only six

Two entries must have magnitude 1. If one were w, its contribution of magnitude 3 could not be canceled by the other. The first three slots therefore contain one 1, one -1 and one zero in all six orders.

All six arrows have length √2. A and B have dot product -1, so their angle is 120 degrees. Their sum bisects that angle. Including the three opposites gives equal angular gaps of 60 degrees.

### 2    A taller stack

The minima are √2, √2 and √13. Thus P = 2√13 and E = √39, giving P / E = 2/√3. In general the common factor √(1 + 3m²) cancels from numerator and denominator.

### 3    Repair a grid

The determinant is -6. Replace the first row by half the sum of the first two rows, giving (1,0,0). The determinant is now -3. Divide the last row by 3. The new determinant is -1. The first row minus the second gives (0,1,0).

### 4    A volume in four coordinates

The Gram table has rows (2,-1,0), (-1,2,0) and (0,0,4). Its determinant is (4 - 1) × 4 = 12. The four minors are -3, 1, -1 and 1. Their squares give 9 + 1 + 1 + 1 = 12. Their gcd is 1.

## Worked solutions    /    5 through 8

### 5    A point in the wrong ball

The point has length 3, less than 5. Its ellipsoid test gives 9/4, greater than 1. The last active slot is the second. In the plane of the first two axes the longest semiaxis is only 2. The third axis cannot help a point whose third coordinate vanishes.

### 6    The fourth dimension

The factor is 32/π², about 3.24. The estimate allows integer magnitudes 1, 2 and 3. It cannot decide which occur.

In four dimensions the all-ones arrow has length 2. The four doubled axes attain the minima and miss the odd points. Replacing the last doubled axis by the all-ones arrow gives a basis still attaining the minima. In five dimensions that replacement costs extra length.

### 7    One odd row

Twice the all-ones arrow minus the four retained arrows gives the missing doubled axis. Thus we reach every even list. Adding one all-ones arrow reaches every odd list. Expansion down the last column gives volume 16, compared with 32 for the five doubled axes.

### 8    A redundant equation

The second row is seven times the first. All two-column minors vanish, so there is no nonzero list to make primitive. The rank is one. Retain the first row to get E = √12. With three free coordinates the product bound is 6√12 / π.

## What survives a product?

Imagine two machines like the one on page 185. Each returns zero on its own space of solutions. Form a rectangular table by multiplying every coordinate of one solution by every coordinate of the other.

> ‖U ⊗ V‖ = ‖U‖ ‖V‖.

A pure tensor pays exactly the product of the two lengths. If we have short independent arrows for each machine, pairing them gives a supply of short tables.

### A question for the next chapter

We can also add those tables and use negative integer coefficients. Entries may cancel. Could the shortest nonzero table in the resulting tensor product lattice be shorter than every nonzero pure tensor in it?

The first step is to describe exactly which tables belong to this lattice.

### Notes and sources    /    Classical

[15] Notes on geometry of numbers, Theorems 1 and 2. Compare the general convex-body upper bound with the proof for balls on pages 193 to 196. Throughout this chapter a lattice basis must generate by integer coefficients.

[16] Louna Seppälä, Siegel’s Lemma and Minkowski’s Theorems, University of Oulu, 2015, §6.2. Compare the Bombieri-Vaaler estimate there with page 201. The gcd of the maximal minors is the factor removed when making our list primitive.
