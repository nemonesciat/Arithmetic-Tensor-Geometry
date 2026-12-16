# What can a table of points reveal?

## Where can the sixth point go?

Someone gives you five dots on graph paper. You may place a sixth wherever you like. The challenge is to keep all six on the zero set of a single nonzero polynomial of total degree at most two.

![Five points at negative two, four through two, four. Two choices for the sixth point are (3,9) and (3,8).](figures/sixthdot.svg)

The first five are (−2, 4), (−1, 1), (0, 0), (1, 1) and (2, 4). You probably see a pattern. The choice (3, 9) continues it. What if we choose (3, 8)?

You may be tempted to say that the last dot is wrong because three squared is nine. But the rules let us change the equation. Perhaps a tilted ellipse, two crossing lines or some other quadratic could rescue the point.

### The question behind the picture

Can we rule out every other equation of the allowed degree in one calculation? We will do this twice. First we will find the weights that work. Then we will make a determinant tell us exactly where the sixth dot can go.

For this experiment every plotted coordinate is rational. We will begin with rational weights. On page 162 we will see why that qualification matters.

## Give every point the same six questions

Return to the tensor square of (1, x, y) on page 116. After collecting repeated entries, our list is

> (1, x, y, x², xy, y²).

Make one row for each point. Use (3, 8) for the moment. Cover the last row with a piece of paper while you read the first five.

![The six columns are the constant, x, y, x squared, xy and y squared, evaluated at five fixed points and the candidate (3,8).](figures/sixreadings.svg)

Try the first row by hand. In particular, xy is −8 because the two inputs have opposite signs. Now look down the columns. Which two agree until you uncover the last row?

The y and x² columns agree on the first five points. Subtracting the third column from the fourth amounts to giving the columns weights

> (0, 0, −1, 1, 0, 0).

The first five answers are zero. The last is 1. We have found an equation and seen it fail. We still owe an argument that no different choice of weights can save all six points.

## The weights are the unknowns

Call our evaluation table M. Give its six columns weights a, b, c, d, e and f. At a point (x, y) the weighted sum of its row is

> a + bx + cy + dx² + exy + fy².

Call this polynomial P. If we stack the weights in a column w, the matrix product Mw lists the readings of P at all our points. For example, the row at (0, 0) reads just a. So a must be zero if P vanishes there.

### A dictionary for the rest of the chapter

![One row gives a point, one column gives a monomial, a vector of weights gives a polynomial, and the product gives its readings.](figures/evalkey.svg)

The set of all w with Mw = 0 is called the kernel, or null space, of M. It always includes the all-zero vector. Our challenge is to find another vector in it.

A nonzero vector here really does give a nonzero polynomial. Each monomial occurs only once. If we had kept both copies of xy from the tensor square, their difference would have fooled us exactly as on page 114.

## Rank counts the freedom left

Suppose we have six columns. Pick as many independent ones as possible. In the picture we put them first. Their number is the rank r. Every remaining column must be a combination of the chosen ones. Otherwise we could have picked one more.

Give the remaining columns any weights you like. Their weighted sum is a combination of the chosen columns too. We can cancel it by putting the opposite combination on the chosen columns. That choice is unique, because the chosen columns are independent.

![Six positions split into five independent columns and one free weight. A second example has four independent columns and two free weights.](figures/rankfreedom.svg)

So each of the 6 − r remaining columns gives one free weight in a solution of Mw = 0. This is the rank–nullity theorem in our setting. Nullity is the number of independent directions in the kernel.

The weights marked “Fixed” are determined once you choose the free ones.

### Read the answer before solving

Rank six leaves no freedom. Rank five leaves one free weight, so every nonzero solution is a multiple of a single recipe. Rank four leaves two free weights.

The same reasoning works with any number of columns. Five rows alone can never give six independent columns. The interesting question for our first five points is whether they give as many as five.

## Whose weights are allowed?

Our entries are rational. Finding the rank by elimination involves swapping rows, multiplying a row by a nonzero number, and adding multiples of one row to another. With rational entries we can use rational numbers throughout. The same steps work over the reals, and the same nonzero pivots survive.

A pivot is the nonzero entry we use to clear the other entries in its column. Finishing the elimination identifies the independent columns. We therefore get the same rank over the rationals and over the reals for this table.

### Now change one entry

Take the single row (1, √2). With real weights it has an immediate cancellation.

> (−√2) × 1 + 1 × √2 = 0.

With rational weights the only cancellation is the trivial one, as we proved on page 111. The entries of this row are real, and requiring rational weights changes the question.

### A warning about our own experiment

A numerical rank calculation on decimal approximations to π and e cannot certify their algebraic independence. Rounding changes the inputs. Also, a fixed degree tests only a finite list of powers. The proof in Chapter 10 had to cope with every degree and with the exact numbers.

## Why five points pin down the rule

Return to the first five rows. Every one has y = x². Suppose our general quadratic P vanishes on them. Substitute x² for y throughout P. We get a polynomial in one variable.

> a + bx + (c + d)x² + ex³ + fx⁴.

The mixed term xy has become x³. The term y² has become x⁴. Our five different x values are all roots.

![Five distinct input marks from negative two to two. A nonzero polynomial of degree at most four cannot have all five roots.](figures/fiveroots.svg)

By page 131 a nonzero polynomial of degree at most four cannot have five distinct roots. The substituted polynomial must be identically zero. Its coefficients must all vanish.

> a = b = e = f = 0       and       c + d = 0.

So P is exactly d times (x² − y). The free choice is d. By page 161 the rank is five.

### Uncover the sixth row

At (3, 8) the reading is d times (9 − 8), which is d. Requiring zero forces d = 0. Rank has risen to six. At (3, 9) every d still works. Rank stays five.

Now we know why changing the equation could never rescue (3, 8).

## Let the last point move

Give the last point coordinates (s, t). Write D(s, t) for the determinant of the six-row table. Replace the fourth column by itself minus the third. Page 66 tells us this preserves the determinant.

![After the subtraction the fourth column is zero in its first five entries and s squared minus t in its last entry.](figures/lastcolumn.svg)

The only surviving entry of that column is s² − t. Move the column to the far right by two swaps. Each reverses the sign, so the two together leave it alone.

The last column now points entirely in the sixth direction. Its signed height is s² − t. The base consists of the first five rows with that column removed. This is the same base-times-height calculation we used on page 119.

### What is the base?

On the first five points the remaining columns read 1, x, x², x³ and x⁴. Write V for this five-by-five table of powers. We have

> D(s, t) = (s² − t) det V.

We already know det V is nonzero, because a polynomial of degree at most four cannot vanish at all five inputs unless all its coefficients vanish. Can we find the number?

## A determinant we can count

Our inputs are −2, −1, 0, 1 and 2. Write z = x + 2. The new inputs are 0, 1, 2, 3 and 4. Instead of using the powers of x, use the following five polynomials.

> 1,    z,    z(z − 1),    z(z − 1)(z − 2),    z(z − 1)(z − 2)(z − 3).

Each has leading coefficient 1 in x. Its column is the corresponding power of x plus a combination of earlier powers. Make the changes from the last column backward, so the earlier powers are still available. These additions leave the determinant unchanged.

![A triangular table with diagonal entries 1, 1, 2, 6 and 24. Every entry above the diagonal is zero.](figures/fallingtable.svg)

At z = 2, for instance, every product with three or more factors contains a zero. That explains the staircase. Expanding along the first row repeatedly gives the product of the diagonal entries.

> det V = 1 × 1 × 2 × 6 × 24 = 288.

Our moving determinant is therefore 288(s² − t). A six-by-six calculation has drawn the very curve we were looking for.

## The primes hidden in 288

Put the last dot back at (3, 8). Our determinant is 288. We can now ask a question from page 9. Which primes make this full-rank table lose rank?

> 288 = 2⁵ × 3².

Only 2 and 3 divide the determinant. Look at what happens to the first five x values when we work with remainders.

![Modulo two the five inputs become 0, 1, 0, 1, 0. Modulo three they become 1, 2, 0, 1, 2.](figures/residuefive.svg)

Two equal x labels among the first five give two identical rows, since y there is x². The collapse is visible before we take the determinant.

### An equation that appears only after reduction

Modulo 2 every possible input x has x² = x. So the polynomial x² − x gives a zero reading at every row, including the last. Its coefficients are nonzero as a list modulo 2.

Over the rationals, this same polynomial fails already at x = 2. Its reading there is 2. The table has acquired an extra relation by changing the arithmetic.

This is another reason to name the allowed numbers before announcing a rank. Even a perfectly exact calculation can answer a different question.

## How does rank begin to change?

Stand at the sixth point (3, 9). Here the determinant is zero. Move right by h and up by k. These letters can be negative. Substitution gives an exact formula.

> D(3 + h, 9 + k) = 288(6h − k + h²).

The terms 6h − k are linear in the move. The term h² is quadratic. If we halve both components, the linear part halves and the quadratic part drops to a quarter.

![At the point (3,9), a horizontal move has first order coefficient 1728 and a vertical move has coefficient minus 288.](figures/localread.svg)

The two coefficients 1728 and −288 are the partial derivatives of D at (3, 9). You can recover them by applying the pencil rule on page 148 to 288(s² − t), once for each variable. Together they form the gradient.

### Which direction is quiet?

The linear part is the dot product of the gradient with (h, k). It vanishes exactly when k = 6h. This direction is perpendicular to the gradient.

On page 37 we chose weights to detect a three-way rule. Here the determinant itself has supplied the weights for a local test. Does passing it keep the determinant zero?

## The tangent misses by a square

Take h = 0.1. The quiet direction tells us to take k = 0.6. Our point becomes (3.1, 9.6). But 3.1 squared is 9.61.

![Subtracting the linear rise of 6h levels the tangent line. After a horizontal move h their vertical separation is h squared.](figures/tangentgap.svg)

The picture subtracts the same rise 6h from both heights so we can see the gap. On the tangent line, k = 6h, so the determinant becomes 288h². At our chosen step that is 2.88. At half the step it is 0.72. It approaches zero rapidly, yet every nonzero step on that line gives rank six.

To keep rank five, we must follow the actual curve. Choose k = 6h + h². Then the determinant stays exactly zero.

### What did the derivative preserve?

The derivative told us which straight move cancels the first-order change. The exact equation supplied the correction needed for a finite move.

Rank itself jumps from five to six. There is no intermediate rank of five and a half. We studied the smooth change in the determinant because it lets us see how that jump happens.

## Two readings make a matrix

Keep the first coordinate s and use the vertical displacement from the parabola as our second coordinate. Call the resulting map F.

> F(s, t) = (s, t − s²).

Every point of the parabola goes to the horizontal axis. The second output is the negative of our determinant divided by 288.

At (3, 9) the input change (h, k) produces the exact output change (h, k − 6h − h²). Keep the terms that are linear in h and k, one row for each output.

![The Jacobian has first row 1, 0 and second row minus 6, 1. Multiplying by the input arrow gives h and k minus six h.](figures/jacrows.svg)

This matrix of partial derivatives is the Jacobian matrix. Its first column tells us the linear response to a horizontal move. Its second column does the same for a vertical move.

### Two determinants in the same picture

The six-by-six evaluation determinant at (3, 9) is zero. The two-by-two Jacobian determinant is 1.

The first asks whether a quadratic fits six points. The second measures the signed area factor of the local linear map. Both answers can hold at the very same point.

## Does a little square keep its area?

At any starting point (s, t), the linear part of the change under F is (h, k − 2sh). Its matrix has rows (1, 0) and (−2s, 1). Its determinant is always 1.

Picture a tiny square. The linear map sends its vertical side straight up and tilts its horizontal side. The resulting parallelogram has the same base and perpendicular height if we use the vertical side as the base.

![A unit square and its image under the linear shear at s equal to one half. The vertical side stays fixed, with the same horizontal separation.](figures/areashear.svg)

At s = 1/2 the arrow (1, 0) becomes (1, −1) under the linear map. Its squared length doubles. Preserving area leaves plenty of room to change lengths.

### Can we undo the whole transformation?

In this example we can check directly. If the outputs are (u, v), the inputs must be (u, v + u²). Substitute them back to verify both coordinates.

The determinant calculation describes the local linear map. The explicit inverse settles the global question for this particular F. Keeping those two arguments separate will matter when we meet less cooperative maps.

## Why the choice of columns matters

Apply F to all six points with the last one at (3, 8). The first five land on the horizontal axis. The last lands at (3, −1). Can a quadratic now vanish at all six?

![Five transformed points on the horizontal axis and the last point on the parallel line of height negative one.](figures/twolines.svg)

Yes. The two lines together are described by v(v + 1) = 0. So our new quadratic table has rank below six. Yet the transformation is reversible and its Jacobian determinant is 1 everywhere.

### Follow the equation back

Replace v by t − s². The old coordinates then satisfy

> (t − s²)(t − s² + 1) = 0

at all six original points. Expanding gives a term s⁴. The earlier table stopped at degree two. It had no column for that term.

An invertible polynomial change with polynomial inverse preserves the existence of some polynomial relation when all degrees are allowed, by the substitution argument on page 152. It can change which degree first reveals a relation. A bound on degree is part of the question.

## What does a spectrum remember?

A square matrix can send a nonzero arrow to a multiple of itself. The multiplier is an eigenvalue. The spectrum of a matrix consists of its eigenvalues, allowing complex numbers when necessary.

Try two diagonal matrices. Their actions on the horizontal and vertical unit arrows tell us the eigenvalues immediately.

![The identity and the diagonal matrix with entries two and one half have determinant one but different eigenvalues.](figures/samesize.svg)

Both preserve area. Their eigenvalues differ. So a determinant of 1 cannot by itself guarantee an unchanged spectrum.

### A comparison with shared indices

The asymptotic spectrum of tensors uses the word spectrum in a different sense. Here we consider a family of numerical measurements. Each respects the allowed direction of conversion. If one tensor can be converted to another in both directions, a measurement that cannot increase either way must agree on them.

[14] OpenAI, “Euclidean geometry in the asymptotic spectrum of tensors,” November 24, 2026 preprint. The authors describe the price of a shared bit at three sites as half their triangle’s perimeter. Compare Chapter 4.

For that price, rotating the sites preserves the three distances and hence the price. The calculation uses geometry. It makes no assertion that a Jacobian preserves a list of tensor eigenvalues.

## Workshop • choose the measurement

### 1   Detect the last point

Use the first five points from page 158. Put the last dot at (−3, 10). Find the evaluation determinant and rank. Which vertical move restores rank five?

### 2   A quiet move

Start the last point at (−1, 1). It coincides with an earlier point. Expand D(−1 + h, 1 + k). Find a direction that cancels the first-order change. What extra vertical adjustment keeps the determinant zero?

### 3   Count the missing directions

For the six transformed points on page 171, use columns 1, u, v, u², uv and v². Find the exact rank. The first five rows have v = 0. What can the last row add? Find two independent polynomials of degree at most two that vanish on all six.

### 4   Choose the coordinates

Replace F by the linear change (s, t) going to (s, t − 6s). Can this change the rank of the quadratic table? Try substituting in both directions and keeping track of total degree.

### 5   A measurement with no warning

Replace D by its square. It has exactly the same zeros over the reals. What becomes of the first-order test at (3, 9)?

## Solutions • the last dot

### 1   Keep the sign

At (−3, 10) the determinant is 288 times (9 − 10), or −288. It is nonzero, so the rank is six. Move down by 1 to (−3, 9). The determinant vanishes, and the first five rows already have rank five. Thus the new rank is exactly five.

A negative sign changes the orientation recorded by the determinant. It does not cost a direction of independence.

### 2   Start at a repeated point

Expanding the square gives

> D(−1 + h, 1 + k) = 288(−2h − k + h²).

The linear part vanishes if k = −2h. The exact correction is again to add h², giving k = −2h + h². At h = 1 the tangent prediction takes us to (0, −1). The correction brings us to (0, 0), another point already in the list.

The repeated row is harmless for the argument. The first five rows never moved. The sixth row can add at most one direction.

## Solutions • count the columns

### 3   Exactly two free weights

On the first five rows only the columns 1, u and u² survive. These three are independent because a nonzero polynomial of degree at most two cannot vanish at five distinct inputs. The first five rows have rank three.

The last row has v = −1. Every combination of the earlier rows has zero in that position. The last row adds one direction, giving rank four. Six columns leave two free weights.

Two vanishing polynomials are

> v(v + 1)       and       v(u − 3).

The first contains v² and the second contains uv. Neither of those terms occurs in the other polynomial, so they are independent.

### 4   A linear change

The inverse takes (u, v) to (u, v + 6u). Neither substitution raises total degree because each letter becomes a linear expression. Substitution gives a reversible linear correspondence between the two spaces of vanishing quadratics, including all lower degrees.

Their numbers of free weights agree. Both tables have six columns, so their ranks agree. For the original six points with the last at (3, 8), the rank remains six.

## Solutions • when the gradient is silent

### 5   Squaring the detector

At the point (3, 9) the new reading after a move is

> 288² (6h − k + h²)².

Every term has degree at least two in the changes h and k. There is no linear part. Both partial derivatives are zero. Every direction now passes the first-order test.

Yet the zero set is still precisely the same parabola. Try moving straight up by k. The original reading becomes −288k. Its square becomes 288²k². Both are nonzero whenever k is nonzero.

### Which measurement would you keep?

If the question is only whether the six points fit a quadratic, either reading works. If we want the tangent direction from the first derivatives, the original determinant tells us more.

Recall the Gram determinant from Chapter 5. For a square real matrix M the determinant of its Gram matrix is the square of det M. We have just seen a price of that squaring beyond the loss of the sign.

### A question to carry forward

Six columns made a convenient puzzle. In arithmetic we may have thousands of possible columns and far fewer points. A nonzero relation then comes for free. Can we insist that its integer coefficients be small?
