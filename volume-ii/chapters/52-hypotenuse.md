# Where did the hypotenuse go?

## Two steps up, one across

Can a right triangle have two nonzero legs and a hypotenuse of length zero?

Draw one with legs one and two. Leave the hypotenuse unmarked. Instead, build a square on it.

![The diagonal from the origin to (1, 2) is one side of a tilted square on the unit lattice.](figures/tilt52.svg)

How much paper did we use for the square? The enclosing square costs nine little squares. Four triangles take one apiece. We have five left.

Take the drawing to the inspector at five. The legs earn readings one and two. The square on the hypotenuse earns zero.

Before we decide what has disappeared, ask the inspector for the two ends of the hypotenuse. Are they the same point?

## The arrow is still there

Our ends are (0, 0) and (1, 2). They disagree in both places. Even after reduction modulo five we can tell which way to go to get from one to the other.

Write Q(x, y) = x² + y². On the real plane we have been doing two things in such quick succession that we hardly notice the second.

![Squaring and adding gives five over the integers and zero at five. The arrow stays nonzero.](figures/read52.svg)

First we compute Q. Then we infer from a zero answer that both coordinates vanish. In the real argument each square is nonnegative. Neither can pay for the other.

At five the square of two is four, and four is also minus one. The two squares pay for each other exactly.

A nonzero arrow on which a quadratic form reads zero is called isotropic. We have found one. We have yet to find an ordinary distance that puts distinct points zero units apart. The rules for a distance forbid it.

## Did Pythagoras fail?

Call the horizontal step u = (1, 0) and the vertical step v = (0, 2). The dot product is zero. Expand the square just as we did when we first turned a pair of axes.

> Q(u + v) = Q(u) + 2(u · v) + Q(v).

The middle term vanishes. We get one plus four. Pythagoras has delivered precisely the answer that bothered us.

![The three vertices are distinct. The two legs have zero dot product. The diagonal has zero dot product with itself.](figures/legs52.svg)

Try one more dot product. Let w = u + v. At five we have w · w = 0. The diagonal is perpendicular to itself in the sense of this dot product.

Does that make w perpendicular to every arrow? Test it against u.

## Turn the diagonal

A quarter turn takes (x, y) to (-y, x). Call the turn J. Apply it to our diagonal and reduce the result at five.

> J(1, 2) = (-2, 1) = (3, 1).

That last arrow is three times (1, 2). We have turned the arrow through a quarter turn and landed on its own line.

![The four nonzero multiples of (1, 2) on the five by five residue board, in the order visited by the quarter turn.](figures/cycle52.svg)

Apply the turn once more. Three times three gives four. We have reached the negative of the starting arrow, just as we should.

We can now answer a question we did not ask about our paper square. Do the two sides issuing from the origin still span a plane? Both survived. Together they span only a line.

## Every point on that line

Start with the four multiples we just visited. All give zero, since multiplying an arrow by t multiplies Q by t². Are there any more?

![All zeros of x squared plus y squared on the boards at three and five. The origin is marked separately.](figures/zeros52.svg)

If x is zero then y² is zero, so y is zero too. Otherwise divide both coordinates by x. Our question reduces to finding a slope m with

> 1 + m² = 0.

At five both 2 and -2 work. Their lines share only the origin. This accounts for nine dots. There can be no third slope, since m² - 4 factors as (m - 2)(m + 2).

At three the only squares are zero and one. There the origin stands alone. We met that lonely dot on [page 1038 (Chapter 50)](50-grid.md). It kept us from buying a square of area 105.

## Which primes let the square fold?

Try seven, thirteen and seventeen. We need only square the residues up to the halfway mark. The others repeat the same answers in reverse order.

![Odd primes through seventeen and the slopes that solve the equation.](figures/primes52.svg)

### Result 52.1    Four divides p - 1 if minus one is a square

Suppose m² = -1 at an odd prime p. Pick any nonzero residue a. Multiply by m until we return.

> a,      ma,      -a,      -ma,      a.

The first four are distinct. An earlier return would require m to be one, m² to be one, or m³ to be one. The last, together with m⁴ = 1, would also give m = 1.

These little circuits partition the nonzero residues. Starting at any member gives the same circuit. Thus four divides p - 1.

Could all the places be available for circuits and yet no suitable multiplier turn up?

## Find the turn without guessing

Multiply every nonzero residue modulo p. Pair each with its reciprocal. All the pairs give one. A residue left to pair with itself satisfies a² = 1, so it is one or minus one. Their product is minus one.

Now arrange the very same factors in pairs a and -a.

![At thirteen the six opposite pairs give six minus signs and the square of the product from one through six.](figures/pair52.svg)

Let h = (p - 1)/2. We have proved

> -1 = (-1)^h (1 · 2 · ... · h)².

If four divides p - 1, then h is even. The product of the first h residues is the square root of minus one we wanted.

At thirteen the product is 720. Divide by thirteen and the remainder is five. Check that 25 leaves minus one.

We asked where a square could fold. The answer came from counting the steps of a turn and then pairing the factors of a product in two different ways.

## Put the sides into a board

Write our arrow down the first column. Write its quarter turn down the second. Let x and y vary again.

![Two fixed boards, the identity and the quarter turn, supply the columns of the mixture.](figures/pencil52.svg)

Call the fixed boards I and J. Every board in our family has the form xI + yJ. Its signed area is

> det(xI + yJ) = x² + y².

Over the reals this is the square of the length of the first column. At five it tells us exactly when two columns fall on one line.

Look again at the two fixed boards. Put I in the front and J in the back. We have made a two by two by two tensor with four lit lamps. Which tensor did we make?

## Ask it to do a multiplication

Feed a column (a, b) into the moving board. Read off the two outputs.

> s = xa - yb,      t = xb + ya.

Recognize the rule? Multiply x + iy by a + ib and collect the ordinary part and the coefficient of i. All we used was i² = -1.

![The four products feed the two output lamps with one minus sign.](figures/products52.svg)

We can use the two displayed formulas in any field. At five we should keep both output slots. Simply putting i = 2 gives us s + 2t, which is only one reading of the pair.

The obvious recipe costs four multiplications. We count a product of a linear expression in x, y with one in a, b. Adding, subtracting and multiplying by fixed field elements are free.

Can we save a multiplication before we ask which prime we are using?

## A product with two guests

Pay for xa and yb. We need the other two products only as a sum. Invite them into the same multiplication.

> (x + y)(a + b) = xa + xb + ya + yb.

Subtract the two products already paid for. We have t. Their difference gives s.

![A three-product recipe, with the coefficients used to produce each output.](figures/three52.svg)

Try x = 1, y = 2, a = 3 and b = 4. The three products are 3, 8 and 21. The outputs are -5 and 10.

At five both outputs vanish. Neither input pair vanishes. Our zero on the hypotenuse has come back as a multiplication in which two nonzero inputs give zero.

Can we use that apparent failure to save another product?

## Listen from the other side

At five we tried replacing i by two. We have a second choice. Replace it by minus two as well.

> P = (x + 2y)(a + 2b),

> R = (x - 2y)(a - 2b).

Expand. The coefficient of yb is four in both products. Four is minus one. So P = s + 2t and R = s - 2t.

![The two evaluations separate the pair. Inverses of two and four recover the original outputs.](figures/two52.svg)

Add the readings to get 2s. Subtract them to get 4t. Both divisors are available at five. We have the entire answer for two multiplications.

Try the inputs on the last page. One factor of P vanishes. A different factor of R vanishes. Can you find them?

## Why could three not do the same?

The failure to find two slopes at three rules out the recipe we just used. A cleverer recipe might conceivably have nothing to do with slopes.

Give it every freedom our rules allow. Write the first payment as

> (rx + ky)(ua + vb).

The two outputs can use any fixed multiples of that payment. With x and y held still, what can this single payment do to the column (a, b)?

![One scalar paid to two output slots can only produce multiples of a fixed column.](figures/one52.svg)

Whatever the input column, the contribution lies on one fixed line or is zero.

Now set (x, y) = (k, -r). We have switched off the whole first payment. We may assume r and k are not both zero, since otherwise we were paying for nothing.

If there were only two payments, the one left would have to do the entire job. What would that say about the determinant of the moving board?

## What one payment cannot buy

At three our chosen pair is nonzero. Every such pair gives a board of nonzero determinant. As the input column varies, its outputs fill the whole plane. One surviving payment cannot do that.

We have proved that three multiplications are necessary at three. The same argument works over the reals.

![The number of singular directions and the exact product count over the reals and three odd prime fields.](figures/rank52.svg)

At an odd prime with a square root m of minus one, replace two by m in the recipe on page 1086. Recover the outputs by dividing the sum by two and the difference by 2m. One product never suffices, since (x, y) = (1, 0) gives the identity.

The least number of payments is the tensor rank of this bilinear map. Each payment uses one linear form on each input and one fixed output column. Those are the three factors of a simple tensor.

## What does the discriminant see?

The determinant polynomial has coefficients 1, 0, 1. Its discriminant is -4. At three the reading is two. At five it is one.

Both are nonzero. Had we installed only a window that lights up when the discriminant vanishes, we would have missed the difference in price.

![At three and five the readings are both nonzero. Only one is a square.](figures/window52.svg)

Dividing -4 by the nonzero square four recovers -1. At an odd prime the discriminant is a square precisely when our two slopes are available.

Recall [page 682 (Chapter 32)](32-polynomials.md). Invertible changes in the three slots multiply the discriminant by a nonzero square. A square stays a square. A nonsquare cannot become a square, since we could divide back.

The sign that distinguished two real examples has given way to a question we can ask even where there is no ordering of the field.

## The missing direction

For a general pair of boards the determinant may be

> F(x, y) = Ax² + Bxy + Cy².

We have been dividing by x. Try that on the old diagonal board with entries x and y. Its determinant is xy. Setting x = 1 produces just one root. Where is the second?

![Representatives of the six directions at five. The vertical direction has no finite slope.](figures/directions52.svg)

Two nonzero pairs represent the same direction when one is a nonzero multiple of the other. We can use (1, m) for every direction except (0, 1). For xy the missing direction is itself a zero.

The collection of directions is called the projective line. We have already been working on it every time we counted a whole line of dots as one choice of mixture.

## How to count without losing a root

Work over a field where two is nonzero. Suppose C is nonzero. The vertical direction fails the test, and completing the square gives

> 4C F(1, m) = (2Cm + B)² - Δ,

> Δ = B² - 4AC.

As m varies, 2Cm + B visits every field element exactly once. A nonzero square gives two directions. A nonsquare gives none. Zero gives one, counted twice.

![Numbers of distinct zero directions of a nonzero binary quadratic in odd characteristic.](figures/count52.svg)

When C is zero we have F = x(Ax + By). If B is nonzero the two factors give distinct directions and Δ = B². If B is zero and A is nonzero we have the vertical direction twice.

If all three coefficients vanish, every mixture is singular. Keep that case out of the table.

## Two has been waiting

At two the diagonal (1, 1) gives zero. We have a singular direction. Try to use it to buy the two-product recipe.

> x² + y² = (x + y)².

The two readings agree before we begin. There is no second direction to listen from.

![Three nonzero settings at two and the ranks of the corresponding boards.](figures/last52.svg)

Suppose two payments worked. Their first input forms must be independent. Otherwise both vanish at the same nonzero setting, yet no nonzero setting gives the zero board. Look at the first column.

Independent forms have distinct kernel lines. Killing either payment leaves at most one, so both lines must give singular boards. We have only one such line. The price is three again.

We found a zero on the hypotenuse and still could not save the multiplication. What mattered was having two different ways to make the area vanish.

## Workshop    /    Turn the arrow

### 1    A companion at five

List the four nonzero arrows on the second zero line at five. Find the multiplier by which J acts on that line. Is it the same multiplier as on page 1079?

### 2    Perpendicular to what?

At five let w = (1, 2). Find every arrow perpendicular to w. Then find a vector perpendicular to every arrow. Explain why the two questions have different answers.

### 3    A square at seventeen

Use opposite pairs as on page 1082 to obtain a root of minus one at seventeen. Find both zero directions and count all the zeros of Q, including the origin.

### 4    The prime follows the pencil

Let p be an odd prime leaving three on division by four. Show that if p divides the integer x² + y², then p² divides it. Use this to rule out a square of area 77 with integer vertices.

## Workshop    /    Count the products

### 5    Two silent outputs

At five take the inputs on page 1085. Locate the zero factor in each product on page 1086. Now keep the first input and change the second to (1, 0). Recover both outputs from the two payments.

### 6    Two prices at thirteen

At thirteen write a two-product recipe using the root found on page 1082. Give the exact multipliers for recovering s and t. How many multiplications would the same integer board need at eleven?

### 7    The missing mixture

Work modulo seven. Count the zero directions of x² + 3xy, of x² + 3xy + 4y² and of x² + y². Give the representatives. Which example would fool a search confined to finite slopes?

### 8    Run the lower bound backwards

Suppose two independent two by two boards U and V have exactly two distinct singular directions in their pencil. Prove that their bilinear map can be computed with two payments. Is it enough to know that the determinant polynomial vanishes everywhere?

## Worked solutions    /    Turn the arrow

### 1    A companion at five

The other slope is three. The arrows are (1, 3), (2, 1), (3, 4) and (4, 2). Turning the first gives (-3, 1) = 2(1, 3). Linearity carries this to the whole line. The first line had multiplier three. Their product is one at five.

### 2    Perpendicular to what?

Solve a + 2b = 0. All solutions are multiples of (1, 2), including zero. To be perpendicular to everything we must in particular have dot product zero with (1, 0) and (0, 1). Both entries vanish. The dot product can detect every nonzero vector even though some fail to detect themselves.

### 3    A square at seventeen

The product from one through eight is 40320, leaving thirteen at seventeen. Its negative is four. Each square leaves sixteen. The directions are (1, 4) and (1, 13). Each has sixteen nonzero multiples. Add the origin once to obtain thirty-three.

### 4    The prime follows the pencil

There is no root of minus one by the four-step circuit on page 1081. Thus the only zero pair modulo p is the origin. Both integer entries are multiples of p. Each square is divisible by p². Seven divides 77 just once, so the proposed side cannot exist.

## Worked solutions    /    Count the products

### 5    Two silent outputs

The first factor of P is 1 + 4. The second factor of R is 3 - 8. Both vanish at five. With the new input P = 0 and R = -3 = 2. We get s = 2/2 = 1 and t = -2/4 = 2 in the field.

### 6    Two prices at thirteen

Use P = (x + 5y)(a + 5b) and R = (x - 5y)(a - 5b). Multiply the sum by seven and the difference by four. Indeed 2 times 7 and 10 times 4 both leave one. At eleven the circuit test fails, so the cost is three.

### 7    The missing mixture

The first factors as x(x + 3y), giving (0, 1) and (1, 2). The second has discriminant 9 - 16 = 0 modulo seven. Its double direction has slope -3/8 = 4. The third has no zero direction. Only the first loses a direction by insisting on x = 1.

### 8    Run the lower bound backwards

The two directions give independent combinations of U and V. Neither board obtained is zero, so each has rank one. Write each as a column times a row. Express xU + yV in this new basis. Each coefficient is linear in x and y. Multiply it by the corresponding row applied to the other input. This costs two products. If every mixture is singular, U and V themselves already work. Independence rules out a single payment in either case.

## What survived the turn?

Go back to the square on page 1076. At five its sides fell on the same line. Take that very square to the inspector at two. Its area is odd. It survives. We had to draw a different square, with first side (1, 1), to make the area vanish at two.

What about our original question? The hypotenuse never went anywhere. Its ends stayed apart. What we lost was the right to infer from a zero sum of squares that those ends had met.

### Notes and sources    /    Classical

For the determinant pencil and its transformation law see [pages 681-682 (Chapter 32)](32-polynomials.md) and reference 40 in Chapter 32. The inverse pairing on page 1082 proves Wilson's theorem for odd primes along the way. The rank calculations count bilinear products over the stated field. They give no estimate for the cost of implementing field arithmetic.

The same four integer lamps have taken three payments, then two, then three again. The loss of a direction at two looks quite unlike its absence at three. At three the two roots are missing from our field. At two they have met.

Can we watch two roots meet while keeping the field fixed?
