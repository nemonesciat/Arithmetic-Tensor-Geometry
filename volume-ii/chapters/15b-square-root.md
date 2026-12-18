# Interlude

## Who chose the square root?

Lay four unit errors at four different addresses. Add the absolute values and the answer is 4. Add their squares and take a square root and it is 2. Keep the largest and it is 1.

Which of these three answers did arithmetic require?

![The unit balls for the sum, Euclidean and maximum norms are a diamond, circle and square on identical axes.](figures/balls15.svg)

All three rulers measure a single unit error as 1. In two coordinates, however, their unit balls enclose different sets of affordable errors. The point (1,1) is on the square, outside the circle and further outside the diamond.

The prime condition has said nothing about these shapes. It has simply marked the centers. To decide which steps from those centers are affordable, we supply a geometry.

Let us change that geometry while keeping the arithmetic fixed.

## Keep the grid, change the exponent

Use q for a real exponent with q ≥ 1. This leaves p free for a prime. Write x(i) for the i-th entry of a list x of length n. The q-norm N raises the absolute entries to the power q, adds and takes the q-th root.

> N(x) = (|x(1)|^q + · · · + |x(n)|^q)^(1/q).

For this discussion we use the standard q-norms. The estimate below requires only the displayed formula. If s nonzero entries have magnitude at least h, the sum inside is at least s h^q. Hence

> N(x) ≥ h s^(1/q).

For the maximum norm the corresponding lower bound is h whenever s is positive.

### Ask the lamps again

At a finite q, each wrong column on page 326 now costs at least one unit of the q-th power of the allowance. Omitting a term attains that price. Replace floor(R²) by floor(R^q) in the answer.

With five labels and allowance 2 the sum norm requires three terms. The Euclidean norm requires one. Under the maximum norm the zero device already passes. The same determinant argument is present in all three cases. Its power to force a large rank depends on the ruler.

## A test that admits too many answers

Perhaps the decisive requirement is that lengths multiply under tensor products. Take two lists x and y. For q = 1 the entries of x ⊗ y have absolute values |x(i)| |y(j)|. Summing them gives the product of the two original sums.

![The products of lists one two and three four form a rectangle whose sum is twenty-one, maximum eight and sum of squares one hundred twenty-five.](figures/product15.svg)

For the lists (1,2) and (3,4) the sum norm gives 3 x 7 = 21. The Euclidean norm gives √5 x 5 = √125. The maximum norm gives 2 x 4 = 8.

For any finite q, raising the absolute entries to q still gives a product, |x(i)|^q |y(j)|^q. The double sum factors. Taking roots proves multiplicativity for every q in the family.

Aubrun and Nechita proved a converse for a norm on finitely supported real sequences. Invariance under permutations of coordinates and multiplicativity under tensor products characterize this family, including the maximum norm.

Those requirements narrow the choice considerably. They leave the exponent undecided.

## Two ways to single out two

First require invariance under every ordinary rotation in a real plane. Normalize the horizontal unit arrow to length 1. Rotate any arrow to the positive horizontal axis. Homogeneity now gives its ordinary Euclidean length, since rotation has preserved it.

This argument imports the ordinary rotations. They already know what a circle is.

### Start instead with a law of addition

The parallelogram identity from Volume I equates the sum of the squared diagonal lengths with the sum of the four squared side lengths.

> ‖x + y‖² + ‖x - y‖² = 2‖x‖² + 2‖y‖².

Take x = (1,0) and y = (0,1). Both diagonals have q-norm 2^(1/q). The identity therefore requires

> 2 x 2^(2/q) = 4.

This gives q = 2. The maximum norm fails too, since its two squared diagonal lengths add to 2.

The Jordan–von Neumann theorem says that the parallelogram identity characterizes norms coming from inner products. An ellipse can pass this test. To select the ordinary circle as well, one must fix the surrounding symmetry or specify which basis is orthonormal.

## A small test of necessity

Suppose the only available facts about a ruler are these. It ignores permutations, gives a unit entry length 1 and multiplies under tensor products. Can the length of (1,1,1,1) be determined?

Try to settle the question before reading further.

### Three witnesses

The sum norm, Euclidean norm and maximum norm satisfy every condition stated. Their answers are 4, 2 and 1. A single pair of different answers already disproves uniqueness.

Now require in addition that disjoint lists contribute additively to squared length. Split the four entries into four unit lists, padded with zeros in the other positions. The squared length must be 4. The length must be 2. The same reasoning on one coordinate at a time recovers Euclidean length on every finite list.

The square was already present in that extra requirement. When an exponent appears in a conclusion, it pays to find the first line of the proof that depended on it.

### Notes and sources    /    Classical

[25] G. Aubrun and I. Nechita, The multiplicative property characterizes lp and Lp norms (2011), Theorem 1.1. The finite-sequence setting explains why one consistent norm across sizes matters.

[26] P. Jordan and J. von Neumann, On Inner Products in Linear, Metric Spaces (1935). Volume I develops the parallelogram criterion and polarization.
