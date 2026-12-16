# The arithmetic of waves

## The sixth arrow is spoken for

Give each positive integer a dial. Turn the dial for 2 by a quarter turn. Leave the dial for 3 alone. Can the dial for 6 point anywhere we like?

If these dials are to respect multiplication, its new position is already decided. Call the readings for 2 and 3 respectively z and w. The reading for 6 must be zw. Now give 3 a sixth of a turn as well.

![Three dials illustrate multiplication. A quarter turn added to a sixth of a turn gives five twelfths.](figures/dials44.svg)

Now try the reverse experiment. Give a dial to each prime. Choose its position freely on the unit circle. Does this prescribe one consistent reading for every positive integer made from those primes?

The exponent boxes in Chapter 21 answer yes. We shall use those very same boxes to turn a sum of waves into a tensor calculation.

## Lift six terms

Consider a short Dirichlet polynomial, a finite sum of terms a(n) n^(−s). Take the six addresses 1, 2, 4, 3, 6 and 12.

> D(s) = 1 + 2 · 2^(−s) + 4^(−s) + 3^(−s) − 12^(−s).

The coefficient at 6 is zero. Use z for the prime 2 and w for 3. Replace each integer by the monomial with the same exponent address.

> F(z,w) = 1 + 2z + z² + w − z²w.

![Coefficients sit in two rows indexed by the exponent of three and three columns indexed by the exponent of two.](figures/array44.svg)

This replacement is the finite Bohr lift, named for Harald Bohr. See [32] on page 864. Substituting z = 2^(−s) and w = 3^(−s) recovers D exactly.

Addition of exponents explains why multiplication works too. For example z times zw lands in z²w, just as 2 times 6 lands at 12. Contributions landing at the same address must be added.

## One table, two independent readings

Let the row vector be (1,w) and the column vector have entries 1, z, z² from top to bottom. Place the coefficient matrix A from the preceding page between them.

> F(z,w) = (1,w) A column(1,z,z²).

No conjugation is needed. Multiplying out gives

> F(z,w) = (1 + z)² + w(1 − z²).

### Can we do it with one product?

A single separated product U(w)V(z) of polynomials would give a coefficient table whose rows were scaled copies. The first and last columns of A make a square with determinant −2. They are independent.

Consequently two separated products suffice and one is impossible. This is exactly the rank question of Chapter 4.

The first summand uses the row factor 1. The second uses the row factor w. These are the two products whose sum gives the table.

The table also admits the factorization (1 + z)[1 + z + w(1 − z)]. Why does that factorization leave our rank calculation untouched?

## Two independent circles

Let z and w run independently around their unit circles. Their space of choices is called a two-dimensional torus. We can draw it as a square of turns whose opposite edges are identified.

![Each point records two turns. Opposite edges describe the same readings and the four corners agree.](figures/torus44.svg)

Average over the w circle first and then over z. Each nonconstant integer power of a unit dial has zero average. This includes negative powers.

To read the coefficient at 12, multiply F by z^(−2) w^(−1) before averaging. Only the term −z²w becomes constant in both directions. The result is −1.

A test at 6 gives zero. A blank cell in our table becomes a vanishing Fourier coefficient.

## Measure the whole table

Multiply F by its complex conjugate. On a unit circle the conjugate of z is 1/z. Thus a pair of cells with addresses (j,k) and (a,b) contributes a multiple of

> z^(j−a) w^(k−b).

The double average is zero unless j = a and k = b. Each surviving diagonal term is the squared length of a coefficient.

> Mean of |F|² = 1 + 4 + 1 + 1 + 0 + 1 = 8.

### A familiar length in a new place

Take the square root. The root mean square reading of the polynomial is √8, the Frobenius norm of the matrix.

The rank calculation needed a minor. This calculation uses all the entries. For our particular table changing signs leaves the central zero in place, so its two rows stay independent. Could a different table change rank under a sign change while keeping its mean square?

## One hand turns all the clocks

Put s = iy. Then z = exp(−iy log 2) and w = exp(−iy log 3). Our two independent knobs are now driven by a single hand.

![A straight path with opposite edges identified records the two angles as the height increases. Crossings at the edges continue on the opposite side.](figures/track44.svg)

A return to the start at y > 0 would require y log 2 and y log 3 to be positive integer multiples of 2π. Their ratio would be rational. Clearing denominators would give 2^m = 3^n for positive integers m and n. Unique factorization forbids this.

### The question we actually need

Could averaging along this one path recover the answer obtained with two independent circles? We can settle the question for our finite polynomial without first deciding which points the path approaches.

## How long until a wave washes out?

Average exp(iyv) from y = 0 to y = T, where v is real and nonzero. Its primitive is exp(iyv)/(iv). Dividing the endpoint difference by T gives

> [exp(iTv) − 1] / (iTv).

The numerator joins two points on a unit circle. Its length is at most 2. The average therefore has length at most 2/(T |v|). If v = 0 the average is exactly 1 instead.

### Use the bound twice

Multiply D(iy) by exp(iy log m). The term indexed by n has frequency log m − log n. Only n = m survives in the limiting average.

Now expand |D(iy)|². Each pair m,n has that same difference frequency up to sign. Only equal indices survive.

> Limiting mean of |D(iy)|² = Σ |a(n)|² = 8.

There are finitely many pairs, so we can add their limits. Two independent circles and one long experiment give exactly the same mean square.

## Moving off the unit circles

Hold x fixed and read D(x + iy). The coefficient at n now has length |a(n)| n^(−x). Its frequency has not changed. The same proof gives

> Limiting mean of |D(x + iy)|² = Σ |a(n)|² n^(−2x).

### One passage to an infinite sum

For x > 1 the first N terms S of ζ approximate it uniformly at every height. Write E for the tail bound on page 747. Both |S| and |ζ| are at most ζ(x), so

> | |ζ|² − |S|² | ≤ 2 ζ(x) E.

The same bound holds after averaging over any duration. First choose N so this error and the tail of Σ n^(−2x) are small. With that N fixed, choose T large enough for the finite average. We obtain

> Limiting mean of |ζ(x + iy)|² = ζ(2x),    x > 1.

The sum of squares on the right converges even for x > 1/2. Our uniform approximation on the left used x > 1. Crossing that gap would require another argument.

## Problems • from arrays to sound

### 1   The same energy

Compare the two tables with first row (1,1) and second rows (1,1) and (1,−1) respectively. Find their ranks and mean squares. Explain why the factorization on page 789 does not contradict the rank there.

### 2   Build a third direction

Lift the terms for 10, 15, 30 and 50 using the three primes 2, 3 and 5. Give the addresses and the monomials. Which two terms multiply to the same monomial as the product of the terms for 5 and 30?

### 3   A finite waiting time

For D(s) = 1 + 2^(−s), give a duration T that guarantees the average of |D(iy)|² differs from 2 by at most 1/100. Use the chord estimate.

### 4   Two close frequencies

In the same estimate replace the pair 1, 2 by 100, 101. Why does the sufficient waiting time grow? What would fail if we tried to give one such waiting time for all consecutive pairs?

## Solutions • the price of resolution

### 1   Two different measurements

Both mean squares are 4. The first table has identical nonzero rows and rank one. The second has determinant −2 and rank two. On page 789 the bracket mixes z and w. A separated product would require one factor in each variable alone.

### 2   A third dial

In the order 2, 3, 5 use z, w, v. The four addresses are (1,0,1), (0,1,1), (1,1,1), (1,0,2). Their monomials are zv, wv, zwv and zv². The product of the first two is zwv², the address of 5 times 30.

### 3   Two cross terms

Each cross term costs at most 2/(T log 2). It suffices to take T ≥ 400/log 2, for example T = 578.

### 4   The beat slows

The new denominator uses log(101/100) in place of log 2. For consecutive integers n and n + 1 this difference tends to zero. On any fixed time interval the phase difference then stays uniformly close to zero. The two cross terms together approach 2 on that interval instead of averaging away.

The experiment that began with five lamps now reads an array of prime exponents. The next experiment begins with a square.
