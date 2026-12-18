# Interlude

## How large is a hypotenuse?

Stand a stick of length one on the table. Tie a thread to its tip. Pull the other end along the table until it is x units from the foot. If the hand travels another inch, how much thread must slip through the fingers?

![A horizontal displacement has a smaller projection along the thread. The vertical stick has unit length.](figures/string81.svg)

The length is L = √(1 + x²). Differentiate its square first.

> 2L L′ = 2x,     L′ = x/L.

The hand moves horizontally. Only the part of its motion along the thread pays out thread to first order. At the foot we can move a little for almost nothing. Far away we must give up nearly the whole inch.

Let x be three. The thread costs √10 and the rate is 3/√10. Now give the hand a second direction along the table. Can it move at full speed and pay nothing at that instant?

And if we replace the hand by a whole rectangular board, how many threads have we tied?


## A single thread through every entry

Make one long arrow T of all the entries of a real tensor. Give it one new perpendicular coordinate, with value one. Write L(T) for the length of (1,T). Let B be the velocity of the entries. In the square of L(T + tB) the coefficient of t is twice the sum of the entrywise products.

> D L(T)[B] = (T · B)/L(T).

Test each coordinate separately. The list of answers is the gradient Y = T/L(T). Its length is less than one. A velocity perpendicular to T gives zero, even when many individual entries are changing.

![At three and four the radial velocity has rate five over root twenty-six. The tangent velocity has rate zero.](figures/tangent81.svg)

| T | Unit velocity | Dot product | Rate |
| --- | --- | --- | --- |
| (3,4) | (0.6,0.8) | 5 | 5/√26 |
| (3,4) | (−0.8,0.6) | 0 | 0 |

### Can we recover the hand?

The missing coordinate of the unit thread is positive. Its square must be 1 − ‖Y‖². Divide the observed part by the missing part.

> T = Y / √(1 − ‖Y‖²).

The complete list of slopes remembers every entry. Near the rim a small error in a slope can be expensive. Keep that division in mind when we reach the next chapter.


## Give every direction its own thread

Choose a cut of the tensor. Call its real matrix A. Lay a unit arrow x on the input floor. Above its tip erect the output Ax in a perpendicular room. The slanted arrow joining the origin to that point is (x,Ax).

> ‖(x,Ax)‖² = x^(T)(I + A^(T)A)x.

Instead of drawing the whole graph we can work on the floor. The positive square root R of I + A^(T)A gives exactly the same length ‖Rx‖. In the right singular directions of Chapter 81 the lengths are √(1 + σ_j²), including one for each unused input direction.

![For the two axes the rises are three and four. The sloping lengths are root ten and root seventeen.](figures/graph81.svg)

Take a diagonal board with entries three and four. We have two perpendicular slanting arrows. Together they enclose an area √10 times √17. The single thread through all the entries cost only √26.

> 170 − 26 = 144.

Cover the two unit legs in the drawing. What familiar square might account for all 144 missing units?


## Where the old area went

Stack I above A. Call the resulting tall board G. Its columns are the slanting arrows. Their volume V is the square root of the Gram determinant.

> V(A)² = det(G^(T)G) = det(I + A^(T)A).

By Cauchy–Binet we may instead add the squares of every full column minor of G. Select k rows downstairs. The identity rows we kept upstairs use up all but k columns. Expand along those ones. The k unused columns and k chosen rows give precisely one minor of A, up to sign.

Choose any square minor of A. Its columns tell us exactly which identity rows to leave out. We have counted it once. Choosing nothing downstairs contributes the one.

![The empty minor, entries and area supply three layers of the squared graph volume.](figures/layers81.svg)

| Order | Pieces on the diagonal board | Sum of squares |
| --- | --- | --- |
| 0 | 1 | 1 |
| 1 | 3, 0, 0, 4 | 25 |
| 2 | 12 | 144 |

For rows (a,b) and (c,d) we have found

> V² = 1 + a² + b² + c² + d² + (ad − bc)².

Our first thread stopped at order one. The new hypotenuse carries all orders of area that survive the cut. If the board has rank one, how much of the difference remains?


## Which length are we differentiating?

Slide the entries at velocity B. Differentiate R² = I + A^(T)A, writing X for the velocity of R.

> RX + XR = A^(T)B + B^(T)A.

In a fixed orthonormal basis diagonalizing R at this instant, divide entry ij of the right side by r_i + r_j, the sum of two positive diagonal entries. This uniquely solves the equation. The linear map on symmetric matrices is invertible, so the implicit function theorem justifies differentiating the positive root locally.

Change only the upper right entry of our diagonal board at unit speed. The off-diagonal entries on the right are both three. Both corresponding velocities are 3/(√10 + √17). Dividing on the left by 2R would give two different answers.

### What does the volume feel?

Write M = I + A^(T)A. Factor M from M + tC. In det(I + tM^(−1)C) the linear term comes from choosing just one diagonal change. Its coefficient is the trace of M^(−1)C.

Use C = A^(T)B + B^(T)A. The two trace contributions agree by transposition and cyclic exchange. The square root cancels the two. Under the entrywise inner product we get

> gradient of V = V A(I + A^(T)A)^(−1).

The off-diagonal slide just moved the square root. It leaves the volume stationary to first order. Check the expansion on the previous page.


## What order does the slope measure?

Write c_k for the sum of squares at order k, including c_(0) = 1. Stretch the board by t > 0. Every entry of a k-rowed determinant receives t, so every product in it receives t^k.

> V(tA)² = Σ_k c_k t^(2k).

Give each layer its share p_k of this total. Double the magnification. An area now contributes sixteen times its old square, an entry only four times. As in Chapter 77, a crowd of terms has acquired a center of gravity.

![The shares of orders zero, one and two at three magnifications. The order two share grows fastest.](figures/scale81.svg)

Differentiate with respect to log t, which means apply t times the ordinary derivative. The two in 2k cancels the half from taking the logarithm of a square root.

> d log V(tA) / d log t = Σ_k k p_k = μ.

At t = 1 our board gives (25 + 288)/170. Although no minor has order 313/170, this is the order measured by the moving thread.


## A second derivative we have met before

Differentiate each share as a quotient. The numerator has relative rate 2k and the common denominator has relative rate 2μ. So the share changes at rate 2(k − μ)p_k. Multiply by k and add.

> dμ / d log t = 2(Σ_k k² p_k − μ²).

Twice the variance. Spread the orders apart and the mean can move rapidly. Leave only one order and the slope stays put. For our example the second moment is (25 + 576)/170. The variance is 601/170 − (313/170)².

### Where is the angle?

Compute the very same derivative from the product of the slanting lengths. Each singular direction contributes

> (tσ_j)² / (1 + (tσ_j)²) = sin² θ_j,

where θ_j is its angle above the floor. For our board 9/10 + 16/17 gives 313/170 again. On a single line the contribution is the square of the rate at which thread slipped through our fingers.

Let t tend to zero. The empty minor wins. Let t grow without bound. The last nonzero order wins. A continuous measurement has taken us all the way from zero to the rank of the cut.


## Two cuts of one object

Put a one at 000 and another at 110. Leave the other six places dark. Stand first at the last switch. Then stand at the first. Predict the graph volumes before doing any multiplication.

![The same two lamps occupy one row at one cut and two perpendicular rows at the other.](figures/cuts81.svg)

| Rows indexed by | Row for zero | Row for one |
| --- | --- | --- |
| Last switch | 1 0 0 1 | 0 0 0 0 |
| First switch | 1 0 0 0 | 0 0 1 0 |

### Try the two measurements

What does the single thread cost? Which cut has a nonzero area? At scale one which cut gives the larger mean order? Could turning the paper separately at each switch remove the difference?

### Worked solutions

Both lists have squared length two. The single thread costs √3. At the last switch all areas vanish, giving V² = 3. At the first switch one area has square one, giving V² = 4. The two means are 2/3 and (2 + 2)/4 = 1. Separate orthogonal turns preserve the singular values on each cut, so the difference survives.

### Notes and sources    /    Classical

These are classical graph volume and Gram determinant calculations. The equation for the square root is a Sylvester equation. The sum of squared sines is the squared chordal distance between the graph and the input plane in the convention that counts each principal angle once.

What happens to a small error when the return journey is allowed to stretch?
