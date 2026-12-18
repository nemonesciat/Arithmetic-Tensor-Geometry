# When two roots meet

## Move one lamp

Take the two boards of [page 1083 (Chapter 52)](52-hypotenuse.md). On the second board cover the minus one. Put a sliding dial in its place. Allow its reading c to run from minus one to plus one.

![The identity stays fixed while the upper right corner of the second slice changes.](figures/dial56.svg)

The mixture has rows (x, cy) and (y, x). Its determinant is

> x² - cy².

At c = -1 we have our old square. At c = 1 we have a difference of squares. Somewhere on the journey the number of real directions in which area disappears has to change.

This time the field stays still. Start at plus one and walk towards zero. Which way do the two directions turn?

## A window across the pencil

We cannot lose a root by setting y equal to one. The omitted direction (1, 0) gives the identity. So draw the line y = 1 across the plane of mixing instructions.

For c positive write c = h² with h positive. The two lines of zero area meet our window at x = h and x = -h.

![Three pairs of rays from the origin intersect the same window at successively closer points.](figures/window56.svg)

As h decreases they close upon the vertical. At c = 0 the window sees just one point, x = 0. A little farther, at negative c, the real window sees none.

The discriminant is 4c. While the two points are visible it is precisely the square of their separation on this window. If we move the window to y = 2, what becomes of that statement?

## Try to keep the cheaper recipe

Multiply the moving board by the column (a, b). The answers we need are

> s = xa + h²yb,      t = xb + ya.

Pay for the two products obtained by listening at h and -h.

> P = (x + hy)(a + hb) = s + ht,

> R = (x - hy)(a - hb) = s - ht.

![The two products at four separations, for inputs (2, 1) and (3, 4).](figures/listen56.svg)

The mean gives s. Divide the difference by 2h to obtain t. In the table the second answer is eleven all the way down.

Cover the column giving h. Looking only at the two reports, can we tell how much of their growing agreement is due to a small second answer?

## What survives the meeting?

Set h = 0 before we start. The two payments both give xa. We have lost xb + ya.

Instead write out the entire curve of one payment. Use z for the visitor's position.

> F(z) = xa + (xb + ya)z + ybz².

At zero the height is xa. The slope is xb + ya.

![The chord through equal and opposite arguments has the same slope as the tangent at zero.](figures/chord56.svg)

Subtract F(-h) from F(h). The constant and the square cancel. For every nonzero h the slope of that chord is exactly the slope we wanted. We did not need to make h small.

We have encountered the product rule for differentiation by asking a pair of multiplication instructions what they remember when their two addresses become one.

## A lamp for a slope

Represent a linear expression by its value and slope at zero. Thus x + yz comes to the desk as (x, y). On multiplying two expressions keep the constant and linear terms. Put the quadratic term aside.

![The multiplication table for a unit and a marker whose square is zero.](figures/dual56.svg)

### Result 56.1    Multiplication at a double root

Write the marker as e. The rule is e² = 0, although e itself is a nonzero second coordinate. These pairs are called dual numbers. The product is

> (xa, xb + ya).

Is it fair to throw a term away when the next multiplication might need it? Multiply any discarded term z²G(z) by a polynomial. The result is still divisible by z². No subsequent addition or multiplication can bring it back into the first two positions.

One price per point has given way to two kinds of information at a single point.

## The third product returns

Three payments suffice. Buy xa, xb and ya. Could we still manage two by changing the forms in both inputs?

The moving board at zero has rows (x, 0) and (y, x). It vanishes only for the zero pair. Its determinant is x².

![Two different first-input kernels would both have to fit on the single vertical line.](figures/line56.svg)

The two first-input forms of a successful recipe would be independent. Otherwise some nonzero pair would silence both. Each of their distinct kernels must supply a singular mixture by [page 1092 (Chapter 52)](52-hypotenuse.md). We have only one.

Thus the exact rank at the meeting is three. The answer about the slope was exact too. Where did the argument with two payments spend something it was no longer entitled to spend?

## Turn the cube over

Write the three surviving products as addresses. Use the first digit for the choice between x and y, the second for a and b and the third for the output s or t.

![The three lit addresses before and after exchanging the two output labels.](figures/addresses56.svg)

Exchange the names of the outputs. The lights sit at 112, 121 and 211. Each is one step from 111. We have met W again.

Where did the dial go? Before the exchange the term cyb contributed to the first output. Afterwards its address is 222. A single light at the far corner, with score h², restored the two-product recipe.

In Chapter 30 we approached this cube by changing three frames. This time we arrived by sliding two observation points together. The extra lamp tells us how fast the two approaches agree in this choice of units.

## What the approximation costs

For positive h the error in the tensor has just one entry, h². Its Frobenius length is h². On a pair of inputs the first answer has error h²yb. The second is exact.

Suppose each of P and R also arrives with an unknown error of magnitude at most d. The error in their mean is at most d. The error in the recovered slope can be as large as d/h.

![Halving the separation quarters the tensor error and doubles the worst error in the slope.](figures/noise56.svg)

The worst slope error occurs when the two errors have opposite signs. These are errors in the delivered products. We have assumed the remaining arithmetic exact.

To get near W we want h small. To read the slope in a noisy room we may want the visitors a little farther apart. How far?

## A place to put the visitors

Ask that |y| and |b| be at most one. Give the two products an error allowance d = 1/1000 each. Use the larger absolute error in the two answers as the bill.

> Worst bill = max(h² + d, d/h).

The first entry is attained by taking y = b = 1 and both errors positive. The second is attained with opposite errors. We need not attain them on the same trial to take the worst over all trials.

![A rising and a falling charge bracket their crossing between 0.096 and 0.097.](figures/cross56.svg)

One price increases strictly, the other decreases strictly. Their meeting minimizes the worst bill. Multiply by h to get

> h³ + dh = d.

Even here the square has company. A quadratic approximation error and a reciprocal cost of separation have given us a cubic.

## Two identical shadows

Set the dial back to zero. Beside the board with rows (x, 0) and (y, x), put the board with rows (x, 0) and (0, x).

Both determinant polynomials are x². Both discriminants vanish. Both windows report a double root at zero.

![At the double direction the first mixture retains one column. The second is the zero matrix.](figures/shadows56.svg)

At the root, one board has rank one and the other has rank zero. Away from it both are invertible. Can the second family be computed with two payments?

Buy xa and xb. The second family never looked at y. One payment fails because x = 1 gives the identity. The ranks of the two tensors are therefore different.

We knew the entire determinant polynomial, including its repeated root. We still had to go back to the board to find out how it had become singular.

## What the line touched

Let a moving board have rows (a, b) and (c, d). Its signed area is ad - bc. At the board with only c = 1, change all four entries by small multiples of t.

Give the increments names A, B, C and D in row order. The new area is

> -tB + t²(AD - BC).

For a path to have zero first change we need B = 0. Our first family on the window has precisely that property. The path follows a tangent direction to the surface of singular boards. The second-order term then carries it off the surface.

![An ordinary crossing, a tangent contact and a passage through the zero board.](figures/contact56.svg)

Read the graphs from left to right as t increases. Height records signed area. At the zero board every first change vanishes. We have no single tangent plane given by the first change there. This is a singular point of the surface itself.

The two shadows on page 1155 have finally come apart.

## Workshop    /    Read the slope

### 1    Change the window

At c = 9 put the window at y = 2. Calculate both intercepts, their squared separation and the discriminant of the polynomial in x on this new window.

### 2    A nearly silent difference

Use x = 2, y = 1, a = 3 and b = 4. Put h = 1/100. Find P, R and the recovered slope. Repeat after adding 1/1000 to P and subtracting it from R.

### 3    One more multiplication

In dual numbers cube the pair (x, y). Predict the second coordinate of its nth power for positive n. Prove the claim by multiplication.

### 4    Where did the light go?

Write all four addresses after the exchange on page 1152 when c is negative. Does changing its sign change the Frobenius distance from W? Does it change the real rank compared with a positive c of the same magnitude?

## Workshop    /    Contact

### 5    Check the crossing

For d = 1/1000 show that the optimal h lies between 96/1000 and 97/1000. Which error dominates at h = 1/10?

### 6    Stay on the surface

At the board on page 1156 with c = 1 and all other entries zero, give a nonzero straight motion with vanishing first change that never leaves the singular boards. Give another with nonzero first change.

### 7    A double shadow without a spare coordinate

Suppose U and V are independent and det(xU + yV) = x². Can the mixture at (0, 1) be zero? Show why two payments are impossible.

### 8    A third listener

Use the three reports F(-1), F(0), F(1) to recover the full quadratic on page 1149. Why is this a genuine three-product recipe for the truncated answer even though one coefficient will be discarded? Which step fails at two?

## Worked solutions    /    Read the slope

### 1    Change the window

The polynomial becomes x² - 36. Its roots are -6 and 6. The squared separation is 144, the discriminant of that polynomial. The binary form before substitution had discriminant 36. The window scaled the separation by two.

### 2    A nearly silent difference

The polynomial is 6 + 11z + 4z². The reports are 6.1104 and 5.8904. Their difference divided by 0.02 is eleven. The perturbed difference is 0.222, so the new slope is 11.1. Opposite errors left the mean unchanged.

### 3    One more multiplication

The cube is (x³, 3x²y). The second coordinate at step n is nx^(n-1)y. Multiplication by (x, y) adds x^n y to x times the old second coordinate. The result is (n + 1)x^n y. The claim starts at n = 1.

### 4    Where did the light go?

The addresses are 112, 121, 211 and 222. The last score is c. The distance is |c| for either sign. For negative c there is no real singular direction. Two payments fail. Three suffice by buying xa, yb and (x + y)(a + b). For positive c two suffice.

## Worked solutions    /    Contact

### 5    Check the crossing

Multiply the cubic equation by a billion and put h = j/1000. Compare j³ + 1000j with a million. At 96 the result is 980736. At 97 it is 1009673. At one tenth the first bill is 0.011 and the second is 0.010.

### 6    Stay on the surface

Change a alone. The second column stays zero and the determinant vanishes throughout. Change b alone at unit speed instead and the determinant becomes -t.

### 7    A double shadow without a spare coordinate

The mixture is V, which cannot be zero by independence. No nonzero setting gives the zero board. Two payments would require independent first-input forms, hence two different singular directions. We have only one.

### 8    A third listener

The constant is F(0). Half the difference of the outer readings gives the linear coefficient. Half their sum less F(0) gives the quadratic coefficient. Each report is a product of two linear forms. At two the outer settings coincide and we cannot divide by two. The direct three-term formula on page 1151 still works.

## A visit to the grid

In the real experiment we chose h so small that two different settings seemed almost the same. The arithmetic inspector can make them agree exactly without setting h equal to zero.

Take h = 5. The two real visitors stand ten units apart. At five they occupy the very same place.

### Notes and sources    /    Classical

For the earlier approach to W see [pages 627-631 (Chapter 30)](30-boundary.md). The meeting here gives a real border rank of two. A smaller limit rank is excluded because the two independent slices of W give a nonzero flattening minor, while every such minor vanishes on every rank-one tensor and its limits. The error estimate on page 1154 assumes bounded additive errors in the two products alone.

Go to the next arithmetic board, modulo twenty-five. The visitors occupy different places again. Does that give us permission to divide by their separation?
