# A bell at every integer

## Cut the line into strips

Imagine printing a Gaussian on a long sheet of transparent film. Cut the film at every integer. Slide the pieces onto the same unit interval, keeping their left edges together. Where the pieces overlap, add their heights.

![Five consecutive intervals under a bell are cut apart and translated to the same interval. Matching ticks show the shared position within each strip.](figures/cut32.svg)

A mark one quarter of the way across the stack receives contributions from the original positions

> … , −7/4, −3/4, 1/4, 5/4, 9/4, … .

We have lost the address of the strip that supplied each contribution. Yet some measurements of the original bell can still be recovered exactly from the stack.

### Which measurements survive?

Place a wave along the original sheet. For the wave to give the same reading after stacking, it would help if every mark that lands at the same position also lands at the same stage of a turn.

How many turns can the wave make in one strip?

## Two views of the same sum

Fix a positive number t. Write b(x) = e^(−πtx²). We keep t fixed while x moves. The stack on the first page suggests the sum

> P(x) = Σ b(x + n).

Here and throughout the chapter n runs through all integers unless we give a range. At position x we include one height from each strip. Equivalently, the graph of b(x + n) is a bell centered at −n. There is a bell at every integer. This way of making a repeating function from a function on the line is called periodization.

![Several translated bells and their summed profile for t equal to two. The height of the sum repeats between neighboring integers.](figures/stack32.svg)

The drawing uses t = 2 so the dips between bells are easy to see. With t = 1 the sum looks much flatter.

### A sum still needs a meaning

Begin with just the terms from −N to N. Call their sum S(N,x). Increasing N adds two more bells. These finite sums are continuous. We must show they settle down and that the resulting profile is continuous too.

## One bound for a whole strip

Take 0 ≤ x ≤ 1 and an integer j ≥ 2. The two bells with centers at j and −j are each at least j − 1 units away. Moving x toward one of them moves it away from the other.

![A unit strip between distant centers. The nearer end of the strip is at least j minus one units from either center.](figures/distance32.svg)

Let q = e^(−πt). Then 0 < q < 1. Each height is at most q raised to the power (j − 1)². Since (j − 1)² ≥ j − 1, each is at most q^(j − 1).

### Add up everything missing

For N ≥ 1, the first missing pair has j = N + 1. Its bound is 2q^N. The next bound is 2q^(N + 1), and so on. The geometric series gives

> 0 ≤ P(x) − S(N,x) ≤ 2q^N / (1 − q).

Indeed every finite extension obeys this bound, so the increasing partial sums are bounded and have a limit. The right side tends to zero independently of the position in the strip.

## A seam that disappears

What happens when we move one unit to the right? In the finite sum, shifting x by one changes the addresses from −N through N to −N + 1 through N + 1.

![The two rows share all the middle addresses. One address leaves at the left and another enters at the right.](figures/seam32.svg)

Subtract the two rows. Only the ends remain.

> S(N,x + 1) − S(N,x) = b(x + N + 1) − b(x − N).

For fixed x both heights vanish as N grows. Wherever the sum converges at x, it therefore converges at x + 1 with the same value. The identity read backwards gives the same conclusion one unit to the left.

Every real position is an integer shift of a point in the first strip. We have proved existence everywhere and the periodicity rule

> P(x + 1) = P(x).

In particular the stack has the same reading at its two ends. We may join them to make a ring.

## Can the stack develop a jump?

Page 589 gives us uniform convergence on the unit interval. This means a single choice of N makes the error small at every position at once. The choice may depend on t and on our tolerance.

Choose a point a in the strip. Compare the infinite stack at a and at a nearby point x by taking a detour through the finite stack.

![Three comparisons link the two infinite readings by way of the two finite readings. Each cost must be less than one third of the tolerance.](figures/bridge32.svg)

### Spend the tolerance in thirds

First choose N so that the uniform error is below one third of the tolerance. This pays for each of the two vertical comparisons.

Now keep N fixed. The finite stack is continuous at a, so bringing x close enough to a makes the middle comparison cost less than the remaining third. By the triangle inequality the full change is below the tolerance.

At an integer, approach from the right using the beginning of the strip and from the left using the end. The limiting values agree by page 590. Thus P is continuous on the whole line.

## The waves that fit

A turn at frequency m gives the arrow E(mx). Shifting the position by an integer n multiplies this arrow by E(mn). To preserve the arrow for every integer shift, it is necessary that E(m) = 1. Taking n = 1 already asks for that.

![At positions zero through four a frequency of one repeats its arrow. A frequency of one half alternates between opposite arrows.](figures/fit32.svg)

A real number of turns returns to the starting arrow precisely when it is an integer. Conversely if m is an integer, every mn is an integer. The test is complete.

### The dual lattice returns

On page 296 we looked for arrows pairing to whole numbers with all lattice vectors. In one dimension the pairing is just multiplication. The lattice of integer positions has the integers as its dual.

Here is the same condition in an experiment. If we want the correcting wave E(−mx) to be independent of the strip address, the allowable frequencies are exactly the points of the dual lattice.

This tests the wave itself. A special choice of heights could cause an accidental cancellation even when the wave fails the test.

## What a single period tells us

Choose an integer k. The kth Fourier coefficient of the stack is the reading from Chapter 24.

> c(k) = ∫₀¹ P(x) E(−kx) dx.

We want to unfold this integral. First replace P by the finite stack S(N,x) and call the resulting coefficient C(N,k).

### Why the replacement is safe

The correcting wave has length one. At each point the change in the arrow is therefore exactly the change in height. Bound the length of the integral of the change by the integral of its length.

The interval is one unit wide. Thus the bound on page 589 gives

> |c(k) − C(N,k)| ≤ 2q^N / (1 − q).

Every frequency shares the same guarantee. We can perform the next calculation with finitely many pieces, then let N grow.

### A first prediction

At k = 0 this reading is the area under one period. Stacking should preserve all the ink on the original sheet. For t = 1 we expect area one, even though the stack rises above one at every integer.

## Unfold a single piece

Take the term b(x + n) in the finite stack. Its contribution to the reading is

> ∫₀¹ b(x + n) E(−kx) dx.

Move this piece back to its old position by setting u = x + n. The interval now runs from n to n + 1. A translation preserves every strip width. The height is b(u). What has become of the wave?

> E(−kx) = E(−ku + kn) = E(−ku) E(kn).

The last factor is one. Here, in a single line, is where we use the integer frequency.

![The real part of the correcting wave at k = 1 reaches the same height at the ends of three consecutive intervals. The middle interval is highlighted.](figures/unfold32.svg)

The contribution is exactly the integral of b(u)E(−ku) from n to n + 1. Every piece now carries the same formula. Only the endpoints change.

For example, the piece with n = −2 fills the interval from −2 to −1. At k = 3 the extra turn count is −6, which leaves the arrow unchanged.

## The stack samples the transform

Join the pieces for n from −N through N. The first starts at −N. The last ends at N + 1. Every internal endpoint is shared by neighboring intervals, so ordinary addition of integrals gives one integral from −N to N + 1.

As N grows, the left and right ends both escape to infinity. The absolute value of the integrand is b(u), whose integral is 1/√t by page 582. The two ends may therefore move independently.

On the stack side C(N,k) approaches c(k) by page 593. On the unfolded side we obtain the whole-line transform evaluated at k.

> c(k) = ∫ b(u) E(−ku) du = (1/√t) e^(−πk²/t).

### What survived the cut?

We can recover every integer-frequency reading of the original bell from the stack. At zero this gives the promised area. At other integers it records how the height varies around the ring.

For t = 1, the kth reading equals the original bell height at the integer k. A measurement involving every point of the stack has become a single sample of the bell.

## How flat is the stack?

For t = 1 the first few readings are already very small. The signs of the frequencies come in pairs with identical coefficients.

![Table of the first four Fourier coefficients of the standard stack, including an upper bound for the third nonconstant frequency.](figures/notes32.svg)

What would the constant and the first two opposite waves draw? Add the arrows with k = 1 and k = −1. Their vertical components cancel. Together with the constant they give the profile

> H(x) = 1 + 2e^(−π) cos(2πx).

At x = 0 this predicts about 1.08643. At x = 1/2 it predicts about 0.91357. We can compare that second value with the original stack directly. The two closest terms alone contribute 2e^(−π/4), about 0.91188.

### A distinction worth keeping

The two closest bells in position and the first pair of waves in frequency are different approximations. We have proved an error bound for cutting off distant bells. To turn the small remaining coefficients into an error bound for reconstruction, we still need to prove that the waves recover P.

## Build a second profile

Form the wave sum Q(x) by adding c(k)E(kx) over all integers k. We can build this second curve without assuming it agrees with the first.

Put r = e^(−π/t). For |k| ≥ 1 the length of the kth arrow is at most r raised to |k|, divided by √t. This follows from k² ≥ |k|. Beyond the terms −K through K, the total length is at most

> 2r^(K + 1) / [√t (1 − r)].

The bound is independent of x. Thus Q exists by absolute convergence and is continuous by the same three comparisons as on page 591. Each term repeats after one unit, so Q does too.

### Check what the second profile hears

Choose an integer j. Multiply a finite wave sum by E(−jx) and integrate over one period. The term with index k now turns k − j times. Every nonzero integer turn integrates to zero. The stationary term gives c(j) once K ≥ |j|.

The tail bound also bounds the change in the integral, just as on page 593. Sending K to infinity proves that Q has precisely the same Fourier coefficients as P.

Two continuous profiles. Every integer reading agrees. Can we conclude that their heights agree everywhere?

## Workshop • the folded line

### 1   A finite seam

Use N = 1 and t = 1. Compute S(1,1) − S(1,0) without adding both stacks in full. Why is its sign reasonable?

### 2   A guaranteed accuracy

For t = 1 we have q < 1/20. Find an N for which the bound on page 589 guarantees error less than 1/1,000 everywhere. How many bells does this use?

### 3   A missing phase

Take frequency 1/2 and strip number n = 3. What factor appears when the piece is unfolded? Which strip numbers would give the opposite factor?

### 4   A different spacing

Cut the line into strips of length a > 0. Add b(x + an) over the integers. Which real frequencies preserve phase? For the kth allowed frequency what is the average corrected reading over a strip? Remember to divide the integral by the strip length.

### 5   An invisible change

Start with the constant profile zero. Change the height at every integer to one, leaving every other height zero. Show that all the integer-frequency readings remain zero. Which hypothesis of the question on page 597 has been lost?

## Solutions • cuts and phases

### 1   A finite seam

The identity on page 590 gives b(2) − b(−1), or e^(−4π) − e^(−π). This is negative. The shift drops a nearby contribution and replaces it with a more distant one.

The infinite stack has no such defect. At either end of a growing list the heights lost or gained approach zero.

### 2   A guaranteed accuracy

Take N = 3. The bound is below

> 2 × (1/20)³ × (20/19) = 1/3800.

The centers run from −3 to 3, so seven bells suffice. This argument makes no claim that seven is the smallest possible number. The estimate discarded much of the decay when it replaced a square by a first power.

### 3   A missing phase

The extra factor is E(3/2) = −1. Each odd address gives the same reversal. Every even address gives the opposite factor, namely one.

One could record the even and odd stacks separately. Their difference would retain precisely the signs needed for this half-frequency reading. A measurement lost by one way of grouping the strips can survive a finer grouping.

## Solutions • spacing and continuity

### 4   A different spacing

The shift by a multiplies the positive wave by E(ma). It preserves phase exactly when ma is an integer. The allowed frequencies are k/a.

For 0 ≤ x ≤ a the distant terms at addresses ±j are at most e^(−πta²) raised to (j − 1)² for j ≥ 2. The geometric bound on page 589 therefore works with q = e^(−πta²). The finite stacks can again be integrated before taking the limit.

Unfolding fills the line with adjacent intervals of length a. The extra phase is E(kn) = 1. Write v = k/a. The average is the transform at v divided by a.

> c(k) = (1 / (a√t)) e^(−πv²/t).

### 5   An invisible change

Only the two endpoints of the unit interval have changed. Enclose them in strips of arbitrarily small total width. The change in the corrected integral has length at most that width, so every coefficient is still zero.

The altered profile is discontinuous. A continuous difference that is nonzero at a point must persist nearby. Can we build a combination of integer waves that concentrates its attention on just that neighborhood?
