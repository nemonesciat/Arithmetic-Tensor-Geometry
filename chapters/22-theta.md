# How does a square grid separate?

## Nine dots and one choice

Draw a square of nine dots, three across and three down. Put the origin in the middle. Give that dot weight 1. Every time the squared distance from the center increases by one, halve the weight.

![The central dot has weight one. Its four nearest neighbors have weight one half and its four diagonal neighbors have weight one quarter.](figures/nine22.svg)

Add all nine weights without using a calculator. The center contributes 1, its four nearest neighbors contribute 2, and the four corners together contribute 1. The total is 4.

### Now cover six dots

Leave only the middle row visible. Its weights are 1/2, 1 and 1/2. Their sum is 2. Square that answer and you have the total for the whole picture.

Was that a coincidence? Try changing the rule. Keep the center at 1, but multiply the weight by one third for each extra unit of squared distance. Find the sum of the middle row first. Then find the sum of the whole picture.

The question from page 370 is already here. Can one line tell us the weight of an entire square?

## The whole picture in one row

With the new rule the middle row weighs 1/3 + 1 + 1/3 = 5/3. Each corner is two units away in squared distance, so each weighs 1/9. The total is

> 1 + 4/3 + 4/9 = 25/9 = (5/3)².

Let q stand for the multiplier. Throughout this chapter q is a real number strictly between 0 and 1. The middle row is now the list q, 1, q.

![An outer product of the list q, one, q with itself gives a three by three array with q squared at its corners.](figures/outer22.svg)

Each outer row is q times the middle row. If the middle row weighs A, the whole square weighs qA + A + qA. But q + 1 + q is exactly A. So the answer is A².

### Look back at rank

The matrix in the picture has rank one. Every column is a multiple of the middle column and that column is nonzero. We can describe all nine entries using one short list and the instruction to multiply.

Try extending the picture one step in each direction. What multiplier will take the middle row to the new top row?

## A square of any size

The new top row has height 2. Moving from (x, 0) to (x, 2) adds 4 to the squared distance, whatever x we choose. The whole row is multiplied by q⁴.

![A five by five array lists squared distances. From the center row to the top row every entry increases by four.](figures/exponents22.svg)

The numbers in the picture are exponents. For example the entry 5 stands for the weight q⁵. Read across the top to see the five exponents 8, 5, 4, 5 and 8.

### Keep the middle row

Choose a positive integer N. Use every coordinate from −N through N. Call the sum of the middle row A(N). The weight at (x, y) factors by the exponent law.

> q^(x² + y²) = q^(x²) × q^(y²).

The row at height y therefore weighs A(N) times q raised to y². Summing these row totals gives a second copy of the same one-dimensional sum as a factor.

> weight of the square = A(N)².

We proved this for every finite square centered at the origin with sides along the axes. No passage to infinity has taken place.

## Where did the right angle enter?

Take two moves a and b in the plane. At address (m, n) put the dot ma + nb. Its squared length can be found from three numbers. Write A = a · a, B = b · b and C = a · b.

> (ma + nb) · (ma + nb) = Am² + 2Cmn + Bn².

The two copies of C come from pairing the first part with the second in both orders. This is the calculation behind the Gram matrix on page 63.

### If the moves are perpendicular

Then C = 0. The weight splits into a part depending only on m and another depending only on n.

> q^(Am² + Bn²) = q^(Am²) × q^(Bn²).

The two lists can differ. For a = (1, 0) and b = (0, 2), moving one step along b costs four units of squared distance. The vertical list uses q⁴ where the horizontal list uses q.

### If the moves lean together

The extra term 2Cmn involves both addresses. It spoils our recipe. Could some clever choice of two different lists still give the right weights?

We can settle the question by examining just four entries. Recall the very first determinant of this course.

## Four entries settle the question

Take the addresses (0, 0), (1, 0), (0, 1) and (1, 1). If the weights come from multiplying a column list by a row list, the two diagonal products must agree. Each uses the same four factors.

![Four dots at zero, a, b and a plus b give a two by two weight table for the slanted moves (1,0) and (1,1).](figures/minor22.svg)

In the picture a = (1, 0) and b = (1, 1). The squared lengths are 0, 1, 2 and 5. The diagonal products are q⁵ and q³. They differ for every q strictly between zero and one.

### Why the test is exact

In general the first product is the weight at a + b, since the weight at zero is 1. Its exponent is A + B + 2C. The other product has exponent A + B.

Different real exponents give different powers of our fixed q. Thus the products agree exactly when C = 0. Page 374 proved that in this case the entire table separates.

> For these weights, separation into two lists is equivalent to perpendicular moves.

That conclusion concerns the chosen moves. A lattice can have many bases. What happens if we draw this very grid with the ordinary horizontal and vertical moves?

## Change the address, keep the dots

Our slanted moves (1, 0) and (1, 1) reach (m + n, n). Every ordinary integer dot (x, y) has exactly one such address. Take n = y and m = x − y.

![The same nine addresses from minus one through one give a square under the ordinary basis and a parallelogram under the slanted basis.](figures/shear22.svg)

The two bases give the same infinite grid. Yet the finite pictures above contain different dots. For example, the slanted picture reaches (2, 1) and misses (−1, 1).

### Which measurement changed?

The weight at any particular physical point stayed the same. The address table changed. The ordinary basis gave rank one. The slanted basis failed the two-by-two determinant test.

Rotate both original moves together and their dot product survives, so the separation survives. Shearing one move can change that dot product.

### A question about infinity

If we add the weights over larger and larger pictures, must both ways of visiting the grid give the same result? Chapter 20 suggests comparing the regions by containment. We first need a finite ceiling. The ordinary basis makes one easy to find.

## Give the line a name

On the integer line the weights at opposite points agree. Count the origin once, then collect every other dot with its partner.

> θ(q) = 1 + 2q + 2q⁴ + 2q⁹ + 2q¹⁶ + …

The Greek letter θ is called theta. This is the theta series of the integer line. The exponents are the squares 0, 1, 4, 9, 16 and so on. We are using q itself as the variable.

![Symmetric weights on the line for q equal to one half. The terms at distances one, two and three have denominators two, sixteen and 512.](figures/line22.svg)

### Why does it converge?

For every positive integer n, the square n² is at least n. Raising a number between zero and one to a higher power makes it smaller. So each weight on the positive half of the line is at most q raised to n.

The geometric list q, q², q³ and so on has sum q/(1 − q) by page 339. Count both halves and restore the origin.

> θ(q) ≤ 1 + 2q/(1 − q).

This ceiling works for every partial sum A(N). Page 334 now guarantees a finite limit. We can use the name θ(q) with confidence.

## How much lies beyond the window?

At q = 1/2 keep the seven positions from −3 through 3. The middle row weighs

> A(3) = 1 + 1 + 1/8 + 1/256 = 545/256.

The first missing positive position is 4. Its weight is 1/65536. How much could all the missing positions weigh together?

![After the exponent sixteen, the squares start at twenty-five and thirty-six. A geometric comparison fills in every missing integer exponent.](figures/tail22.svg)

On the right the actual exponents are 16, 25, 36 and so on. Insert every skipped exponent. We have only added positive terms. The enlarged list is geometric, starting at 1/65536 with ratio 1/2. Its sum is 1/32768. Double it for the two ends of the line.

> 0 ≤ θ(1/2) − A(3) ≤ 1/16384.

### A bound for any window

If the first missing positive position is M, the first missing exponent is M². Filling in all later integer exponents on both sides gives the bound 2q^(M²)/(1 − q).

Be careful with the index. When we stop at N the first missing position is M = N + 1.

## Let the square grow

Page 373 gave the total A(N)² for a square of side 2N + 1 dots. The line totals tend to θ(q). Their squares tend to θ(q)². We can see exactly how the error changes.

Write T = θ(q) and A = A(N). Subtract the squares.

> T² − A² = (T − A)(T + A).

The first factor tends to zero. The second never exceeds 2T, a fixed finite number. Thus the growing squares have a finite limiting weight, namely θ(q)².

### Keep the numerical promise

Suppose the line error is at most ε. Then T ≤ A + ε. Substituting this larger value into the second factor gives

> 0 ≤ T² − A² ≤ ε(2A + ε).

At q = 1/2 and N = 3, page 378 gave A = 545/256 and ε = 1/16384. The square of 49 dots weighs about 4.532242. The missing weight is less than 0.000260.

### What have we saved?

To evaluate that square we used just four distinct line weights, including the origin. The multiplication rule did the rest. The estimate above certifies how close those few entries bring us to the weight of the entire plane grid.

## Does the route matter?

Let the ordinary square contain all (x, y) with both coordinates between −N and N. The slanted picture uses the same range for m and n, with x = m + n and y = n.

![A slanted window with address bound two lies inside the ordinary square with bound four.](figures/contain22.svg)

Every point in the slanted window has |x| at most 2N and |y| at most N. The ordinary window with bound 2N contains it. Conversely, if |x| and |y| are at most N then |x − y| is at most 2N. The slanted window with bound 2N contains the ordinary one.

### Now compare weights

All weights are positive. The slanted totals increase and are bounded above by θ(q)², so they converge. The reverse inclusion shows their limit is at least the limit of the ordinary totals. They agree.

We can choose addresses that make a calculation easy, then know exactly which part of the result will survive a change of basis.

One more route will reveal the arithmetic. Collect the dots in order of their distance from the origin.

## What does one circle contribute?

A circle of squared radius n contains r₂(n) integer dots. Each has weight q raised to n. The circle therefore contributes r₂(n) times that power. We set r₂(0) = 1 to include the origin.

![The circles of squared radii one, two, four and five contain four, four, four and eight integer points respectively.](figures/rings22.svg)

A disk through squared radius N² fits inside the ordinary square of bound N. That square fits inside the disk through squared radius 2N². The same containment argument as on page 345 proves equality of the limits.

### One total, two descriptions

> θ(q)² = 1 + 4q + 4q² + 4q⁴ + 8q⁵ + …

The missing third power is a geometric fact. No integer dot has squared distance three. The coefficient 8 on the fifth power comes from the two orders of 1 and 2 and four choices of signs.

The left side comes from independent coordinate choices. The right side has forgotten the addresses and kept the squared lengths. How does multiplication recover the count at a particular length?

## Find the coefficient of 25

Make two copies of the line series. To produce the power q²⁵ in their product, choose a square exponent from each copy so that the exponents add to 25.

![Four ordered pairs of square exponents add to 25. Their coefficient products are two, four, four and two.](figures/twentyfive22.svg)

At exponent zero the coefficient is 1. At every positive square it is 2. That is why the pair (0, 25) supplies only two dots while (9, 16) supplies four.

> 2 + 4 + 4 + 2 = 12.

This recovers the count from page 348 without drawing a single circle.

### A finite calculation inside an infinite one

For a desired exponent n, a position x with x² greater than n cannot contribute. The other coordinate would need a negative square. So the square window through any N with N² at least n already gives the exact coefficient.

There is a difference between finding a coefficient and calculating a value. We can finish the coefficient at 25 exactly with a finite window. Evaluating the whole series at q = 1/2 still requires controlling a tail.

## The coefficients remember the primes

On page 282 we counted representations by factoring n. The theta series gives us another way to read the same numbers. Let us compare the two methods at 45.

### From the coordinate lists

Among the squares from 0 through 36 the only pair adding to 45 is 9 and 36, in either order. Each order gives four sign choices. So the coefficient is 8.

### From the prime lists

We have 45 = 3² × 5. The prime 3 occurs to an even power, so it contributes one choice. The split prime 5 contributes two. Restore the four units to get 8 again.

### From the divisor votes

The votes on the divisors 1, 3, 5, 9, 15 and 45 are 1, −1, 1, 1, −1 and 1. They sum to 2. Multiplying by four gives 8.

These counts agree for every positive n by Chapters 17 and 21. The three calculations record different features of the same dots.

> The coefficient of q^n in θ(q)² is four times the sum of the votes χ(d) over all positive divisors d of n.

There is a reason for the word positive here. At the center of the grid the usual argument about four quarter turns changes.

## The one dot that stays put

Multiply a nonzero Gaussian integer by 1, i, −1 and −i. The four results are distinct. They have the same squared length and generate the same ideal. On page 286 we used this fact to divide the count by four.

![Four points related by quarter turns form one orbit. Four turns of the origin all give the same single point.](figures/orbit22.svg)

At zero all four results coincide. Counting a quarter of that dot would give a fraction where we wanted a count. The zero ideal is also excluded from the zeta sum. Remove the origin first.

> (θ(q)² − 1)/4 = q + q² + q⁴ + 2q⁵ + …

The coefficient at each positive n is now c(n), the number of nonzero Gaussian ideals of norm n.

### A check at the other end

Let q decrease toward zero. Page 377 traps θ(q) between 1 and 1 + 2q/(1 − q). Both approach 1. The entire line weight settles onto the origin.

The expression above therefore tends to zero, exactly as it should once we have removed that point.

## Two ways of weighing the same count

Pick one positive integer n. Place c(n) objects in its box. There are two familiar ways to assign a weight to each object.

![For norms one, two, four and five, the table compares geometric weights at q equal to one half with reciprocal square weights at s equal to two.](figures/weights22.svg)

The theta column uses q raised to n, with q = 1/2 here. The zeta column uses 1/n². Each row includes the number of objects in that box. For example, at 5 the two objects contribute 2/32 and 2/25.

### Could one choice of q make the rules agree?

At n = 1 the zeta weight is always 1. The theta weight is q, strictly smaller than 1. Even allowing a common scale factor cannot fix the ratios. From n to n + 1 the theta weight always gains the same factor q. For reciprocal squares the ratio changes with n.

So far we have a shared sequence of counts. To turn one weighting into the other we will eventually need to combine many choices of scale. Before doing that, we should understand how changing q reshapes the picture.

## A bell on the number line

Let the position x vary continuously between the integers. Plot the height q raised to x². This is a Gaussian curve. At the integer positions its heights give precisely our original list.

![Three symmetric bell curves for q equal to one sixteenth, one half and nine tenths have height one at the center. Larger q gives a wider bell.](figures/bells22.svg)

As q increases toward 1 the center stays at height 1. Every other height rises. More distant dots begin to carry appreciable weight.

### A stretch we can calculate

Start with q = 1/2. Replace q by q⁴. The new height at x is the old height at 2x, because (2x)² = 4x². The new bell is half as wide at every fixed height between zero and one.

Sampling this narrower bell at all integers gives the same total as sampling the original bell at the even integers.

> weight of the even positions = θ(q⁴).

A change in the width of a curve has become a change in the spacing of a lattice. What familiar wave can separate the even positions from the odd ones?

## A wave sorts the bell

On page 309 a half turn per step produced the alternating signs 1, −1, 1, −1 and so on. Start at the origin and extend that sign pattern in both directions.

![At integer positions from minus three through three the Gaussian weights are multiplied by alternating signs. The even positions retain their weight and the odd positions reverse sign.](figures/signbell22.svg)

The diagram uses q = 1/2. Let W(q) be the sum of the signed weights for any q between zero and one. Opposite positions still agree. The opening terms are

> W(q) = 1 − 2q + 2q⁴ − 2q⁹ + 2q¹⁶ − …

The absolute weights sum to θ(q), so the positive and negative parts both have finite totals. Add the signed list to the original list. At every odd position the two entries cancel. At every even position they double.

> θ(q) + W(q) = 2θ(q⁴).

This is the two-position filter from Chapter 19 applied to an infinite list. The finite total of the absolute weights makes the operation safe.

One wave has picked out a more widely spaced grid. We can now ask how much of a whole pattern we could recover by measuring its response to many different waves.

## Workshop • read the same grid twice

### 1   One list or two?

Take the moves (1, 0) and (0, 2). Use the addresses −1, 0, 1 in each direction. Find the total at q = 1/2 by multiplying two line totals. Check by counting the center, the axis dots and the corners.

### 2   Four entries

Repeat the determinant test from page 375 for a = (2, 1) and b = (−1, 2). Then replace b by a + b. Does the new table separate? Did the set of reachable dots change?

### 3   A coefficient without a circle

Find the coefficient of q⁶⁵ in θ(q)² by listing ordered pairs of squares. Verify it by factoring 65.

### 4   A guaranteed window

At q = 1/2 use the bound on page 378 to find the smallest positive integer M for which that bound is less than one millionth. How many positions on the line must you keep?

### 5   A filter for three

Give position n the sum of three arrows with turn counts 0, n/3 and 2n/3. Divide their sum by three and multiply by the weight at n. Which positions survive? Write their total as a single theta value.

## Solutions • addresses and coefficients

### 1   One list or two?

The horizontal weights are 1/2, 1, 1/2. Their sum is 2. The vertical weights are 1/16, 1, 1/16. Their sum is 9/8. The product is 9/4.

The center contributes 1. The horizontal pair contributes 1 and the vertical pair contributes 1/8. Each corner has squared distance 5, so all four together contribute 4/32 = 1/8. We get 9/4 again.

### 2   Four entries

Both moves have squared length 5 and their sum has squared length 10. Both diagonal products are q¹⁰. The moves are perpendicular, so the entire table separates.

The new second move is (1, 3), with squared length 10. Adding it to the first gives (3, 4), with squared length 25. The diagonal products are now q²⁵ and q¹⁵. They differ. But subtracting the first move from the new second move restores the old one. Both bases reach exactly the same dots.

### 3   A coefficient without a circle

Subtract the squares from 0 through 64 from 65 in turn. The ordered pairs that work are (1, 64), (64, 1), (16, 49) and (49, 16). Each supplies four sign choices. The coefficient is 16.

Both 5 and 13 split, and 65 = 5 × 13. The prime rule gives 4 × 2 × 2 = 16.

## Solutions • windows and waves

### 4   A guaranteed window

At q = 1/2 the bound becomes 4 divided by 2 raised to M². At M = 4 this is 1/16384, too large. At M = 5 it is 1/8388608, less than one millionth. Since the bound decreases with M, the first choice that works is 5.

We keep positions −4 through 4, nine in all. The bound concerns the line sum. For the square we would still have to use page 379.

### 5   A filter for three

When n is a multiple of 3 the three arrows all equal 1. Otherwise they form an equilateral triangle when added tip to tail. Their average is zero. Thus only positions n = 3m survive.

The squared position is 9m². Giving every surviving dot its original weight gives exactly θ(q⁹). The absolute weights are bounded by the original summable list, so taking the limit of the filtered windows is justified.

### A question to carry forward

Imagine a circular row of five lamps with unknown brightnesses. The total brightness is one number. Now give the lamps successive fifths of a turn and add their brightness-weighted arrows. Repeat with steps of two, three and four fifths.

We have made five measurements, counting the original total. Could they tell us every individual brightness? If so, we could use cancellation to reconstruct a list as well as to select some of its entries.
