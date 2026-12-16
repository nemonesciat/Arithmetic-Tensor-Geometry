# Gram matrices and volume

## What did the columns remember?

On page 49 two arrows generated a whole plane. Could we tell that they span a plane if someone erased their coordinates but left us a table of dot products?

> u = (1, 0, 1)       v = (0, 1, 1)

Each arrow has squared length 2. Their dot product is 1 because only the final coordinates contribute. Put those four pairings in a table. We have just built a Gram matrix.

![A three by two matrix X and the two by two matrix of column dot products, with 2 on the diagonal and 1 elsewhere.](figures/firstgram.svg)

### Why transpose?

A transpose swaps rows and columns. We write it as X' (read “X transpose”). Its first row is u written sideways. Multiplying that row by the columns of X gives the dot products of u with u and of u with v. The second row does the same for v. Thus the Gram matrix of the columns is G = X'X.

The two diagonal entries add to 4. The determinant is 2 × 2 − 1 × 1 = 3. Both numbers describe our arrows. What question does each answer?

## How much arrow is there?

The trace of a square matrix is the sum of its diagonal entries. For the Gram matrix, that is the sum of the squared lengths of the original columns. Every entry of X contributes its square exactly once.

> trace(X'X) = squared Frobenius norm of X

For our pair, the squared norm is 4 and the norm is 2. Now keep u but replace v by another copy of u. Both arrows still have squared length 2. The trace stays at 4.

![Two equal-length arrows meeting at sixty degrees span a parallelogram. Two identical arrows span a line.](figures/sametrace.svg)

### What the trace overlooks

The new Gram matrix has a 2 in every position. Its determinant is 4 − 4 = 0. The trace missed the collapse of a plane into a line.

The picture shows the plane of the original arrows laid flat on the page. Their angle is 60 degrees because the cosine is 1 divided by (√2 × √2), or one half. We can draw the shape from the dot products alone.

## Where the area is hiding

Call the lengths of two arrows r and s. Write P for their dot product. Their Gram matrix has r² and s² on its diagonal and P in both off-diagonal positions. Its determinant is therefore

> det G = r²s² − P².

Look back at page 6. We have met this expression before. Drop a perpendicular from the tip of the second arrow to the line through the first. For r positive the shadow has length |P|/r. Pythagoras gives the height squared as s² − P²/r².

![An arrow decomposes into a shadow and height. Squared base times squared height equals the Gram determinant.](figures/gramheight.svg)

Multiply by the squared base r². The result is exactly det G. If the first arrow is zero, the area and determinant both vanish. Our original pair therefore spans a parallelogram of area √3.

### Two square roots

The square root of the trace gives the Frobenius norm. The square root of the determinant gives the area spanned by two columns. The first counts every squared coordinate. The second depends on how the arrows meet.

## The same rank in two places

Take any real matrix X with N columns. A list of N weights, written as a column c, gives a combination Xc. Could replacing X by its Gram matrix G hide a combination that vanishes?

### From X to G

If Xc = 0, then Gc = X'(Xc) = 0. Any cancellation in X survives in G.

### From G back to X

Now suppose Gc = 0. Multiply on the left by the row of weights c'. Regroup the factors.

> 0 = c'Gc = (Xc)'(Xc)

The right side is the sum of squares of the entries of Xc. Over the real numbers those squares are nonnegative, so every entry must vanish. We have recovered precisely the same cancellations.

### Why the ranks agree

A list of columns is dependent if some choice of weights, not all zero, makes their sum zero. To test just a subset, set all other weights to zero. The argument above works for every subset. Exactly the same subsets are independent in X and in G. The largest independent subsets therefore have the same size.

> rank(X'X) = rank(X)

Keep the words “over the real numbers” in mind. On page 67 we will break this argument with a single prime.

## A choice of which Gram matrix

Take the ten-digit agreement tensor from page 45. Flatten it into a matrix M with ten rows and a hundred columns. Each row contains one 1. No two rows place that 1 in the same column.

![A three-label miniature with three rows and nine columns. Its row Gram matrix is the three by three identity.](figures/rowgram.svg)

### Pair the rows

The row Gram matrix MM' is the ten-by-ten identity. Its trace is 10, its rank is 10 and its determinant is 1. The ten arrows have unit length and are perpendicular to one another.

### Pair the columns

The column Gram matrix M'M is a hundred by a hundred. Ten columns of M are different coordinate arrows and ninety are zero. So M'M has ten diagonal ones and zeros everywhere else. Its trace and rank are both 10. Its determinant is zero.

The same array gives the same Frobenius norm √10 either way. The volume questions are different. Ten independent rows can enclose ten-dimensional volume. A hundred columns living in ten dimensions cannot enclose a hundred-dimensional volume.

## The tallest possible box

In any dimension we get volume by multiplying the base volume by the perpendicular height. The determinant of a square matrix is the signed volume of its columns. It is zero for dependent columns.

### Remove the shadows

Keep the first arrow. From each later arrow subtract its projections onto the perpendicular directions already obtained. This is Gram–Schmidt orthogonalization. If an arrow becomes zero, the original arrows were dependent and the volume is zero.

### Why this preserves the Gram determinant

We use a standard determinant rule. Subtracting a multiple of another column preserves a determinant, as does the corresponding row operation. This follows from linearity in that column and the fact that a determinant with repeated columns vanishes.

Replacing an arrow by itself minus a multiple of another arrow performs exactly those two operations on its Gram matrix. First update the column of pairings, then the row. So each shadow removal leaves the determinant unchanged.

At the end the Gram matrix is diagonal. Its determinant is the product of the squared perpendicular heights. Removing a shadow never increases length, by Pythagoras. Hence

> det G ≤ product of the original squared lengths.

This is Hadamard’s inequality in Gram form. For nonzero arrows equality holds precisely when they were mutually perpendicular to begin with.

## A prime breaks the argument

Take a matrix X with just one column, the arrow (1, 2). Its Gram matrix has one entry, 1² + 2² = 5. Over the reals both matrices have rank 1.

![Over the reals the Gram entry is 5. Modulo 5 the vector survives while the Gram entry becomes zero.](figures/isotropic.svg)

Reduce every entry modulo 5. The original column still begins with a 1. Its rank is 1. But the Gram matrix is now the one-by-one zero matrix. Its rank is 0.

### Which sentence on page 64 failed?

Over the reals a sum of squares can vanish only when every summand vanishes. Modulo 5, the square of 2 is 4, which is also −1. It cancels the square of 1. The nonzero vector pairs to zero with itself. Such a vector is called isotropic for this quadratic form.

We do not take a real square root of a residue to define a length. The dot-product formula still makes sense as arithmetic, while the positivity argument that supported the real geometry has disappeared.

This example is a reason to check the number system before carrying a geometric proof into arithmetic.

## Workshop   Which measurement?

### 1   More columns

Append u + v to the two columns on page 61. Predict the new rank, Gram determinant and Gram trace. Which answer requires an actual length calculation?

### 2   Same trace, larger area

Two arrows each have squared length 2. Can their Gram determinant exceed 3? How large can it be? Give coordinates that achieve the maximum.

### 3   A different prime

Modulo 3, can a nonzero pair (a, b) have a² + b² = 0? What if you may use three coordinates?

### Solutions

1. The old columns remain and the third is their sum, so the rank is 2. The Gram matrix has three columns and rank 2, hence determinant zero. The new column is (1, 1, 2), of squared length 6. Only the trace required that calculation. It rises from 4 to 10.

2. The determinant is 4 minus the squared dot product. It reaches 4 for perpendicular arrows, such as (1, 1) and (1, −1).

3. A square modulo 3 is 0 or 1. Two such numbers sum to zero modulo 3 only when both vanish. Three ones do sum to zero modulo 3. The vector (1, 1, 1) works.

> Modulo 5, a zero dot product concealed a nonzero arrow. What can rank miss even over the reals? Return to the triangle on page 56. Its cut ranks allowed a price of 6. Can a large batch get close?
