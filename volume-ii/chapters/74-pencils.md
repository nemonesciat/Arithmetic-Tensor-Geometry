# Two tensors with the same discriminant

## Three attempts to make an even number

Take two integers x,y, at least one odd. Try to make x² + xy + y² even.

![All three nonzero pairs over the field with two elements.](figures/ledger74x1.svg)

| x mod 2 | y mod 2 | x² + xy + y² mod 2 |
| --- | --- | --- |
| 1 | 0 | 1 |
| 0 | 1 | 1 |
| 1 | 1 | 1 |

Now allow both numbers to be even. Removing a common two removes a four from the answer. We can certainly obtain an even number. Can we obtain one divisible by two exactly once?

The little table says no. The first nonzero digit of a sum of three terms has just told us something about every digit at which the answer can begin. We shall use the table to rule out every possible squeeze of a certain cube.

## A staircase with every other tread missing

Allow x and y in the field at two, with at least one nonzero. Put j equal to the smaller of their valuations. Take out 2^j from both. The remaining pair has integral entries at two with at least one unit. The table still applies.

> v₂(x² + xy + y²) = 2j.

Now try a second pencil

> 2x² + xy + y²/2 = 2 [x² + x(y/2) + (y/2)²].

Every nonzero value of this pencil has odd valuation. Denominators cause no difficulty. If j is negative, twice j is still even.

![Two alternating rows of marked valuations from minus four through four.](figures/treads74.svg)

The discriminant of the first pencil is 1 − 4. That of the second is 1 − 4 as well.

## Make the two cubes

It is easy to write two polynomials. Do they come from actual cubes? Use slices U,V with entries in reading order.

![Each row gives one slice of a cube. The order is 11, 12, 21, 22.](figures/ledger74x3.svg)

| Cube | Slice | 11 | 12 | 21 | 22 |
| --- | --- | --- | --- | --- | --- |
| White | U | 1 | 0 | 0 | 1 |
| White | V | 1 | −1 | 1 | 0 |
| Ochre | U | 2 | 0 | 0 | 1 |
| Ochre | V | 1 | −1/2 | 1 | 0 |

For the white cube the rows of xU + yV are (x + y,−y) and (y,x). For the ochre cube they are (2x + y,−y/2) and (y,x). Taking determinants gives the two pencils.

Both discriminants are units at two. The quartic estimate gives a lower bound of one for both costs. The white cube is already there. The ochre cube costs four as displayed. Could we move the half?

## Something a change of basis cannot disturb

Give a runner the right to substitute every possible pair x,y from the local field. Collect the numbers the pencil returns. Call this set its represented values.

Changing rows or columns with determinant one leaves every returned number alone. Mixing slices changes the order of the runner’s tests. An invertible substitution on pairs is a bijection, so the collection of returned numbers is unchanged.

![The same set of pairs before and after a bijective substitution supplies the same set of determinant values.](figures/pairs74.svg)

The discriminant records one number about the pencil. The set we have just kept records enough to distinguish the cubes. In particular no legal move turns the ochre cube into the white one. That alone does not prove their minimum costs differ. There could be some third, integral position.

## Three tests on an unseen cube

Suppose the ochre cube reaches an integral position at two. Its determinant pencil has integral coefficients A,B,C. Test it three times.

![Three integral represented values that must all be even.](figures/ledger74x5.svg)

| Pair | Value |
| --- | --- |
| 1, 0 | A |
| 0, 1 | C |
| 1, 1 | A + B + C |

An integral number of odd valuation is even. A zero value is even too. Hence all three readings are even. Subtract the first two from the third. The middle coefficient B must be even too.

But then B² − 4AC is divisible by four. The discriminant is −3. The supposed position cannot exist. Some entry has size at least two in every position.

### Result 74.1    A cost invisible to the discriminant

The white cube costs one and the ochre cube costs four at two. Both have geometric cost one. Both have the very same real minimum squared length, 2√3.

## Change the directions alone

Adjoin a root z of z² + z + 1. The polynomial has no root in the original field. A root would give a nonzero pair (z,1) with zero value on [page 1397 (Chapter 74)](74-pencils.md). In the larger field the first pencil factors, and so does the second by substitution.

Have we also slipped in half steps? Every element has the form a + bz. The product with its conjugate is a² − ab + b². For a nonzero element this has valuation twice the smaller valuation of a,b by our table with a sign changed.

Conjugation preserves the extended absolute value by uniqueness of that extension. The two conjugates have equal valuation. Hence a + bz has integral valuation. We have enlarged the field without adding any marks.

The opposite lamps now exist. Their valuations sum to zero. Whole steps suffice to balance them. The price falls from four to one.

## Try an odd prime

At three use x² − 2y². Modulo three every nonzero square is one. The equation x² = 2y² has only the zero pair. The two pencils below therefore have the same even and odd behavior.

![The second example at three.](figures/ledger74x7.svg)

| Pencil | Discriminant | Least squared cost |
| --- | --- | --- |
| x² − 2y² | 8 | 1 |
| 3x² − 2y²/3 | 8 | 9 |

In general choose integral B,C so that x² + Bxy + Cy² has no nontrivial zero modulo p and unit discriminant. Use U with diagonal p,1 and V with rows (B,−C/p),(1,0). For the first cube replace p in these entries by one.

The argument with three tests works word for word. In the second cube C is a unit, so the displayed denominator gives cost p². In the first cube all entries are integral and the cost is one.

## Another warning at two

For an integral cube at two the discriminant is a square modulo four. It can only be zero or one modulo four. This small restriction matters even after we have counted the available whole steps.

Use U equal to the identity and V with rows (0,−c),(1,0). The pencil is x² + cy².

![Both displayed cubes are integral. Dividing a hypothetical even position by two would give an impossible residue.](figures/ledger74x8.svg)

| c | Δ | Valuation | Δ divided by 16 |
| --- | --- | --- | --- |
| 4 | −16 | 4 | −1 |
| −8 | 32 | 5 | 2 |

The quartic permits valuation one for all entries. If we reached it, divide the resulting cube by two. Its quartic would be divided by sixteen, giving a forbidden residue in either case. Thus both costs are one.

In the first example the target valuation was exactly one. There was no rounding to blame.

## Workshop    /    The two colors

### 1    A denominator

Evaluate the valuations of both pencils on [page 1397 (Chapter 74)](74-pencils.md) at (1/4,1/2). Check directly.

### 2    A failed argument

A reader tests the prospective integral position only at (1,0) and (0,1). Give an integral pencil which passes both evenness tests but has odd discriminant.

### 3    The common scale

Double both cubes of [page 1398 (Chapter 74)](74-pencils.md). Compute the new discriminants and both local costs at two. Are the examples now integer tensors?

### 4    Unequal images

Explain why the image sets used on [page 1399 (Chapter 74)](74-pencils.md) are unequal even though both contain zero. Does the proof need every number of even valuation to occur in the white image?

## Workshop    /    Looking at another prime

### 5    A pair at five

Choose C with B = 0 giving a white and an ochre pair at five. Give the two pencils, their common discriminant and their costs.

### 6    A necessary residue

Suppose v₂(Δ) = 4k + r with 0 ≤ r < 4. What residue test is necessary for attaining valuation k? Which r is always excluded?

### 7    No solution printed    /    The other places

For the white and ochre cubes on [page 1398 (Chapter 74)](74-pencils.md) compute every finite cost away from two. Give a reason that works at the prime dividing the discriminant as well.

### 8    Investigation    /    How much information?

For unit discriminant at an odd prime, attempt to normalize one nonsingular slice by row moves. How far can the parity of the represented valuations take the calculation? State separately the cases in which you have a proof.

## Worked solutions    /    The two colors

### 1    A denominator

For the white pencil the smaller input valuation is −2. The valuation is −4. For the ochre pencil replace y by 1/4 before taking the smaller valuation and then add one. The valuation is −3. Direct substitution gives 7/16 and 3/8 respectively.

### 2    A failed argument

Use xy. Both axis values vanish and the discriminant is one. At (1,1) the value is one. The third test detects precisely the coefficient the first two missed.

### 3    The common scale

The quartic acquires a factor of sixteen, giving −48 in both cases. The squared sizes acquire a factor of 1/4 at two. The new costs are 1/4 and one. All the entries are integers. Scalar multiplication commutes with every move, so the scaling rule holds for the minima as well.

### 4    Unequal images

The value one occurs in the white set and cannot occur in the ochre set. This suffices. The obstruction needed only the restriction on possible values of the ochre pencil.

## Worked solutions    /    Looking at another prime

### 5    A pair at five

Nonzero squares modulo five are one and four. Take C = −2. The pencils are x² − 2y² and 5x² − 2y²/5. Both discriminants are eight. The first cube has cost one. All nonzero values of the second have odd valuation by removing a common power from x and y/5. The three tests exclude integral positions. The displayed realization on [page 1402 (Chapter 74)](74-pencils.md) costs twenty-five.

### 6    A necessary residue

Divide a position of least valuation k by 2^k. The new integral cube requires Δ divided by 2^(4k) to be zero or one modulo four. Valuation one is impossible since it gives two modulo four.

For r = 0 the remaining unit must be one modulo four. For r = 2 or 3 the residue test alone imposes no further condition. For a reminder of its limits, the ochre cube passes with −3 congruent to one modulo four.

## What a square root supplied

For one and five we already had directions. A new field let us take half a step. For the ochre cube we already had the step. A new field let us see the directions.

Both difficulties disappear when arbitrary algebraic moves are available. To keep the arithmetic of the original experiment we ought to record what it cost to stay at home.

### Turn the grey cube

Keep U equal to the identity. Give V the rows (0,−2) and (1/2,1). The pencil is still the white f(x,y) = x² + xy + y². Has the half disappeared?

Stand at a different face. For the column z = (x,y) put Uz and Vz side by side. Their determinant is

> x²/2 + xy + 2y² = f(x,2y)/2.

Every nonzero value has odd valuation at two. The three tests on page 1400 rule out an integral position. The half on display gives cost four. Using the transposed slices instead gives a third pencil, with value −2 at (1,0). Which face we inspect matters.

### Notes and sources    /    Project argument, unrefereed

The valuation argument uses only reduction of a primitive pair and homogeneity of degree two. The calculation on [page 1401 (Chapter 74)](74-pencils.md) uses uniqueness of the extension of the absolute value on a complete local field. Our examples separate two costs. They give no general classification of nonsplit orbits.

When we multiply the answers from all the inspectors, will these extra costs disappear against one another?
