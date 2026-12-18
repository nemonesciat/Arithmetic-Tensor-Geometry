# The arithmetic of interference

## A drawer with a hundred slips

Place a hundred ones in a drawer. The squares give a hundred. Square the sum and we get ten thousand. Reverse fifty signs. The squares still give a hundred. The sum has vanished.

Now put ten ones in one drawer and ninety in another. Are we entitled to the same factor of a hundred? Try to find the largest factor before doing any arithmetic.

![Equal slips in drawers of two different sizes yield two different gains.](figures/gain87.svg)

One precaution will save us trouble. We shall count all positions assigned to a drawer, including positions at which the reading happens to be zero.

## A subtraction we can measure

Call the readings in one drawer x₁ through x_m. Let s be their sum and let u = s/m. Replace every reading by u. The sum survives. How much has the squared length fallen?

Write x_j = u + (x_j − u). The last quantities add to zero, so all the mixed terms disappear when we square and add.

### Result 87.1    Loss as a sum of squared differences

> sum x_j² = s²/m + sum (x_j − u)².

The first term belongs to a constant row. The second belongs to a row perpendicular to it. Multiply through by m. The difference between the ceiling m times the original bill and the reported square s² is itself a sum of squares.

For complex readings take squared magnitudes throughout. The cross term is twice the real part of the product of one reading with the conjugate of the other. Its sum still vanishes.

![A common reading stands perpendicular to the silent part.](figures/orth87.svg)

## Ask every pair

A second way of measuring disagreement avoids the mean. Lay out 1, 2, 6. The pairwise gaps are 1, 5, 4. Their squares give 42.

> 3(1 + 4 + 36) − 9² = 42.

Expand the squared difference of every unordered pair. Each original square occurs m − 1 times. Each mixed product occurs with factor −2. We get exactly

> sum over i < j of (x_i − x_j)² = m sum x_j² − s².

The pairwise differences that allowed the visitors to check one another now measure the loss from perfect agreement. A drawer can be silent while its occupants have a great deal to say about one another.

## The sound of a silent drawer

Three slips carry 1, 2 and 6. Remove the common reading three from each. The drawer, which just announced nine, now announces zero.

How much did we have to spend to silence it? Try spending everything on the loudest slip instead.

![Two changes silence the same drawer at different squared costs.](figures/trial1538.svg)

| Change | New slips | Sum | Cost |
| --- | --- | --- | --- |
| −3, −3, −3 | −2, −1, 3 | 0 | 27 |
| 0, 0, −9 | 1, 2, −3 | 0 | 81 |

Look at the changes themselves. The second is the first plus (3,3,−6). This extra arrow has sum zero, so it stands at right angles to the first change. Its square is 54. We have found the excess 81 − 27 without looking at the slips again.

Draw the plane of all silent lists. Its perpendicular is the line through (1,1,1). The shortest repair had to follow that line. Now give the drawer its voice back. The projection on that line has length 9/√3. Why did the clerk announce nine?

The clerk used a ruler of length √3. When we merge coordinates we must account for the ruler as well as for the part of the arrow that disappeared.

## One ceiling for all the drawers

Let M be the size of the fullest drawer. Write E for the total of the original squares and F for the total of the squared sums.

In each drawer of size m, first pay (M − m) times the sum of its squares. Next pay the squared gap for each pair inside it. The previous calculation shows that all the payments together give exactly ME − F.

Consequently F is at most ME. A nonzero board attains equality precisely when its occupied positions lie in drawers of size M and the readings within each such drawer are constant. Different drawers may choose different constants.

With drawers of sizes ten and ninety the answer is ninety. We can realize it by erasing the ten slips and leaving the other ninety alone. Can the board still have this shape if it came from two independent hands?

## Workshop

### 1    Three slips

Compare the two measures of disagreement for 0, 3, 6.

### 2    A zero counts

Compare the bills of (2,2) and (2,2,0) in one drawer.

### 3    A normalized voice

By what positive factor should we multiply the sum of m equal slips to reproduce their original squared length after squaring?

### 4    Two drawers

File (1,1) and (3,0,−3) separately. Account for the gap from the common ceiling.

## Workshop    /    A longer look

### 5    No ceiling lost

For drawers of sizes 2, 4, 4, find all real lists attaining the common ceiling. What is the dimension of this family?

### 6    From a sum to a board

Only the sum s in each nonempty drawer is known. Find the least possible original squared length. Can there be two minimizers?

### 7    No solution printed    /    Opposite requests

Can a board with positive squared length both attain the ceiling for one filing and give zero for a different filing? Try a two by two board filed by rows and by columns.

### 8    Investigation    /    A product constraint

On an r by r board file by the sum of the indices, starting at zero. Which drawer is largest? Can a nonzero product board live entirely in that drawer and be constant there for r greater than one?

## Worked solutions

### 1    Three slips

The mean is 3. Squared deviations total 18. Pair gaps give 9 + 36 + 9 = 54, three times as much.

### 2    A zero counts

Both give E = 8 and F = 16. The ceiling rises from 16 to 24. The new gap is the sum of two differences squared, 4 + 4.

### 3    A normalized voice

For common reading u the desired square is m times u². Multiply the sum by 1/√m. This is the coordinate along the unit constant row.

### 4    Two drawers

E = 20, F = 4, M = 3. The first drawer pays 2 for size. The second pays 9 + 36 + 9 for disagreement. Total 56.

## Worked solutions    /    A longer look

### 5    No ceiling lost

All three payments for disagreement must vanish, as must the size payment. The first drawer is zero. The last two each take an arbitrary constant. Two independent lists, the indicators of the last two drawers, span the family.

### 6    From a sum to a board

Assign the mean s/m to every position of a drawer. The minimum is the sum over drawers of s²/m. Every departure adds the sum of its squared deviations, so the minimizing board is unique. With complex scores replace s² by its squared magnitude.

### Choose the signs first

For 7. Try making one whole row positive and the other its negative. Look at the board once along the rows and once down the columns. The numbers have stayed in their places.

For 8. The longest diagonal meets every row and every column. If a product is nonzero at all those positions, which row or column score could vanish? Remember the equality condition for the smaller drawers.

## Which measurement did we make?

Let a drawer send its sum divided by the square root of its size. The squares of the messages now add to at most the original bill. We can reproduce every constant drawer by dividing its message by the same square root and writing the result at every position.

Ordinary multiplication insists on the unscaled sum. It gives a louder voice to a larger drawer. To predict the strength of that voice we also need to know how closely the slips agree.

### Notes and sources    /    Classical

This is orthogonal projection onto the span of disjoint normalized indicator vectors. The gap identity is the pairwise form of the variance calculation in Part VII. Each statement here concerns finite nonempty drawers.

Try now to put product scores along one long diagonal without lighting its neighbors.
