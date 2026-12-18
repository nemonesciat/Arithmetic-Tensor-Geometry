# How small can a tensor become?

## One more lamp

Give the third switch a third position. We now have three boards, each with two rows and two columns. Compare the two arrays below. A single lamp in the lower right corner of the first board distinguishes B from A.

![A has three unit lamps in positions 11, 12 and 21 on successive boards. B adds a unit lamp at 22 on board one.](figures/extra36.svg)

The squared lengths are 3 and 4. In either array the three boards are independent. A glance at the upper left, upper right and lower left entries recovers the three coefficients of any mixture.

We may mix rows, columns and boards independently. Each mixing matrix must have determinant one. Can we make every entry smaller in absolute value than one thousandth?

One of these arrays can pass that test for any positive threshold. The other cannot even get its squared length below three.

## What rank can tell us

Cut either array into two row lists. Board two lights only the first row and board three only the second. The lists are independent. For the column cut these boards exchange roles.

![A and B have the largest possible flattening rank at all three switches.](figures/ranks36.svg)

Every allowed move preserves these ranks. Yet independent lists can be very short. How close can the array get to zero?

### Capacity

For a real tensor T of any format let g range over all independent real determinant-one changes in its slots. Write

> cap(T) = inf ‖gT‖².

We use the sum of the squares of all entries. This is the quantity called B on [page 765 (Chapter 35)](35-imbalance.md). The new name lets us discuss it even when we know no formula for computing it.

The identity move is available, so capacity lies between zero and the starting squared length. A zero capacity means we can come arbitrarily close to the zero tensor. We call the set of such arrays the null cone for this action.

## An escape route for A

Choose a positive t smaller than one. Multiply the first row by t³ and the second by its reciprocal. Do the same to the columns. For the three boards use the factors 1/t⁴, t² and t². In each slot the factors multiply to one.

Keep the address order row, column, board. The table records exponents. We add them because the factors multiply.

![At the three occupied addresses the row, column and board exponents add to two.](figures/shrink36.svg)

Every occupied entry becomes t². Empty entries stay empty. Consequently the squared length is 3t⁴, which tends to zero.

For example, take t = 1/10. The first board gets a multiplier of ten thousand. Its only lamp also receives two factors of one thousandth. It finishes at one hundredth. Taking t = 1/100 already beats the opening threshold.

All three flattenings keep their full ranks at every positive t. The ranks fall only at the limit.

## A failed attempt on B

Apply the identical prescription to B. Compare the two lamps sharing the first board. One sits at the crossing of the two shrinking directions. The other sits at the crossing of the two expanding directions.

![The exponents at 111 sum to 2. At 221 they sum to minus 10.](figures/obstacle36.svg)

At t = 1/10 the extra lamp reaches ten billion. We have ruled out one proposed route to zero. There are still infinitely many other routes, including changes which fill positions that were originally dark.

Here a simple property of capacity helps. Start by applying any allowed change h. From hT the possible outcomes are ghT. As g runs over the group, gh runs over exactly the same group. To reach a chosen move k, take g equal to k times the inverse of h.

> cap(hT) = cap(T).

The starting length may change, and our favorite route may become hard to see. The set of attainable lengths survives. To exclude every route at once, we shall look for another quantity that survives and is easier to compute.

## The fourth direction

Return to the normal arrow of Chapter 8. In three dimensions two independent arrows span a plane. In four dimensions three independent arrows leave just one perpendicular direction.

Read a board in order 11, 12, 21, 22. Stack its four entries in a column. Put the three columns side by side. Let h be the score of the extra lamp, so h = 0 gives A and h = 1 gives B.

![The first three rows form the identity. The last row is h, zero, zero.](figures/lists36.svg)

The four-entry list (−h, 0, 0, 1) is perpendicular to every column. Its first and last entries cancel against the first board. The other two dot products vanish separately.

Many multiples of that list work. We need a way to fix its size as well as its direction. Recall how a cross product remembers the area of the two arrows that made it. Our new normal will remember a three-dimensional volume.

## Give the normal its length

Call the three board columns U, V and W. Append a fourth column Z and take the determinant. Expand along Z. The coefficient of each entry of Z is the signed three by three minor obtained by omitting its row from the original table.

![Expansion down the last column has signs minus, plus, minus, plus. The four coefficients are minus h, zero, zero and one.](figures/signs36.svg)

Collect the four coefficients into N. The rule for any three boards is now

> N · Z = det[U  V  W  Z].

Substituting any of the three original columns for Z repeats a column. This proves all three perpendicularities at once. When the boards are dependent every three-row minor vanishes and N is zero.

Why does the length of N give volume? For independent boards, append the unit column N/‖N‖. The determinant has magnitude ‖N‖ by the displayed rule. It also measures the original three-dimensional volume times a perpendicular height of one. The two readings agree.

## Fold the arrow into a board

Take the first two coordinates of N as the first row of a new board and the last two as its second row. We use the same letter N for the board. Its squared length is still the sum of the same four squares.

![The normals of A and B become a rank-one board and an invertible board.](figures/normal36.svg)

Now a measurement unavailable to an unstructured list of four numbers suggests itself. Take the determinant of this board. Call the result P(T).

> P(T) = N₁N₄ − N₂N₃.

For the family on page 771 this gives −h. The normal is nonzero in both opening examples. Its two rows enclose zero area in one and unit area in the other.

Each normal entry is a determinant of size three. Scaling all original entries by a number multiplies every normal entry by its cube. Taking the new determinant makes P a polynomial of degree six.

Before trusting this number we must check what happens to it under all three kinds of move.

## Why the normal moves backwards

Mixing the three boards by a determinant-one matrix leaves det[U  V  W  Z] unchanged for every Z. Only the first three columns are mixed. The normal itself stays fixed.

A row change R acts on the four positions by mixing the rows in each of the two columns of a board. Call this four-dimensional map L. Its determinant is the square of det R, hence one. Apply it to all four columns, including the test board Z.

> N new · LZ = N old · Z.

![A diagonal row change doubles one row of the test board and halves the corresponding row of the normal. The opposite happens in the other row.](figures/action36.svg)

The identity holds for every Z. Moving L across the dot product transposes it, so the new normal is obtained by applying the inverse transpose of L. In board language its rows are mixed by the inverse transpose of R. This still has determinant one.

The column move gives the same argument with columns exchanged for rows. The normal can change length under either move. Its board determinant P survives all three.

## How much volume can three boards hold?

Let the three boards have squared lengths a, b and c. Their volume is at most the product of their lengths. To see this, keep the first edge, remove from the second its component along the first, then remove from the third its component in the plane of the first two.

![A sheared box beside a box with perpendicular edges. Removing the sideways component preserves volume and shortens the leaning edge.](figures/volume36.svg)

These subtractions preserve volume. Each perpendicular remainder is at most as long as its original edge. The dependent case has volume zero. Squaring and using the normal from page 772 gives

> ‖N‖² ≤ abc ≤ (S/3)³.

Here S = a + b + c. The second inequality is the arithmetic–geometric mean inequality for three numbers. The first workshop problem gives a proof by factoring a sum of cubes.

For a positive volume, equality throughout requires three perpendicular boards of equal weight. We have met that requirement before with two slices. The third board changes the power.

## A number that forbids collapse

Regard N as a two by two board again. Its squared length is at least twice its absolute determinant, by the area bound on [page 689 (Chapter 32)](32-polynomials.md). Combine this fact with the volume estimate.

![The chain of inequalities runs from twice the absolute determinant through the squared length of N to the cube of the average board weight.](figures/floor36.svg)

### Result 36.1    The degree-six obstruction to collapse

The left end is unchanged by every allowed move. At the right end we can put the squared length of any transformed array. Taking cube roots gives

> cap(T) ≥ 3 × cube root of (2|P(T)|).

For B the absolute determinant is one. Its squared length can never fall below three times the cube root of two, about 3.780. If all twelve entries had magnitude less than one thousandth, their squares would sum to less than 0.000012.

One number has ruled out every conceivable sequence of allowed moves. For A the bound reads zero. That lower bound alone would tell us nothing. It was the explicit construction on page 769 that settled A.

The bound for B lies close to its original reading of four. Can we actually reach it?

## An adjustment with three hands

The boards of B are already perpendicular. Their weights are 2, 1 and 1. The product of these weights stays two when we scale the boards by three factors with product one.

If the final weights are equal, each must therefore be the cube root of two. Write this number as w. Give the boards the entry multipliers √(w/2), √w and √w.

![The three unequal weights become three copies of the cube root of two. Numbers inside the bars identify boards.](figures/level36.svg)

The product of the multipliers is √(w³/2) = 1. This move is allowed. Its squared length is 3w, exactly our lower bound.

We can now see why one lamp mattered so much. The extra entry turned a normal of zero area into a normal of positive area. Once that happened, no rearrangement of the three boards could drive their volume to zero.

We have settled both opening examples. The next question is whether there are other ways for a three-board array to behave.

## Three cases exhaust the possibilities

Fix any three real two by two boards. Their normal board N is either zero, of rank one or of rank two. We shall reduce each case to a configuration we understand.

![Dependent boards have zero normal. Independent boards give either a rank-one or a rank-two normal.](figures/cases36.svg)

### Case one    /    Dependent boards

Choose a nontrivial linear combination of the three boards that vanishes. Take those three coefficients as the last row of a mixing matrix. Fill in two independent rows to make the matrix invertible. Divide the first row by the determinant to make that determinant one.

The third board is now empty. Multiply the first two boards by t and the third by 1/t². Let t tend to zero. The capacity is zero.

### A useful freedom

For independent boards we will often want to replace one ordered basis of their span by another. The required mixing matrix M might have determinant d different from one. Divide every entry of M by the real cube root of d, even if d is negative. The determinant becomes one. We get the desired basis up to a common nonzero factor.

## When the missing board has rank one

A nonzero rank-one normal is a column times a row. Rotate the column to the second axis and do the same for the row. Rotations act on the normal by the same rotations, since the inverse transpose of a rotation is itself.

The normal now has just its lower right entry occupied. Perpendicularity forces the lower right position of every original board to be empty. The three independent boards therefore span exactly the space with that corner missing.

![Three coordinate boards form a basis for the space of boards with lower right entry zero.](figures/missing36.svg)

Choose the three displayed boards as the new basis. By page 778 we can realize them up to a common factor. This is A again. The squeeze on page 769 sends every occupied entry toward zero, whatever that common factor is.

We now know that P = 0 always implies zero capacity in this format. Either the normal vanishes or its only surviving direction can be turned into a missing corner. The reverse implication follows from the lower bound.

## When the missing board has rank two

Let p = det N be nonzero. Put s = 1 for positive p and s = −1 for negative p. Choose a target normal K with diagonal entries √|p| and s√|p|. It has the same determinant as N.

The matrix K times the inverse of N has determinant one and takes N to K by left multiplication. Use its inverse transpose as the row move on the original tensor. Page 774 shows why this produces exactly the desired normal.

A board perpendicular to K has lower right entry equal to −s times its upper left entry. Here is a perpendicular basis of that space.

![The first board has diagonal entries one and minus s. The other two are the off-diagonal coordinate boards.](figures/model36.svg)

Change to this basis up to a common factor k as on page 778. The unscaled model has |P| = 1 by page 773 with h = −s. Therefore |p| = |k|^6. The adjustment on page 777 now gives squared length 3k² times the cube root of two. This equals three times the cube root of 2|p|.

The lower bound is attained for every nonzero p.

## Which power belongs to the ruler?

We have computed capacity for every real two by two by three array under the three independent determinant-one actions. Compare the two formats we have met.

![The degree-four invariant enters through a square root. The degree-six invariant enters through a cube root.](figures/compare36.svg)

We are still adding the squares of the entries. The cube root appears because the new invariant has degree six. It converts that degree to two. As on [page 765 (Chapter 35)](35-imbalance.md), scaling predicts the exponent once we know a single power will do. The constructions explain why it does.

### A first arithmetic consequence

If the original entries are integers, the signed minors are integers. So is P. Whenever P is nonzero, its magnitude is at least one. No matter which real moves we allow within our group, the squared length then stays at least three times the cube root of two.

The entries after the first move may already be irrational. The integer that matters was computed before we moved. The opening example B shows that the uniform lower bound is sharp.

## Workshop    /    Building the certificate

### 1    The mean of three weights

Let x, y and z be the nonnegative cube roots of a, b and c. Expand the following expression and use it to prove the estimate on page 775.

> (x + y + z)((x − y)² + (y − z)² + (z − x)²)/2.

### 2    Four signs

Replace the first board of A by the board with rows (2, 0) and (0, 3). Keep the other boards. Compute N from the signed minors and verify its dot product with all three boards. Find P and the capacity.

### 3    A smaller escape route

On A try row and column factors t and 1/t instead of t³ and 1/t³. Keep the board factors from page 769. Does this work? Find a different set of board factors that makes all three entries tend to zero.

### 4    A repeated board

Start with the boards of B. Replace the third by the sum of the first two. Exhibit a determinant-one change that empties the third board. Explain how the first board can be invertible while the tensor has zero capacity.

## Workshop    /    The reach of the invariant

### 5    An invisible stretch

On B multiply the first row by 3 and the second by 1/3. Give the new normal using the inverse transpose rule. What happened to its squared length, its area and the capacity?

### 6    All three switches

After the adjustment on page 777 the squared length is 3w. Check directly that both row slices have weight 3w/2 and zero overlap. Do the same for the columns. Why would requiring all seven slice weights to agree be a mistake?

### 7    A rational lamp

In the family on page 771 set h equal to 1/54. Find the capacity. Explain why the arithmetic lower bound on page 781 does not apply. What happens to capacity if every entry is multiplied by 54?

### 8    How close can positive get to zero?

Let h approach zero through positive real values. Show that the capacity tends to zero even though every tensor along the way has positive capacity. Can capacity along this family have a finite right derivative at h = 0?

## Worked solutions    /    The certificate

### 1    The mean of three weights

Expansion gives x³ + y³ + z³ − 3xyz. The expression is nonnegative, so a + b + c is at least three times the cube root of abc. Cube both sides and divide by 27. For a positive product equality requires x = y = z.

### 2    Four signs

The minors before the alternating signs are 3, 0, 0, 2. The signed list is (−3, 0, 0, 2). Its first dot product is −6 + 6. The other two read the middle zeros. Thus P = −6 and capacity is three times the cube root of twelve.

### 3    A smaller escape route

At 111 the exponent becomes 1 + 1 − 4 = −2. This entry grows. Choose board factors 1/t, √t and √t instead. Their product is one. The three occupied entries become t, √t and √t.

### 4    A repeated board

Subtract the first and second boards from the third, leaving the other boards untouched. Adding multiples of other rows to a row of a mixing matrix preserves its determinant, here one. Now shrink both surviving boards as on page 778. Invertibility of a particular board need not survive arbitrary mixing of boards.

## Worked solutions    /    The reach

### 5    An invisible stretch

The old diagonal entries of N were −1 and 1. They become −1/3 and 3. The squared length rises from 2 to 82/9. The signed area stays −1 and capacity stays three times the cube root of two.

### 6    All three switches

Each row picks up one entry of weight w/2 from the diagonal board and a single entry of weight w from one of the other boards. The two lists have disjoint supports. The same holds for columns. The three board weights each equal w. Each cut shares the same total among its own number of slices, either two or three.

### 7    A rational lamp

The absolute determinant is 1/54. Twice this is 1/27, with cube root 1/3. Capacity is one. The extra lamp is not integral. Multiplying every entry by 54 makes the array integral and multiplies every attainable squared length by 54², so the new capacity is 2916.

### 8    How close can positive get to zero?

For positive h the capacity is three times the cube root of 2h. This tends to zero. At zero the capacity is zero. The difference quotient from the right is three times the cube root of 2/h². It grows without bound. A polynomial certificate can be smooth even when the quantity it determines has no finite derivative at the boundary.

## The information in a missing direction

The normal in Chapter 8 recorded a plane by pointing away from it. The normal here does the same job for a three-dimensional space of boards. Folding its four entries back into a square made one more question possible. Do its own two rows span an area?

In this format the answer decides whether the original array can approach zero. With more missing directions, a single perpendicular arrow may no longer describe the space. The definition of capacity still works.

### Notes and sources    /    Derived here

For the invariant-theoretic setting of capacity and the null cone see reference 41 on [page 695 (Chapter 32)](32-polynomials.md). Here capacity uses squared Euclidean length, real matrices and a determinant-one action in every slot. Reference 40 on that page gives background on hyperdeterminants. We specified the signs of the minors explicitly so the normalization of P can be checked directly.

The lower bound used far less than the exact formula. We needed a polynomial that stayed fixed, an estimate for its size on short tensors and a reason its initial value could not be arbitrarily small.

Suppose we can find such a polynomial but have no idea how to reach equality. How much of the arithmetic argument can we keep?
