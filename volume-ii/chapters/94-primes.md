# When the number of primes grows

## Two orders of filling

Give a lamp at address n the positive score 1/n. Suppose we have room to start with just six lamps. We could light 1 through 6. Or we could choose the first three powers of 2 starting with 1, and multiply each by 1 and 3.

![A rectangular prime box contains 12 but misses 5. The initial shelf contains 5 but misses 12.](figures/box94.svg)

The two lists differ by one exchange. Their squared lengths differ by 1/25 − 1/144. Shall we get the same answer if we keep enlarging them?

## One prime at a time

Allow a real exponent σ greater than zero. At p place a strip

> 1, p^(−σ), p^(−2σ), p^(−3σ), …

Its squared length is 1/(1 − q), where q = p^(−2σ). Stop at exponent J and the fraction of its squared length retained is 1 − q^(J+1).

Choose finitely many primes. Give each its own strip. In the product every tuple of exponents names a different integer and the score at that integer is n^(−σ).

For finite strips the squared lengths multiply by ordinary distributivity. Let their ends recede. Every partial sum has nonnegative terms and is bounded by the product of the full geometric sums. With finitely many primes the rectangular partial sums approach that product.

## How much did the box miss?

Take the first r primes and allow exponents through J in each. Every positive integer through L lies in the box as soon as it contains all primes through L and 2^(J+1) exceeds L. A higher exponent of any prime would already exceed L.

### Result 94.1    The tail beyond a finite box

For σ greater than one half, the omitted squared length is then at most

> sum for n > L of n^(−2σ) ≤ L^(1−2σ)/(2σ − 1).

The last quantity is the area under x^(−2σ) from L to infinity. This gives a common answer for both orders of filling. The boxes may grow at different speeds as long as each fixed initial shelf eventually fits and stays inside.

At σ = 1/2 the initial shelves give harmonic sums, so the boxes cannot stay bounded either.

![A box of nine places extends beyond the first nine integers.](figures/box94new.svg)

## A square box and a crooked shelf

Keep just the primes two and three and allow each exponent to reach two. Take σ = 1. The box reaches as far as 36. Does it do a better job than a shelf stopping at nine?

Write an address in every square. Then replace each address by the reciprocal of its square.

![The box reaches thirty-six but misses five and seven.](figures/trial1603.svg)

| Power of 3 | 1 | 2 | 4 |
| --- | --- | --- | --- |
| 1 | 1 | 2 | 4 |
| 3 | 3 | 6 | 12 |
| 9 | 9 | 18 | 36 |

The common addresses are 1, 2, 3, 4, 6 and 9. The shelf alone holds 5, 7 and 8. The box alone holds 12, 18 and 36. Pair them in that order. Every payment on the shelf is larger than its partner in the box.

We can settle the comparison without knowing the value of the infinite sum. Count places, measure the farthest reach and measure the retained square. Three plausible descriptions give a tie, a victory for the box and a victory for the shelf.

To guarantee all addresses through nine, which primes and which exponents must we admit? The answer 2³, 3², 5 and 7 buys a box of 48 places.

## The old lamp at one

Write ζ(u) for the sum of n^(−u) over positive integers when u is real and greater than one. What fraction of the total squared length belongs to address 1?

> share at one = 1/ζ(2σ).

At each prime independently, give exponent j probability (1 − q)q^j. On a finite set of prime strips the all-zero choice has probability equal to the product of the factors 1 − q. Our calculation gives its limit.

We can also start with the probability of an integer n proportional to n^(−2σ). To ask whether a prime p divides it, sum over n = pm. The answer is q. For two different primes, divisibility by both has probability equal to the product of their two answers.

## Workshop

### 1    An early exchange

Compute the difference between the six-lamp squared lengths at σ = 1 as a single fraction.

### 2    A single strip

Keep exponents 0 through 2 at prime 2 with σ = 1. What fraction of the squared length is lost?

### 3    A common box

How far must the exponents run to include every integer through 100 if all primes through 100 are available?

### 4    An allowance

For σ = 1 find an initial shelf guaranteeing an absolute squared tail at most 1/1000.

## Workshop    /    A longer look

### 5    An exact exponent

Under the normalized integer law, prove that the exponent of p equals j with probability (1 − q)q^j. Include j = 0.

### 6    Several primes

For two distinct primes p and r prove independence of the exact exponents. Does this require an infinite sequence of random choices?

### 7    No solution printed    /    The missing address

Keep all powers of two and three forever. Which positive fraction of the complete squared length do you retain at σ = 1? Leave the answer in terms of ζ(2).

### 8    Investigation    /    Entropy again

Write the information of the integer n in bits under this law. Use an integral estimate to show that its expectation is finite for each σ greater than one half.

## Worked solutions

### 1    An early exchange

The initial shelf gains 1/25 and loses 1/144 relative to the box. The difference is 119/3600.

### 2    A single strip

Here q = 1/4. The lost fraction is q³ = 1/64.

### 3    A common box

Six suffices since 128 exceeds 100. Five misses 64, so six is necessary.

### 4    An allowance

Take L = 1000 in the integral bound.

## Worked solutions    /    A longer look

### 5    An exact exponent

The event of exponent at least j consists of multiples of p^j. Substitution gives probability q^j. Subtract the probability q^(j+1) for the next event. At j = 0 the first event is certain.

### 6    Several primes

The chance that the two exponents are at least j and k is p^(−2σj) times r^(−2σk) by substitution of the product of the powers. Difference first in j and then in k. The answer factors. All probabilities came from one ordinary distribution on the positive integers.

### Normalize only at the end

For 7. First calculate the unnormalized bill by multiplying two geometric sums. Then divide by the full bill. Forgetting this division would give a purported share larger than one.

For 8. The only new tail to control is a constant times the sum of (log n)n^(−2σ). In the integral let x = exp(y). A decaying exponential must now pay for a single factor y.

## A qualification about length

At σ = 1 the squared lengths converge. Set every prime dial to one. The actual scores on the initial shelf now sum to the harmonic sum, which diverges. The same vector has finite squared length and an unbounded reading under this growing experiment.

### Notes and sources    /    Classical

Volume I, Chapter 21 introduced the prime boxes. Taking u = 2σ makes the Euler product there a formula for the squared length of a tensor of strips. We have used positive sums throughout.

What becomes of that length if we multiply two of these infinite lists and let every pair of divisors meet?
