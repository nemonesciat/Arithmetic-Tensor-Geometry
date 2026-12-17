# Minkowski’s convex body theorem

## Where does the difference land?

Take the two points from page 208. Their difference was a lattice vector. But when we put its tail at the origin, where does its tip go?

> (2.5, 0.5) − (0.5, 1.5) = (2, −1).

Our rectangle ran from 0 to 3 horizontally and from 0 to 2 vertically. The tip has dropped below the rectangle. Blichfeldt’s lemma gave us a difference. We would like a point in a region of our choosing.

![Two points inside a rectangle determine an arrow. Moving the same arrow to the origin puts its tip below the rectangle.](figures/tipoutside.svg)

### Work backward

Suppose we want the tip to land in the square given by |x| ≤ 3 and |y| ≤ 3. Where could we safely pick the two points?

Try the smaller square given by |x| ≤ 1.5 and |y| ≤ 1.5. Two horizontal coordinates there differ by at most 3. The same holds vertically. The difference must land in the original square.

We used half the side length in each direction. Can we make this trick work when the boundary is slanted or curved?

## Two properties of a shape

Call the region we want to hit K. We will need two promises about it.

### Symmetry about the origin

If an arrow ends in K, then the opposite arrow also ends in K. In symbols, whenever x belongs to K, so does −x. A half turn about the origin carries the whole region onto itself.

### Convexity

If two points belong to K, the entire straight segment joining them belongs to K. In particular their midpoint belongs to K.

![A centered diamond has both properties. A shifted disk is convex but misses its reflection. A centered ring has a missing midpoint.](figures/promises.svg)

These promises do different jobs. The first lets us introduce a minus sign. The second lets us take an average.

That is nearly the whole proof. We just need to recognize a difference as an average of the right two points.

Before turning the page, try to write u − v as the midpoint of two arrows. One arrow should point in the direction of u and the other in the direction of −v.

## The midpoint trick

Write ½K for the region obtained by halving every arrow from the origin to a point of K. Choose u and v in ½K. Then 2u and 2v belong to K.

By symmetry, −2v belongs to K too. By convexity, the midpoint of 2u and −2v belongs to K. Compute that midpoint.

> (2u + (−2v))/2 = u − v.

![The outer rectangle contains 2u and the reflection of 2v. Their joining segment has midpoint u minus v. The smaller rectangle contains u and v.](figures/midpointtrick.svg)

### Check it with numbers

In the picture K runs from −4 to 4 horizontally and from −3 to 3 vertically. Take u = (1, 1) and v = (−1, 0.5). Both are in the half-size rectangle.

The endpoints are 2u = (2, 2) and −2v = (2, −1). Their midpoint is (2, 0.5), exactly u − v.

We have proved a statement about every pair of points in the smaller region. So far there is no lattice. We can now bring one in.

## Minkowski’s theorem in the plane

Let L be a plane lattice with cell area D. Let K be a bounded convex polygonal region symmetric about the origin. If

> area of K > 4D,

then K contains a nonzero point of L. [16]

### Proof

Halve K in every direction. Its area becomes one quarter of the original area. So ½K has area greater than D.

Apply Blichfeldt’s lemma from page 208 to ½K. There are distinct points u and v in ½K for which u − v belongs to L.

Page 216 puts u − v in K. Since u and v are distinct, their difference is nonzero. This proves the theorem.

![Blichfeldt supplies two distinct points in the half-size region. Their difference belongs to the lattice and the full region.](figures/twopromises.svg)

### What made the proof short?

We did the counting in Chapter 13. We did the geometry on the previous page. Each part tells us one thing about the very same arrow.

The theorem also holds for disks and other bounded convex regions with area. That needs a cut-and-slide argument for curved pieces, which we have not given. We prove and use the polygonal case only.

## Try it on the lattice we know

Return to x + 2y = 5z. Our projected lattice has cell area 5. Choose the square centered at the origin with side length 5. Its area is 25, and 25 exceeds 4 × 5.

Minkowski’s theorem gives a nonzero lattice point (x, y) in that square. Its coordinates have magnitude at most 2.5. Since they are integers, their magnitudes are at most 2.

![A square of side five contains the origin and the four closest nonzero points of the lattice from Chapter 13.](figures/fivesquare.svg)

We recover z = (x + 2y)/5. Its magnitude is at most 6/5, so it can only be −1, 0 or 1.

### Have we already done this?

Yes. The square of side 5/2 on page 209 was exactly the size required for the first half of this proof. There we bounded the two coordinates of the difference separately. The midpoint argument now does the same work for a whole family of shapes.

The picture shows four nonzero points. The theorem guarantees at least one, and symmetry supplies its opposite. It makes no promise about the exact count.

## Could we lower the factor four?

Use the ordinary integer grid. Its cell area is 1. Look at the open square where both coordinates lie strictly between −1 and 1. Its area is 4.

The only integer point inside is the origin. Every other candidate touches the excluded boundary or lies beyond it.

![An open square excludes all eight neighboring integer points. The closed square of the same size includes them.](figures/openclosed.svg)

So equality alone cannot work for open regions. What if we agree always to include the boundary?

### A challenge for any smaller constant

Suppose someone proposes replacing 4 by 3.9. Take a closed square centered at zero with side 1.98. Its area is 3.9204. Its edges are only 0.99 away from the center, so it still misses every nonzero integer point.

For any proposed positive constant smaller than 4 we can choose a side length between its square root and 2. This gives the same failure.

Even with the boundary included, 4 is the best universal factor. There is still a delicate question. Can a closed region of area exactly 4D avoid every nonzero lattice point?

## The boundary at equality

For a closed bounded convex polygonal region symmetric about the origin, area equal to 4D is enough. Closed means that a limit of points in the region still belongs to the region.

Imagine enlarging the region about the origin by a factor of 1 + 1/n, first for n = 1, then 2, then 3, and so on. Each enlarged copy has area strictly above the threshold. Each therefore contains a nonzero lattice point.

### What if the point keeps changing?

All the enlarged copies fit inside the first, twice-size copy. Indeed, convexity and symmetry put the origin in K, so shortening any arrow in K keeps it there. A bounded region contains only finitely many lattice points. Their integer addresses have bounded coordinates.

Choose one nonzero point from each enlarged copy. Some point w must be chosen infinitely often. Otherwise finitely many points would account for only finitely many choices.

For those choices, scale back down. The points

> w / (1 + 1/n)

belong to K. Along the chosen indices n grows without bound, so these points approach w. Closedness puts w itself in K.

The extra argument explains exactly why including the boundary matters. The open square on page 219 loses the point in the final step.

## What changes in more dimensions?

A square of side 1 has area 1. Halve the side and the area becomes 1/4. In a cube the same operation leaves 1/8 of the volume.

![Halving all lengths retains one half, one quarter and one eighth of the original measure in dimensions one, two and three.](figures/halves.svg)

In dimension n the scaling matrix has n diagonal entries equal to 1/2. Its determinant is 1 divided by 2^n. This gives the volume factor.

### The general statement

Take a lattice with n independent basis arrows in an n-dimensional Euclidean space. Let D be the absolute determinant of those arrows in orthonormal coordinates. A bounded convex region symmetric about the origin contains a nonzero lattice point whenever

> volume of K > 2^n D.

The proof on page 217 goes through. A basis cell now has n address coordinates between 0 inclusive and 1 exclusive. Subtract their integer parts. The translated pieces still preserve volume, and more than one cell’s volume still forces overlap. The midpoint identity needs no change.

Count dimensions in the space occupied by the lattice. The lifted lattice on page 206 lies in a plane in three-dimensional space. For area in that plane the factor is 4, even though the points have three coordinates.

## Can area force an exact equation?

So far we have found points that satisfy bounds. Try asking for an equality.

> x² + y² = 13.

Of course 2² + 3² works. The challenge is to find a reason that will also work for a large prime whose representation we cannot see.

### Leave room for only one answer

Suppose we could arrange two things. Every lattice point has squared length divisible by 13. Every point of our chosen region has squared length strictly less than 26.

![The multiples zero, thirteen and twenty-six on a number line. Only thirteen is positive and less than twenty-six.](figures/onlythirteen.svg)

If the region contains a nonzero lattice point, its squared length must be 13. A divisibility condition and a geometric bound would give us an equality.

We used this idea on page 191, where a multiple of 5 had to fit between −2 and 2. There the only possibility was zero. Here the origin is precisely the possibility Minkowski lets us discard.

We need a lattice that controls divisibility and a region that controls length. Let us build them separately.

## A lattice tailored to thirteen

Notice that 5² + 1 = 26. Thus 5² has the same remainder as −1 modulo 13. Look for integer pairs with x and 5y equal modulo 13. This means that x − 5y is divisible by 13.

Squaring preserves congruence. We get

> x² + y² ≡ 25y² + y² ≡ 0   (mod 13).

The symbol ≡ means that the quantities on its two sides have the same remainder for the indicated modulus.

### Find the cell area

Every allowed point satisfies x = 13k + 5y for some integer k. Hence its address is

> (x, y) = k(13, 0) + y(5, 1).

Conversely every such combination works. The two arrows form a basis and their determinant is 13.

![Allowed x residues from zero to twelve at five successive heights. Each increase of one in y adds five modulo thirteen.](figures/thirteenrows.svg)

Minkowski asks us for area greater than 52. We must get that much area without allowing squared length 26. How much room have we got?

## Cut the corners off a square

Start with the square from −4 to 4 in each coordinate. Its area is 64. That is plenty, but its corner (4, 4) has squared length 32.

Cut off a right triangle with legs of length 2 at each corner. The four cuts leave a convex octagon symmetric about the origin.

![A square with corners at plus or minus four has four triangles removed. The new vertices include (4,2) and (2,4).](figures/cutthirteen.svg)

Each triangle has area 2. The octagon has area 64 − 8 = 56, still more than 52.

Every new vertex has squared length 4² + 2² = 20. The disk of radius √20 is convex by the triangle inequality. Since it contains the vertices, it contains the entire octagon. So every point of the octagon has squared length at most 20.

### Put the two estimates together

Minkowski gives a nonzero lattice point in the octagon. Its squared length is a positive multiple of 13 and at most 20. It must be 13.

One witness in this particular lattice is (−3, 2). Check the sign. We have −3 − 5 × 2 = −13. The point (3, 2) has the same length but misses our chosen lattice.

## One octagon for many primes

Let p be a prime. Suppose we can find an integer r such that p divides r² + 1. Use the rule x ≡ ry modulo p. The calculation on page 223 gives basis arrows (p, 0) and (r, 1). The cell area is p, and p divides every squared length.

Now take the octagon on page 224 and scale every length by √(p/13). Both area and squared length pick up the same factor p/13.

![The original cell area, octagon area and squared length bound are multiplied by p over thirteen.](figures/octscale.svg)

The new octagon has area 56p/13. This exceeds 4p because 56 exceeds 52. Every point has squared length at most 20p/13. This is less than 2p because 20 is less than 26.

Minkowski supplies a nonzero lattice point. Its squared length is a positive multiple of p below 2p. Therefore

> x² + y² = p.

### One task remains

We scaled the region. We built the lattice afresh for each p. Where do we find the number r that makes its divisibility rule work?

## Pair every number with its inverse

Work modulo 13. Two numbers are multiplicative inverses if their product leaves remainder 1. For instance, 2 and 7 are partners because 14 leaves remainder 1.

![The inverse pairs modulo thirteen are two and seven, three and nine, four and ten, five and eight, six and eleven. One and twelve are their own inverses.](figures/inversepairs.svg)

Multiply all the numbers from 1 to 12. Each two-person pair contributes 1 modulo 13. The two numbers left alone are 1 and 12. Their product is congruent to −1.

### Why this works for any odd prime p

Fix a number a from 1 to p − 1. Multiply every nonzero remainder by a. No two results agree modulo p. If p divides a times a difference and p does not divide a, p must divide the difference by the cancellation argument on page 856.

Thus we get all the nonzero remainders in some order. Exactly one result is 1. This gives a unique inverse for a.

A number is its own inverse precisely when p divides a² − 1. Factor this as (a − 1)(a + 1). One factor must be divisible by p. So only 1 and p − 1 are their own inverses.

Multiplying all the pairs proves the prime case of Wilson’s theorem.

> (p − 1)! ≡ −1   (mod p).

## Split the product down the middle

Return to 13. In the product 1 × 2 × … × 12, pair the first number with the last, the second with the next to last, and so on. This is a different pairing from the one on page 226.

![Opposite pairs one and twelve through six and seven each give a negative square modulo thirteen.](figures/oppositepairs.svg)

Each pair now contributes a negative square. For example, 2 × 11 gives the same remainder as 2 × (−2). There are six minus signs. They cancel, leaving (6!)². By Wilson’s theorem the result is congruent to −1.

Check 6! = 720. Dividing by 13 leaves 5. We have recovered the number that began our construction.

### Now let p = 4k + 1 be prime

There are 4k nonzero remainders. Pairing the ends gives 2k negative squares. The number of minus signs is even, so

> ((2k)!)² ≡ (p − 1)! ≡ −1   (mod p).

Take r to be the remainder of (2k)! modulo p. This is exactly the condition required on page 225.

Every prime of the form 4k + 1 is a sum of two integer squares.

## Which primes have we missed?

There is just one even prime. It works because 2 = 1² + 1². An odd prime leaves either remainder 1 or remainder 3 when divided by 4.

An even square is divisible by 4. An odd square leaves remainder 1, as we see by expanding (2m + 1)². Add two such remainders.

![Squares modulo four can only give zero or one. Their pairwise sums give zero, one or two.](figures/squareresidues.svg)

There is no way to get 3. We have proved the prime case of Fermat’s two-square theorem. [17]

> A prime is a sum of two integer squares exactly when it is 2 or leaves remainder 1 modulo 4.

### Look back at the proof

Multiplying remainders gave us a square root of −1 modulo p. That root gave us a lattice. Its determinant set the area we needed. The cut corners kept the squared lengths small. Finally, the gap between successive multiples of p forced an exact answer.

At the start of this course a determinant told us which primes could divide it. Here we chose a prime, made it the determinant, and let geometry tell us something about that prime.

## Workshop • where is the point?

### 1   Use both promises

Let K be the diamond |x| + |y| ≤ 6. Take u = (2, 1) and v = (−1, 2). Verify that both points belong to ½K. Find the two endpoints used by the midpoint proof. Check the difference directly.

### 2   Remove a hypothesis

In the ordinary integer grid, find a closed convex rectangle of area greater than 4 that misses every lattice point. Then find a bounded region symmetric about the origin of area greater than 4 that contains the origin but no other lattice point. For the second example you may use a union of rectangles.

### 3   Try seventeen

Show that r = 4 works for p = 17. Give a basis for the lattice, check the two estimates from page 225 and find a point in the lattice with squared length 17.

### 4   Would a square have worked?

Try the same length argument with an axis-aligned square centered at the origin, with corners (±a, ±a). Can its area exceed 4p while every point has squared length strictly less than 2p? What does your answer say about our decision to cut corners?

### 5   A cube at equality

For the ordinary integer lattice in three dimensions, consider the closed cube given by |x|, |y| and |z| all at most 1. Compare its volume with the threshold. How many nonzero lattice points are in it? What happens if all inequalities are strict?

## Solutions • keep track of the shape

### 1   A midpoint on the diamond

The half-size diamond requires the sum of the two absolute coordinates to be at most 3. Both inputs reach 3. The endpoints are 2u = (4, 2) and −2v = (2, −4). Each has absolute coordinate sum 6.

Their midpoint is (3, −1). Subtracting v from u gives exactly this point. Its absolute coordinate sum is 4, so it belongs to K.

### 2   A long narrow strip

Take the closed rectangle with horizontal range from 1/4 to 3/4 and vertical range from −5 to 5. Its area is 5. No integer first coordinate is available. The rectangle is convex but lacks symmetry about the origin.

Reflect this rectangle through the origin and keep both strips. Join them by a small central square with both coordinates between −1/4 and 1/4. The union is symmetric about the origin and contains the origin. Its area already exceeds 4 from the first strip alone.

The square contains no other lattice point and the strips contain none. The union is not convex. For instance, the points (−1/2, 3) and (1/2, 3) are present but their midpoint (0, 3) is missing.

## Solutions • the price of a corner

### 3   Seventeen

Since 4² + 1 = 17, take the basis (17, 0), (4, 1). The scaled octagon has area 952/13, greater than 68. Its squared length bound is 340/13, less than 34. The vector (4, 1) itself has squared length 17.

### 4   An axis-aligned square

The square has area 4a². To exceed 4p we need a² > p. The squared length at a corner is 2a², now greater than 2p. This square cannot satisfy both strict estimates. Cutting off the corners saves more in the length bound than it costs in area.

### 5   The cube

The volume is 8, exactly the threshold for a lattice with cell volume 1. The closed cube has three choices per coordinate, hence 27 lattice points including the origin. Opening the faces leaves only the origin.

### Further reading

[16] S. Galbraith, Mathematics of Public Key Cryptography, section 16.2. See the volume arguments of Blichfeldt and Minkowski.

[17] “Minkowski’s Theorem,” section 1. Compare the application to sums of two squares with the octagon proof here.

### A question to carry forward

Our lattice of cell area p contains an arrow (x, y) of squared length p. Does its quarter turn (−y, x) belong to the same lattice? If it does, what can their Gram determinant tell us about the entire lattice?
