# The functional equation

## Which number is opposite two?

On a number line the answer depends on where we put the mirror. With the mirror at zero we obtain −2. With it at 1/2 we obtain −1.

Why should a sum over the positive integers choose the second mirror?

![The labels two and minus one are equally far from a half. The corresponding scale weights are exchanged.](figures/mirror42.svg)

Read the Dirichlet series alone and there is little to suggest such a pairing. At 2 it adds the inverse squares. At −1 its proposed terms grow like 1, 2, 3 and so on.

We shall rebuild the equation in three moves. Watch for the exact moment at which the number one enters the reflection s becoming 1 − s. It enters before we ever divide by Gamma.

## First move • change the spacing

A Gaussian lamp at distance x contributes exp(−πx²). Move every integer lamp to √t times its old position. Its new contribution is exp(−πtn²). The total, including the lamp at zero, is Θ(t).

![On a line with spacings two and one half, the same length contains different numbers of fundamental cells.](figures/spacing42.svg)

The dual lattice has spacing 1/√t. Chapter 31 showed that the Fourier transform of our Gaussian is the same Gaussian. Chapter 34 supplied the reciprocal cell length in Poisson summation. Together these give

> Θ(t) = Θ(1/t)/√t.

The prefactor counts cells per unit length. For a square grid the two coordinate factors multiply to 1/t. A change of dimension will change our mirror.

## Second move • weigh each scale

Separate the origin and pair the lamps at n and −n. Writing Θ = 1 + 2R gives

> R(t) = R(1/t)/√t + (1/√t − 1)/2.

Now use relative widths dt/t. Under v = 1/t they become −dv/v. Reversing the endpoints removes the minus sign. The scale weight changes as follows.

![The exponent s over two loses one half to the cell factor and then changes sign under inversion.](figures/weight42.svg)

In ordinary symbols the entire calculation is

> t^(s/2) t^(−1/2) = v^[(1−s)/2].

This is the birth of the reflection. The power on the right has exactly the original form with a new label. Solving for that label gives 1 − s.

## Third move • account for the origin

For real s > 1 split the weighted R integral at one. The upper half is A(s). The transformed part involving R is A(1 − s). What is left?

The correction contributes half the difference of two elementary integrals on (0,1). In relative widths their powers are (s − 1)/2 and s/2. Since the integral of t^(a) dt/t there is 1/a for a > 0, we get

> 1/(s − 1) − 1/s = 1/[s(s − 1)].

### A useful check at two

The two terms are 1 and 1/2. Dropping the correction would lose exactly 1/2 in ζ(2)/π. Most of the answer would disappear with one lamp.

Consequently the completed function takes the form

> Λ(s) = A(s) + A(1 − s) + 1/[s(s − 1)].

Every term on the right is defined off 0 and 1 in the complex plane. The two A terms exchange places under reflection. The last term stays fixed.

## What the completion completes

For Re s > 1 the original computation and Chapter 40 identify

> Λ(s) = π^(−s/2) Γ(s/2) ζ(s).

Chapter 41 continued the factors. At negative even integers a Gamma pole meets a zeta zero. To interpret the product there, first simplify it away from the exceptional points using page 763.

> Λ(s) = 2 ξ(s) / [s(s − 1)].

This formula fills those holes. It is also the expression on the previous page by the construction of ξ. At 0 and 1 it has genuine simple poles because ξ takes the value 1/2 at each.

### The functional equation

As meromorphic functions, and with the indicated values filled in, we have

> Λ(s) = Λ(1 − s).

Multiplying by s(s − 1)/2 removes both poles and preserves the reflection. For every complex number s we obtain

> ξ(s) = ξ(1 − s).

## Walking the equation backwards

We know a convergent series at 2. Let us use it to compute a value at −1. The completed equation gives

> Λ(−1) = Λ(2) = ζ(2)/π.

The Gamma recurrence gives Γ(1/2) = (−1/2) Γ(−1/2), hence Γ(−1/2) = −2√π. Put this into the left side.

> Λ(−1) = √π (−2√π) ζ(−1).

Combining the two readings,

> ζ(−1) = −ζ(2)/(2π²).

### What this number measures

The inverse squares add to about 1.645. The continued value is therefore about −0.0833. Meanwhile the first N positive integers add to N(N + 1)/2 and grow without bound.

There is no ambiguity if we name the operation. Here we used reflection of a meromorphic function. Ordinary addition of the positive integers has no finite result.

## Look down the middle

Write s = 1/2 + w. Reflection now acts by replacing w with −w. The power series of ξ about the midpoint has only even powers, since changing the sign must leave every coefficient unchanged.

### A second operation

Conjugating our integrals conjugates their values. On the vertical line s = 1/2 + iy, reflection and conjugation arrive at the same point. Therefore

> ξ(s) = ξ(1 − s) = conj(ξ(s)).

![At a point on the vertical middle line the half turn about one half and reflection across the real axis have the same endpoint.](figures/cross42.svg)

A real continuous function cannot pass from positive to negative without passing through zero. We can detect a zero on this line by a sign change of a real reading. That test alone misses even order zeros and it says nothing about points away from the line. What other information can we bring to bear?

## Problems • change the mirror

### 1   A different grid

For a square grid the full lamp total is Θ(t)². Its scale factor is 1/t. Keep the weight t^(s/2) and invert the scale. Find the reflected label and its fixed point. Repeat for d independent coordinates.

### 2   A missing contribution

Take real s = 3. Find the central correction directly by integrating (1/√t − 1)t^(3/2)/2 with relative widths from zero to one. Check it against the rational term.

### 3   Another backward step

Express ζ(−3) in terms of ζ(4) and π. Predict its sign before performing the final division.

### 4   An even function in disguise

Prove that ξ′(1/2) = 0 directly from reflection. Can reflection alone tell whether the graph on the real axis bends upwards or downwards there?

## Solutions • three checks and a limit

### 1   A dimension enters

Multiplying by t^(−1) and inverting gives the power (2 − s)/2. The fixed label is 1. In d dimensions the product of d cell factors is t^(−d/2). The new label is d − s and its fixed point is d/2. This calculation concerns the scale weight. A complete integral argument must also handle the origin and convergence.

### 2   The central lamp

With ordinary widths the integrand is (1 − √t)/2. Its area is (1 − 2/3)/2 = 1/6, as predicted by 1/(3 × 2).

### 3   Alternating signs

Γ(−3/2) = Γ(−1/2)/(−3/2) = 4√π/3. Both Gamma factors are positive, so the answer is positive. Equating (4π²/3) ζ(−3) with ζ(4)/π² gives

> ζ(−3) = 3 ζ(4)/(4π⁴).

### 4   Zero slope

The difference quotients with opposite steps are negatives of one another. Their common limit is zero. The two functions 1 + w² and 1 − w², with w = s − 1/2, have the same reflection and opposite curvatures.
