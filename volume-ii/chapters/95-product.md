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

## Assemble the strips

Use all powers of a finite set of primes. Each local squared bill multiplies the others, since the divisor choices are independent across different primes. Include successive primes in increasing order.

For σ > 1/2 the denominator factors in the last expression give four copies of ζ(2σ) in the numerator of the final answer. The factors 1 − q² supply the reciprocal of ζ(4σ). Both limits exist and the divisor is positive.

> sum of τ(n)² n^(−2σ) = ζ(2σ)⁴ / ζ(4σ).

To identify the left side, every finite shelf eventually lies among the allowed integers, and every partial product counts only terms from the full nonnegative sum. The two inequalities give equality.

We have an exact bill for the infinite product of the two lists. We still owe an explanation of which finite measurements converge to it.

## Cut before or after?

Cut both original lists at N. The new product has readings r_N(n)n^(−σ), using the restricted divisor count on [page 1573 (Chapter 91)](91-divisors.md). Its squared length is exactly the long fourth mean from Chapter 92 with the new scores.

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

### 7    Three strips

At a single prime find the multiplicity at exponent j for three factors. Can you bound the corresponding squared bill by a product converging for every σ greater than one half?

### 8    Approach the edge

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

### Notes and sources

This is the Dirichlet series for the square of the divisor function. The proof has used the Euler product only in its region of absolute convergence. Which of these computations gives a mean of the zeta function itself?
