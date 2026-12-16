# Why symmetry forces cancellation

## The missing arrow

Five identical arrows point from the center of a regular pentagon toward its corners. Someone erases the arrow pointing right. Can you predict the sum of the four that remain without measuring a single angle?

![A regular five-arrow star loses its rightward arrow. The other four add to a single leftward arrow.](figures/missing20.svg)

On page 316 the sum of all five was zero. Put the missing arrow back in your imagination. The four survivors must add to its opposite. If the erased arrow was (1, 0), their sum is (−1, 0).

### Two ways to lose symmetry

Suppose someone doubles the rightward arrow instead of erasing it. We now have the original five plus one extra rightward arrow. Their sum is (1, 0).

Both altered pictures still have a mirror line. Reflection across the horizontal axis preserves each collection. Yet one sum points left and the other points right.

Why could a rotation settle the exact sum while this reflection only tells us the line on which to look?

## What can stay put?

Call the sum of a finite list of arrows S. A linear transformation T respects addition. If T rearranges the list, keeping track of repeated arrows, adding the transformed arrows has to give S again.

> TS = S.

Subtract S. Recall that I is the identity matrix, so IS = S. Our geometric question has become an equation of the kind we solved for polynomial weights on page 160.

> (T − I)S = 0.

The kernel of T − I consists of all arrows the transformation leaves fixed. We know our sum must be in that kernel.

### Try the mirror

Reflection in the horizontal axis sends (x, y) to (x, −y). Subtracting the original arrow gives (0, −2y). This vanishes whenever y is zero. The whole horizontal axis survives the test.

### Try a quarter turn

Now (x, y) goes to (−y, x). A fixed arrow needs x = −y and y = x. Putting them together gives x = −x. Both entries are zero.

Can we do every planar rotation at once? The determinant gives us a way to ask whether a nonzero answer has any room to exist.

## A determinant we can draw

Let R be a rotation about the origin. Suppose the rightward unit arrow lands at (a, b). The upward unit arrow must land a quarter turn farther around, at (−b, a). The two images form the columns of R.

![The matrices R and R minus I have columns (a,b), (−b,a) and (a−1,b), (−b,a−1) respectively.](figures/rotmatrix20.svg)

Take the determinant of the second matrix. The negative sign on b turns subtraction into addition.

> det(R − I) = (a − 1)² + b².

We have seen this expression before. It is the squared distance from (1, 0) to (a, b). It vanishes only if the rotation leaves the rightward arrow exactly where it started. Then the upward arrow also stays put and R is the identity.

### Where the cosine enters

The horizontal coordinate a of a rotated unit arrow is called the cosine of its angle. Since a² + b² = 1, expanding the square gives 2 − 2a. Both formulas measure the same squared distance.

Every nonidentity planar rotation gives a nonzero determinant. Its fixed arrows therefore consist of zero alone. This proves the cancellation on page 316 once more.

## How close to fixed?

Mark the two ends of the chord from (1, 0) to (a, b). Call its length d. We just proved that d² is a determinant. What does d itself measure?

![A rotation moves a unit arrow by a short chord and an arrow twice as long by twice the chord.](figures/chord20.svg)

Take an arrow S of length L. The triangle made by S and its rotated copy has two sides of length L and the same angle as in the unit picture. All lengths in the triangle scale by L.

> length of (RS − S) = d × L.

The formula also works when S is zero. Now suppose our collection almost returns to itself. We measure the distance between the old and new sums and find it is at most 1/10.

For a half turn, d = 2. The original sum has length at most 1/20. For a very small turn with d = 1/100, the same evidence allows a sum of length 10.

Exact symmetry settled the question for every nonidentity turn. With an error allowance we must also measure how far the turn moves a unit arrow.

## What if the list never ends?

Take the alternating arrows 1, −1, 1, −1 and so on. A half turn exchanges the two directions. There are infinitely many of each. Can we conclude that the sum is zero?

![Successive sums of alternating right and left arrows visit one and zero in turn.](figures/partial20.svg)

Stop after two arrows and the total is zero. Stop after three and it is 1. Every even stopping place gives zero and every odd one gives 1. No matter how long we wait, the next arrow still changes the answer by a full unit.

### Find the step that broke

On page 326 we rearranged a finite list. Here we have yet to establish that there is a sum to rearrange. Pairing neighbors takes only the even stopping places into account.

A useful test for a proposed total is to ask whether all sufficiently late stopping places stay as close to it as we wish. For this list even a tolerance of one quarter is impossible. No number lies within a quarter of both 0 and 1.

The sums we meet next will have positive terms. That removes the back-and-forth motion. It leaves a different difficulty. How can we tell whether a total that keeps climbing will ever run out of room?
