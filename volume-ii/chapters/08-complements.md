# The height of what is missing

## A line weighs as much as a plane

Mark the origin O = (0,0,0). Each step between dots on an axis is one unit. Starting at O, walk two steps along x, three parallel to y, then five straight up along z. Join O directly to the endpoint N = (2,3,5).

![Left, the three legs to N and the direct arrow. Right, the same axes with the gold cell spanned by U and W on the solution plane.](figures/sheet8.svg)

Keep the axes fixed. The sheet through O perpendicular to N satisfies

> 2x + 3y + 5z = 0.

Start again at O for each arrow. For U = (1,1,-1), take one step along x, one along y and one down. For W = (-3,2,0), go three steps backward along x and two along y. Stay at height zero. The dotted guides show the last steps.

Right angles can look slanted here. Check both triples in the equation.

N has length √38. Could the gold cell have area √38? Find its three signed shadows before turning the page.

## A normal in disguise

Read the coordinates in pairs. For example, in view 13 the two rows become (1,-1) and (-3,0). Their determinant is -3.

![Three signed areas in views 12, 13 and 23 become components 3, 2 and 1 of the normal.](figures/three8.svg)

The signed areas in order are (5,-3,2). Reverse the list and change the middle sign. Out comes (2,3,5), exactly the arrow we started with.

### Why the middle sign?

Expand a three-row determinant with first row (x,y,z) and remaining rows U and W. The cofactor signs along the first row are plus, minus, plus.

> x(2) - y(-3) + z(5) = 2x + 3y + 5z.

Put U or W in the first row. The determinant vanishes because a row repeats. That is why the recovered arrow is perpendicular to both.

The areas have common divisor 1. By Chapter 7 this parallelogram is a full lattice cell. Its area is √(25 + 9 + 4) = √38. We compared numerical measurements in fixed unit coordinates. Length and area still have different units.

## When both sides are planes

Move up one coordinate. Write the unknowns as (x,y,s,t). We impose two conditions.

> x + 2s + t = 0          y - s + 3t = 0.

Read the coefficients across each equation. The resulting arrows A and B span a plane V in four dimensions.

![The two rows of coefficients with their identity columns and their remaining block highlighted.](figures/system8.svg)

Every solution has dot product zero with A and with B. It therefore has dot product zero with every combination of them. We write V⊥ for the space of all such arrows and read it as “V perpendicular.”

### How large is the solution space?

Choose s and t freely. The equations return exactly one x and one y. The solution space is itself a plane. No single normal arrow could describe it.

Here is the question we can now test. Can we recover all six signed areas of the solution plane directly from the six signed areas of the equation plane?

## Two switches for the solutions

Solve the two equations on page 164 for the first two coordinates.

> (x,y,s,t) = (-2s - t, s - 3t, s, t).

Turn on one free coordinate at a time. With (s,t) = (1,0) we get C. With (s,t) = (0,1) we get D.

![Solution rows with their last two coordinates highlighted as the free choices.](figures/free8.svg)

Every solution is sC + tD. The final two slots let us read the coefficients back, so this representation is unique. In this example integer solutions correspond exactly to integer choices of s and t.

### Check the crossing

Take the dot product of A = (1,0,2,1) with D. The first coordinate contributes -1 and the last contributes 1. They cancel. The other three crossings give zero too.

The two pairs now sit on equal footing. Each supplies two rows. In each table we can keep any two columns and take the resulting determinant.

## Two lists, one surprise

Use the same order of views for both tables. Call the minors of A,B the list p and those of C,D the list q.

![Two lists of six signed minors compared in the same coordinate order.](figures/lists8.svg)

The 7 has traveled from one end to the other. Check where it came from.

> p34 = 2 × 3 - 1 × (-1) = 7.

> q12 = (-2) × (-3) - 1 × (-1) = 7.

Look next at p14 = 3. Its partner is q23 = 3. The two views together use every coordinate exactly once.

### An experiment with a minus sign

The complement of view 13 is view 24. Here p13 = -1 while q24 = 1. The magnitudes fit. What decides whether the sign changes?

Write the two view labels side by side, keeping the equation view first. How many neighboring swaps will put 1,3,2,4 back in order?

## Count the crossings

Place the chosen coordinates first, in increasing order. Follow them with the unused coordinates, also in increasing order. Count the pairs that occur out of numerical order. Each such pair is called an inversion.

![Three wiring diagrams sort 1234, 1324 and 1423 with zero, one and two crossings.](figures/wires8.svg)

A neighboring swap that repairs an inverted pair removes exactly one inversion. Each swap reverses the sign of a determinant.

> Even count gives +1.     Odd count gives -1.

For 14 followed by 23 the 4 has to pass both 2 and 3. Two reversals restore the sign. For 13 followed by 24 only the 3 and 2 cross.

### Finish the count

Start with 2,4,1,3. The 2 passes 1. The 4 passes 1 and 3. Three crossings explain why the partner of p24 = -1 is q13 = 1.

## The Hodge star

There is a linear operation on the shadow lists of Chapter 6. Send each entry to its complementary slot and multiply by the sign just found. Here is the complete instruction for two coordinates out of four.

![Each input view paired with its complementary output view, inversion count, sign and result.](figures/star8.svg)

### Result 8.1    Complementary minors and the Hodge star

With our usual dot product and the orientation fixed by the ordered coordinate axes, this operation is the Hodge star. We write it as *.

> *(1,-1,3,-2,-1,7) = (7,1,-2,3,1,1).

Read the right side in ordinary order, starting at 12. The first output comes from the last row of the table.

The rule makes sense for any six numbers. When the input comes from a plane, we want to prove that the output comes from its perpendicular plane. One example leaves room for coincidence.

## What exactly must we prove?

In n coordinates take k independent rational rows, with 0 < k < n. Call their matrix A and their span V. From here on A and B denote whole matrices. Write r = n - k.

Solving the k independent equations leaves r free coordinates. Ordinary elimination uses rational arithmetic, so we can choose r rational solution rows forming a basis of V⊥. Put them in a matrix B.

![Two matrices of width n with k equation rows and r solution rows, and a diagram pairing chosen and omitted columns.](figures/blocks8.svg)

Pick k column positions I. Let J contain all remaining positions. Write p(I) for the determinant of A in columns I and q(J) for the determinant of B in columns J. Let sign(I,J) be the sign from page 167.

### The complementary minors theorem

There is a single nonzero number c such that for every choice of I,

> q(J) = c × sign(I,J) × p(I).

Doubling one basis row of B doubles every q. This explains why we must allow a common factor. The force of the theorem is that the factor never depends on the view.

## Complete the square table

A rectangular matrix has many maximal minors. We can pick out just one by adding rows until the table is square.

Return to the example on page 164. Choose I = 13. The unused positions are J = 24. Below A put the unit rows pointing along axes 2 and 4. Call the resulting square matrix T.

![A four by four matrix with unit rows added below the equations. Columns 1 and 3 remain after the two marked entries claim columns 2 and 4.](figures/pick8.svg)

The bottom rows each have a single 1. In every nonzero determinant term they claim columns 2 and 4. Only columns 1 and 3 remain for the top rows.

### Keep the sign

Reorder the columns to 1,3,2,4. Below the first two columns we now have zeros. Below the last two we have the identity. The reordered determinant equals p13. The single swap means det T = -p13 = 1.

For any I the same construction gives

> det T = sign(I,J) × p(I).

## A second square table

Hold the equation rows fixed. This time complete them with all the solution rows. Call this square table S.

![Equation and solution rows stacked to form S, then paired by dot products. The off-diagonal rectangles vanish.](figures/stack8.svg)

Why is S invertible? An arrow in both spaces is perpendicular to itself. Its squared length is zero, so the arrow is zero. Thus no nonzero combination from one basis can cancel a combination from the other. Together we have n independent rows.

### The block we need

Write G for the table of dot products of the equation rows with one another. It is the Gram matrix G = AA^T. Here the superscript T means transpose.

In our example the squared lengths are 6 and 11. The mutual dot product is 1. Thus det G = 6 × 11 - 1 = 65.

In general G is invertible. A combination of equation rows perpendicular to every equation row would again be perpendicular to itself. Independence forces all its coefficients to vanish.

## Multiply the two tables

Form T times the transpose of S. Each entry is a dot product of one row from each table. Follow the four rectangles separately.

![Product with the Gram matrix in the upper left, zero in the upper right and the transposed complementary minor in the lower right.](figures/product8.svg)

At the top we pair the equation rows with themselves and then with the solutions. This gives G and a rectangle of zeros.

Below, the unit rows pick out coordinates J. Against the solution rows they return precisely the transpose of the square table defining q(J).

### Why can we ignore the lower left?

In a nonzero determinant term the top k rows must use the first k columns. They use them all. The bottom rows must take the remaining columns, so the determinant factors into the two diagonal determinants.

A transpose preserves a determinant. Multiplication multiplies determinants. Combining these facts gives

> det T × det S = det G × q(J).

## One factor for every view

Substitute the value of det T from page 170 into the identity on page 172. Divide by det G, which we know is nonzero.

> q(J) = sign(I,J) × p(I) × det S / det G.

Both S and G were fixed before we chose the columns. The only changing pieces are the sign and the selected minor. This proves the theorem, even in views where the projected volume vanishes.

### A useful shortcut

We seldom need to calculate det S. One nonzero pair of corresponding views determines the ratio. In our example p12 and q34 are both 1, and the order 1,2,3,4 has positive sign. So c = 1.

Reverse the two solution rows. Now c = -1. Multiply the first of those reversed rows by 3. Now c = -3. The solution plane has stayed still throughout.

### A check on the star

Applying the star twice gives two signs from blocks of sizes k and r, read in opposite orders. Each of the k positions in one block forms a pair with each of the r in the other. Exactly one ordering of each pair is inverted. The combined sign is therefore (-1)^(kr).

For a line in two dimensions this is the familiar half turn obtained from two quarter turns. The arrow reverses. The line returns.

## Two heights survive

Recall the recipe for a rational space. Take the maximal minors of a row basis. Clear denominators and divide by the common divisor to get a primitive integer list. Only an overall sign remains undecided.

The theorem on page 169 says the two raw lists differ by a signed rearrangement and one rational factor. A signed rearrangement preserves the common divisor. Making the lists primitive removes the factor up to sign.

![The two primitive lists lead to the same largest magnitude and the same sum of squares.](figures/measure8.svg)

Write H for the largest absolute entry and E for the square root of the sum of squares. For the usual dot product in our fixed coordinates we have proved

> H(V⊥) = H(V)          E(V⊥) = E(V).

In the example both heights can be read directly from either table. The largest magnitude is 7. The squares sum to 1 + 1 + 9 + 4 + 1 + 49 = 65.

This explains why the Gram determinant on page 171 looked familiar. The equation rows already gave a primitive list.

## The missing half

Replace C and D on page 165 by C + D and C - D. We can recover C by adding the new rows and dividing by two. The rational span is unchanged.

![A grid in the free coordinates s and t. Filled points occur only where the coordinates have matching parity.](figures/parity8.svg)

An integer combination with coefficients a and b now has free coordinates (a + b, a - b). They have the same parity. Conversely, matching parity makes both (s + t)/2 and (s - t)/2 integers.

We have lost exactly half the grid. The solution C with free coordinates (1,0) is missing.

### What the shadows report

The two-row change has determinant -2. Every signed area acquires that factor. The new parallelogram has area 2√65. Its list has common divisor 2, so the plane still has Euclidean height √65.

Here the common divisor counts the cells enclosed by the chosen arrows. The height describes the plane regardless of which arrows we picked.

## Which perpendicular?

The equation x + y = 0 selects the same solutions whenever we read it. Calling (1,1) its normal uses a choice of dot product.

Try an inner product that doubles the first coordinate’s weight.

> g((a,b),(x,y)) = 2ax + by.

With the usual dot product the perpendicular to (1,1) is generated by (1,-1). With g the perpendicular to that same arrow is generated by (1,-2).

![Two lines through the origin with slopes minus one and minus two compared against the same direction.](figures/metric8.svg)

Keep measuring heights in the original coordinates. The line through (1,1) has H = 1. Its new perpendicular has H = 2. The equality on page 174 really did use the usual dot product.

To keep the original equation under g, use the normal (1/2,1). Pairing it with (x,y) gives x + y again. An equation acts on an arrow. An inner product lets us represent that action by another arrow.

## A solution before a search

Suppose we are handed only the equations on page 164. How short an integer solution can we guarantee without solving them?

The six equation minors already give E = √65. By page 174 this is the height of the solution plane too. Now apply the two-dimensional bound on page 150 to that plane.

> λ₁² ≤ λ₁ λ₂ ≤ 2√65 / √3 < 10.

The squared length of an integer arrow is an integer. It is therefore at most 9 for a shortest nonzero solution. Some solution has length at most 3.

### Compare the guarantee with reality

The row C on page 165 has squared length 6. The row D has squared length 11 and C · D = -1. Their projection coefficient is -1/6, inside the halfway marks. These rows already form a reduced lattice basis. The shortest length is √6.

We traded precision for the ability to work entirely on the equation side. The dimension of the solution space supplied the exponent. The coefficients supplied the height.

What can we still guarantee if there are many free coordinates and we have no reduction procedure at hand?

## More inputs than answers

Here is an elementary form of Siegel's lemma. Take k homogeneous linear equations with integer coefficients in n unknowns, where n > k. Suppose every coefficient has magnitude at most M, an integer at least 1.

Try all vectors with entries from 0 through an integer L. There are (L + 1)^n inputs. Record the k values returned by the left sides.

![Two different input vectors give the same output. Their difference gives zero.](figures/collision8.svg)

In one equation each term ranges over an interval of length at most ML. Adding n terms gives an interval of length at most nML, even when some coefficients are negative. There are at most nML + 1 integer values in it.

All k answers together therefore have at most (nML + 1)^k possibilities. A repeated answer is certain if

> (L + 1)^n > (nML + 1)^k.

Subtract the two inputs. Their difference is nonzero, solves every equation, and has each coordinate between -L and L.

## The price of one more equation

We can choose L without trial and error. Take the least integer at least

> (nM)^(k/r)          where r = n - k.

Then (L + 1)^r exceeds (nM)^k. Multiplying by (L + 1)^k gives

> (L + 1)^n > (nM)^k (L + 1)^k.

Since nM ≥ 1, the right side is at least (nML + 1)^k. This proves the strict inequality needed on page 178.

### Compare two kinds of information

Our example has n = 4, k = 2 and M = 3. Counting gives L = 12. That bounds each coordinate separately. The plane argument bounded the entire length by 3.

Now multiply just the first equation by 100. The counting estimate using the displayed coefficients grows to 800. Every maximal minor acquires the same factor 100, so the primitive list and the length guarantee stay unchanged.

The elementary count works whenever there are more unknowns than equations. It also gives us a reason to seek a stronger result. Could a bound in every dimension depend on the height of the equations, surviving even a wholesale change of row basis?

## Read the missing coordinates

Try the first two problems with pencil and paper before referring to the sign table. Keep the coordinate order fixed throughout.

### 1    A normal from two arrows

Take U = (1,2,0) and W = (0,1,3). Find their three minors, an equation for the plane, and both heights. Check the normal against each arrow.

### 2    A view that disappears

Take equation rows (1,0,2,0) and (0,1,0,3). Which two views have zero area? Predict the missing views on the solution side. Find a basis of solutions by choosing the last two coordinates and verify the prediction.

### 3    The sign of the journey home

In five coordinates put I = 25 first and the remaining positions in increasing order after it. Find the sign. Repeat with the two blocks exchanged. How does the product compare with the rule on page 173?

### 4    An expensive description

In the example on page 164 replace A by 2A + B and B by A - B, using the old rows in both expressions. What happens to the six minors, their common divisor, H and E? Give an integer arrow in the original row lattice missing from the new one.

## From descriptions to guarantees

### 5    The one-row case

The equation 6x + 9y + 15z = 0 has no preferred scale. Use the primitive normal and the result of Chapter 7 to give an integer upper bound on the squared length of a shortest nonzero integer solution. Exhibit a shortest solution and justify minimality.

### 6    A smaller box

For x + 2y + 3z = 0, use only the eight inputs with coordinates 0 or 1. How many integer values can the left side take? Find a collision, subtract, and compare the bound with the general choice of L on page 179.

### 7    What passes between the spaces?

A plane in four coordinates has primitive minors (1,-1,3,-2,-1,7). A second observer gives the list (-14,-2,4,-6,-2,-2) for a candidate perpendicular plane. Is the observation compatible? What could the factor and the minus sign mean geometrically?

### 8    Same height, different lengths

For the two planes on page 164 and page 165, find the two successive minima on each side. Check that the products satisfy the same bounds. Does equal height force a match of shortest lengths?

## Worked solutions    /    1 through 4

### 1    A normal from two arrows

The minors in order 12,13,23 are 1,3,6. They are primitive. The normal is (6,-3,1), giving 6x - 3y + z = 0. The two dot products are 6 - 6 and -3 + 3. We obtain H = 6 and E = √46.

### 2    A view that disappears

Columns 1 and 3 are parallel, as are 2 and 4. The equation list is (1,0,3,-2,0,6). The complements of 13 and 24 are each other, so the same two views disappear. Solution rows (-2,0,1,0) and (0,-3,0,1) give (6,0,-2,3,0,1).

### 3    The sign of the journey home

In 2,5,1,3,4 the 2 passes one entry and the 5 passes three. In 1,3,4,2,5 only the 3 and 4 pass the 2. Both signs are positive. Their product agrees with six pairs exchanged between the blocks.

### 4    An expensive description

The change has determinant 2(-1) - 1 = -3. Every minor is multiplied by -3. The common divisor becomes 3. After reduction H = 7 and E = √65.

To recover A, add the two new rows and divide by 3. The coefficients are unique since the new rows are independent. Thus A cannot be an integer combination of them.

## Worked solutions    /    5 through 8

### 5    The one-row case

Divide by 3 to obtain (2,3,5). The squared minimum is at most 2√38 / √3, hence at most 7. The solution (1,1,-1) has squared length 3. A squared length of 1 would require a zero coefficient in the equation. A squared length of 2 would require two equal magnitudes. Neither occurs.

### 6    A smaller box

All seven integers from 0 through 6 occur. Both (1,1,0) and (0,0,1) give 3. The difference (1,1,-1) needs only L = 1. The general recipe gives the square root of 9, hence L = 3.

### 7    What passes between the spaces?

The candidate list is -2 times the star on page 168. It is compatible. For example, reverse the solution rows and double one. The orientation reverses and the parallelogram covers two fundamental cells.

### 8    Same height, different lengths

The equation rows form a lattice basis because their first two coordinates read back the coefficients. They have squared lengths 6 and 11 and dot product 1. The solution basis has the same squared lengths and dot product -1. Both are reduced, giving √6 and √11 on each side.

Both products equal √66, between √65 and 2√65 / √3. This example has an extra symmetry. To decide whether it is necessary, turn the page.

## A coincidence explained

The example gave matching lengths for a reason. Exchange the first pair of coordinates with the last pair. Then reverse the signs in positions 1 and 4 of the result. This sends A to C and B to -D.

### Break the coincidence

Take instead the equation rows (1,0,0,0) and (0,1,1,1). Their plane contains a unit arrow. Its perpendicular is given by

> x = 0          y + s + t = 0.

No coordinate unit arrow satisfies both equations. The solution (0,1,-1,0) has length √2, so that is the shortest length. Both planes still have Euclidean height √3.

A list of signed areas can pass intact, up to rearrangement and signs, between spaces whose shortest arrows differ. How many short independent solutions can the common height guarantee at once?

### Notes and sources    /    Classical

[13] Yuchen Chen, Hodge Decomposition, §2.1. Compare the inner product on exterior powers with the Gram determinant. The signed complement rule here uses a positively oriented orthonormal basis.

[14] Lenny Fukshansky, Siegel’s Lemma with Additional Conditions, Journal of Number Theory 120 (2006). Look for the Brill-Gordan duality principle relating complementary minors. Compare the paper’s additional restrictions on solutions with the elementary counting argument on page 178.
