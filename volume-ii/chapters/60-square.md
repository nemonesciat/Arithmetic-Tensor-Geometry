# The square returns

## The label has worn off

A box holds three real numbers. We are allowed to ask for sums of powers. We get three, four, ten, twenty-eight and eighty-two, starting with the zeroth power. Count each visitor once even at zero.

![Sums of the first five powers for a hidden set of three visitors.](figures/mom60.svg)

| Power | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Total | 3 | 4 | 10 | 28 | 82 |

How far apart are they?

A friend offers to find all three numbers first. We have another proposal. Write the five answers along the slanting lines of a square board so each step to the right or down raises the power by one.

> (3, 4, 10)      (4, 10, 28)      (10, 28, 82)

These are the rows. Take the determinant. If you get thirty-six, leave it on the table. We are going to draw it.

## Two columns meet

Open the box just far enough to see the columns of the evaluation board V. The first column consists of ones. The second holds the addresses. The third holds their squares.

Take the inner product of the second column with itself. We get ten. Take the first with the third. Ten again. A product of powers at one address adds the exponents.

![Three columns meet in pairs. The equal entries on each rising diagonal come from the same exponent sum.](figures/gram60.svg)

| Columns | Ones | Addresses | Squares |
| --- | --- | --- | --- |
| Ones | 3 | 4 | 10 |
| Addresses | 4 | 10 | 28 |
| Squares | 10 | 28 | 82 |

Our board of answers is the Gram board G, the transpose of V multiplied by V. Determinants multiply and a transpose leaves the determinant alone.

> det G = (det V)².

Now we know the product of the three ordinary distances. It is six. The box might as well have been sealed.

## The discriminant

For a monic polynomial with roots x₁ through x_n counted with repetitions, multiply the squares of all pair differences. The result is its discriminant. An empty product is one.

For our box try 0, 1 and 3. Their powers give exactly the reports on page 1204. Their polynomial is

> X(X − 1)(X − 3) = X³ − 4X² + 3X.

![Three gaps one, two and three. Their squared product is thirty-six.](figures/roots60.svg)

With two roots a and b the monic polynomial has middle coefficient −(a + b) and constant ab. Its discriminant is

> (a + b)² − 4ab = (a − b)².

The square root in the quadratic formula was telling us the separation of the two visitors. It even knew when two of them had taken the same seat.

## Without opening the box

Suppose we have only the monic polynomial F. How shall we fill the Gram board? Try our cubic. Every root satisfies x³ = 4x² − 3x. Multiply by successive powers and add over the roots. This supplies every later sum from the first few.

How do we start? Write s_k for the sum of the kth powers. We have s₀ = 3 and s₁ = 4. Square the sum of the roots. The pair products occur twice, and their sum is the coefficient three.

> s₂ = 4² − 2 · 3 = 10.

![Ten and four produce twenty-eight. Twenty-eight and ten produce eighty-two.](figures/rec60.svg)

| Power | Four times | Subtract | Result |
| --- | --- | --- | --- |
| 3 | 4 × 10 | 3 × 4 | 28 |
| 4 | 4 × 28 | 3 × 10 | 82 |

Expansion of our determinant now gives 3 · 36 − 4 · 48 + 10 · 12 = 36. The middle minor is 328 − 280. The last is 112 − 100. We have recovered the entire squared product of gaps without solving the cubic.

## A machine for larger boxes

Write F(X) as a product of its linear factors over the complex numbers. Reverse its coefficients by making

> Q(t) = product of the factors (1 − xt).

The root zero contributes one. Keep the degree n of F separately. Differentiate one factor at a time and divide by Q. Then

> −tQ′(t) / Q(t) = sum of xt / (1 − xt).

On the right each visitor contributes xt + x²t² + x³t³ and so on. Thus the coefficient of t^k is s_k for every positive k.

We need only powers through 2n − 2. Multiply a truncated geometric sum by 1 − xt and the error begins beyond the last power we keep. No question of convergence arises.

Multiply back by Q. Its constant term one lets us solve for each new sum by subtraction. For an integer monic polynomial the sums and the determinant are integers, even if none of the visitors is rational.

## Four shadows of one volume

With three real visitors the determinant of V is one signed volume. What if a fourth visitor helps measure the same three lamps? V now has four rows. The Gram board still has three.

Take addresses 0, 1, 2, 3. Omit each visitor in turn. We get four square boards with ordinary volumes 2, 6, 6 and 2.

![The four triples of visitors and the squared volumes four, thirty-six, thirty-six and four.](figures/omit60.svg)

| Omit | Keep | Volume | Square |
| --- | --- | --- | --- |
| 0 | 1, 2, 3 | 2 | 4 |
| 1 | 0, 2, 3 | 6 | 36 |
| 2 | 0, 1, 3 | 6 | 36 |
| 3 | 0, 1, 2 | 2 | 4 |

The sums of powers are 4, 6, 14, 36 and 98. Use them as on page 1204. The Gram determinant is eighty.

> 80 = 2² + 6² + 6² + 2².

We know this arrangement of squares. The four volumes are the coordinates of a single arrow of minors from Chapter 24. Why must the sum work for every rectangular board?

## Where the mixed products went

### Result 60.1    The sum of squared minors

Let V have n columns and at least n rows. Write r for a row, turned upright when needed. Column j of the Gram board is the sum, over all rows, of r standing upright times its jth entry.

Expand the determinant by choosing one row for each column. Any repeated choice gives two proportional columns. Discard it.

![For rows (a,b) and (c,d), the two choices produce ad and minus bc.](figures/perm60.svg)

| Column one | Column two | Sign | Product |
| --- | --- | --- | --- |
| Row one | Row two | + | ad |
| Row two | Row one | − | bc |

For two rows (a,b) and (c,d) the little sum is ad − bc. Fix a set of n different rows in their original order. Every ordering gives the determinant of that little square board times the sign of the ordering, multiplied by the chosen entries. Add over the orderings. The signed entry products give the very same determinant again.

Each set therefore pays its square. Sum over the sets. This is the Gram case of the Cauchy–Binet formula. It explains the eighty on page 1209 and the single square on page 1205.

## Which product survives?

For real columns, remove the projection onto the preceding columns at each step. These column additions have determinant one on the list of columns. Every maximal minor stays put. The new Gram board is diagonal.

![Each successive perpendicular length supplies one factor in the volume.](figures/feet60.svg)

The product of the perpendicular lengths is therefore the Euclidean norm of the list of maximal minors. A dependent column gives zero on both sides. This is the product we can carry unchanged through a shear.

Moving a visitor generally changes it. Multiplying a column by ten multiplies it by ten. Changing the sign of one column turns all the minors around while their length stays put.

And over the complex numbers? For roots i and −i the discriminant is −4. A squared length cannot do that. The transpose used for the discriminant has no conjugation. A complex Gram board for length needs conjugation and gives four instead.

## Workshop    /    A locked box

### 1    Three ringing answers

A box contains the roots of X³ − 7X + 6. Find the first five sums starting at degree zero and compute the discriminant by a determinant. Check with the roots 1, 2 and −3.

### 2    An invisible repetition

A box of three gives 3, 4, 6, 10, 18. Show that two visitors have met. Supply their addresses.

### 3    A negative square

Use X² + 2X + 5. Compute the discriminant first from the coefficients and then from the Gram calculation without conjugation. What does the squared absolute determinant give?

### 4    Four pins, two lamps

Let the columns be ones and the four numbers 1, 2, 4 and 7. Compute the squared length of the arrow of minors by its six entries and by the Gram board.

## Workshop    /    A longer arrow

### 5    A balance point

For n real numbers show that the sum of squared gaps over unordered pairs is n times the sum of squared distances to their mean. Use problem 4 to test the formula.

### 6    A misleading preservation

Add twice the first column to the second in problem 4. Which of the following survive? The length of the second column, each pair gap, the Gram board, the Gram determinant. Now double just the first column. What happens to the arrow of minors?

### 7    No solution printed    /    A missing power

The first four sums from page 1204 are known and the fifth is lost. Recover it assuming exactly three real visitors. Try removing the third sum instead.

### 8    Investigation    /    When the box lies

Four reported moments after the count are 4, 10, 28 and z. For which real z is the Gram board positive semidefinite? Which of those answers can actually come from three equally weighted visitors?

## Worked solutions    /    A locked box

### 1    Three ringing answers

The sums begin 3, 0, 14. The roots obey x³ = 7x − 6, so the next sums are −18 and 98. Expand along the first row.

> 3(14 · 98 − 324) − 14³ = 400.

The gaps have sizes one, four and five. Their product is twenty.

### 2    An invisible repetition

The rows (3,4,6), (4,6,10), (6,10,18) have consecutive differences (1,2,4) and (2,4,8). The determinant vanishes. The addresses 1, 1, 2 reproduce all five sums.

### 3    A negative square

The ordinary calculation gives 4 − 20 = −16. The first sums are 2, −2 and −6. The determinant gives 2(−6) − 4 = −16. The roots are −1 plus or minus 2i. The absolute gap is four and its square is sixteen.

### 4    Four pins, two lamps

The gaps are 1, 3, 6, 2, 5 and 3. Their squares add to 84. The column sum is fourteen and the sum of squares is seventy.

> 4 · 70 − 14² = 84.

## Worked solutions    /    A longer arrow

### 5    A balance point

Subtract the mean times the first column from the second. Every two-row minor remains the same. The second column is now perpendicular to the first. Their squared lengths are n and the sum of squared deviations. Multiply. In our example the mean is 3.5 and the squared deviations total 21.

### 6    A misleading preservation

The second column becomes 3, 4, 6, 9. Its squared length rises to 142. The off-diagonal reading rises from fourteen to twenty-two. The gaps and Gram determinant survive. Doubling the first column now doubles every minor, so the norm doubles and the Gram determinant quadruples.

## A product with a memory

A list of numbers can be passed to us in three different envelopes. One contains the gaps. One contains sums of powers. The third contains coefficients of a monic polynomial. Each can tell us the same discriminant.

When we added a visitor on page 1209 we kept the number of lamps fixed. There were now several competing volumes. Pythagoras kept them all.

### Notes and sources    /    Classical

For the earlier arrow of minors see Chapters 6 and 24. The coefficient calculation on page 1208 is a form of Newton’s identities. The argument on page 1210 proves the case of Cauchy–Binet used here. All length interpretations on page 1211 assume real columns unless a conjugate is specified.

Put the visitors back in a room with walls at minus one and one. Give us four lamps and four chairs. Where should we put the chairs to make their single volume as large as possible?
