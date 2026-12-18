# The best possible cut

## A reading that cannot contain both ones

Give the row observer a unit arrow u and the column observer a unit arrow v. The first reading of the identity square in their new coordinates is

> u₁v₁ + u₂v₂.

This is the dot product of two unit arrows. Its absolute value cannot exceed one. Yet the total squared length is two. Even the best pair of observers loses at least half by keeping a single reading.

![The unrestricted first row can point along the two diagonal entries. A product first row captures at most one unit of squared length.](figures/pair81.svg)

We can attain one by giving the observers the same arrow. What becomes of this argument for a rectangular board and a shelf with room for k readings?

## Give the shelf an unfair advantage

Write the board as M. Let the observers choose orthonormal bases on their respective sides. A single retained entry supplies, in the old coordinates, a multiple of the outer product of the two corresponding basis arrows.

Keeping k entries gives a sum of k such products. Its columns lie in the span of at most k left arrows. Its matrix rank is at most k.

Now let our rival use any board of rank at most k. Its columns need only lie in some space L of dimension at most k. For a fixed L, project each old column perpendicularly onto L. This gives the best possible answer by Pythagoras.

> Best squared error for L = ‖M‖² − ‖PM‖²,

where P projects onto L and the norm adds the squares of all entries. We need the space catching the largest total.

## The directions of the board

Diagonalize the real symmetric board M^T M in an orthonormal basis v_i. Its eigenvalues are nonnegative since the quadratic form at v is ‖Mv‖². For the positive eigenvalues write σ_i² in decreasing order.

The arrows Mv_i are perpendicular and have lengths σ_i. Divide by those lengths to obtain orthonormal u_i. Zero eigenvalues give zero images. Thus

> M = sum of σ_i u_i v_i^T.

![Two orthogonal input arrows map to perpendicular arrows of unequal lengths. The longer one is retained.](figures/svd81.svg)

This is the singular value decomposition. The stretches of Chapter 67 have brought their directions with them. Read PM on the same input basis. Orthogonal changes preserve the sum of squares. We get

> ‖PM‖² = sum of σ_i² ‖Pu_i‖².

How much freedom have we given to the numbers following the squares?

## Spend the projection

Put a_i = ‖Pu_i‖². Each lies between zero and one. Complete the left arrows to an orthonormal basis. Adding the squared projections over that whole basis gives the dimension of L.

Indeed, take one unit axis of L at a time. The squares of its coordinates in the completed basis sum to one. Add over the axes. Consequently the sum of the original a_i is at most k.

![Two dimensions of projection spent on three stretches.](figures/ledger81x4.svg)

| Squared stretch | 9 | 4 | 1 | Captured |
| --- | --- | --- | --- | --- |
| Allocation | 1 | 1/2 | 1/2 | 11.5 |
| Best | 1 | 1 | 0 | 13 |

Move any available weight from a smaller squared stretch to a larger one until the first k are filled, or all are full. Allowing arbitrary allocations only helps our rival. Yet this best allocation is possible. Choose the space spanned by the first k left arrows.

## The rival and the two observers tie

Use the singular arrows on both sides and complete the bases. Only the diagonal survives. The two observers can keep the first k diagonal entries. They have matched the unrestricted rank-k rival.

### Result 81.1    Best approximation across one cut

> Least squared error = sum of σ_i² over i > k.

This holds both for approximation by a board of rank at most k and for retaining k scalar entries after independent orthogonal basis changes on the two sides.

The two budgets have the same error curve here. A general rank-k board still needs a description of its directions. The formula prices the number of terms. It assigns no storage cost to their numerical data.

For the identity square the squared stretches are one and one. The first reading on [page 1483 (Chapter 81)](81-cut.md) was already optimal.

## What the cut remembers after repetition

Flatten a nonzero tensor along a fixed cut. Let the two observers each act on their whole side. Write w_i = σ_i² / ‖M‖² for the positive shares. Let r_n be the least matrix rank attaining relative squared error at most ε for n copies grouped along that cut.

Pair the singular arrows of two copies. Their inner products multiply, so they give orthonormal lists. Their stretches multiply too. Repeat. The new squared shares are exactly the word shares of Chapter 78.

### Result 81.2    The rate across one cut

> lim (log r_n)/n = H(w).

For the diagonal board with scores √3 and one, the counts on [page 1461 (Chapter 79)](79-dimension.md) now have a second meaning. They are optimal ranks even when each observer may mix the addresses of a hundred visits.

If a side contains several switches, we have granted its owner the right to mix them. We shall take that privilege back in Chapter 84.

## Tilt the shelf by one triangle

Keep one direction of the board with diagonal entries three and four. Take a unit arrow (3/5,4/5) for the line we shall keep. Project the columns onto it. The first column has projection length 9/5 and the second 16/5.

One might add the two lengths and announce five. Where have we heard that number before?

![Squared lengths count the two projected columns separately.](figures/trial1472.svg)

| Line | First square | Second square | Total |
| --- | --- | --- | --- |
| Horizontal | 9 | 0 | 9 |
| Tilted | 3.24 | 10.24 | 13.48 |
| Vertical | 0 | 16 | 16 |

The entire board had length five. If the tilted shelf really kept five we could reproduce a rank-two board with one direction.

The projections are parallel in the output room but occupy different columns in the board. Their squared contributions add. The loss is 25 − 13.48 = 11.52. For a unit arrow (u,v) the retained square is 9u² + 16v² = 16 − 7u². Every tilt away from vertical costs something.

We have asked what can be kept on a line. What if we stand each column on a unit leg of its own and keep the entire sloping figure?

## Workshop    /    A share of the board

### 1    A single thread

The rows are (1,2,2) and (2,4,4). Compute the squared length, the positive squared stretches and the entropy across this cut.

### 2    A hidden diagonal

Use the board with rows (2,1),(1,2). Find the least rank for relative squared error at most one tenth. Exhibit a best approximation.

### 3    A strict inequality

For the same board require error strictly less than one tenth. Repeat with two grouped copies and the original weak inequality.

### 4    A repeated stretch

For the identity square show that any common choice of first unit direction gives an equally good rank-one approximation. What does this say about uniqueness?

## Workshop    /    The weight on a cut

### 5    A crude certificate

If the largest squared singular share is w, prove a finite lower bound for the rank needed at n copies. When is the rounded bound exact for every n and ε?

### 6    The signs again

For the wide cut of Chapter 70 the squared stretches are 4,1,1. Find the rank rate and identify a familiar distribution. Can this rate tell the stacks apart?

### 7    No solution printed    /    No gain by turning

Prove that among all orthogonal basis pairs, the entropy of the squared entry shares is least on a singular diagonal. Use the ordering of all partial sums from Result 81.1 or apply it to many copies.

### 8    Investigation    /    The price of insisting on one basis

Suppose both observers must use the same orthogonal basis. Investigate the square with rows (0,1),(−1,0). Can one retained entry reach the best rank-one cost? Then try a nonsymmetric rank-one board.

## Worked solutions    /    A share of the board

### 1    A single thread

The second row is twice the first. There is one surviving stretch. Its square is 9 + 36 = 45. Its share is one and the entropy is zero. Rank one suffices for every number of copies.

### 2    A hidden diagonal

The normalized sum and difference of the coordinate axes have stretches three and one. Drop the difference. The remaining board has every entry 3/2. The squared error is one out of ten. Rank zero would lose everything.

### 3    A strict inequality

One term can achieve exactly one tenth and cannot do better. We need both. For two copies the squared stretches are 81,9,9,1. Two terms give ninety out of a hundred. One falls short.

### 4    A repeated stretch

For a common direction u use the outer product of u with itself. It is the perpendicular projection onto that line. In adapted coordinates only the other diagonal entry is lost. Every line supplies a minimizer, although the least error is a single number.

## Worked solutions    /    The weight on a cut

### 5    A crude certificate

No individual product of shares exceeds w^n. To retain at least 1 − ε take at least (1 − ε)/w^n terms, rounded up. Equal positive shares suffice for exactness.

Conversely let r be the rank. If the shares differ then rw > 1. For large n the rounded bound even at zero loss is less than r^n. Choose positive ε smaller than the smallest product share. Exact retention of every term is necessary at that tolerance. The bound cannot always be exact.

### 6    The signs again

Divide by six. In descending order the shares are 2/3,1/6,1/6. We are looking at the first visitor relation again. Compute the rate by charging log(3/2) for the heavy address and two bits extra for either light address. The result is log(3/2) + 2/3.

Both stacks have this rate. One has positive capacity while the other can disappear. The rate leaves the old distinction unresolved.

## A freedom we paid for

The diagonal board with scores √3 and one has returned a rate that the two observers cannot lower by turning their respective papers. Yet a single observer holding the unfolded arrow could make the rate zero.

The same object now has two compression laws. We can point to the exact step at which they part company. The first row on [page 1483 (Chapter 81)](81-cut.md) had to be a product.

### Notes and sources    /    Classical

Result 81.1 is the Frobenius norm case of the Eckart–Young theorem. The proof uses the real spectral theorem for a symmetric matrix. The repeated-copy conclusion uses the elementary typical-set estimate on [page 1452 (Chapter 78)](78-almost.md). No theorem about approximation by three-way tensor rank has been used.

Before putting down the board, stand a unit leg at right angles to each of its columns. Can we still read the singular values in the new figure?
