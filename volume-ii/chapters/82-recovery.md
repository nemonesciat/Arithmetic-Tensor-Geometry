# The price of recovery

## An almost empty drawer

Put a one in each of two drawers. Multiply the first by ten and divide the second by ten. A clerk asks how much of the new squared length sits in the second drawer.

![The second score almost disappears in the new units.](figures/ledger82x1.svg)

| Stage | First | Second | Second share |
| --- | --- | --- | --- |
| Start | 1 | 1 | 1/2 |
| Squeeze | 10 | 1/10 | 1/10001 |
| Keep first | 10 | 0 | 0 |
| Undo | 1 | 0 | 0 |

The clerk discards a share smaller than one ten-thousandth. Turn the two knobs back to their original positions. We have lost half the squared length of the message.

The determinant was one. We conserved the area of the measuring square at every reversible step. What went wrong with the tiny estimate of the loss?

## Whose error?

Let A be an invertible real board. Suppose the stored list is Ax + e. On applying the inverse B the receiver obtains

> B(Ax + e) = x + Be.

The transformed error e and the recovered error Be may have very different lengths. Define the operator norm of A to be the largest length of Au among unit arrows u. Write it as ‖A‖_o.

![A unit circle maps to an ellipse. The inverse enlarges an error along its short axis.](figures/needle82.svg)

From the singular coordinates it is the largest stretch. The inverse has largest stretch equal to the reciprocal of the smallest. Their product κ is the condition number for this Euclidean ruler.

Do not add all the squared entries here. The identity board of order r has operator norm one and squared entry sum r.

## Two directions in one estimate

For a nonzero input x compare the errors relative to the lengths in their respective rooms.

> ‖Be‖ / ‖x‖ ≤ κ ‖e‖ / ‖Ax‖.

Indeed ‖Be‖ is at most the operator norm of B times ‖e‖. Also ‖Ax‖ is at most the operator norm of A times ‖x‖. Multiply the inequalities after division by the appropriate positive lengths.

### Result 82.1    Relative recovery

A squared error fraction δ at the transformed desk costs at most κ²δ at the original desk.

Equality is possible for arbitrary additive errors. Take x along a greatest input stretch and e in the output direction of a least stretch. The two inequalities then become equalities. A deletion error has to come from the actual message and may have fewer choices.

## Repeat a modest inconvenience

For the opening squeeze the stretches are 10 and 1/10. The condition number is one hundred. Try the more modest change with stretches √2 and 1/√2. A single use has condition number two.

![The worst amplification of relative errors under independent repetition.](figures/ledger82x4.svg)

| Copies | Length factor | Squared factor |
| --- | --- | --- |
| 1 | 2 | 4 |
| 5 | 32 | 1024 |
| 10 | 1024 | 1048576 |

The singular arrows pair under tensor products. The greatest stretches multiply and so do the least. Thus the condition numbers multiply. For n copies we must allow for the nth power of the old condition number.

This is a worst direction calculation. We have yet to ask which errors the actual apparatus produces. Return to the two drawers. Can we arrange for a deletion to cost even more than everything we started with?

## Throwing away more than the whole

Give the input (0,1) to a board A with rows (1,m) and (0,1). Its determinant is one. It returns (m,1). Keep the large entry alone. Undo the addition.

> Input (0,1)    Reading (m,1)    Restored (m,0).

The squared error fraction at the clerk’s desk was 1/(1 + m²). The recovered squared error fraction is 1 + m².

![Two oblique components of the vertical unit arrow. Their horizontal pieces cancel only when both are present.](figures/slant82.svg)

The original vector decomposes as (m,0) plus (−m,1). These arrows have dot product −m². Losing the second loses the cancellation. Our old proof by adding the squares of omitted scores required perpendicular components.

For m a positive integer every reversible operation here is an integer operation with integer inverse.

## Two promises about the same machine

We can guarantee a final error fraction ε by insisting on a transformed error fraction at most ε/κ². This is sufficient. For a particular message we can do better by measuring the final error directly.

For instance, a squeeze of any severity leaves (1,0) exactly recoverable from its first score alone. The same machine that was dangerous for one input behaves perfectly on another.

![Questions to ask at three different times.](figures/ledger82x6.svg)

| When | Question |
| --- | --- |
| Before compression | Which inputs must be handled? |
| At storage | Which coefficients may be changed? |
| After decoding | How far is the result from the input? |

From now on we shall usually measure the actual error after recovery. We may also limit κ in advance to control sensitivity. These are separate requirements. Does a limit on sensitivity alone prevent a change of basis from concentrating the scores?

## Keep the smaller reading instead

Return to (0,1) and the shear with m = 3. The clerk has two tickets, three and one. We blamed the clerk for keeping the larger. Hand the choice to the receiver.

Undo the shear by subtracting three times the second coordinate from the first. Try every possible shelf.

![Losing both can beat either one-coordinate choice.](figures/trial1483.svg)

| Kept | Restored | Squared error |
| --- | --- | --- |
| Both | (0,1) | 0 |
| First | (3,0) | 10 |
| Second | (−3,1) | 9 |
| Neither | (0,0) | 1 |

Even the receiver would prefer an empty shelf to either single ticket. We have found an experiment in which adding a reading makes the result worse. The receiver had to restore each retained reading at its old value and set the rest to zero.

Allow the receiver instead to choose the best multiple of the second inverse column (−3,1). Its dot product with our message is one and its squared length is ten. The projection coefficient is one tenth. The squared error falls to nine tenths.

That last improvement has a price. The number on the ticket has been rewritten. Which promise about recovery would allow the change?

## Workshop    /    Two rulers

### 1    Repeat the opening

Use stretches a and 1/a with a greater than one. Give the transformed loss from deleting the second score of (1,1). Compare with the recovered loss.

### 2    A sharp bound

For the same board take x = (1,0) and e = (0,b). Check Result 82.1 with equality.

### 3    Undo a deletion

For m = 3 on [page 1507 (Chapter 82)](82-recovery.md), retain only the smaller output instead. Find the recovered error. Which single retained output is better?

### 4    Turn and scale

Prove that κ = 1 precisely for a positive scalar multiple of an orthogonal matrix.

## Workshop    /    The price grows

### 5    One extra bit

At each of n visits use a board of condition number two. Each extra precision bit halves an existing upper bound on relative error in length. How many extra bits compensate for the worst amplification?

### 6    The projection that leans

For the shear on [page 1507 (Chapter 82)](82-recovery.md) write the entire map that keeps only the first transformed score and reconstructs. Verify that applying the map twice changes nothing. Find the largest output length for unit input.

### 7    No solution printed    /    The correct inner product

Find an inner product on the transformed room for which A becomes an isometry. When are the original coordinate drawers in that room still mutually perpendicular under this new product?

### 8    Investigation    /    A chain of choices

Interpose an orthogonal turn between two identical squeezes in a plane. Find the largest and smallest condition numbers attainable. Can a large local price disappear in the composite?

## Worked solutions    /    Two rulers

### 1    Repeat the opening

The fraction is (1/a²)/(a² + 1/a²) = 1/(a⁴ + 1). The restored point is (1,0), giving error fraction one half independently of a.

### 2    A sharp bound

The transformed relative error in length is |b|/a. The recovered error has length a|b| and the input is unit. Multiplication by κ = a² is exact. Squaring gives the stated result.

### 3    Undo a deletion

The retained list (0,1) goes back to (−3,1). The squared error is nine. Keeping the larger score gives ten. Dropping both scores would give error one. This last option is allowed if we promise at most one occupied drawer.

### 4    Turn and scale

The ratio of largest to smallest stretch is one exactly when all stretches agree. Divide by that common positive stretch. The resulting board sends an orthonormal basis to an orthonormal basis. Conversely an orthogonal map followed by uniform scaling has only one stretch value.

## Worked solutions    /    The price grows

### 5    One extra bit

The amplification factor in length is 2^n. We need n extra halvings to keep the original guarantee. In squared units the factor is 4^n and each extra bit divides the bound by four. The same n bits suffice. This assumes the stated error model and says nothing about the number of individual scores to be rounded.

### 6    The projection that leans

The map sends (x,y) to (x + my,0). Its square equals itself since the second coordinate has vanished. Its largest length on a unit input is √(1 + m²), attained in the direction (1,m) by the dot product inequality.

The map fixes the horizontal axis and kills (−m,1). Except when m = 0 these two lines meet at an oblique angle. A projection can be perfectly repeatable and increase length. The harmless projections of Chapter 81 had an additional property.

## An old requirement returns

Real rotations have condition number one and can align any single real arrow with the first axis. What if our new drawers must be obtainable by integer additions, sign changes and swaps, with every old drawer recoverable by the same kinds of moves?

The rotation at the beginning of Chapter 80 is already barred. But the dangerous shear of [page 1507 (Chapter 82)](82-recovery.md) is allowed. We need a calculation that uses the arithmetic restriction together with the price of recovery.

### Notes and sources    /    Classical

The condition number is the spectral condition number. The proof treats perturbations of the transformed data with the matrix fixed. Errors in the matrix itself require a different estimate. The shear is an example of oblique projection.

If I hand you one integer column of a recovery board and tell you its length, how many lamps can it possibly light?
