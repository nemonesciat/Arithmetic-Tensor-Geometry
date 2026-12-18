# The arithmetic of a plane

## Three shadows of one frame

Set one corner of a parallelogram at the origin. Let its two edges be the arrows U and V from the last workshop.

> U = (1,0,2)          V = (0,1,3)

Look straight down on the floor. The first arrow travels one step east. The second travels one step north. From above, the frame looks like a square.

![An oblique view of the raised frame with vertical guides to the floor, beside a direct overhead view of its unit square.](figures/room6.svg)

Now raise the tip of U and the corner U + V by the same amount, keeping every corner over its old spot. Nothing changes on the floor. The other two shadows have a different story to tell.

### A puzzle

Someone has kept just three numbers, the signed areas of the shadows on the floor and the two walls. Could we recover the plane of the frame from so little information?

## A shadow with a minus sign

Our shadows are coordinate projections. For the view labeled 13, keep coordinates 1 and 3 in that order. The first runs to the right on the page. The second runs upward. Drop every other coordinate.

![The floor and two walls viewed straight on at the same scale. Teal marks U, rust marks V. The signed areas are one, three and negative two.](figures/views6.svg)

Follow the teal arrow U first. Turn toward the rust arrow V through the smaller angle. A counterclockwise turn gives positive area. A clockwise turn gives negative area. Parallel arrows, or a vanished arrow, give zero.

In view 23 the first arrow points straight up and the second leans right. The turn is clockwise. This explains the minus sign on page 105.

### Keep the order

Exchanging the arrows reverses every sign. Reading just one view with its axes exchanged reverses only that sign. The difference will matter when we try to put the views together.

## Where the numbers come from

Write U above V. This makes a two-row table. Each view takes two columns from the table and computes the determinant of the square they form. Such a determinant is called a minor.

![The same two rows are printed three times. Each pair of highlighted columns leads to its two-by-two determinant.](figures/minors6.svg)

For instance, in view 23 the projected rows are (0,2) and (1,3). The signed area is 0 × 3 − 2 × 1 = −2.

We write p₁₂, p₁₃ and p₂₃ for the three results. A subscript such as 13 lists two column labels. It is read “one, three.”

> (p₁₂, p₁₃, p₂₃) = (1,3,−2).

### What did we discard?

The table contained six entries. We kept only three numbers. Try replacing V by V + U. Each projected parallelogram changes by a shear whenever the projection has positive or negative area. Check that the three determinants stay put.

## A staircase on the floor

For the original frame any point of its plane can be reached by traveling x times along U and y times along V. The numbers x and y can be negative.

> xU + yV = (x,y,2x + 3y).

The floor tells us exactly how much of each arrow to take. One step east raises us by 2. One step north raises us by 3.

![A route on the floor from zero to two east and one north. A companion elevation plot records successive rises of two, two and three.](figures/stairs6.svg)

For example, the point above the floor address (2,1) has height 7. Taking the northward step first lands us at the same point.

### Which shadow records each rise?

Replace the two rises by unknown numbers a and b. The arrows are now (1,0,a) and (0,1,b). The three minors are

> (1,b,−a).

Read the last two entries backward, remembering the minus sign. The list (1,3,−2) tells us that the equation of the plane is z = 2x + 3y.

## Choosing a new pair of edges

Another observer supplies the list (−2,−6,4). The first number tells us that the projected edges on the floor no longer give the standard ordered unit square.

Can we choose new edges in the same plane that do? Yes. The first two columns form an invertible square matrix B because its determinant is nonzero. Multiply the whole table on the left by the inverse of B. Its first two columns become the identity.

![The basis with rows one one five and one negative one negative one is converted to the original rows by taking their half-sum and half-difference.](figures/straight6.svg)

Every minor is multiplied by the determinant of the inverse, namely 1/p₁₂. The new list is

> (1, p₁₃/p₁₂, p₂₃/p₁₂) = (1,3,−2).

We recover precisely the old rises. The plane needs only the ratios of the three numbers. If the floor view has zero area, use a wall with nonzero area instead.

## An equation that needs no division

Suppose we have (0,2,3). A floor area of zero means the floor shadow has collapsed. Does the plane itself collapse?

![A vertical frame spanned by two three zero and zero zero one. The floor sees one segment. The walls see rectangles of areas two and three.](figures/edge6.svg)

Take U = (2,3,0) and V = (0,0,1). These give exactly the three measurements. The plane consists of the points (2t,3t,s), so its equation is 3x − 2y = 0.

### Result 6.1    The plane equation from signed minors

Stack the row (x,y,z) below U and V. A point lies in their plane exactly when the three rows are dependent, so the three-by-three determinant must vanish. Expanding along its last row gives

> p₂₃ x − p₁₃ y + p₁₂ z = 0.

For (1,3,−2) this reads −2x − 3y + z = 0. For (0,2,3) it gives our vertical plane. The same equation handles both cases.

## Building an algebra for area

What rules should a symbol for an ordered pair of edges obey? Start with signed area in a single view. Fix V and add two possible first edges. The two signed areas add, by linearity of the determinant in its first row.

![Three parallelograms share the same vertical second edge. Their first edges are two one, one negative one and three zero. The signed areas are four, two and six.](figures/add6.svg)

Every coordinate view obeys the same rule. Write U ∧ V, read “U wedge V,” for the object recording all these oriented areas at once. We require linearity in each input separately, or bilinearity.

> (U + W) ∧ V = U ∧ V + W ∧ V.

A repeated edge encloses no area in any view. We require U ∧ U = 0. This rule is called alternation. Expand (U + V) ∧ (U + V) and the two repeated terms vanish, leaving

> V ∧ U = −U ∧ V.

The sign convention has followed from the two rules.

## From tensor products to wedges

The ordinary tensor product already gives us bilinearity. To build the exterior square of a vector space, start with its tensor square and declare every X ⊗ X to be zero. More precisely, identify two tensors if their difference is a linear combination of such squares. This construction is called a quotient.

Write U ∧ V for the class of U ⊗ V. If the original space is called E, its exterior square is written Λ²E. Its elements are called bivectors.

![A three by three grid of tensor basis elements loses the diagonal and pairs each lower tile with the negative of its upper partner.](figures/tiles6.svg)

For a basis e₁,e₂,e₃, only the tiles e₁ ∧ e₂, e₁ ∧ e₃ and e₂ ∧ e₃ are needed. They are independent. Each coordinate determinant is linear on the tensor square, vanishes on repeated inputs and picks out exactly one of these tiles with value 1.

Thus the three tiles form a basis. The three shadows really are the coordinates of a single object.

## Watch the mixed terms pair up

For our running example write U = e₁ + 2e₃ and V = e₂ + 3e₃. Distribute the wedge product just as we distributed the tensor product.

![Four products from the two terms in each vector. The lower left term reverses order and the lower right term vanishes.](figures/expand6.svg)

The last term has two copies of e₃. The term 2e₃ ∧ e₂ must be put into increasing order, introducing a minus sign. We obtain

> U ∧ V = e₁ ∧ e₂ + 3e₁ ∧ e₃ − 2e₂ ∧ e₃.

### The same pairing in any dimension

In the full expansion, positions i and j occur in two orders. One contributes the i entry of U times the j entry of V. The reversed order subtracts the j entry of U times the i entry of V.

What remains is precisely the determinant of columns i and j. This explains why the minors appear as coefficients whenever we expand a wedge of two vectors.

## A frame, a bivector, a plane

Choose new edges R = aU + bV and S = cU + dV. Distribute, erase repeated terms and reverse V ∧ U. The result is

> R ∧ S = (ad − bc)(U ∧ V).

![Three frames in the same two-dimensional parameter plane. A shear preserves the wedge, while swapping and doubling a side multiplies it by negative two.](figures/basis6.svg)

### The frame, the bivector and the plane

An ordered frame remembers the two arrows. A shear changes the arrows but can leave the bivector untouched. The bivector remembers oriented area. Changing that area can still leave the plane untouched.

If ad − bc is nonzero, the new edges span the same plane. All the wedge coordinates scale together. Taking their projective point forgets that last common factor.

The resulting homogeneous coordinates are called Plücker coordinates. In three dimensions the equation on page 111 proves that equal projective data give equal planes. We will prove the corresponding assertion with four coordinates shortly.

## Which basis changed?

There are two different choices of basis in the last calculation. One describes the plane from inside. The other sets the coordinate axes of the surrounding space.

![The same rising line in an east and vertical section has rise two in the old vertical unit and rise one in a doubled vertical unit.](figures/units6.svg)

Keep the physical frame fixed. Take a new vertical basis vector twice as tall as the old one. Our vectors now have entries (1,0,1) and (0,1,3/2). Their minors are (1,3/2,−1). The old list was (1,3,−2). These lists are not proportional.

Nothing happened to the frame. The tiles used to express its bivector changed. Each new tile containing the vertical basis vector is twice as large, exactly compensating for its halved coefficient.

### A convention for arithmetic

We fix the ambient coordinate axes and the associated integer lattice when defining the height below. If we change coordinates passively we must also translate the measuring rules. Reapplying an unchanged coordinate formula in a new system can change the answer.

## The height of an entire plane

A rational plane here means a two-dimensional linear subspace with a basis of rational vectors. Use any such ordered basis U,V and form its nonzero list of minors P. Define the height of the plane to be H([P]) from Chapter 5.

For our running plane, two frames gave (1,3,−2) and (−2,−6,4). The height of the first list is 3. Watch what happens to the second list.

![The ordinary maximum doubles to six. At two the maximum halves. Every other prime maximum remains one.](figures/height6.svg)

The real ruler notices the doubling of all three areas. The binary ruler notices the same doubling in the opposite direction.

### Why this always works

For any rational change of basis inside the plane, the multiplying factor on page 115 is a nonzero rational determinant. Each local maximum picks up its absolute value there. The product formula cancels these factors exactly.

The resulting height is independent of the rational basis spanning the plane. This argument works with any number of ambient coordinates.

## The return of the Gram determinant

The frame U = (1,0,2), V = (0,1,3) has three signed areas 1, 3 and −2. How large is the parallelogram itself in ordinary Euclidean space?

The squared lengths of U and V are 5 and 10. Their dot product is 6. By the Gram determinant formula from Volume I the squared area is

> 5 × 10 − 6² = 14.

![The three signed areas give squares of sizes one nine and four. Together they account for the squared Euclidean area fourteen.](figures/gram6.svg)

The same answer appears in the shadows. For any two real vectors, square each two-column minor and add. In the expansion of the product of squared lengths minus the squared dot product, the equal-index terms cancel. Each remaining unordered pair contributes exactly the square of its minor.

For this primitive list the Euclidean height from page 98 is √14. The maximum height is 3. If the list had a common integer factor, we would first have to remove it to read off these heights.

## Will any three numbers work?

We know that a plane in three coordinates gives three signed areas. Which nonzero lists can we get?

Take any triple (A,B,C) with A nonzero. The two rows below do the job.

> U = (1,0,−C/A)          V = (0,A,B).

Their minors are A, B and C, including the exact scale. When A is zero but B or C is nonzero, use (B,C,0) and (0,0,1). The minors are then 0, B and C.

![Two routes to a three-coordinate frame, depending on whether the first area is nonzero.](figures/three6.svg)

Thus every nonzero bivector in three dimensions is decomposable. That word means it can be written as one wedge U ∧ V.

### Add a fourth coordinate

There are now six ways to select two columns. Suppose someone hands us six numbers. Could we always find a single frame that produces them? Before trying algebra, let us see what a fourth coordinate adds.

## Six views of four coordinates

Add a fourth entry to each familiar row.

> U = (1,0,2,1)          V = (0,1,3,−1).

The smaller label runs horizontally. Find our three familiar views, then look at the three that involve coordinate 4.

![Six coordinate projections in order twelve, thirteen, fourteen, twenty-three, twenty-four and thirty-four. The signed areas are one, three, negative one, negative two, negative one and negative five.](figures/six6.svg)

Check view 34. Its arrows are (2,1) and (3,−1). The determinant is 2 × (−1) − 1 × 3 = −5.

Read across each row. We keep this order throughout.

> (1, 3, −1, −2, −1, −5).

## Cover the sixth view

Cover view 34. Keep the first five numbers. Could a different plane produce these five and have last area −4?

The first area is 1. We can take the first two columns to be the identity by page 110. This change has determinant 1, so all six areas stay exactly as they were.

![A two-row table with its first two columns fixed. The measurements thirteen and twenty-three determine the third column. Fourteen and twenty-four determine the fourth.](figures/hidden6.svg)

View 13 now reads the bottom of column 3 directly. View 23 reads the negative of its top. The same rules recover column 4.

The five visible measurements have forced both rows. Their last determinant must be −5. Changing it to −4 gives an impossible set of shadows.

### Why the fourth coordinate matters

In three dimensions we had just one column left to recover after fixing the first two. Now there are two recovered columns. They have a determinant with each other, and that gives us a check.

## The Plücker relation

Let the first area p₁₂ be nonzero. Divide all six numbers by it and call the results q. In particular q₁₂ = 1. For genuine measurements this is exactly the change produced by making the first two columns the identity.

![The normalized table has rows one zero negative q23 negative q24 and zero one q13 q14. Its last pair of columns is highlighted.](figures/chart6.svg)

The last two columns give the determinant

> q₃₄ = (−q₂₃)q₁₄ − (−q₂₄)q₁₃.

Each q on the right contains a denominator p₁₂. Multiply by (p₁₂)² to clear both denominators and move all terms to one side.

> p₁₂ p₃₄ − p₁₃ p₂₄ + p₁₄ p₂₃ = 0.

This is the Plücker relation for a plane in four coordinates. Every term has degree two, so a common rescaling multiplies the left side by the square of the scale. Whether it vanishes is independent of the representative.

Our derivation divided by p₁₂. One case is still open.

## Why the identity survives a zero

Regard columns 1, 2 and 3 as little two-entry vectors A, B and C. Write [A,B] for their two-by-two determinant on this page. There is an identity with no division.

> [A,B]C − [A,C]B + [B,C]A = 0.

![Three signed multiples of columns one two and three form a closed triangle in the example. The terms are two three, zero negative three and negative two zero.](figures/cancel6.svg)

For the first component, write A = (a,r), B = (b,s), C = (c,t). The sum is

> asc − brc − atb + crb + bta − csa.

Each term cancels a partner. The second component is

> (as − br)t − (at − cr)s + (bt − cs)r.

Expanding again gives zero.

Take the determinant of the entire vector identity against column 4 as the second argument. Linearity gives exactly the three products on page 122. The proof works even if the first two columns are parallel or zero.

## Three pairings, one equation

Arrange the labels 1, 2, 3 and 4 around a square. A term in the relation uses each label once. There are just three ways to pair them.

![Three squares show the two uncrossed pairings with positive signs and the crossed pairing with a negative sign.](figures/pairs6.svg)

The crossing is a memory aid for the minus sign in the increasing order convention. The proof came from determinants.

### Relabel carefully

We can move any nonzero minor into the first position by permuting columns. When a pair arrives in reverse order use p₂₁ = −p₁₂, and likewise for the others.

Why does the equation survive? Swapping labels 1 and 2 changes its left side to

> −p₁₂ p₃₄ − p₂₃ p₁₄ + p₂₄ p₁₃.

This is the negative of the old expression. Swapping 2 with 3 or 3 with 4 likewise reverses the sign, as direct substitution shows. Every permutation is built from adjacent swaps. Zero therefore stays zero.

## Can every passing list be built?

Take six rational numbers, at least one nonzero, satisfying the equation. We have no frame yet. Relabel as on page 124 to make p₁₂ nonzero, then divide through by p₁₂.

![Choose a nonzero pair of columns, normalize them to the identity, then check the final minor.](figures/flow6.svg)

Build two rows using the table on page 122. The first five normalized minors are correct by construction. The equation guarantees the last one. The rows are independent because the first two columns form the identity.

To obtain the exact original scale multiply just one row by p₁₂. Undo the column permutation. We now have all six requested numbers.

### A complete test

A nonzero six-entry list gives the minors of a single frame exactly when the Plücker relation holds. The all-zero list also satisfies the equation, but gives no projective point and no two-dimensional span.

### Is the plane unique?

Normalizing the same pair of columns in any other solution forces the same two rows. Undoing the changes gives the same row space. The projective list therefore determines one plane. The collection of all such planes is called the Grassmannian Gr(2,4).

## A floor with no area

Try the list (0,2,4,3,6,1). The equation gives 0 − 12 + 12 = 0. To avoid dividing by zero, exchange columns 2 and 3.

![Exchanging columns two and three turns the list into two zero four negative three one six. The old area in view twenty-three has changed sign.](figures/pivot6.svg)

The reordered list is (2,0,4,−3,1,6). In particular the old 23 area changes sign. Divide through by 2. The normalized rows from page 122 are

> (1,0,3/2,−1/2)      and      (0,1,0,2).

Double the first row and restore the old column order. The result is

> U = (2,3,0,−1)      V = (0,0,1,2).

Read off the last area directly. It is 0 × 2 − (−1) × 1 = 1. The first two columns are parallel but the rows are independent. A vanishing shadow has told us where to avoid looking for a coordinate system.

## Two impossible squares

Light up just two tiles of the exterior square.

> W = e₁ ∧ e₂ + e₃ ∧ e₄.

Each term is a perfectly good unit square. The sum is a perfectly good bivector. Can it be made from one frame?

![Two unit squares in views twelve and thirty-four, with zero area in all four mixed views. These are proposed measurements.](figures/impossible6.svg)

The list is (1,0,0,0,0,1). The Plücker expression is 1. It cannot be one wedge.

### See the obstruction directly

The first two columns would be independent. The zero areas 13 and 23 would make column 3 parallel to both of them, forcing it to be zero. The same goes for column 4. Their determinant could never be 1.

Two simple pieces were enough to make W. We have proved that two are necessary. This is a first example of a lower bound on the number of wedges in a sum. Ordinary tensor rank asks a different question.

## What if the signs go missing?

A camera reports only ordinary, unsigned areas. It gives the six numbers 1, 3, 1, 2, 1, 5. Substituting all six as positive numbers produces 5 − 3 + 2 = 4.

Yet the camera was looking at the frame on page 120. The signed list gives −5 + 3 + 2 = 0.

![The same six magnitudes with all positive signs and with the signs from the working example.](figures/signs6.svg)

One cannot reject a photograph by treating the missing signs as positive. Even knowing all the magnitudes exactly can leave us with more than one possible plane.

### Reflect a coordinate

Negate coordinate 4 of both rows on page 120. Every minor involving 4 reverses sign. The new list is

> (1,3,1,−2,1,5).

All six magnitudes are unchanged. The lists are not proportional because their first entries agree while their last entries differ. They describe different planes of the same height.

## A prime spots a false shadow

Suppose a copyist changes the last entry of our signed list from −5 to −4. We can detect the error without multiplying any large numbers. Keep only the parity of each entry.

![The original list gives zero modulo two in the quadratic test. Replacing negative five by negative four gives one.](figures/parity6.svg)

Every exact integer identity remains true after reduction. For the altered list, the first product is even, the middle product is odd and the last product is even. The sum cannot vanish.

### What if the test passes?

Replace −5 by −3 instead. Parity sees no difference. But the full expression is −3 + 3 + 2 = 2, which fails modulo 3.

Failure at one prime rules out a proposed integer list. Success at one prime leaves the question open. Can several finite tests together certify an exact identity? The height bound from Chapter 5 will let us do just that.

## How many digits certify a plane?

Start with a nonzero rational list. Clear denominators and remove the common factor. Let B be the maximum absolute entry in the resulting primitive list. This is its projective height whether or not it comes from a plane.

Write F for the Plücker expression on that primitive list. Each product has absolute value at most B². Therefore

> |F| ≤ 3B².

If the test gives zero modulo an integer m greater than 3B², then F is a multiple of m strictly smaller than m in absolute value. It must be zero.

![Between negative seventy-five and seventy-five the only multiple of eighty-eight is zero. The adjacent multiples lie outside the shaded interval.](figures/bound6.svg)

At height 5 the bound is 75. Suppose the expression vanishes modulo 8 and modulo 11. These moduli are coprime, so their product 88 divides F. The exact identity follows, and page 125 supplies the plane.

We needed both an ordinary size bound and divisibility. Either one by itself would have left room for false positives.

## Workshop · recover the frame

### 1   A reversed shadow

A plane has signed areas (2,−6,4) in the three-coordinate convention. Write its equation. Find the unique rows whose floor view is the identity. What changes if all three signs reverse?

### 2   One area or three?

Take U = (1,2,0) and V = (0,2,2). Compute the minors and the squared Euclidean area. Find both the maximum height and the Euclidean height of the plane. Explain why the frame area differs from the Euclidean height here.

### 3   A fourth entry

Extend the frame on page 106 by appending a to U and b to V. Express the three new minors in terms of a and b. If the 14 and 24 readings are 4 and −3, predict the 34 reading without solving any quadratic equation.

### 4   A different observer

In the original three-dimensional example a new vertical unit is twice the old one. Apply the unmodified maximum-height formula to the new coordinate list on page 116. What answer do you obtain? How would you recover the old measurement?

## Workshop · possible or impossible?

### 5   Repair a single entry

The proposed list is (2,4,−2,−6,2,t). Which t makes it possible? Give two rows producing the exact list. What is the height of the plane?

### 6   A missing first view

For (0,1,2,2,4,−3), start with the first and third columns as your identity. Find a frame in the original column order. Verify all six minors.

### 7   Beyond one wedge

Show that e₁ ∧ e₃ + e₂ ∧ e₄ needs two wedges. Then show that e₁ ∧ e₃ + e₂ ∧ e₃ needs only one. Give both an algebraic and a geometric reason for the difference.

### 8   A finite certificate

A primitive six-entry list has height at most 7. The Plücker expression is zero modulo 16 and modulo 9. Does the bound on page 130 alone certify it? Which extra test, modulo 2 or modulo 5, would suffice if it also passed? Why does coprimality matter?

## Worked solutions    /    read the signs

### 1   A reversed shadow

The equation is 4x + 6y + 2z = 0. The rises are −2 and −3, giving (1,0,−2) and (0,1,−3). Reversing every sign reverses the orientation recorded by the original list. The ratios, normalized rows and plane stay fixed.

### 2   A common factor

The minors are (2,2,4). The squared area is 4 + 4 + 16 = 24. Divide by 2 to obtain the primitive list (1,1,2). The maximum height is 2 and the Euclidean height is √6. The original frame covers twice the area given by the primitive list. Indeed replacing V by V/2 gives an integer frame with those primitive minors.

### 3   The last view

The new entries are p₁₄ = b, p₂₄ = −a and p₃₄ = 2b − 3a. Thus b = 4 and a = 3, giving 8 − 9 = −1.

### 4   The units matter

The new list (1,3/2,−1) becomes (2,3,−2) when made primitive. Its maximum height is again 3, a coincidence. Convert the last two entries of the original fractional list back to the old units by multiplying them by 2. A vertical unit five times the old one would give (1,3/5,−2/5). The unmodified formula then gives height 5.

## Worked solutions    /    check the construction

### 5   One forced value

The equation is 2t − 8 + 12 = 0, so t = −2. Normalize by 2 to get (1,2,−1,−3,1,−1). The normalized rows are (1,0,3,−1) and (0,1,2,−1). Double the first row for the requested list. The primitive maximum is 3.

### 6   Start with columns 1 and 3

Take (1,2,0,3) and (0,0,1,2). Columns 1 and 3 are the identity. The first two columns are parallel, giving area zero. The other minors in order are 1, 2, 2, 4 and −3.

### 7   Two different sums

The first list is (0,1,0,0,1,0). The Plücker expression is −1, so two summands are necessary. After relabeling, the first square forces both remaining columns to vanish as on page 127. In the second sum the common edge e₃ lets us factor the expression as (e₁ + e₂) ∧ e₃. It gives one frame with the shared edge as a side.

### 8   The gap in the bound

The bound is 147. The two tests force a multiple of 144, leaving ±144 within the bound. This estimate alone cannot rule them out. Testing modulo 2 adds nothing because 2 divides 16. Testing modulo 5 forces divisibility by 720, which exceeds 147.

## Small planes, long arrows

The original tilted frame contains the integer arrows (1,0,2) and (0,1,3). We can replace the second by V + 100U. Its coordinates become (100,1,203), while the three signed areas stay (1,3,−2).

![Three shears in the parameter plane replace V by V plus zero, one and three copies of U. The base and altitude stay fixed.](figures/last6.svg)

An individual basis can be made arbitrarily large without raising the height of its plane. Can the opposite task always be done? Given a rational plane of small height, can we find independent integer arrows inside it and control how large they need to be?

This question takes us back to the geometry of numbers. We now have an arithmetic measurement for the space in which the lattice points must live.

### Notes and sources    /    Classical

[9] Keith Conrad, Exterior Powers. The construction from tensors and the basis theorem give a broader setting for pages 112–114.

[10] Alexander Postnikov, Positive Grassmannian, lecture notes, Example 1.3. Compare the six coordinates and the quadratic equation for Gr(2,4).
