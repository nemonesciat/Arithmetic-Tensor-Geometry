# Where should we stand?

## Four places on a shelf

A shelf extends from −1 to 1. Pin the first visitor to the left end and the last to the right. We are free to slide the other two. Give each visitor the same four lamps of Chapter 59.

![Four equally spaced marks above another arrangement with the middle two at minus and plus one half.](figures/shelf61.svg)

Try equal spacing. The three short gaps are 2/3, the two longer ones 4/3 and the full length two. Their product is 256/243.

Now put the two inner visitors at −1/2 and 1/2. The product is 9/8.

We have brought two pairs closer and won. Why did the shelf reward us for making the shortest gap shorter?

## Who told us to use the ends?

Start again. Place four visitors anywhere on the closed shelf. Write their addresses in order. A repeated address gives zero volume. A positive volume is possible, so a winner must have four distinct addresses.

![Moving the first visitor to the left stretches exactly the three gaps touching that visitor.](figures/end61.svg)

If there is room on the left, slide the first visitor all the way out. The three gaps from this visitor increase. The other three stay fixed. Do the same on the right.

This works with any number of visitors greater than one. A best arrangement exists since the product is continuous on a closed bounded set of ordered positions. Its two extreme visitors must occupy the ends.

Can we argue just as easily that the middle pair must sit symmetrically? The shelf itself is symmetric. That alone would allow two different winners facing opposite ways.

## Slide the pair together

Keep the distance between the middle visitors at 2s. Call their midpoint m. Their addresses are m − s and m + s.

![The two outer gaps have sum twice one minus s. The two crossing gaps have sum twice one plus s.](figures/pair61.svg)

Pair the two outside gaps. Their product is

> (1 − s)² − m².

Pair the gaps from each end to the farther interior visitor. Their product is

> (1 + s)² − m².

The remaining gaps are two and 2s. All factors are positive in the interior. Bringing m to zero improves both paired products whenever m was nonzero.

Two little copies of the calculation at the end of Chapter 58 have forced the symmetry. We did not need to guess it.

## One dial left

### Result 61.1    Four optimal positions

Multiply the six gaps at −1, −s, s, 1.

> V(s) = 4s(1 − s²)².

![The product rises from zero, peaks just before one half and falls to zero at one.](figures/peak61.svg)

Push s toward one. The two visitors in the middle pull farther apart. The end pairs begin to suffer. Differentiate to see when the bargain turns.

> V′(s) = 4(1 − s²)(1 − 5s²).

From zero to one the sign changes exactly once in the interior. The winning address is 1/√5. Its companion is −1/√5. The volume is 64/(25√5).

Where did five come from? We can find it without expanding a polynomial of degree five.

## What one visitor feels

Move only the visitor at s. Hold the others fixed at −1, −s and 1 during the move. For a small displacement u the three affected gaps acquire factors

> 1 + u/(1 + s),    1 + u/(2s),    1 − u/(1 − s).

![Two pushes to the right and one to the left balance at the winning address.](figures/pull61.svg)

The first-order change of their product vanishes when

> 1/(1 + s) + 1/(2s) = 1/(1 − s).

Move the first fraction to the right. What remains there is 2s/(1 − s²). Cross multiplication gives 1 − s² = 4s².

Add the missing s² to both sides. We have five equal squares with total area one. We could have drawn a right triangle with legs s and 2s and hypotenuse one. The horizontal position we want is its shorter leg.

## A room full of pushes

Write the logarithm of the positive gap product as a sum of natural logarithms. An interior visitor at t feels one signed reciprocal 1/(t − a) from each other visitor a. At a maximum their sum vanishes.

Could several arrangements settle all these accounts? Join two ordered arrangements with the same fixed ends by moving each visitor at constant speed from one arrangement to the other. Each gap g stays positive and has constant velocity v. Along this journey

> (log g)″ = −v²/g².

![Straight motions of four visitors preserve order. A changing gap contributes a strictly negative second derivative.](figures/journey61.svg)

At least one gap changes if the arrangements differ. Add over all pairs. The derivative of the total logarithm strictly decreases. It cannot be zero at both ends of the journey.

With the two ends fixed, every interior equilibrium is therefore the unique ordered maximum, since a maximum exists and satisfies the same equations.

## Let the polynomial do the listening

Write F(x) for the monic polynomial of all the addresses. At an interior root t peel off one factor.

> F(x) = (x − t)G(x).

At t the first derivative gives G(t). The second gives 2G′(t). Differentiating the product for G and dividing by its value at t gives precisely the reciprocal sum on page 1222.

![The two interior roots of a fourth degree polynomial are also the zeros of its second derivative at equilibrium.](figures/listen61.svg)

Every interior address is therefore a zero of F″. There are n − 2 such addresses for n visitors. The leading coefficient of F″ is n(n − 1). Restore the two endpoints.

> (x² − 1)F″(x) = n(n − 1)F(x).

Our shelf has written a differential equation. The unknowns were positions. Which coefficient of the polynomial will give away the next set of positions?

## Five visitors

With five visitors the unique arrangement must agree with its reflection. One visitor sits at zero. Put the other two interior visitors at the roots of x² − q.

> F(x) = x⁵ − (1 + q)x³ + qx.

The second derivative must be twenty times the product of the interior factors. Compare

> 20x³ − 6(1 + q)x = 20x³ − 20qx.

Thus q = 3/7. The middle visitor has pushed the pair farther out.

![The maximizing arrangements for three, four and five visitors on the same shelf.](figures/five61.svg)

We have found the points by maximizing a volume. We have said nothing about the error in reading one lamp. Suppose only the last score matters. Would we still pay for the same arrangement?

## Workshop    /    A crowded shelf

### 1    Three visitors again

Use the reciprocal pushes to seat three visitors on the interval from two to eight. Compute the largest gap product. Check by the circle construction of Chapter 59.

### 2    A fair comparison

For the two arrangements on page 1217 find the percentage gain on moving from equal spacing to the half positions. Compare the half positions with the optimum by squaring the volumes.

### 3    A tilted pair

Start with middle visitors at −1/4 and 3/4. Keep their distance fixed. By what factor does centering improve the product? Which of the six gaps remain unchanged?

### 4    No calculus at four

Put q = s². Apart from a constant, V² is q(1 − q)⁴. Divide one unit into five pieces, the first of size q and the others equal. Use the arithmetic and geometric means to locate the winner.

## Workshop    /    The listening polynomial

### 5    A coefficient that knows the room

For n at least three write the first terms of F as x^n + ax^(n−1) + bx^(n−2). Compare coefficients in the equation on page 1223. Find the sum of the squares of the winning addresses.

### 6    Remove a wall

Give the four visitors the entire real line. Can the reciprocal equations hold for all four? Can the sum of all four signed pushes vanish even so?

### 7    No solution printed    /    One fixed visitor

Pin one of four visitors at zero, keeping the walls at −1 and 1. Find all arrangements of greatest volume. How does the reflection argument change?

### 8    Investigation    /    Six seats

For six visitors use reflection and the differential equation to find a quadratic whose two roots are the squares of the positive interior addresses. Check the pushes directly.

## Worked solutions    /    A crowded shelf

### 1    Three visitors again

The single interior visitor feels equal and opposite pushes when the distances are equal. The middle address is five. The product is 3 · 3 · 6 = 54. The semicircle has radius three and its greatest squared height is nine.

### 2    A fair comparison

The ratio is 2187/2048. The increase is 139/2048 of the original, about 6.79 percent. The winning square is 4096/3125 against 81/64. Cross multiplication gives 262144 against 253125. Halfway was close.

### 3    A tilted pair

Here s = 1/2 and m = 1/4. The paired products start at 3/16 and 35/16. They rise to 4/16 and 36/16. The gain factor is 144/105 or 48/35. The middle gap and the full length stay fixed.

### 4    No calculus at four

Multiply q and four copies of (1 − q)/4. The product is greatest when all five quantities equal 1/5. Multiplying back by 4⁴ leaves the same winner.

## Worked solutions    /    The listening polynomial

### 5    A coefficient that knows the room

The coefficient equation for a reads (n − 1)(n − 2)a = n(n − 1)a, forcing zero. For b we obtain

> (n − 2)(n − 3)b − n(n − 1) = n(n − 1)b.

Hence b = −n(n − 1)/(4n − 6). The sum of the roots vanishes. As on [page 1207 (Chapter 60)](60-square.md) the sum of their squares is −2b, or n(n − 1)/(2n − 3).

### 6    Remove a wall

The leftmost visitor feels every push to the left. No equilibrium is possible. Every pair supplies two opposite pushes, so the total still vanishes. An overall balance can conceal a local failure.

## The two jobs of a wall

The end visitors could never have balanced their own accounts. They sit against the stops. Whenever we differentiated freely we had quietly left those two chairs alone.

The inner visitors, on the other hand, settled their bills down to the last reciprocal. We found their positions without specifying a single score to be sent.

### Notes and sources    /    Classical

Maximizers of the product of pair distances on a compact set are called Fekete points for the ordinary unweighted problem. Pages 1217–1222 give the interval argument used here. The equation on page 1223 also connects this question with Legendre polynomials. We have needed no facts about those polynomials.

One draft of our instructions to the visitors has been missing. How accurately must they report? Give each a pencil that can miss by one unit.
