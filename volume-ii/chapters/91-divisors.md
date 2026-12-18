# The price of a repeated product

## A drawer marked twelve

Lay out every integer from 1 through 6. Twelve has six positive divisors. Yet the drawer marked twelve receives only four orders.

![The divisor pairs of twelve with the two orders beyond the ends of the shelf set aside.](figures/pairs91.svg)

The divisor function counts all choices of the first factor. Our shelf requires both factors to fit. For the shelf ending at N count just the divisors d satisfying n/N ≤ d ≤ N. Call the result r_N(n).

For n at most N we get the full divisor count. Beyond N the loss depends on where the divisors sit. How do we sum the squares of such irregular numbers?

## Count the first points

Write E_N for the energy of the shelf. Return to the rays in the square on [page 1599 (Chapter 90)](90-energy.md). A first point (u,v) has relatively prime positive coordinates. Put m = max(u,v). The number of points on this ray is the integer part of N/m. Write this as floor(N/m).

At m = 1 only (1,1) occurs. For m greater than one, let φ(m) count the integers from 1 through m relatively prime to m. Put m on the right edge or on the top edge. The two lists have no common corner since (m,m) has a common factor.

### Result 91.1    Counting primitive pairs

> E_N = N² + 2 sum for m = 2 to N of φ(m) floor(N/m)².

For N = 6 we get 36 + 2(9 + 8 + 2 + 4 + 2) = 86. We have counted every order with every partner without listing a single large product.

## A logarithm from above

Replace φ(m) by m and floor(N/m) by N/m. The first replacement counts unwanted directions and the second lets a ray take a fraction of its next step. Both can only increase the estimate.

> E_N ≤ N²(1 + 2 log N).

To get the displayed bound, pay for 1/m by the area under 1/x from m − 1 to m.

A shelf twice as long gives about twice as many choices of a first point along an edge. A typical ray in the next range can fit about half as many copies. We need to know how many first points survive the common-factor test.

## How many arrows are primitive?

In the positive square through L, at most floor(L/j)² points have both coordinates divisible by j. Add this bound for every j from 2 onward. Some points are charged several times. For an upper estimate we can afford that.

> 1/4 + 1/9 + 1/16 + … ≤ 1/4 + 1/9 + 1/3.

The tail beginning at 4 is paid for by the integral of 1/x² from 3 to infinity. The right side is 25/36. Hence at least 11L²/36 points are primitive.

For even L remove the entire square through L/2, even its nonprimitive points. At least L²/18 primitive points remain. Every one has larger coordinate between L/2 and L, with the left end excluded.

![Removing the inner square at side ten leaves a border of primitive points.](figures/sieve91plot.svg)

## The same payment at every scale

Use L = 2, 4, 8 and so on up to N. The square borders we just counted are disjoint. Each first point in one border supplies at least floor(N/L) points of the large square.

![Successive square borders. Each doubling gives a fresh collection of directions.](figures/borders91.svg)

### Result 91.2    Energy on successive scales

For x at least one, floor(x) is at least x/2. Each border therefore contributes at least

> (L²/18)(N/(2L))² = N²/72.

There are floor(log₂ N) such borders. Together with the upper estimate this proves that E_N has order N² log N as N grows. The little square on L has disappeared from the answer. Its area paid exactly for the square of the number of copies.

## Workshop

### 1    An early drawer

For N = 6 count the orders at 6 and at 18.

### 2    A first point

How many points through 100 lie on the ray through (21,14)?

### 3    A small audit

Use the ray formula at N = 3 and check directly.

### 4    The half step

Justify floor(x) ≥ x/2 for every real x at least one.

## Workshop    /    A longer look

### 5    The size of the product shelf

Prove that at least N²/(1 + 2 log N) distinct products occur. Does this say a positive fixed fraction of the N² places must be used for all N?

### 6    A second ceiling

Use only the number of first points in each border L/2 < m ≤ L to give another upper estimate of order N² log N. Include the last incomplete border.

### 7    Worked return    /    A more careful bill

In the exact formula replace floor(N/m)² by (N/m)². Prove that the total change is at most 4N². What weighted sum of φ would now determine a leading constant?

### 8    Investigation    /    A different room

In a cube with three positive coordinates, count ordered pairs of points on common rays. Does the same logarithm appear? Compare the number of directions with the square of the number of steps.

## Worked solutions

### 1    An early drawer

Six gets four from divisors 1, 2, 3, 6. Eighteen gets only (3,6) and (6,3).

### 2    A first point

Divide by seven. The first point is (3,2). We can take 33 steps.

### 3    A small audit

The formula gives 9 + 2(1 + 2) = 15. Products 1, 2, 3, 4, 6, 9 have counts 1, 2, 2, 1, 2, 1.

### 4    The half step

Put j = floor(x). Then x < j + 1 ≤ 2j because j ≥ 1.

## Worked solutions    /    A longer look

### 5    The size of the product shelf

Chapter 90 gives N⁴/E_N. Substitute the upper bound on energy. The guaranteed fraction tends to zero. That alone tells us neither that the actual fraction tends to zero nor that it stays away from zero.

### 6    A second ceiling

There are at most L² points and each ray supplies fewer than 2N/L copies. A border contributes at most 4N². Take powers of two up to the first power at least N. A partial border cannot cost more. Include N² for the diagonal. The number of payments is at most 1 + log₂ N besides the diagonal.

### Keep the fractional part

For 7. For x at least one, compare x² and floor(x)² by factoring their difference. The gap between their square roots is less than one. In the resulting sum, φ(m)/m is at most one.

For 8. Each new border in a cube has a third power of the side available. A pair on a ray still costs only a square of the number of steps. Try summing from the largest border downward.

## How much did the last step cost?

### Return to problem 7

Write x = N/m. Replacing floor(x)² by x² adds less than 2x. Since φ(m) ≤ m, each of the N − 1 prices changes by less than 4N. The total error is bounded by 4N². Count the m = 1 term twice for a moment, taking φ(1) = 1. The extra N² is of the same size as our allowance.

> E_N / N² = 2 Σ_(m≤N) φ(m)/m² + O(1).

Here O(1) means an error bounded independently of N. The logarithm will grow past any fixed error, however slowly. What fraction of the harmonic sum survives?

![The three exclusions at thirty have to give back their overlaps.](figures/sieve91.svg)

| Divisors of 30 | 1 | 2, 3, 5 | 6, 10, 15 | 30 |
| --- | --- | --- | --- | --- |
| Signed count | 30 | −15 −10 −6 | 5 +3 +2 | −1 |

Eight numbers survive. Divide the row by thirty. Each divisor d has contributed 1/d with alternating sign. A repeated prime never enters the list of distinct exclusions twice. Call this sign μ(d), setting it to zero for a repeated prime factor and to one for d = 1.

This is inclusion and exclusion applied to the prime divisors of m. It gives φ(m)/m as the sum of μ(d)/d over d dividing m.


## The density that the square remembers

Insert that last sum. Write m = dj. Write H(j) for the sum of the first j reciprocals.

> Σ_(m≤N) φ(m)/m² = Σ_(d≤N) μ(d) H(floor(N/d))/d².

The integral comparison gives H_(floor(x)) = log x + O(1) uniformly for x ≥ 1. Replace log(N/d) by log N − log d. Both the bounded errors and the log d terms together cost a bounded amount, since Σ (1 + log d)/d² converges by integration. Extending the coefficient of log N to infinity costs at most (log N)/N.

Multiply Σ μ(d)/d² by Σ 1/j². Both converge absolutely. At product m the numerator is the sum of μ(d) over its divisors. For m > 1 a prime divisor pairs each square-free choice omitting it with one containing it. The signs cancel. Only m = 1 remains.

Use the classical Basel sum Σ 1/j² = π²/6, quoted here. The coefficient we wanted is its reciprocal. Remember the two edges of the square.

### Result 91.3    The leading price

> E_N = (12/π²) N² log N + O(N²).

One factor of two came from the two edges. The reciprocal square sum came from asking both coordinates to avoid a common divisor. The logarithm came from paying at every scale. Each part of the answer belongs to a different step in the drawing.

## Why the square was special

In a cube a border has at most L³ directions. The square of the step count costs at most 4N²/L². The resulting upper bounds now grow with L. Adding them as a geometric progression costs only a constant times N³. Pair each point with itself for the reverse bound.

In the plane we had to pay again at every scale. The logarithm marked the equality of two exponents.

### Notes and sources    /    Classical

The border proof needs only a union bound. The sharper estimate uses the classical Möbius inversion for the totient and the quoted Basel sum. Neither argument assumes an error estimate for the distribution of primes.

We have put a logarithm into a count of equal products. Can we make it appear in the average of a moving wave?
