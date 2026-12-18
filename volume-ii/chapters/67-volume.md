# The height of what survives

## A board with a memory

Give a desk three scores and let it return two answers. Use the rows below.

![Two measuring rows and the three areas they see.](figures/ledger67x1.svg)

| Row | First | Second | Third |
| --- | --- | --- | --- |
| A | 1 | 1 | 0 |
| B | 1 | 7 | 12 |

The three two-column determinants are 6, 12 and 12. Their common divisor is six. Their squared lengths add to 324. The area is eighteen.

Subtract the first row from the second. We get six times (0,1,2). We could have begun with that shorter row. The experiment would forget exactly the same messages over the rationals.

Keep the six outside. The remaining area is three. Find an integer message of length three the desk cannot hear.

## A quiet direction

The first row asks the first two scores to cancel. The shorter row asks the second to cancel twice the third. Put one in the last position. The silent message is (2,−2,1).

![The two original rows and their saturated replacements give the same primitive perpendicular of length three.](figures/normal67.svg)

Write R for the rational plane spanned by the rows. Its primitive list of minors is (1,2,2). The perpendicular message is obtained by reversing the order and changing the middle sign. The Euclidean height E(R) is three. So is E of the line the board forgets.

There is no missing direction among the answers. Over the rationals any two answers can be supplied. We can change that without giving the desk a single new power.

## A clerk who adds

Ask a clerk to append the sum of the two reports. The new row is (2,8,12). The three answers now lie in the plane C perpendicular to (1,1,−1).

![The nine minors. Rows name report pairs and columns name score pairs.](figures/ledger67x3.svg)

| Pair | 12 | 13 | 23 |
| --- | --- | --- | --- |
| AB | 6 | 12 | 12 |
| AC | 6 | 12 | 12 |
| BC | −6 | −12 | −12 |

The list of minors has acquired two complete copies of itself, one with signs reversed. The common divisor stays six. The area grows by √3.

> √972 = 6 · 3 · √3.

The missing message has length three. The relation among the answers has length √3. The clerk did nothing to the first length and supplied the entire second one.

Why a product? The lists of minors at the two ends have met in every possible pair.

## The middle desk

Let M be an integer board of positive rank r. Its rational column space C holds the possible reports. Its rational row space R holds the measuring directions. Use an integer basis of all the integer points in each space. Write these basis vectors as columns of U and W respectively.

![Messages pass through the transpose of W, an invertible square desk A and the embedding U.](figures/factor67.svg)

The word all matters. A list spanning the right plane may skip integer points. A basis of the full lattice is called saturated. Its Smith steps are all one. In Smith coordinates just read off the first r entries. Undo the basis moves and we have an integer left inverse L for U. Obtain K for W the same way.

> A = L M K^T,          M = U A W^T.

Indeed UL fixes every column of M and WK fixes every transposed row. The middle desk A has integer entries and rank r. It contains no empty direction.

## Every pair of windows

Choose r reports I and r scores J. The square window of M is the product of three square boards. Its determinant is the corresponding row minor of U, times det A, times the corresponding row minor of W.

![One possible factorization for the clerk. Each row lists one factor of the outer product.](figures/ledger67x5.svg)

| List | First | Second | Third |
| --- | --- | --- | --- |
| Output minors | 1 | 1 | −1 |
| Input minors | 1 | 2 | 2 |

The two lists of minors are primitive. At any given prime each has some entry free of that prime. Pick those two entries together. No prime divides all the pair products.

Consequently the common divisor δ of all the rank-r minors is exactly |det A|. This is the Smith product written Δ on [page 659 (Chapter 31)](31-measurements.md). We use the small letter here so we can keep the discriminant nearby.

The transpose of W maps the whole input lattice onto the integer r-grid, since it has an integer right inverse. A skips cells of index δ. U carries the full grid onto the saturated output lattice. We have recovered the meaning of the eight tickets.

## The two-sided volume identity

Square each window determinant and add. For any two lists u and w we have

> sum over i,j of (u_i w_j)² = ‖u‖² ‖w‖².

Call the length of the list of rank-r minors V. Each primitive list has length equal to the Euclidean height of its space. Take the positive square root.

### Result 67.1    The height of what survives

> V = δ E(C) E(R).

The same proof works for a single row or a single column. A full ambient space has height one. So does the zero space, using the empty minor one.

The kernel of M is perpendicular to R. Chapter 8 therefore lets us write

> V = δ E(C) E(ker M).

One factor in the volume of what survives is the height of what the board forgets. A square invertible board hides this fact particularly well. Both heights there are one.

## Change the size of every score

Multiply all entries by a nonzero integer h. Each rank-r minor acquires the factor h^r. Both V and δ acquire its absolute value. We can therefore take a rational board, clear denominators however we please and read

> η(M) = log(V/δ) / r.

Here and throughout this part log is natural. The reading is nonnegative since each primitive list has at least one nonzero integer entry.

![A unit column becomes the column one, two under a determinant-one shear. The gcd stays one.](figures/shear67.svg)

Does every reversible move preserve this reading? Send the column (1,0) to (1,k) by adding k times the first row to the second. The reading rises from zero to half the logarithm of 1 + k².

We have kept the ordinary rulers on the axes. A local map can raise η. Remember this example when a rule for tensor products begins to sound like a spectral point.

## Use two desks at once

Let the ranks be r and s. In perpendicular coordinates a board has one positive stretch for each surviving direction. These are its positive singular values. The product of the stretches is V. Indeed orthogonal moves preserve the length of the list of minors, and on the diagonal only one maximal minor survives.

Take the tensor product. Each pair of perpendicular directions supplies one new direction with the product stretch. Every stretch of M occurs s times and every stretch of N occurs r times.

> V(M ⊗ N) = V(M)^s V(N)^r.

Repeat with the two Smith diagonals. Their tensor product may miss the divisibility order, but its sole nonzero maximal minor still gives the common divisor. The same formula holds for δ.

### Result 67.2    A height per direction

Divide the logarithm of the ratio by rs. We obtain η(M ⊗ N) = η(M) + η(N). Use the same cut on grouped tensor copies and this reading grows exactly linearly.

## Workshop    /    Two ends of one board

### 1    A single thread

Take the outer product of (2,4) and (3,6,6). Find the rank, Smith product, two heights and surviving volume.

### 2    Let the clerk subtract

Replace the last report on [page 1302 (Chapter 67)](67-volume.md) by two times A minus B. Without expanding nine determinants find the new volume and index.

### 3    A very small height

An integer board has V = δ. What can you say about the two surviving spaces in the given coordinate axes?

### 4    Orthogonal moves

For a tall matrix with independent columns, prove that an orthogonal change of the output coordinates preserves the norm of its maximal minors. Extend the argument to arbitrary rank using the factorization on [page 1303 (Chapter 67)](67-volume.md).

## Workshop    /    One desk beside another

### 5    Separate alternatives

Place M and N in separate diagonal blocks with zeros elsewhere. Find η of the resulting board. Why does the answer differ from [page 1307 (Chapter 67)](67-volume.md)?

### 6    Two copies of the clerk

For the board on [page 1302 (Chapter 67)](67-volume.md) find the rank, Smith product and volume of its tensor square. Check the factor of two in η.

### 7    No solution printed    /    A quiet clerk

Append a report uA + vB with integer u,v. Determine all pairs giving the same height as in problem 2. Do all choices produce the same Smith factors?

### 8    Investigation    /    Three matching shadows

Find two boards with the same Smith list and surviving volume but different pairs of row and column heights. Can you do it with rank two, excluding transposes and coordinate permutations?

## Worked solutions    /    Two ends of one board

### 1    A single thread

The rank is one. Pull two from the first arrow and three from the second. The primitive arrows (1,2) and (1,2,2) have lengths √5 and three. The common divisor is six and V = 18√5.

### 2    Let the clerk subtract

The primitive relation is (2,−1,−1). Its length is √6. The row height stays three. Adding an integral combination of existing rows leaves the gcd unchanged because we can subtract it again. The volume is 18√6.

### 3    A very small height

Both heights must be one. A primitive integer list of length one has just one nonzero coordinate. Choose the corresponding invertible row window of a basis. Every replacement of one of its rows by an outside row has zero determinant. Expanding that row in the chosen basis shows every coefficient is zero. Both spaces are coordinate subspaces.

### 4    Orthogonal moves

The column Gram board stays unchanged. Apply Chapter 60. For arbitrary rank use the two lists of minors of U and W from [page 1303 (Chapter 67)](67-volume.md). The output move affects only U, whose columns are independent. Here we need the real factorization and the norm calculation alone.

## Worked solutions    /    One desk beside another

### 5    Separate alternatives

A surviving maximal minor must spend r rows and columns on the first block and s on the second. Otherwise at least one block has insufficient rank for the selected positions.

Every pair of maximal minors occurs. Their list has length V(M)V(N) and gcd δ(M)δ(N) by the same primitive-list argument. The rank is r + s. Hence

> η(M ⊕ N) = (rη(M) + sη(N))/(r + s).

A pair of independent desks offers either set of directions. The tensor product couples every direction of one with every direction of the other.

### 6    Two copies of the clerk

The rank becomes four. The index is 6⁴ and the volume is (18√3)⁴. The ratio is (3√3)⁴. Divide its logarithm by four to get log(3√3), twice the old reading.

We can check directly by making the two lists of pairwise stretches. Each of the old stretches appears twice in the first position and twice in the second.

## The passage we skipped

On [page 659 (Chapter 31)](31-measurements.md) we took a single nonzero minor. We knew it could pay the Smith product. We bounded it by the lengths of its rows and then by the length of the entire board.

We have just calculated what we would have obtained by keeping all the minors. Put their volume between the two ends of that argument.

> δ ≤ V ≤ (‖M‖ / √r)^r.

The first inequality now has an exact price. The second uses the arithmetic and geometric means of the squared stretches. The same two means appeared at every prime.

### Notes and sources    /    Classical

The saturated lattice calculation uses Chapters 7–9 and 25. For the sum of squared minors see Result 60.1 on [page 1210 (Chapter 60)](60-square.md). The perpendicular coordinates in the product argument come from diagonalizing the real symmetric Gram board and normalizing the nonzero output arrows.

Suppose we refuse to discard the difference between the two means. What have we been throwing away?
