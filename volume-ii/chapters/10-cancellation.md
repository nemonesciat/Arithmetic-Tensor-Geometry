# Can cancellation win?

## Two long tables make a short one

Here are two multiplication tables. In each, multiply a column of two numbers by a row of two numbers. Add the finished tables entry by entry.

![The outer products of (1,0) with (1,-3) and of (3,1) with (0,1) sum to the identity.](figures/sum10.svg)

Measure a table by squaring all its entries, adding the squares and taking the square root. This is the Frobenius norm from Volume I. Each table on the left has length √10. The sum has length √2.

Replace 3 by a million and -3 by its negative. Both summands grow enormously. The answer stays put.

### What did we beat?

We beat both tables we added. But the integer grid also permits the table with a single 1 in its upper left corner and zeros elsewhere. That table is itself a product. Its length is only 1.

Could we ever beat the shortest nonzero product available, even one we never used in the sum?

## The rules for making tables

Choose two Euclidean lattices L and M. Use perpendicular unit coordinates in each of their spans. Write arrows as columns. For x in L and y in M, write x ⊗ y for the table xy^T. We call this a pure tensor.

![A column and row form a rectangular array of six products, with one row highlighted.](figures/outer10.svg)

The tensor product lattice L ⊗ M consists of all finite sums of these tables. We may subtract because the negative of an allowed arrow is allowed. Integer multiples are repeated sums. Arbitrary real multiples need not be available.

### One table has a predictable length

Row i is a copy of y scaled by entry i of x. Its squared length is that entry squared times ‖y‖². Sum over the rows.

> ‖x ⊗ y‖² = ‖x‖² ‖y‖².

Let a and b be the shortest nonzero lengths in L and M. Every nonzero pure tensor has length at least ab. Choosing a shortest arrow in each lattice attains ab.

We now have an opponent worth beating.

## Two different sets of coordinates

Collect a lattice basis of L as the columns of a square matrix B. Do the same for M in a matrix D. Both are invertible in the coordinates chosen on page 208.

Take any integer table C of the appropriate size. The table in ordinary perpendicular coordinates is

> X = B C D^T.

![The entry in position 2,1 weights the second column of B paired with the first column of D.](figures/slot10.svg)

A single 1 in slot (i,j) of C selects column i of B paired with column j of D. Adding these contributions gives X. Conversely, each permitted product has integer coefficients in those slots, because each factor has integer coordinates in its own lattice basis.

Thus every allowed X appears once. We can recover C by undoing the two basis matrices. This invertible linear change of the integer grid also explains why the tables form a lattice.

### Which table do we measure?

C tells us which combinations are permitted. X tells us their lengths. Squaring the entries of C can give the wrong answer when the lattice bases are slanted or stretched.

## Can a product be hiding?

A nonzero pure table has rank one. Could a sum have rank one over the reals yet fail to be a product of permitted lattice arrows?

Multiplication by invertible matrices preserves rank. So if X has rank one, its integer coefficient table C from page 209 also has rank one.

![Three parallel integer columns reduced to multiples of the primitive column (2,3).](figures/factor10.svg)

Choose a nonzero column of C. Divide out the gcd of its entries to obtain a primitive integer column u. Every column of C lies on the same line, so it is a multiple of u.

That multiplier is rational. Read it in any position where u is nonzero. Its reduced denominator must divide every entry of u, since the resulting column is integral. The gcd is 1. Each multiplier is therefore an integer.

Collect the multipliers in a column v. Then C = uv^T, so

> X = (Bu) ⊗ (Dv).

Both arrows belong to the required lattices. Any table that beats ab must have rank at least two.

## A grid that always resists

Suppose L has a lattice basis of pairwise perpendicular arrows. Group all terms using the same first basis arrow. With three basis arrows the result looks like this.

> X = U ⊗ s + V ⊗ t + W ⊗ u.

The arrows s, t and u belong to M. Their lengths and angles can be quite arbitrary.

![Three perpendicular rows in the space of tables. Each row comes from a single basis direction.](figures/rows10.svg)

Choose perpendicular unit axes along U, V and W. The three terms now occupy separate rows. Their squared lengths add because no two terms contribute to the same slot.

Every occupied row has length at least ab. Two occupied rows already force length at least √2 times ab. With just one occupied row the table is pure.

The same proof works with any number of perpendicular basis arrows. If we want a counterexample we must look beyond lattices with an orthogonal lattice basis in either factor.

## When the rows can cancel

Try two basis arrows U and V in L. Allow them to lean toward one another. Every table still has the form

> X = U ⊗ s + V ⊗ t.

The two parts can now meet in the same slots. The inner product of two tables is the sum of the entrywise products. In this case it factors.

> (U ⊗ s) · (V ⊗ t) = (U · V)(s · t).

To see why, sum first across a row. That gives s · t times the product of the two row multipliers. Adding down the rows supplies U · V.

### A negative mixed term

Use the arrows A = (1,-1,0,0) and B = (0,1,-1,0) from page 185. Let both lattices be the grid generated by A and B. Consider

> X = A ⊗ A + B ⊗ (-B).

Each term has squared length 4. Since A · B = -1 and A · (-B) = 1, the mixed contribution is -2. The squared length drops from 8 to 6.

Our shortest pure tensor has squared length 4. Is the gap between 6 and 4 an accident of these arrows?

## Two areas block the shortcut

Assume L has dimension two and X has rank two. In the expression on page 212, s and t must be independent. Otherwise X collapses to rank at most one.

Work in perpendicular unit coordinates inside the plane of U,V and inside the plane of s,t. The two planes may live in different spaces. All contributions to X fit in a two-by-two table in these coordinates.

![Two parallelograms. The first is spanned by U and V, the second by s and t.](figures/areas10.svg)

Let F have columns U,V in the first plane and G have columns s,t in the second. The little table is FG^T. Its absolute determinant is the product of the two parallelogram areas.

### Reading a length from two rows

Call the rows of that little table R and S. Their area is at most ‖R‖ ‖S‖. Twice that product is at most ‖R‖² + ‖S‖² because the square of the difference of their lengths is nonnegative. Thus

> ‖X‖² ≥ 2 × area(U,V) × area(s,t).

## The price of rank two

Chapter 7 bounded the product of two successive minima by 2/√3 times the cell area. Apply this to the grid generated by U and V. Both minima are at least a, so

> area(U,V) ≥ (√3 / 2) a².

The same reasoning applies to the two-dimensional grid generated by s and t. It may miss many points of M. Every nonzero point it does contain still has length at least b. Its cell area is at least (√3 / 2) b².

### Result 10.1    The area bound for rank two

Substitute both estimates into page 213.

> ‖X‖² ≥ (3/2) a² b².

### The earlier example was exact

In the example on page 212, a = b = √2. The lower bound is 6 and the table achieves it. Even the best possible cancellation at rank two leaves a strict gap above the shortest pure product when one lattice is a plane.

The plane estimate used here works for a grid in any Euclidean plane. The reduction proof only needs a lattice basis and finitely many grid points in each bounded disk. No ambient integer axes are required.

So far, whenever one factor has dimension two, every shortest nonzero tensor is pure. What could replace the area argument in many dimensions?

## Return to the first two tables

On page 207 we paired (1,0) with (1,-3) and (3,1) with (0,1). Arrange the two first factors as a basis. Put their partners alongside them.

![A slanted basis and its dual in separate copies of the plane. Each arrow pairs to zero with the other arrow's partner.](figures/dual10.svg)

Each basis arrow has dot product 1 with its partner and 0 with the other partner. These four dot products are the entries of the identity table.

### A small experiment

Take an arbitrary arrow (p,q). Its dot products with the partners give p - 3q and q. Use these numbers as weights on the original basis.

> (p - 3q)(1,0) + q(3,1) = (p,q).

This explains why the large entries disappeared. The sum of the two tables acts on every input by returning it unchanged.

Volume I called the partners a dual basis. We can repeat the construction with any lattice, even one for which the dual arrows look quite different from the originals.

## The identity is always available

Let L be a full lattice in n-dimensional Euclidean space. Its dual L* consists of all arrows having integer dot product with every member of L. Here the star denotes the dual lattice.

If B contains the basis columns of L, the test for y to belong to L* is that B^T y have integer entries. Thus the inverse transpose of B supplies a basis of L*. Call its columns the partners.

Pair each original basis arrow with its partner and sum all n tables. In the notation of page 209, C is the identity and D^T is the inverse of B. The result is the identity I.

![A diagonal of ones in an otherwise empty square table. Each one contributes one unit of squared length.](figures/identity10.svg)

> I belongs to L ⊗ L*          ‖I‖ = √n.

This is a remarkably inexpensive table if both lattices have long shortest arrows. We need only arrange that the product of their shortest lengths exceeds √n.

We do not have to prove that I itself is shortest. One table below every pure product will settle the question.

## A different use for remainders

We shall build two lattices together. Choose a prime p. Reduce each coordinate of an integer arrow modulo p. Keep the arrow if its remainder list belongs to a chosen linear subspace C of the remainder space. Call the resulting lattice L(C).

Here C denotes a space of lists. Take p = 3 and C = {(0,0), (1,1), (2,2)}. The teal points and the origin have equal remainders in both coordinates.

![A square integer grid. Highlighted points have coordinates equal modulo three.](figures/sieve10.svg)

Addition and subtraction preserve membership. Multiples of p along all axes are always present because their remainders are zero. Thus the retained points form a full lattice. This construction is often called Construction A.

### A second selection

Keep a second list whenever its dot product modulo p with every list in C vanishes. These lists form the perpendicular space C⊥ over the remainders. Apply the same lifting rule to obtain L(C⊥).

How are the two integer lattices related?

## The factor of p

Take x in L(C) and z in L(C⊥). Their ordinary integer dot product is divisible by p. Consequently z/p belongs to the dual of L(C).

Now go backward. If y belongs to that dual, test it against the arrows with a single entry p and all others zero. Every coordinate of py is an integer. Put z = py.

For every x in L(C), the dot product z · x is a multiple of p. Every list in C has an integer representative among those x. Hence z reduces into C⊥. This proves the exact equality

> L(C)* = (1/p) L(C⊥).

![The second integer lattice is scaled down by a factor p to give the dual.](figures/scale10.svg)

### Set the target in integer units

If both integer lattices have shortest squared length strictly greater than p√n, their shortest lengths have product greater than p√n. Divide the second length by p. The product for L(C) and its dual now exceeds √n, just as page 216 requires.

Can we keep every short nonzero arrow out of two different grids at once?

## A space chosen at random

Use n = 1024 and p = 47. These numbers are chosen for comfortable estimates. The target squared length is

> p√n = 47 × 32 = 1504.

Call a nonzero integer arrow dangerous if its squared length is at most 1504. There are finitely many. None reduces to zero, since even one nonzero multiple of 47 costs at least 47² = 2209 in squared length.

Choose C uniformly from all 512-dimensional subspaces of the 1024-dimensional remainder space. Uniformly means that each such subspace receives the same probability.

### Two lists of exceptions

For each dangerous arrow, record a mark if its remainder belongs to C. Record another mark if it belongs to C⊥. Count both if both occur.

If every choice of C received a mark, the average number of marks would be at least one. It will suffice to put that average strictly below one.

Imagine a table with one row for each possible C and one column for each dangerous arrow. Each entry is 0, 1 or 2. Adding down the columns or across the rows gives the same grand total. Dividing by the number of rows explains why the column averages add to the average mark count.

We need two estimates. How often does one fixed remainder survive? How many dangerous arrows must we consider? Keep these questions separate.

## One remainder at a time

For a fixed nonzero remainder v, the fraction of choices of C containing v is the same for every v. Extend v to a basis. Do the same with any other nonzero list. The invertible map matching these bases pairs the subspaces containing the first list with those containing the second.

A 512-dimensional space has 47^(512) lists, since each basis coefficient has 47 choices. Omit zero. Each space selects exactly 47^(512) - 1 of the 47^(1024) - 1 nonzero lists. The common fraction is

> (47^(512) - 1) / (47^(1024) - 1) = 1 / (47^(512) + 1).

### Why the other grid gets the same fraction

A basis of C supplies 512 independent equations defining C⊥. Elimination leaves 512 free coordinates. Taking the perpendicular twice returns C, since the double perpendicular contains C and has its dimension.

The operation therefore permutes our finite collection of spaces. Choosing C uniformly makes C⊥ uniform too. This argument needs no assumption that C and C⊥ meet only at zero.

The two tests contribute the same average. Each dangerous arrow contributes a total average of less than 2 / 47^(512) marks. Page 219 lets us add the averages, however closely the events depend on one another.

## A weight that splits into factors

How many integer arrows in 1024 coordinates have squared length at most 1504? Counting a whole box would admit far too many corners. Give each integer k the weight 1 / 2^(k²).

![The weight drops from one at zero to a half at either neighbor and one sixteenth at distance two.](figures/weights10.svg)

Give an arrow the product of the weights of its entries. For example, the arrow (2,-1,0) receives

> (1/16) × (1/2) × 1 = 1/32.

Its squared length is 5. In every dimension the weight is 1 divided by 2 raised to the squared length. Every dangerous arrow therefore weighs at least 1 / 2^(1504).

### Why this choice?

The test for being short couples all the coordinates through one inequality. The weight separates into one factor per coordinate. We can sum those factors independently.

It is the same multiplication rule that lets a Gaussian in many perpendicular coordinates split into one-dimensional Gaussians. Here we only need sums and a geometric series.

## Bound the whole cloud

Let S be the sum of the weights on one integer line. Zero and its two nearest neighbors contribute 2 altogether. For positive k at least 2 we have k² ≥ 2k. The remaining positive tail is bounded by

> 1/16 + 1/64 + 1/256 + ... = 1/12.

Include the negative tail. We obtain S ≤ 2 + 2/12 = 13/6.

### First work in a finite box

Restrict every coordinate to the integers from -39 through 39. Every dangerous arrow is present because 39² exceeds 1504. Expanding a product of 1024 copies of the one-line sum over this interval counts the weight of each arrow in the box exactly once.

If N is the number of dangerous arrows, we have

> N / 2^(1504) ≤ total weight in the box ≤ (13/6)^(1024).

Multiply by 2^(1504). Since 1504 is less than 3 × 512, we can replace 2^(1504) by the larger 8^(512). Group the remaining factors in pairs.

> N < (8 × (13/6)²)^(512) < 38^(512).

We have counted generously. Even the zero arrow contributed to the upper estimate. There is still room to spare.

## A choice with no marks

Each dangerous arrow contributes less than 2 / 47^(512) marks on average. There are fewer than 38^(512) such arrows. The average number of marks is therefore below

> 2 × (38/47)^(512) < 1.

For the last inequality it is enough to check 2 × 38^4 < 47^4. Increasing the exponent only decreases the fraction.

![An average below one for nonnegative integer counts forces at least one zero. A small illustrative list.](figures/marks10.svg)

Some space C receives no marks. Neither L(C) nor L(C⊥) has a nonzero member of squared length at most 1504.

### What did we actually find?

We have proved existence without listing the 512 basis arrows of a successful space. Once such a space is chosen, the remainder test specifies both integer lattices exactly.

The argument is an instance of the probabilistic method. The final conclusion about those lattices has no probability attached to it.

## The identity wins

Use the unmarked space of page 223. Let L be L(C). The shortest nonzero lengths of the two integer grids are both greater than √1504. The dual grid is the second grid divided by 47. Hence every nonzero pure table in L ⊗ L* has length greater than

> √1504 × √1504 / 47 = 32.

The identity belongs to this very same tensor product lattice. Its length is √1024 = 32.

![The identity has squared length 1024. Every nonzero pure product lies strictly beyond it.](figures/win10.svg)

So the answer to the opening question is yes. A sum of permitted products can be shorter than every nonzero pure product. A shortest nonzero table in this lattice must have rank greater than one by page 210.

### Where is the cancellation?

The identity was the sum of 1024 pure tables. Each alone was longer than the result. If we expand the squared length of the sum, the diagonal contributions alone exceed the final answer. The mixed terms must have a negative total.

## Which statements travel together?

For any two lattices the shortest nonzero table has length at most ab. Separate the possible outcomes by asking two questions.

![Strict improvement, a tie at the minimum, and only pure minimizers are distinguished.](figures/cases10.svg)

If every shortest table is pure, the minimum equals ab. Finding just one shortest pure table also gives equality. Equality alone says nothing about whether another table can tie it at higher rank.

### Beyond the proof for planes

A lattice L is said to be of E-type if, for every Euclidean lattice M, all shortest nonzero tables in L ⊗ M are pure. Here the letter E belongs to a historical name. It does not denote the height from Chapter 8.

Kitaoka's theorem gives this property when the rank of L is at most 43. We quote that deeper result. Pages 211 to 213 proved the cases of an orthogonal basis and of dimension two directly.

In the opposite direction, a result attributed to Steinberg gives examples of strict improvement with a lattice and its dual in every dimension at least 292. Our proof used 1024 to keep the counting transparent. None of these numbers is asserted here to be the first dimension where strict improvement occurs.

## When does a sum remain pure?

### 1    Turn the dial

Replace the 3 on page 207 by an integer h and the -3 by -h. Find both squared lengths and the mixed contribution to the squared length of the sum. For which integers h is the sum strictly shorter than each summand?

### 2    Read the coefficient table

An integer table has columns (6,9), (-4,-6) and (0,0). Write it as uv^T with u primitive. If the basis matrix B on the left has columns (1,0) and (2,1) and the basis on the right is the ordinary unit basis, find the physical table and its squared length.

### 3    A second look at the plane

With A and B from page 212 form A ⊗ A + B ⊗ B. Compute its squared length. Compare with the difference. Why do the two tables have the same absolute determinant when expressed inside their two planes?

### 4    A tie at the wrong length

In the usual integer plane take X to be the two-by-two identity table. Find a pure table with the same length. Does this tie tell us whether every shortest nonzero table is pure? Give a separate argument that settles the latter question.

## Duals, counts and witnesses

### 5    A small remainder grid

Use the equal-remainder example on page 217. Find the three lists in C⊥ modulo 3. Find the shortest nonzero length in each integer grid and then in the dual of L(C). Compare the shortest pure length with the length of the identity.

### 6    Two marks on one arrow

Work with two coordinates modulo 5. List the five multiples of (1,2). Show that this line is its own perpendicular. How many lines through zero are there? For a uniformly chosen line, what is the average number of marks for the single list (1,2), counting both tests?

### 7    Weigh a small box

In two coordinates restrict each entry to -1, 0 or 1. Compute the total weight from page 221 first by grouping arrows of equal squared length, then by multiplying one-line sums. How many points of squared length at most 1 does the weight bound allow? How many are there?

### 8    How much did we need?

Suppose an independent argument gives two integer grids as on page 218 in 1024 coordinates, with p = 47. The first has shortest squared length 1400 and the second 1700. Will the identity still beat every pure table? Explain why the two grids did not have to clear the same threshold.

## Worked solutions    /    1 through 4

### 1    Turn the dial

Each summand has squared length 1 + h². The shared slot contributes twice the product of h and -h, namely -2h². The squared length of the sum is 2. For strict improvement we need 2 < 1 + h², so |h| must be at least 2.

### 2    Read the coefficient table

Take u = (2,3) and v = (3,-2,0). Multiplying u by B gives (8,3). The physical table has rows (24,-16,0) and (9,-6,0). Its squared length is (64 + 9)(9 + 4) = 949.

### 3    A second look at the plane

For the sum the two dot products are both -1. The mixed term is 2, giving squared length 10. For the difference the mixed term is -2, giving 6. Reversing one factor changes the sign of the corresponding determinant but preserves its magnitude. Each of the two areas is √3, giving absolute determinant 3 in both cases.

### 4    A tie at the wrong length

The table with first row (1,1) and second row (0,0) has rank one and length √2. Its tie with the identity occurs above the minimum. A shortest nonzero integer table has just one entry equal to 1 or -1 and all others zero. Such a table is pure.

## Worked solutions    /    5 through 8

### 5    A small remainder grid

The perpendicular lists are (0,0), (1,2) and (2,1). Neither integer grid admits a coordinate unit arrow. The original grid contains (1,1) and the second contains (1,-1), so both minima are √2. The dual minimum is √2 / 3. The shortest pure length is 2/3, well below √2.

### 6    Two marks on one arrow

The multiples are (0,0), (1,2), (2,4), (3,1) and (4,3). The self-pairing is 1 + 4, zero modulo 5. The perpendicular space has dimension one and contains the line, hence equals it.

The 24 nonzero lists split into groups of four on six lines. Exactly one choice earns two marks and the others earn zero. The average is 2/6 = 1/3.

### 7    Weigh a small box

The origin contributes 1. Four axis neighbors contribute 4 × 1/2 and four corners contribute 4 × 1/4. The sum is 4, also (1/2 + 1 + 1/2)². Each point tested weighs at least 1/2. This gives an upper bound of 8, while the actual count is 5.

### 8    How much did we need?

Compare 1400 × 1700 = 2,380,000 with 1504² = 2,262,016. The product is large enough. After division by 47² the shortest pure squared length exceeds 1024. Equal thresholds made the counting simpler.

## What is being preserved?

The rule for a single product survived every example in this chapter. We always had ‖x ⊗ y‖ = ‖x‖ ‖y‖. The surprise came when we minimized over a larger collection of tables.

Take several copies of one lattice. At each stage we may tensor together two previously found short arrows. We may also search the sums for a better one. If we record only the shortest length at each stage, which inequality must that sequence satisfy?

This is the question that led us to Fekete's lemma in Volume I. There we studied the ranks of tensor powers of a matrix multiplication tensor. Here the quantity under study is a length.

### Notes and sources    /    Classical

[17] Y. Kitaoka, Scalar Extension of Quadratic Lattices II, Nagoya Mathematical Journal 67 (1977), 159-164, §1. The opening pages introduce E-type and the requirement that every minimal vector be pure.

[18] G. Ivanyos, Á. D. Lelkes and L. Rónyai, Improved algorithms for splitting full matrix algebras, Theorem 1 and the following paragraph. See the summary of the rank 43 theorem and the attribution of the high-dimensional result to Steinberg via Milnor and Husemoller.

The finite counting proof on pages 217 to 223 is included for study. It proves a special case of the known phenomenon without claiming a new dimension bound.
