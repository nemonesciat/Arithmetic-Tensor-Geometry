# A common half-plane

## Two ways to read the same number

Imagine covering the right half of a drawing with a sheet of paper. Two curves enter at the same height. Can we tell whether they meet again? Usually we cannot even tell which one will emerge higher.

Our two formulas agree along a thin real interval. We now want to move straight up off that interval, from 2 to 2 + i. One formula already works there.

> ξ(s) = 1/2 + s(s − 1) S(s) / 2.

The other records an experiment. We measured the area contributed by every positive lamp, then added the areas.

> s(s − 1) π^(−s/2) Γ(s/2) ζ(s) / 2.

### What remains to prove

At 2 + i the second expression asks us to raise positive numbers to complex powers, add infinitely many rotating terms and integrate over an unbounded interval.

If those operations produce a holomorphic function throughout the half-plane to the right of one, Chapter 39 will do the comparison for us. We need never calculate either answer at 2 + i.

## A clock for each integer

Write s = x + iy. For a positive real base a, use its ordinary real logarithm and put

> a^s = exp(s log a).

The addition law for the exponential gives the laws for multiplying powers. In particular, the reading for integer n is

> n^(−s) = n^(−x) exp(−iy log n).

![The same vertical step turns the arrows for 2, 4 and 8 through a quarter, a half and three quarters of a turn clockwise.](figures/clock40.svg)

Hold x fixed. As y increases, the arrow keeps its length and turns clockwise for n > 1. The arrow for 1 never moves.

### A step we can see

Take y = π/(2 log 2). Since log 4 = 2 log 2, the arrow for 4 has turned twice as far as the one for 2. The arrow for 8 has made three quarters of a turn. The arrow for 16 would point home. The drawing gives each arrow unit length to show the turns.

What happens to the lengths if we move one step to the right instead?

## A fence for every height

One step to the right divides the nth length by n. The first arrow stays fixed. The others shrink at different rates.

Fix a real number a > 1. Everywhere in x ≥ a we have

> |n^(−s)| = n^(−x) ≤ n^(−a).

For n > N the rectangle of width one and height n^(−a) fits under the decreasing curve u^(−a) on [n − 1,n]. Summing rectangles gives

> Σ |n^(−s)| ≤ N^(1−a)/(a − 1),     n > N.

![The bound for the tail beyond N at three distances from the line x equals one.](figures/tail40.svg)

### What the estimate buys

The same N works at every height y. This is uniform convergence on x ≥ a. The price rises sharply when a moves toward one.

We have proved existence of the complex sum. Why should its difference quotients converge?

## The cost of a derivative

For a moment keep only finitely many terms. Differentiating n^(−s) brings down −log n. A second derivative costs another log n.

Let a = 1 + 2d with d > 0. We can pay both bills out of one power of n. Put v = d log n. The exponential series for v ≥ 0 gives

> v ≤ exp(v),       v² ≤ 2 exp(v).

Consequently

> (log n)² n^(−a) ≤ (2/d²) n^(−1−d).

The sum on the right converges by the preceding page. The same argument with v pays for a single logarithm.

### Why keep a little room?

If x is greater than one, choose d = (x − 1)/3. A step h of length below d leaves at least the margin 2d. We can use the estimate even while the input is moving.

The next page uses this spare room to bound the error in a difference quotient. The direction of the step will play no part.

## One estimate for the whole series

From the exponential series, the terms of degree two and higher have combined length at most

> |exp(w) − 1 − w| ≤ |w|² exp(|w|)/2.

Indeed, each factorial starting at 2! contains at least twice the factorial two places earlier.

Put w = −h log n. Subtract the proposed derivative from the difference quotient of the nth term. Its error is at most

> (|h|/2) (log n)² n^(−x+|h|).

For |h| < d this is at most |h| n^(−1−d)/d². Add first to a finite cutoff. All three sums converge, so the inequality survives as the cutoff goes to infinity.

### A complex derivative

The total error goes to zero with |h|. We have proved, for Re s > 1,

> ζ(s) = Σ n^(−s),    ζ′(s) = −Σ (log n) n^(−s).

Here and below these sums start at 1. The first term of the derivative is zero, just as the stationary clock predicted.

## An integral with two ends

For z = b + ic define

> Γ(z) = ∫₀∞ e^(−t) t^(z−1) dt,     b > 0.

Take the absolute value of the integrand. The oscillation disappears, leaving the real Gamma integrand with parameter b. Its area is finite by Chapter 36.

![The integral is split at one. The distances to the two ends are controlled by different factors.](figures/ends40.svg)

Why split at one? For t > 1 a larger exponent makes the integrand larger. For t < 1 the ordering reverses. For instance, 4 and 1/4 exchange places when the exponent changes from 1 to −1.

### The derivative we expect

A change h multiplies the integrand by exp(h log t). The linear term proposes one extra factor log t. Near zero this factor is unbounded. We need to see whether the area can absorb it.

## Paying for both ends

Choose d = b/3. Divide the exponential remainder by |h| as before. For 0 < |h| < d the resulting error inside the integral is bounded by

> (|h|/2) e^(−t) t^(b−1) (log t)² exp(d |log t|).

Use v = d |log t| and v² ≤ 2 exp(v). The last two factors together cost at most 2 exp(2d |log t|)/d².

### Below one

Here exp(2d |log t|) = t^(−2d). The remaining power of t is d − 1. Its integral from zero to one is 1/d.

### Above one

Here the same exponential is t^(2d). The upper integral is bounded by Γ(b + 2d) after we take out the constant |h|/d².

Thus the total error is at most

> (|h|/d²) [1/d + Γ(b + 2d)].

A single logarithm is integrable too, since |u| ≤ 1 + u². We have proved that Γ is holomorphic on Re z > 0, with derivative obtained by inserting log t into the integral.

## Where the two roads meet

The series asks for Re s > 1. The integral at z = s/2 asks for Re s > 0. Their common region is the smaller of the two.

![The Gamma factor and Dirichlet series share the open half-plane to the right of one. A short segment lies inside it.](figures/region40.svg)

The factor π^(−s/2) is an exponential of a linear function, hence entire. Products preserve complex differentiability. We may now compare two holomorphic functions on a connected open set. In fact the straight segment between any two of its points stays inside it.

For real s > 1, Chapters 36 and 37 give equality. The identity theorem therefore gives

> ξ(s) = s(s − 1) π^(−s/2) Γ(s/2) ζ(s) / 2

throughout Re s > 1. In particular the two readings at 2 + i agree.

## An unexpected saving

Think of the work we could have done. We might have repeated the change of scale for every lamp with a complex exponent, estimated every tail again and split the resulting integral at one.

Instead, the change of scale was proved once with real positive weights. There the geometric picture of adding areas is especially clear. Complex differentiability has carried the equality to every height.

### Read the formula backwards

On the common half-plane we have

> 2 π^(s/2) ξ(s) = s(s − 1) Γ(s/2) ζ(s).

At s = 2, the Gamma factor is Γ(1) = 1. The formula reduces to ξ(2) = ζ(2)/π, a check we can perform with real areas.

Suppose we now wish to recover ζ by division. Which factors might vanish?

For positive real z, Γ(z) integrates a positive function. A rotating integrand can cancel. Before dividing by Γ at a complex point we owe a proof that this particular rotation never cancels completely.

## Problems • clocks and margins

### 1   A fourth clock

Set s = 2 + iπ/(2 log 2). Find the readings for 2, 4, 8 and 16, including their lengths. Verify the multiplication law using 8 and 2.

### 2   A uniform promise

For every real y, how many terms suffice to guarantee an error at most 1/100 in the series at 2 + iy? Give a sufficient count at 3/2 + iy as well.

### 3   A moving exponent

Show directly that Γ(z + 1) = z Γ(z) for Re z > 0. Start with the derivative of e^(−t) t^(z) on a closed interval away from zero. Explain both endpoint limits.

### 4   A thin witness

Imagine that our real calculation had succeeded only at 2 + 1/n for every positive integer n. Would our comparison have gone through? What if it had succeeded only at the positive integers greater than one?

## Solutions • what the estimates say

### 1   Four directions

The readings in order are −i/4, −1/16, i/64 and 1/256. The product (i/64)(−i/4) is 1/256. Adding the two angles makes a full clockwise turn.

### 2   The cost of approaching one

At x = 2 the bound is 1/N, so 100 terms suffice. At x = 3/2 the bound is 2/√N. Requiring √N ≥ 200 gives 40,000 terms. These counts allow for every direction of every omitted arrow.

### 3   The recurrence

The derivative is z e^(−t) t^(z−1) − e^(−t) t^(z). Integrate its real and imaginary parts. The endpoint term has length e^(−t) t^(Re z), which tends to zero at both ends. Thus z Γ(z) − Γ(z + 1) = 0.

### 4   Inside the region

The first sequence accumulates at 2 inside our half-plane. The integers have no finite accumulation point. The function sin(πs), defined by the exponential formula, vanishes at every integer and is nonzero at 3/2. We could add it to one reading without changing any integer test.
