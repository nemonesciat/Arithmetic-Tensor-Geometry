# Where the nine directions come from

## A product changes its mind

The third product in Strassen’s recipe reads a on the left and f − h on the right. Give it two identity matrices. It returns −1.

Now add twice the first column of the left input to its second column. Subtract twice the second row of the right input from its first row. Give the seven products these changed inputs.

![Two sheared identity matrices multiply to the identity. The third product has changed from minus one to minus three.](figures/shear28.svg)

The third product now returns −3. Its destination Q receives a different contribution. Yet the final answer is still the identity. Where did the difference go?

The fifth product reads (a + b)h. Its value grew from 1 to 3. The two changes cancel in Q.

On [page 555 (Chapter 27)](27-recipe.md) we found fourteen ways to change coefficients while keeping each individual contribution fixed. Here the products have to cooperate. How much freedom does that give us?

## Three places to choose a basis

Think of Y as a map that takes an arrow from a starting plane to a middle plane. The matrix X takes it from there to a final plane. The product XY describes the whole trip.

![Three planes with independent coordinate frames. Y carries an arrow from the starting plane to the middle one, and X carries it onward.](figures/frames28.svg)

We usually draw the same two axes on all three planes. Nothing forces us to. Call the three changes of basis C at the start, B in the middle and A at the finish. Each matrix takes new coordinates to old coordinates in its own plane.

To use Y on new coordinates, translate at the start with C, apply Y, then translate back with the inverse of B. Repeat for X.

> New Y = B^(-1)YC,       New X = A^(-1)XB.

The middle translation disappears in the product.

> (A^(-1)XB)(B^(-1)YC) = A^(-1)XYC.

Multiply on the left by A and on the right by the inverse of C to report the answer in the original coordinates.

## Change the recipe itself

We could convert the two inputs, run the old recipe and convert the answer back. We can also put the changes directly into the lists that describe each product.

A term has two linear readings, l(X) and r(Y), and a two-by-two output board W. Its contribution is the number l(X)r(Y) multiplied by W.

![The new left and right readings and output board are obtained by inserting the three changes of basis.](figures/term28.svg)

The new readings are still linear combinations of four entries. The new output board is still a board of four coefficients. The recipe still uses seven products.

### Follow the third product

On page 565 only the middle basis changes. B has rows (1, 2) and (0, 1). The entry a stays put. The entry f becomes f − 2h, while h stays put. So the new third reading on the right is f − 3h.

No relabeling of the original list by a single scalar can keep the coefficient of f equal to 1 and change only the coefficient of h. This gives us a first motion beyond rescaling.

## Keep just one new digit

Let m be a power of 2 with m at least 2. We know the recipe modulo m and want to change it without disturbing any of those digits. Choose

> A = I + mH,     B = I + mK,     C = I + mL.

Here I is the two-by-two identity. The entries of H, K and L can be zeros or ones. Each change has odd determinant, so it has an inverse modulo every power of 2. The cofactor formula works because an odd denominator is invertible there.

![Multiplication of I plus mH by I minus mH cancels the two linear terms. The remaining square vanishes at the next precision.](figures/inverse28.svg)

The product of I + mH and I − mH is I − m²H². Since 2m divides m², the inverse is I − mH modulo 2m.

Subtract the original input from the changed input and divide the difference by m. Read the result modulo 2. In this last digit subtraction and addition coincide. The two input changes are

> HX + XK,          KY + YL.

The corresponding change of an output board is HW + WL. These formulas let us inspect the new digit using only binary arithmetic.

## The freedoms we already know

One product has three lists. Multiply its left reading by an odd number s and its right reading by an odd number t. Multiply its output board by the inverse of st. The three factors cancel exactly.

At the next digit put s = 1 + mu and t = 1 + mv, where u and v are bits. The three lists receive multiples of themselves.

![The four choices of two scaling bits give four triples with even parity.](figures/scales28.svg)

The left multiplier in the correction is u, the right one is v and the output one is u + v. If we know the changes in the two input lists we can recover both bits, since neither list vanishes modulo 2.

Different products have separate lists. Two independent bits per product give fourteen independent directions. All preserve the individual contributions.

To count the new directions, we must find out when a change of basis can be mistaken for one of these rescalings.

## Twelve entries, three repetitions

There are four places to write a bit in each of H, K and L. That makes twelve possible basis directions. Adding those twelve to fourteen would give 26, yet our kernel has dimension only 23.

Try H = I with K and L zero. The left input change is X, the right one is zero, and every output change is W. Each product has acquired the scaling pattern (1, 0, 1).

![A scalar change in each plane duplicates one of the scaling patterns on all seven products at once.](figures/scalar28.svg)

The same experiment with K = I or L = I also repeats an old freedom. In fact all three scalar choices together give zero, since every list is counted twice.

We are counting the twelve input parameters here. The three scalar settings occupy three independent places in that parameter space. All three can be discarded when we are already allowing the fourteen list scalings.

This leaves at most nine genuinely new directions. We still have to prove that none of those nine is a disguised repetition.

## Choose a representative

Take any two-by-two binary board H. If its lower right entry is 1, add I. If that entry is zero, leave the board alone. Either way the resulting lower right entry is zero.

![Two binary boards differing by the identity give the same motion up to scaling. Exactly one has a zero lower right corner.](figures/normalize28.svg)

We can do this independently to H, K and L. Page 570 tells us how to absorb the discarded scalar parts into the list scalings. Each board now has three free entries.

### Why this corner?

It would be tempting to require trace zero. In binary arithmetic the trace of I is 1 + 1 = 0. Adding I never changes the trace. A trace condition could leave two representatives or none.

The corner condition always selects exactly one. There is nothing special about the lower right beyond that convenience.

From now on use these representatives. Suppose their combined effect can be undone entirely by list scalings. Then every changed reading must be a multiple of its old reading. Let us see what that forces.

## Listen to a and d

Write the rows of X as (a, b) and (c, d). Product 3 reads just a. Product 4 reads just d. The changes in these two readings are the upper left and lower right entries of HX + XK.

Use h(i,j) for the entry of H in row i and column j. Use k(i,j) for K. The two lower right entries are already zero.

![The coefficients of b and c in the changes of a and d expose four off-diagonal entries of H and K.](figures/listen28.svg)

For the change of a to be a multiple of a, the coefficients of b and c must vanish. Hence k(2,1) and h(1,2) are zero.

The change of d has to be a multiple of d. Both its displayed coefficients must vanish as well. This kills h(2,1) and k(1,2).

We have used only two of the fourteen input readings. Both H and K are now diagonal, with just their upper left entries still unknown.

## Two sums settle two bits

Call the remaining upper left entries h and k for this page. Left multiplication by H changes the top row of X. Right multiplication by K changes the first column.

![The four entries of X acquire multipliers h plus k, h, k and zero.](figures/diagonal28.svg)

Product 2 reads c + d. The change is kc. To be a multiple of c + d it must give c and d the same coefficient. Since d has coefficient zero, k must vanish.

Product 6 reads c − a, which becomes c + a modulo 2. Its two entries acquire multipliers k and h + k. Equality forces h = 0.

Thus both H and K vanish. We did not assume that a basis change preserves each reading. We allowed each reading its own scaling and found that even this allowance cannot hide a nonzero normalized change of these two bases.

One plane remains.

## The last plane

The right input has rows (e, f) and (g, h). The middle change K has vanished. Only YL remains. Name the entries of L as shown below.

![The normalized board L has rows u, v and w, zero. The changed input has rows ue plus wf, ve and ug plus wh, vg.](figures/last28.svg)

Product 2 reads e. Its change ue + wf can be a multiple of e only if w = 0.

Product 5 reads h. Its change vg can be a multiple of h only if v = 0.

Product 6 reads e + f. Its change is now ue. Comparing the two coefficients gives u = 0.

All three normalized boards are zero. If a combination of basis changes and list scalings produces no motion, the basis part has therefore vanished. Page 569 then forces every scaling bit to vanish too.

That is the independence test we needed. The output lists were essential to making our changes preserve multiplication, yet we never had to inspect them to prove independence.

## The missing nine

A change of basis gives a true identity for the complete multiplication table. A list scaling gives a true identity for one term. Their next digits therefore belong to the kernel of the binary Jacobian.

![Fourteen scaling directions and three groups of three basis directions fill a kernel of dimension twenty-three.](figures/count28.svg)

We have exhibited fourteen independent scaling directions and nine more directions independent even after scalings are allowed. Their total is 23. [Page 555 (Chapter 27)](27-recipe.md) proved that the entire kernel has dimension 23.

Consequently every binary coefficient motion that leaves the answer unchanged to the next digit is a sum of these motions. With our corner convention its 23 bits are unique.

### The scope of the conclusion

We fixed the seven numbered products and all their coefficients modulo 2. This is a statement about the next digits above that specific recipe. We have not classified every seven-product algorithm over every field.

But each of our 23 directions came from an identity. That gives us more than a dimension count.

## Read a motion backwards

Someone has changed the three bases and perhaps rescaled individual products. We are shown just the next digits of some left readings. Can we recognize the middle change?

Suppose the reading a changes by a + c and the reading d changes by zero. These are changes after dividing by the old modulus and reducing modulo 2.

![The observed changes expose one off-diagonal bit of H. A possible scaling leaves the coefficient of a ambiguous.](figures/decode28.svg)

Page 572 forces h(1,2) = 1. The other three off-diagonal entries in H and K vanish. A scaling of a could have supplied the extra a, so its coefficient alone cannot settle the diagonal bits.

Now suppose the change of c + d is c. Comparing the two coefficients as on page 573 gives k(1,1) = 1. The known upper shear in H affects only the first row of X and contributes nothing here.

This is why we listened for letters missing from a reading and for unequal changes in a sum. Those observations survive arbitrary rescalings of the individual lists.

## Compare two successful lifts

Fix a recipe correct modulo m, still with the original binary digits. Suppose we have two ways to lift it to modulus 2m. Call them Blue and Gold.

Their coefficients agree modulo m. Subtract the two coefficient lists and divide by m. We obtain 84 bits. What does the Jacobian do to them?

![Two solutions of the same correction system differ by a vector in the kernel.](figures/difference28.svg)

Both corrections meet the same demand. Their difference must therefore meet demand zero. Equivalently, expand the products at Blue. Terms involving two differences vanish modulo 2m, and the remaining coefficients reduce to the original binary lists.

By page 575 the difference is given by scaling bits and three normalized basis boards. Apply those changes to Blue using actual factors 1 + mu and matrices I + mH, and likewise for the other parameters.

This carries Blue to Gold modulo 2m. It also gives us a way to carry along any further precision that Blue already possessed.

## Carry a whole path across

Recall the warning on [page 557 (Chapter 27)](27-recipe.md). We had found millions of next digits but had produced only one path known to continue forever. We can now settle the question for this recipe.

Start with the exact signed formula. Choose any successful lift modulo 4. Page 577 supplies changes taking the signed formula to that lift at this precision.

![A continuing solution and an alternative child. Applying the same reversible changes to the continuing path extends the chosen child.](figures/branch28.svg)

Use those very same changes on the exact formula. Their inverses may have odd denominators. They still make sense modulo every power of 2. We have an exact rational recipe agreeing with our chosen child modulo 4.

Choose any successful child of that child modulo 8. Repeat with m = 4, starting from the exact rational recipe just obtained. The new changes leave the earlier digits untouched.

For example, a scaling by 3 at the first step calls for the output multiplier 1/3. Its digits continue changing while the equality stays exact.

Induction proves that every successful finite lift above our fixed starting recipe has an exact rational representative with odd denominators. Every such node can therefore continue indefinitely.

## Count the branches

Above a correct node we now have at least one child. The difference from that child can be any of the 23 independent bits on page 575. Conversely, each choice gives a child and different choices give different coefficient lists.

![At each new binary digit the number of labeled recipes grows by a factor of two to the twenty-third power.](figures/levels28.svg)

### Result 28.1    The number of lifts above a solution

There is one prescribed starting recipe modulo 2. To reach modulus 2^k, where k is positive, take k − 1 steps. The number of labeled coefficient arrays is

> 2^(23k − 23).

The count is already more than seventy trillion at modulus 8. Each array at that level can be obtained from the signed formula by the reversible changes we have described.

What has grown so rapidly is the number of descriptions. If we identify descriptions that differ by these basis changes and list scalings, the entire level above this starting recipe gives one class.

## A path can leave the rationals

Every finite prefix has an exact rational representative. Does that force the infinite path itself to have rational coefficients?

Take an odd 2-adic number s with a 1 in the units place and a 1 at every positive square position. All other digits are zero. Chapter 3 showed why unbounded gaps between successive ones rule out an eventually repeating tail.

![Finite truncations give odd integers. Each truncation adds a more distant binary digit.](figures/gaps28.svg)

Multiply the first left list by s and the first output list by its inverse. Leave the other lists alone. The contribution is unchanged. One coefficient that was 1 has become s, so this path has a nonrational 2-adic coefficient.

At any finite precision we can replace s by its odd integer truncation and use the ordinary rational reciprocal. The resulting exact rational formula matches every digit required at that level.

The distinction is between a rational choice for each finite request and one rational choice that meets all requests simultaneously.

## Workshop    /    Recognize the motion

### 1    Move the middle plane

Use a middle change B with rows (1, t) and (0, 1). Write down the changed entries of X and Y. For identity inputs find the values of products 3 and 5. What happens to Q?

### 2    Find a hidden scalar

A binary board H has rows (1, 1) and (0, 1). Normalize it using the lower right corner. Which scaling bits u and v in each term compensate for the removed scalar?

### 3    A bad choice of gauge

A gauge is a convention for choosing one representative. A student asks for zero trace in place of a zero corner. Give a pair of equivalent boards that both pass the trace test and a pair that both fail it.

### 4    Read a missing letter

A right reading e acquires a correction e + f. The right reading h acquires g. Assume K is zero and allow arbitrary scalings. Which entries of the normalized board L on page 574 are forced? What further reading would determine the last one?

## Workshop    /    Count and continue

### 5    Two motions together

In page 568 take m = 4. Let H have a single 1 in the upper right and K a single 1 in the lower left. Find the correction to a and to d. Verify the first correction by multiplying out the exact change modulo 8.

### 6    A unit that changes its inverse

Multiply one left list by 3. Keep the right list fixed. Find the output multiplier modulo 4, 8 and 16. Why can we use the same input multiplier forever even though the displayed inverse changes?

### 7    Count the descriptions

Fix one successful node modulo 8. How many descendants does it have modulo 32? How many descendants remain if the three normalized basis boards must be zero at both steps and we permit only list scalings relative to a fixed continuation?

### 8    An infinite choice

For the number on page 580 list the occupied binary positions below 16. Find its residue modulo 32 and the inverse of that residue. Explain why taking larger and larger truncations cannot eventually give one fixed integer.

## Worked solutions    /    1 through 4

### 1    Move the middle plane

The rows of XB are (a, b + ta) and (c, d + tc). The rows of the changed Y are (e − tg, f − th) and (g, h). On identity inputs product 3 is −1 − t and product 5 is 1 + t. Their sum Q stays zero.

### 2    Find a hidden scalar

Add I to leave just the upper right 1. The removed H = I contributes (1, 0, 1) to the three list multipliers of every product. Use u = 1 and v = 0 in each term.

### 3    A bad choice of gauge

Zero and I both have trace zero modulo 2. The diagonal boards with entries (1, 0) and (0, 1) both have trace one. In each pair the boards differ by I.

### 4    Read a missing letter

The coefficient of f in the change of e forces w = 1. The coefficient of g in the change of h forces v = 1. The extra e might be a scaling. Inspect e + f. Its basis change is (u + v)e + wf. Adding the two observed coefficients modulo 2 eliminates any common scaling. The result is u + v + w = u.

## Worked solutions    /    5 through 8

### 5    Two motions together

The change of a is c + b and the change of d is zero. The exact inverse on the left subtracts four times row two from row one. The right change adds four times column two to column one. The upper left entry becomes

> a − 4c + 4b − 16d.

Subtract a, divide by 4 and reduce modulo 2. The answer is c + b as predicted.

### 6    A unit that changes its inverse

The inverses are 3, 3 and 11. The products with 3 are 9, 9 and 33, each giving remainder 1 at the required precision. These residues all represent the rational number 1/3. An odd denominator is invertible at every binary level.

### 7    Count the descriptions

There are two steps, through 16 to 32. Each gives 23 independent bits, for 2^(46) choices. Using only the fourteen scaling bits per step gives 2^(28) choices. Distinct earlier choices cannot merge later because reduction recovers the parent.

### 8    An infinite choice

The positions are 0, 1, 4 and 9. Below modulus 32 only the first three matter. They give 1 + 2 + 16 = 19. Its inverse is 27 since 19 times 27 equals 513. Each new square position adds a positive power of 2, so the integer truncations never settle.

## What the count leaves open

A short count has just produced a remarkable number of correct descriptions. We could spend a great deal of time examining individual leaves without noticing that a change of coordinates carries us from one to another.

Our proof used a fixed binary starting point. It leaves a different question. If two recipes have genuinely different starting digits, how can we tell whether a change of basis connects them?

One inexpensive test is already available. A linear reading of four entries can itself be arranged as a two-by-two board. If the left reading has coefficient board M, then replacing X by the new X on page 566 gives coefficient board (A^(-1))^T M B^T. Here T means transpose. Expand one entry to check it. Both outside matrices are invertible, so the rank survives. The right reading works the same way. So does the rank of the output board.

Which group of ranks belongs to each of the seven products? Which groups could never be exchanged?

### Notes and sources    /    Project argument, unrefereed

[27] V. Strassen, Gaussian Elimination Is Not Optimal. The proof uses the particular order of readings on [page 356 (Chapter 17)](17-seven.md).

[34] V. P. Burichenko, On symmetries of the Strassen algorithm. Compare symmetries that preserve the set of terms with the changes here, which may move the terms while preserving the full multiplication rule.
