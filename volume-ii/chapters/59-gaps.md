# Every pair leaves a mark

## The fourth chair

Three visitors sit at 0, 1 and 3. Give them a fourth lamp, sending the cube of each address. Can the three old visitors tell it from a combination of the others?

Take the message

> x(x − 1)(x − 3) = x³ − 4x² + 3x.

![Three zeros and the reading minus two at the new address two.](figures/hide59.svg)

| Visitor | 0 | 1 | 3 | 2 |
| --- | --- | --- | --- | --- |
| Cube | 0 | 1 | 27 | 8 |
| Hidden sum | 0 | 0 | 0 | −2 |

Light the fourth lamp with score one. Give the third score minus four and the second score three. We have made a perfectly invisible message.

Seat the fourth visitor at two. Only this visitor reports anything. The score is minus two. Each of the three old visitors has supplied one factor to that report.

## A new set of lamps

Keep the order 0, 1, 3, 2. Give each new lamp the job of hiding from all earlier visitors. The first lamp may simply shine.

![Reports of the successive lamps one, x, x times x minus one and the cubic from page 1191.](figures/tri59.svg)

| Visitor | Lamp 1 | Lamp 2 | Lamp 3 | Lamp 4 |
| --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 3 | 1 | 3 | 6 | 0 |
| 2 | 1 | 2 | 2 | −2 |

Read down the diagonal. We get 1, 1, 6 and −2. Their product is −12.

Can we trust this determinant? We have changed the messages. But subtracting the second column from the square column makes our third lamp. Subtracting four times the original square column from the cube column and adding three times the second makes the fourth.

Column additions leave a determinant alone. We even know how to undo them over the integers.

## Who paid for each factor?

When the visitor at three sat down, there were two earlier visitors. The six on the diagonal paid for the gaps from zero and from one. The last visitor paid for three gaps. Count the payments.

![Four vertices in visiting order with the one, two and three new connections distinguished.](figures/edges59.svg)

Take any pair. The earlier visitor never paid for this meeting. The later one paid exactly once. Our account therefore gives

> 1 · 3 · 2 · 2 · 1 · (−1) = −12.

Here a gap means the later address minus the earlier one. We can change the sign by exchanging two rows. We cannot change the ordinary size that way.

Why did the three points on the previous page get to occupy the first three chairs? We arranged it so the last payment would reveal an invisible message.

## The general board

### Result 59.1    The gap product

Give n visitors addresses x₁ through x_n. For typographical ease call the visitor now entering t and the earlier addresses a, b, c and so on. The row at t begins with one and ends with the power of degree n − 1.

Replace the column of degree k by the reports of the monic polynomial

> (x − a)(x − b) · · ·

using precisely the first k addresses. Start with the highest degree and work down. Each replacement adds a combination of earlier columns still in their original form. No divisions enter.

Above the diagonal everything is zero. At t the diagonal entry is the product of t less every earlier address. Multiplication down the diagonal proves the Vandermonde formula.

> det V = product of all later minus earlier gaps.

Even at a repeated address the argument works. We merely get zero. The calculation works modulo a composite number too. Which extra demand must we make before solving there?

## Send the bill backwards

At 0, 1, 3, 2 the visitors send 2, 4, 26, 10. Recover the scores on our new lamps. The first two answers force 2 and 2. At three those lamps contribute eight. Divide the excess eighteen by six.

![Successive predictions, residuals and diagonal prices for the four arrivals.](figures/solve59.svg)

| Site | Report | Prediction | Residual | Price |
| --- | --- | --- | --- | --- |
| 0 | 2 | 0 | 2 | 1 |
| 1 | 4 | 2 | 2 | 1 |
| 3 | 26 | 8 | 18 | 6 |
| 2 | 10 | 12 | −2 | −2 |

The first three lamps predict twelve at two. The last report is ten, leaving minus two. One copy of the hidden message pays for it.

> 2 + 2x + 3x(x − 1) + x(x − 1)(x − 3).

Collect the powers. We have sent 2 + 2x − x² + x³. At two this gives ten. At three it gives twenty-six.

We solved in visiting order. Would the last score stay one if the visitors entered in a different order?

## How much of the bill is a choice?

The coefficient on the last lamp is always the leading coefficient of the interpolating polynomial. All other lamps have smaller degree. Earlier scores can change even when every report stays fixed.

Try 0, 1, 2, 3. The diagonal now reads 1, 1, 2, 6. The first two scores are still two. At two the excess is four. Our third score has dropped from three to two.

![Two routes to the same polynomial with distinct intermediate prices.](figures/order59.svg)

| Order | Payments | Scores |
| --- | --- | --- |
| 0, 1, 3, 2 | 1, 1, 6, −2 | 2, 2, 3, 1 |
| 0, 1, 2, 3 | 1, 1, 2, 6 | 2, 2, 2, 1 |

Both constructions fit all four reports. Their difference has degree at most three with four distinct roots. Divide out one linear factor at each root over the rationals. Nothing can remain.

Over the board of twelve that last argument needs care. A product can vanish even though neither factor vanishes.

## An obstruction you can send

At twelve use the four addresses 0, 1, 2 and 3. Light the last new lamp twice.

> 2x(x − 1)(x − 2).

The first three reports vanish. The fourth is twelve. Yet the leading score two survives. None of the addresses coincide modulo twelve.

![Four different addresses modulo twelve, with repetitions after reduction modulo two and three.](figures/twelve59.svg)

| Address | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| At two | 0 | 1 | 0 | 1 |
| At three | 0 | 1 | 2 | 0 |

For any modulus m greater than one the board is reversible exactly when every pair gap is a unit. If they all are, each diagonal payment can be undone. If some gap has a prime p in common with m, two rows agree after reducing at p.

An inverse at m would still be an inverse at p. Two equal rows cannot have one. This proves necessity without trusting division in a room where it might fail.

## The height above a chord

Set the first three addresses in increasing order. Call them a, t, b. Take the picture from the end of Chapter 58 and mark the height h above t.

![The altitude to the diameter separates the two similar right triangles with horizontal legs t minus a and b minus t.](figures/arc59.svg)

The two small right triangles are similar. Their slopes give h² = (t − a)(b − t). Thus our three-row determinant is

> (b − a)h².

What volume is it? Put the three points (x, x²) on squared paper. Give each a leading coordinate one. Subtract the first row from the other two. The remaining two by two determinant is twice the signed area of the triangle on the parabola.

An altitude in one drawing has paid for an area in another. The power of two came from the pair of gaps meeting at the middle visitor.

## Workshop    /    Rows and lamps

### 1    An inconvenient order

Seat the visitors at 2, 0, 3, 1. Write the diagonal payments and find the sign of the determinant. Check the sign by counting inversions in the list.

### 2    One board, two messages

Use that order with the polynomial 2 + 2x − x² + x³. Find the four scores in the new lamps. Which score could you have written down before receiving a report?

### 3    One hidden score

Over the rationals find every polynomial of degree at most four invisible at 0, 1 and 3. How many independent choices survive if we add the visitor at two?

### 4    How many chairs?

At modulus 35 how many visitors can sit down if the square evaluation board must be reversible? Exhibit a winning arrangement and prove it cannot be enlarged.

## Workshop    /    New rulers

### 5    A stretch

Send each address x to u + vx. How does the determinant of n visitors change? Try four visitors and v = −2. Can the order reverse while the sign stays fixed?

### 6    The area on paper

For a = 1, t = 3, b = 9 calculate the height on the semicircle, the determinant and the ordinary triangle area on the parabola. Check by taking a horizontal or vertical distance to the chord of the parabola.

### 7    No solution printed    /    One more modulus

Construct a four-visitor experiment with all addresses distinct modulo fifteen that fails there and works modulo sixteen. Can you reverse the roles of the moduli?

### 8    Investigation    /    The order of payment

At the addresses 0 through 5 vary the visiting order. Minimize the largest ordinary diagonal payment in the Newton board. Find a reason your winner cannot be beaten.

## Worked solutions    /    Rows and lamps

### 1    An inconvenient order

The entries are 1, −2, 3 and 2. The last one comes from (−1) · 1 · (−2). Their product is −12. The pairs 2 before 0, 2 before 1 and 3 before 1 give three reversals.

### 2    One board, two messages

The reports are 10, 2, 26 and 4. Start with ten. At zero the change is minus eight, paid by four copies of x − 2. At three we predict fourteen, leaving twelve. Four copies of (x − 2)x pay for it. At one we predict two. One last copy supplies two. Its score one was forced by the cubic coefficient.

### 3    One hidden score

Divide successively by x, x − 1 and x − 3. The quotient is any linear polynomial, including constants and zero. At two the product of the first three factors is nonzero. The quotient must therefore be a multiple of x − 2. One free scalar remains.

### 4    How many chairs?

Use 0 through 4. Every positive gap is at most four and hence prime to 35. Among six integers two agree at five. This forces a nonunit gap. In general the smallest prime divisor supplies the limit by the same argument.

## Worked solutions    /    New rulers

### 5    A stretch

Every gap gains the factor v. There are n(n − 1)/2 pairs, by summing the payments 0 through n − 1. For four visitors the sixth power of −2 gives 64. All six pair orders reverse. An even number of sign changes preserves the sign.

### 6    The area on paper

The height is √12. The determinant is 8 · 12 = 96. The triangle has area 48. The chord through (1,1) and (9,81) has equation y = 10x − 9. At three its height is 21, twelve above the parabola. Split the triangle there. The common vertical base twelve has horizontal heights two and six on opposite sides. The areas are twelve and thirty-six.

## Which way did we walk?

Forget the order in which the visitors arrived. Hand somebody the polynomial whose roots are their addresses. Every rearrangement gives the same polynomial. Could its coefficients alone tell us the signed determinant?

An exchange of two visitors settles the question. The polynomial stays still and a nonzero determinant changes sign. Yet our height calculation on page 1198 suggests a way out. Keep the square.

### Notes and sources    /    Classical

The triangular change of lamps on page 1194 is the Newton basis for polynomial interpolation. The determinant formula is the Vandermonde identity. Both are proved here. Chapter 23, page 459, treats a moving determinant and Chapter 25 explains why reversible integer moves are especially useful before reduction.

For two roots, taking the square has already given us a very familiar polynomial. What happens to the third pair of gaps when we add a third root?
