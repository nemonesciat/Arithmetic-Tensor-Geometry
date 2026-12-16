# Where the series cannot go

## A division we have yet to earn

Can an average of arrows of length one have length zero? The five lamps gave us many examples. Turn by a fifth of a revolution after each arrow and the five cancel exactly.

For a real number b > 0 choose weights

> w(t) = e^(−t) t^(b−1) / Γ(b),      t > 0.

Their integral is one. Write M[g] for the integral of g(t) w(t) over all positive t. Dividing by the positive real number Γ(b) gives

> Γ(b + ic)/Γ(b) = M[exp(ic log t)].

We are averaging unit arrows. For b close to zero, considerable weight can fall where log t changes very rapidly.

### Move the problem

Suppose Γ(b + ic) vanished. The recurrence on page 755 would force Γ(b + n + ic) to vanish for every positive integer n.

So we can leave c fixed and study what happens very far to the right. How do the weights move when b grows?

## The width of the crowd

We can find the balance point of these weights without drawing the curve. Multiplication by t raises the Gamma parameter by one.

> M[t] = Γ(b + 1)/Γ(b) = b.

Do it twice. We get M[t²] = b(b + 1). Expand the square around the balance point.

> M[(t − b)²] = b(b + 1) − 2b² + b² = b.

![Intervals one root mean square distance each side of the mean on a relative scale at three values of b.](figures/crowd41.svg)

The root mean square distance is √b. The distance from zero is b. In units of that distance our spread is only 1/√b.

### A question about turning

Two nearby inputs need not give nearby angles if the clock turns too quickly. In the new coordinate u = t/b, how much can log u change near 1?

## Keeping most arrows together

Turn the whole picture back by c log b. This preserves the length of its average. The arrows now read exp(ic log u), with u = t/b.

For u ≥ 1/2 the absolute slope of log u is at most 2. The distance from 1 to a point on the unit circle is at most the length of the arc. Hence

> |exp(ic log u) − 1| ≤ 2|c| |u − 1|.

For u < 1/2 the distance between two unit arrows is at most 2. But now |u − 1| exceeds 1/2, so the distance is at most 4|u − 1|.

![Two arrows and the chord between them. Even the longest chord is bounded by the diameter.](figures/arc41.svg)

Both cases are covered by K |u − 1| with K = 4 + 2|c|. The constant can be large. What matters is that increasing b leaves it unchanged.

## Gamma cannot vanish

Set D = M[|u − 1|]. The weighted mean of the square of |u − 1| − D cannot be negative. Expanding that square gives

> D² ≤ M[(u − 1)²] = 1/b.

The triangle inequality for integrals and the previous page now give

> |M[exp(ic log u)] − 1| ≤ K/√b.

When b > K² the average lies strictly less than one unit from the point 1. It cannot be zero. Turning the arrows back leaves a nonzero average, so Γ(b + ic) is nonzero that far to the right.

### Return by whole steps

Take any z with positive real part. Choose an integer n so large that Γ(z + n) is nonzero by this estimate. Repeated use of the recurrence gives

> Γ(z + n) = z(z + 1) … (z + n − 1) Γ(z).

A zero at the start would survive every step. This proves that Γ has no zeros on its original half-plane.

We have used a quadratic measurement to control a complex average. Its usefulness here comes from the exact second moment supplied by the recurrence.

## Continue the reciprocal

Write H(z) = 1/Γ(z) on Re z > 0. A nonzero denominator makes the reciprocal holomorphic by the difference quotient rule. The recurrence becomes

> H(z) = z H(z + 1).

This formula has a useful direction. The input on the right lies one step farther into familiar territory.

![A point at minus two and a half moves three units to the right before the recurrence is used backwards.](figures/steps41.svg)

For any z choose n ≥ 1 so that Re(z + n) > 0. Define

> H(z) = z(z + 1) … (z + n − 1) / Γ(z + n).

Choosing n + 1 gives exactly the same answer by the recurrence at z + n. All admissible choices therefore agree.

The same n works in a small disk around z. On that disk the expression is holomorphic. This constructs an entire function H.

## A map of the exceptional points

The denominator in the formula for H never vanishes. Its numerator exposes every zero. Exactly one factor vanishes at each of

> 0, −1, −2, −3, … .

Near −2, for instance, use three steps. We get

> H(z) = (z + 2) U(z),    U(z) = z(z + 1)/Γ(z + 3).

Since U(−2) = 2, this is a simple zero. The same reasoning works at each listed point.

### Turn the fraction over

Near −2 the reciprocal is 1/(z + 2) times the holomorphic function 1/U(z). We call this a simple pole. More generally, a pole of order m at a has the form

> V(z)/(z − a)^m,      V(a) ≠ 0,

with V holomorphic near a and m a positive integer. A function holomorphic apart from isolated poles is called meromorphic.

We now use Γ for the meromorphic function 1/H. It agrees with the integral wherever the integral was originally defined.

## When a hole can be filled

At z = 0 the formula

> [exp(z) − 1]/z

asks for division by zero. But the exponential series gives 1 + z/2! + z²/3! + … at every nearby nonzero point. Giving the expression the value 1 at zero fills the hole holomorphically.

### Count the factors

Suppose the numerator has a zero of order m and the denominator has one of order n. By the first unequal coefficient argument, the quotient near a is

> (z − a)^(m−n) U(z)/V(z)

where U and V are holomorphic and both are nonzero at a. If m ≥ n the missing value can be filled. This is a removable singularity. If m < n a pole remains.

![Three examples compare the orders of vanishing in the numerator and denominator.](figures/orders41.svg)

This rule is local. We need only count factors near the point we are examining.

## Recovering zeta

Return to the product on page 752. On Re s > 1 we can now solve for ζ. Write the answer using our entire reciprocal.

> ζ(s) = 2 π^(s/2) ξ(s) H(s/2) / [s(s − 1)].

The right side makes sense everywhere except possibly at 0 and 1. It is a continuation because it is holomorphic off those points and agrees with the original series throughout its half-plane.

### At zero

Use H(s/2) = (s/2) H(1 + s/2). The factor s cancels. Near zero we have

> ζ(s) = π^(s/2) ξ(s) H(1 + s/2) / (s − 1).

Since ξ(0) = 1/2 and Γ(1) = 1, we obtain

> ζ(0) = −1/2.

The original series at zero would add 1 forever. Its partial sums tend to infinity. The number −1/2 is the value of the continued function, obtained from a different expression agreeing with the series where it converges.

## The one pole that remains

The formula after cancellation gives a particularly useful entire function

> L(s) = π^(s/2) ξ(s) H(1 + s/2).

Away from one it equals (s − 1) ζ(s). Use Γ(3/2) = √π/2 and ξ(1) = 1/2. Then

> L(1) = √π (1/2) (2/√π) = 1.

There is no cancellation left at one. We can isolate its contribution by writing

> ζ(s) = 1/(s − 1) + [L(s) − 1]/(s − 1).

The second quotient has a removable singularity. Its value there is L′(1). The coefficient of 1/(s − 1) is called the residue at this simple pole. For ζ it is 1.

### Check against real areas

Chapter 36 squeezed (s − 1) ζ(s) toward 1 as s approached one from the right on the real axis. We now know the same limit holds along every complex approach.

## Problems • reading a quotient

### 1   A safe distance

Use K = 4 + 2|c|. How many whole steps suffice to rule out a zero of Γ at 1/2 + 3i by our estimate? Would the answer locate the first place the average is nonzero?

### 2   One factor left

Compute the limit of H(z)/(z + 3) at −3. Use four steps. What is the residue of Γ there?

### 3   A false pole

Classify the singularity at zero of each expression and fill any removable hole.

> H(s/2)/s,       H(s/2)/s²,       H(s/2)²/s.

### 4   A domain for uniqueness

Suppose another function is holomorphic off 1 and agrees with the Dirichlet series in its original half-plane. Explain why its values away from 1 have already been fixed.

### 5   At a negative even integer

Use L(s) to decide the value of ζ(−2). What more would we have to know to claim a simple zero?

## Solutions • counting the factors

### 1   An intentionally loose bound

K is 10. We need 1/2 + n > 100, so 100 steps suffice. Once a nonzero value is reached, the recurrence rules out a zero all the way back to the starting point.

### 2   At minus three

Cancel z + 3. The remaining product is (−3)(−2)(−1)/Γ(1) = −6. Taking its reciprocal gives residue −1/6.

### 3   Near zero

H(s/2) = (s/2) H(1 + s/2), with the last factor tending to 1. The answers in order are a removable hole with value 1/2, a simple pole with residue 1/2, and a removable hole with value 0.

### 4   Around the missing point

Two points in the punctured plane can be joined by segments with a small detour around 1 if necessary. The domain is connected. Apply the identity theorem there.

### 5   What might vanish twice?

H(1 + s/2) has a simple zero at −2, so ζ(−2) = 0. To keep the order at one we need ξ(−2) ≠ 0. Reflection gives ξ(−2) = ξ(3), positive by the real product.
