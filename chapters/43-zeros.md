# What symmetry can forbid

## Four places for one zero

Put a mark at 1/4 + 2i. If the mark represented a zero of ξ, where else would we have to put marks?

![Reflection and conjugation give four illustrative points. The diagram illustrates the symmetry only.](figures/orbit43.svg)

Reflection about 1/2 is a half turn. Conjugation is a flip across the horizontal axis. Together they fill the four corners. All four lie away from the middle line.

### Can a function really do this?

Write w = s − 1/2 and a = 1/4 + 2i. The polynomial

> P(s) = (w² − a²)(w² − conj(a)²)

has precisely those four zeros. It has real coefficients and is even in w. On the real axis it is strictly positive, since a² is nonreal.

To exclude points we need another property. Our first one comes from unique factorization.

## Build the product one prime at a time

Fix s = x + iy with x > 1. Take all primes p ≤ N. For each one expand a geometric series with ratio p^(−s). Its length ratio is p^(−x) < 1.

> P(N,s) = product of 1/(1 − p^(−s)) over p ≤ N.

![Exponents of two and three address the integers in a corner of the product. The first missing prime is five.](figures/box43.svg)

Every term in this finite product of infinite series has a unique address. Truncate each exponent first and expand the finite box. Absolute values sum to at most the corresponding product at x, so passing to larger boxes is legitimate.

The result includes every integer up to N exactly once, and perhaps many larger ones. The omitted terms have total length at most the tail beyond N on page 747. Thus P(N,s) tends to ζ(s).

## Could a product fade to zero?

Each finite product is nonzero. This alone proves very little. Multiplying by 1/2 at every step gives a sequence of positive numbers tending to zero.

Look instead at the reciprocals. Since 1 + u ≤ exp(u) for u ≥ 0,

> |1 − p^(−s)| ≤ 1 + p^(−x) ≤ exp(p^(−x)).

Multiply these upper bounds. The sum of p^(−x) over any finite set of primes is at most ζ(x) − 1. Taking reciprocals gives

> |P(N,s)| ≥ exp(1 − ζ(x)).

### A floor independent of the cutoff

For fixed x > 1 the right side is strictly positive and contains no N or y. Taking the limit proves ζ(s) ≠ 0 throughout the open half-plane x > 1.

As x decreases to one, this floor sinks to zero. Even the sharper bound in Problem 1 tends to zero here. Our argument has reached a boundary. The next move will compare three heights at once.

## Why three heights?

A prime supplies a rotating arrow. Suppose its angle is u. Reading at twice the height gives angle 2u. Can we add a stationary contribution and make a reading that never falls below zero?

Expand the square and use the double-angle formula. This gives a trigonometric identity of Mertens. See [31] on page 864.

> 3 + 4 cos u + cos(2u) = 2(1 + cos u)².

![The three weighted cosine contributions combine to a nonnegative square. At half a turn their sum touches zero.](figures/positive43.svg)

We have one extra requirement. We know how to multiply prime factors, while this identity asks us to add their contributions. A real logarithm of a length will change multiplication into addition.

What does the logarithm of the length of one geometric series look like?

## Listen to one prime

Hold u fixed. For 0 ≤ r < 1 put

> F(r) = −log |1 − r exp(iu)|.

Squaring the length inside gives 1 − 2r cos u + r². Differentiate minus half its real logarithm.

> F′(r) = (cos u − r)/(1 − 2r cos u + r²).

This is the real part of exp(iu)/(1 − r exp(iu)), as multiplying by the conjugate denominator shows. Expand the denominator by the geometric series and integrate from zero to r.

> F(r) = Σ r^k cos(ku)/k,      k ≥ 1.

### Why integration works

On the entire interval from zero to r the derivative series after k = m has tail bounded by r^m/(1 − r). Its omitted area is at most r times that bound. Also F(0) = 0.

For one prime choose r = p^(−x) and u = −y log p. We have just found the logarithm of the length of its Euler factor, using only a real logarithm.

## A product that cannot shrink

For each prime read the previous formula at angles 0, u and 2u with weights 3, 4 and 1. At every positive index k the combined term is

> (r^k/k) [3 + 4 cos(ku) + cos(2ku)] ≥ 0.

Sum over k, then over the finitely many primes up to N. The logarithm of the combined product of lengths is nonnegative. Exponentiate and let N grow. Continuity of multiplication gives

> ζ(x)³ |ζ(x + iy)|⁴ |ζ(x + 2iy)| ≥ 1.

![Three heights on a vertical line approach the boundary together. The middle reading occurs four times.](figures/three43.svg)

This holds for x > 1 and every real y. We shall now hold a nonzero y fixed and move the three points toward the line x = 1.

## Why the fourth power matters

Suppose ζ(1 + iy) = 0 for some fixed y ≠ 0. Write x = 1 + h with h positive and small.

### At height zero

The pole is simple. Since h ζ(1 + h) tends to 1, the first reading has length at most 2/h for sufficiently small h.

### At height y

The function is holomorphic here. Its difference quotient has a finite limit. Under our assumption this means |ζ(1 + h + iy)| ≤ C h for some fixed C.

### At height 2y

The point 1 + 2iy is away from the pole. Continuity supplies a fixed upper bound D for this last reading.

Combining the three estimates would give

> 1 ≤ (2/h)³ (C h)⁴ D = 8 C⁴ D h.

The right side tends to zero. This is impossible. We have proved the classical zero-free line theorem for ζ at real part one. At height zero there is a simple pole.

## Left of the mirror

For Re s > 1 every factor of the completed product for ξ is nonzero. The preceding argument also covers Re s = 1 away from the pole, and ξ(1) = 1/2. Thus ξ has no zeros on or to the right of that line.

Reflection now excludes every point with Re s ≤ 0 for ξ.

![Only the open vertical strip remains for zeros of xi. Negative even integers are indicated as separate zeros of zeta.](figures/strip43.svg)

### Translate back to zeta

Recall (s − 1) ζ(s) = π^(s/2) ξ(s) H(1 + s/2). On the left the only zeros come from H. Its argument must be 0, −1, −2 and so forth. Hence the zeros there are

> −2, −4, −6, … .

Each is simple. These are called the trivial zeros. At zero itself we already found ζ(0) = −1/2.

## What remains inside?

In 0 < Re s < 1, the factors apart from ξ in the expression for ζ are holomorphic and nonzero. Thus ζ and ξ have the same zeros there with the same orders. These are the nontrivial zeros.

For real s, Chapter 37 bounded ξ(s) strictly above zero. No zero lies on the horizontal stretch inside the strip. On the vertical middle line we have a real reading whose sign may change.

### State the remaining question precisely

The region between the vertical lines through zero and one is called the critical strip. Its vertical bisector is the critical line.

The Riemann hypothesis asserts that every nontrivial zero has real part 1/2.

The strip proof permits a quartet like the one on page 776. The zero-free line argument worked because a possible zero, its double-height companion and a pole could all be approached from the region of the convergent Euler product.

At an interior point we cannot take that same limit from x > 1. Identifying the place where a proof uses its hypotheses is one way to see what a stronger argument would have to supply.

## Problems • how far can a bound reach?

### 1   A second floor

Show that 1 + u ≤ 1/(1 − u) for 0 ≤ u < 1. Use the finite products to deduce |ζ(x + iy)| ≥ 1/ζ(x) for x > 1.

### 2   Design the weights

Look for real numbers A, B so that A + B cos u + cos(2u) is a constant multiple of (1 + cos u)² for every u. Recover the constant and both weights.

### 3   A near miss

The expression 1 + cos u is nonnegative too. Repeat the argument with just two readings at heights zero and y and weights 1 and 1. Why does the final contradiction disappear?

### 4   A zero with company

If a holomorphic function satisfies the two symmetries of ξ, prove that an off-axis zero and its three distinct companions have the same order. What happens to the number of distinct companions on the middle line?

## Solutions • what survives the limit

### 1   A sharper floor

Multiplying by 1 − u leaves 1 − u² ≤ 1. Thus each reciprocal factor has length at most 1/(1 − p^(−x)). The finite product of these bounds is at most ζ(x). Invert and pass to the limit.

### 2   The coefficients

Set v = cos u. The expression becomes A − 1 + Bv + 2v². The quadratic coefficient fixes the multiple at 2. The others give B = 4 and A = 3.

### 3   Exact balance

The same computation gives ζ(x) |ζ(x + iy)| ≥ 1. A simple pole paired with a simple zero gives an upper bound (2/h) C h = 2C. It need never fall below 1. We needed the zero to occur more times than the pole in our product.

### 4   Local coordinates

Reflection sends a step h to −h. Conjugation conjugates the step and the value. In the reflected series the leading coefficient gains a sign according to its degree. In the conjugate series it is conjugated. Neither operation changes the first nonzero degree. On the middle line away from the real axis there are just two points in the orbit.
