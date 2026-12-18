# What survives an infinite product?

## A procession at each prime

Multiply the strip at p by itself. Every route to exponent j carries the same score p^(−σj). There are j + 1 routes.

![The diagonal counts in the square of a geometric strip begin 1, 2, 3, 4, 5.](figures/strip95.svg)

At an integer n with several prime divisors we make the choices separately. If n contains p exactly j times, the first factor may take any number from zero through j. The remaining copies go to the second factor.

Thus the product score is τ(n)n^(−σ), where τ(n) counts the positive divisors of n. At twelve the choices are three times two. This time no shelf cuts off a route.

## A square in the numerator

Put q = p^(−2σ) and call the local squared bill S. It begins

> S = 1 + 4q + 9q² + 16q³ + 25q⁴ + …

For 0 < q < 1 the successive term ratios eventually stay below a fixed number less than one. We can subtract a shifted copy.

> (1 − q)S = 1 + 3q + 5q² + 7q³ + …

Subtract once more to get 1 + 2q + 2q² + 2q³ + … . A third subtraction leaves 1 + q. Hence

> S = (1 + q)/(1 − q)³ = (1 − q²)/(1 − q)⁴.

Why keep the longer fraction? Look at the exponent in q². We have already paid for exactly this factor at twice the old scale.

![Slice a five by five square by differences to count the twenty-five choices.](figures/double95.svg)

## Assemble the strips

Use all powers of a finite set of primes. Each local squared bill multiplies the others, since the divisor choices are independent across different primes. Include successive primes in increasing order.

For σ > 1/2 the denominator factors in the last expression give four copies of ζ(2σ) in the numerator of the final answer. The factors 1 − q² supply the reciprocal of ζ(4σ). Both limits exist and the divisor is positive.

### Result 95.1    The series for squared divisor counts

> sum of τ(n)² n^(−2σ) = ζ(2σ)⁴ / ζ(4σ).

To identify the left side, every finite shelf eventually lies among the allowed integers, and every partial product counts only terms from the full nonnegative sum. The two inequalities give equality.

We have an exact bill for the infinite product of the two lists. We still owe an explanation of which finite measurements converge to it.

## Which four choices did we count twice?

At one prime give four travelers nonnegative exponents with total k. Their number is the coefficient of q^k in the fourth power of the geometric series. Our two routes to the same exponent give only (k + 1)² choices.

In the four-traveler list strike out every row in which the first two travelers both paid at least one. Subtract one from each of those two. We recognize exactly the old list at k − 2.

![Deleting a translated copy gives the squares of the successive counts.](figures/trial1612.svg)

| Total k | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Four choices | 1 | 4 | 10 | 20 | 35 | 56 |
| Removed | 0 | 0 | 1 | 4 | 10 | 20 |
| Left | 1 | 4 | 9 | 16 | 25 | 36 |

Why a square? On the surviving list fix the difference j of the first two exponents. One must be zero, so this fixes both. The remaining pair has k − |j| + 1 choices. Start at j = −k and walk to k. The counts rise from one to k + 1 and fall again to one. Two triangular piles fit into a square.

The numerator 1 − q² has acquired a job. It crosses out a whole translated copy of a list at each prime.

## Cut before or after?

Cut both original lists at N. The new product has readings r_N(n)n^(−σ), using the restricted divisor count on [page 1607 (Chapter 91)](91-divisors.md). Its squared length is exactly the long fourth mean from Chapter 92 with the new scores.

For each n through N, r_N(n) = τ(n). Elsewhere it lies between zero and τ(n). Thus the shortfall from the infinite bill is between zero and

> sum for n > N of τ(n)² n^(−2σ).

This tail tends to zero because we just evaluated the convergent positive series. The two ways of cutting have the same limiting bill.

We have proved a statement with time going to infinity first. Reversing the order would require a wave at each time and some control over the average of its errors.

## Workshop

### 1    Twelve again

At σ = 1 find the contribution of twelve to the squared product bill. Compare with the cut N = 6.

### 2    A prime power

How many divisors does 2⁴ times 3² have? Find the corresponding squared multiplicity.

### 3    One local bill

Evaluate S at q = 1/4.

### 4    The first correction

Compare the local bill S with the square of the original squared length. By what factor do they differ?

## Workshop    /    A longer look

### 5    A second derivation

Count ordered pairs of divisors of p^j by the larger of their two exponents. Recover the odd numbers in the shifted subtraction.

### 6    Change the cut

First form the infinite convolution and keep only addresses through N. Compare term by term with first cutting the inputs at N. Which bill is larger? When is the inequality strict?

### 7    No solution printed    /    Three strips

At a single prime find the multiplicity at exponent j for three factors. Can you bound the corresponding squared bill by a product converging for every σ greater than one half?

### 8    Investigation    /    Approach the edge

As σ decreases toward one half, compare the growth of the fourth bill with the square of the second. Use an integral estimate for ζ(u) near one.

## Worked solutions

### 1    Twelve again

The full contribution is 36/144 = 1/4. The cut permits four orders giving 16/144 = 1/9.

### 2    A prime power

Five choices times three give fifteen. Squaring gives 225.

### 3    One local bill

The answer is (5/4)/(3/4)³ = 80/27.

### 4    The first correction

Divide S by (1 − q) raised to power −2. The ratio is (1 + q)/(1 − q), greater than one.

## Worked solutions    /    A longer look

### 5    A second derivation

If the larger exponent is k, the pair lies on the new boundary of a square of side k + 1. There are (k + 1)² − k² = 2k + 1 choices. Sum these odd numbers through k = j. The partial sums are precisely the squares, explaining the first difference.

### 6    Change the cut

The readings agree through N. The product of the two short lists retains additional nonnegative squared terms above N. For N greater than one the pair (N,N) supplies one at N², so the larger bill is strictly larger. At N = 1 the cuts agree.

### Work locally

For 7. Separate three nonnegative exponents by two dividers. Their count grows quadratically. To bound the tail of the squared local bill, extract one factor q from every term after the first and bound every remaining q by 2^(−2σ).

For 8. Compare ζ(1 + t) with the area under x^(−1−t). Meanwhile 4σ approaches two, so the factor ζ(4σ) stays bounded and away from zero.

## What the quotient counts

The numerator alone would count four unrestricted choices of prime exponents adding to j at each prime. For j = 2 this gives ten. We wanted nine. The factor 1 − q² removes exactly one.

For general j the choices number (j + 3)(j + 2)(j + 1)/6, by inserting three separators. Subtract the count at j − 2, taking negative indices as zero. The difference is (j + 1)². The denominator has a local job to do.

### Notes and sources    /    Classical

This is the Dirichlet series for the square of the divisor function. The proof has used the Euler product only in its region of absolute convergence. Which of these computations gives a mean of the zeta function itself?
