# Review of Chapters 1–17

## What can a measurement miss?

### Chapters 1–3   Recover a missing number

On page 23 we used lengths to recover a dot product. Try it with the arrows from page 61. Each has squared length 2. Their sum has squared length 6. Can you fill in their entire Gram matrix without seeing the arrows?

The sum accounts for 2 + 2 from the individual arrows. The remaining 2 comes from counting their dot product twice. Both off-diagonal entries are 1. The determinant is 3, so the area is √3. We still cannot tell which way the arrows point. Rotate both together and every reading survives.

### Chapters 4–5   Change the question

Page 50 lets us make as many columns as we like out of two arrows. Suppose we keep only u + v and 2u + 2v. Can a Gram matrix detect what we lost?

> 6 × 24 − 12 × 12 = 0.

Our new columns span a line. Their lengths grew while their area vanished. Page 67 tests the role of real numbers in this argument.

### Chapters 6–7   Change the scale

The cuts on page 56 allow six per bit on average. One bit alone costs seven. Page 76 uses a circle to help build large batches that approach the bound. Page 94 asks what happens when we run the conversion in the opposite direction.

Why might every finite batch miss the limit? For a model, take a cost of 6n + 1 for n bits. Every average exceeds six, yet each doubling halves the excess.

## Which side holds the unknowns?

### Chapters 8–10   Fix the rule, vary the point

Start with one rule.

> (1, x, x²) dotted with (−2, 0, 1) gives x² − 2.

At x = 7/5 the reading is −1/25. Multiplying by 25 gives the integer −1. Could a different rational input p/q give a smaller nonzero reading in absolute value than 1/q²?

No. Multiplying by q² gives the nonzero integer p² − 2q². Page 111 rules out zero for q positive. Chapter 9 puts a lower bound like this beside an upper bound from approximation. Chapter 10 has a further job. In two variables even infinitely many test points can sit on one line and give zero every time. See page 139.

### Chapters 11–12   Fix the points, vary the rule

Which weights make the reading zero at both 1 and 2?

> a + b + c = 0       a + 2b + 4c = 0.

Subtract to get b = −3c. Substitution gives a = 2c. With integer weights the whole answer is the set of integer multiples of (2, −3, 1). The smallest possible maximum absolute entry for a nonzero solution is 3.

### Chapter 13   Keep all the answers

These solutions form a line of equally spaced dots. On page 195 two independent moves become possible. How much room does each dot occupy?

## A square, a product and a count

### Chapters 13–15   Find the square

Page 206 turns excess area into a difference of two points. Page 214 uses symmetry and convexity to put that difference where we want it. On page 230 we revisit an arrow of squared length 13. Its quarter turn gives a square of area 13, the area of a whole lattice cell. That last equality is what makes the two moves sufficient.

### Chapters 16–17   Count the squares

For 5 we can use a = (2, 1) and b = (−1, 2). Multiplication by 2 + i sends the ordinary coordinate arrows to a and b. Their integer combinations form one ideal. There are eight dots with squared length 5. Why does page 286 give them a total weight of 2/25?

Four dots at a time generate the same ideal. The two groups have representatives 2 + i and 2 − i. Each ideal contributes 1/25. This is one term of a sum taken over all positive squared lengths.

### Turn the question around

Take any dot w = ma + nb in the first ideal. Page 235 suggests a way to recover its address. Try u = a/5 and v = b/5.

> u · a = 1       u · b = 0       u · w = m.

> v · a = 0       v · b = 1       v · w = n.

Neither u nor v is an integer point. Both give integer readings on every dot of the ideal. Is every arrow with this property an integer combination of u and v? Cover the next page and try proving both directions.

## Before Chapter 18

### Find every arrow that works

Suppose t gives integer readings on the whole lattice. In particular r = t · a and s = t · b are integers. The arrow ru + sv gives exactly those same readings on a and b. Subtract it from t. What remains is perpendicular to two independent directions in the plane, so it is zero.

Conversely, (ru + sv) · (ma + nb) = rm + sn is an integer whenever the four coefficients are integers. We have found the entire dual lattice.

### Two tables of dot products

Let B have columns a and b. Let D have columns u and v. As on page 61, a prime on a matrix means transpose. Write I for the two-by-two identity matrix.

> B'B = 5I       B'D = I.

The first table measures the original arrows against each other. The second tells us which address each new arrow reads. The original cell has area 5. Dividing both sides of the square by 5 gives the new area 5/25 = 1/5.

### Break the square

Keep a and replace b by a + b. We can undo that move by subtraction, so we still reach the same dots. But u now reads 1 on both moves. How do we repair it?

Try u − v. It reads 1 on a and 0 on a + b. The arrow v still works. Both lattices remain the same.

Why do the cell volumes multiply to one for any basis? What happens if we stretch the grid?
