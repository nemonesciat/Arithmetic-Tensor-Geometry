# What can a tensor measurement tell us?

## Two corners and three

Last chapter we lit two opposite corners of a cube to make D. For W we lit the three neighbors of the all-off corner. A reversible change in each slot could carry D arbitrarily close to W. The journey back was impossible.

Now give an observer the first switch and let a second observer see the other two together. Each light becomes a mark on a board.

![Across the first cut, D has marks at opposite ends in separate rows. W has two marks in the first row and one in the second. Columns are ordered 11, 12, 21, 22.](figures/cut31.svg)

Both boards have two independent rows. Since each array treats the three players alike, choosing another player to stand alone gives the same result. Every such cut reports rank two.

A measurement can miss the direction of a journey and still tell us something important about its cost. What makes this particular measurement useful when we combine experiments?

## A price for two kinds of combination

Give the observers a choice of two games. Each observer gets separate positions for the first game and for the second. Mixed addresses score zero. This is the direct sum. Across our cut the two boards occupy separate diagonal blocks.

Give them both games to play together instead. Each observer now gets a pair of addresses. Multiply the two scores. This is the grouped tensor product used on [page 634 (Chapter 30)](30-boundary.md).

![A direct sum of boards of ranks two and three places two identity blocks along the diagonal. A product gives two copies of a three by three identity matrix.](figures/blocks31.svg)

For a direct sum the column spaces occupy separate coordinates, so their dimensions add. For a product, reduce each board by reversible row and column moves to an identity block with zeros elsewhere. Apply the paired moves to the product. Each surviving diagonal position of one board pairs with every surviving position of the other.

> R(X ⊕ Y) = R(X) + R(Y).

> R(X * Y) = R(X) R(Y).

Here R is the rank across our chosen cut. Neither calculation requires us to find a shortest tensor recipe.

## A spectral point

Fix a field, a list of at least two players and the grouping by player. A restriction applies one linear map per player. The maps may discard coordinates. Write X ≤ Y when Y can be turned into X this way.

A spectral point assigns a nonnegative real number f to each tensor in this setting. It gives zero to the zero tensor and one to the unit, a single entry equal to one. It obeys the two rules on page 649 and one further rule.

> X ≤ Y    implies    f(X) ≤ f(Y).

![Local maps on each side of a cut combine to give a left and a right matrix multiplication. The middle board cannot gain rank.](figures/restrict31.svg)

Cut rank passes. Group the maps on each side of the cut. On the board they act by left and right matrix multiplication, neither of which can increase rank. We have checked every rule.

The collection of all such measurements is called the asymptotic spectrum of tensors in this setting. A point of this spectrum is a whole rule f. It takes a tensor as input. It is easy to confuse the rule with the single number it returns.

## A bound that repeats without loss

A tensor built from r pure terms can be obtained from a shared label with r settings. At each player, send the jth basis vector to that player’s list in term j. Adding over j reconstructs the tensor.

![A common choice j selects one list at each of three players. Summing over three choices produces three pure terms.](figures/shared31.svg)

The shared label is a direct sum of r units. Every spectral point therefore gives it value r. Monotonicity places f(X) below every such recipe count.

Repeat n times. Exact multiplication of the readings now matters.

> f(X)^n ≤ rank(X^(*n)).

For W the cut gives 2. [Page 634 (Chapter 30)](30-boundary.md) supplies the upper bound (n + 1) 2^n. Taking nth roots squeezes the asymptotic rank to 2.

Here is a further consequence. Every spectral point gives W at most 2, since the same upper bound applies. Every spectral point also gives W at least 1 by selecting one nonzero entry. The cut already reaches the upper limit. We did not need to classify all possible measuring rules to know that.

## What the word modular adds

In Chapter 15 we split a discrepancy into an ordinary small part and a part divisible by a large power of two. The foundational manuscript asks what comparisons survive this allowance when a game is repeated.

Take X and Y with dyadic entries, fractions whose denominators are powers of two. Pick any positive overhead rate ε and any positive integer accuracy rate c. For every sufficiently large n we must be able to approximate n grouped copies of X by restricting a direct sum of at most 2^(εn) copies of Y^(*n).

![The target consists of the restricted result plus two errors. One error is a multiple of two to the cn. The other has magnitude at most two to the minus cn.](figures/errors31.svg)

Entry by entry the first error must be an integer multiple of 2^(cn). The second has ordinary absolute value at most 2^(-cn). The dyadic map entries must have both magnitude and reduced denominator at most 2^(Cn) for a constant C independent of n. C may depend on the chosen rates and tensors.

A modular spectral point is a spectral point over the rationals that also respects this comparison, extended using dyadic representatives. Its value on X may not exceed its value on Y. A single successful reduction modulo two could never check all these requirements.

## Where the players stand

Give each tensor factor a basis and a point in a plane. The resulting object is a placed tensor. The manuscripts call a factor a leg. A leg carries an index. Its point is what we called a site in Volume I.

At one point the players may combine their legs and apply a single linear map to the joint list. Moving a leg can change which operations are available.

![At separate points two binary legs can be read separately. At one point the four joint settings are available to a single map.](figures/sites31.svg)

Consider the shared binary label ee + ff. At two separate points its board is the identity and has rank two. Bring the legs together. The same four coefficients now make a single nonzero vector. One linear map can send a single unit to that vector. Another can select its first entry and recover the unit.

The numbers in the list have stayed put. What changed was the freedom to use them together. A measurement meant to record this freedom must know where the indices live.

## A ruler for a set of points

For a finite set S in the plane, project all its points onto a line. Record the distance between the two outermost projections. Turn the line through half a revolution and average that distance.

![A three by four right triangle and its projections onto the horizontal and vertical axes. The projection lengths are four and three.](figures/width31.svg)

Multiply this average by π/2. This is the normalized mean width W(S) used here. The letter W with a set in parentheses now measures a placement. The tensor on page 648 had no set argument.

Why this normalization? For a segment of length d the projected length at angle θ from the segment is d times the absolute value of cos θ. Its integral from 0 to π is 2d. Averaging and multiplying by π/2 returns d.

For a convex polygon, walk once around its boundary. The projection travels from one extreme to the other and back, so the sum of projected edge lengths is twice the width. Apply the segment calculation to every edge. The normalized mean width is half the perimeter of the convex hull. Our triangle gives (3 + 4 + 5)/2 = 6.

## The same distances in two geometries

Place three points at the corners of an equilateral triangle of side two. Then put three points at the tips of a tripod with arms of length one. On the tripod measure along the arms.

![All pair distances equal two in both drawings. The triangle uses straight distances and the tripod uses paths through its center.](figures/tripod31.svg)

In the plane the shared-label price per bit is half the perimeter, or 3. The tripod construction discussed in the research bibliography assigns the three-way label a price of 8/3 in its own system. The path lengths alone do not prove that assignment.

The sum of the three pair distances is six in either case. Dividing by the three-way price gives 2 in the plane and 9/4 in the cited construction.

### A boundary on the analogy

The planar mean-width rule still gives 3 for any three Euclidean points with these distances. Drawing a junction inside the triangle cannot change that fact. The tripod price uses additional mathematical structure. The arithmetic here explains the ratio. Establishing the price and the resulting complexity bound requires the argument cited in the bibliography.

## A logarithm of rank

A spectral point multiplies its readings under tensor product. A logarithm turns multiplication into addition. From here through the comparison theorem, log means the natural logarithm. Dividing by log 2 converts a reading to bits.

For two points a distance d apart consider a nonzero matrix of rank r. A reversible change of bases reduces it to r diagonal ones and zeros elsewhere. The unused positions can be discarded and restored by restrictions.

![Three diagonal ones at separation d represent three shared choices. At twice the distance the geometric reading doubles.](figures/rank31.svg)

Suppose the shared label on r choices has value d log r and restrictions cannot raise a reading. Since we have restrictions both ways, the matrix must have value d log r too.

At distance one the value is log r. At distance zero it is zero, just as for the single vector on page 653. A geometric tensor functional H extends this kind of measurement to many points. We next need its rule for combining alternatives.

## Adding alternatives at a distance

For positive w, turn each reading h into exp(h/w), add these numbers and take w times the logarithm. Call the result the soft maximum at scale w. For w = 0 use the largest reading.

> soft_w(a, b) = w log(exp(a/w) + exp(b/w)).

![Two equal readings of zero give zero at scale zero, log two at scale one and twice log two at scale two.](figures/soft31.svg)

At a positive scale w, two equal readings h combine to h + w log 2. More generally q zero readings give w log q. Thus a direct sum of q units at the points S gives W(S) log q if the scale is W(S).

On two points a unit apart, combine a matrix of rank two with one of rank three. The two readings log 2 and log 3 give log 5. This recovers the ordinary addition of ranks.

For a placed direct sum, give the alternatives separate blocks at every point of the specified nonempty finite set S. Include every point with a nontrivial factor. Even a point carrying a trivial factor in one summand receives a block. Otherwise the players might disagree about which alternative was chosen.

## One integer matrix, several readings

Take a nonzero integer matrix M of rank r. Let s₁ through s_r be its positive Smith factors. Use Chapter 25 to read the same integers at each prime p. Define a local score

> L_p = log(|s₁|_p + · · · + |s_r|_p).

Here a subscript p indicates the p-adic absolute value. The geometric reading at unit distance is log r. Call the difference log r − L_p the loss at p.

![The matrix with rows 1,1 and 1,1+p reduces to a diagonal board with entries 1 and p. Its two contributions at p are one and one over p.](figures/smith31.svg)

Subtract the first row from the second, then the first column from the second. We have exposed the factors 1 and p. The matrix had an entry equal to 1 from the beginning. A test for a common divisor of all entries would have missed the loss.

At p the reading is log(1 + 1/p). At every other prime it is log 2. For p = 3 the loss is log(3/2). We can prove an upper bound for the total loss using only integer matrices.

## How much can all primes take?

Write Δ for the product of the positive Smith factors. Since each p-adic size is at most one, every loss is nonnegative. Only primes dividing Δ can contribute.

The arithmetic mean of the r local sizes is at least their geometric mean. Take logarithms and change signs. This gives

> log r − L_p ≤ −log |Δ|_p / r.

Sum over the primes. The ordinary product formula turns the right side into (log Δ)/r.

![A nonzero maximal minor is divisible by the product of the Smith factors. Its absolute determinant is bounded above by the product of its row lengths.](figures/minor31.svg)

Choose any nonzero r by r minor. By Chapter 25 its determinant is divisible by Δ. Its absolute value is at most the product of its row lengths by the volume bound. Apply the arithmetic–geometric mean inequality to their squares. Their sum is at most the squared Frobenius norm of M.

> Δ ≤ (‖M‖ / √r)^r.

Consequently the total loss lies between zero and (log Δ)/r, which in turn is at most log(‖M‖ / √r). Here ‖M‖ is the square root of the sum of squares of all entries. The proof works for rectangular matrices too.

## Reading a theorem across all places

Pages 660 to 662 report Theorem A.1 of [38] on page 674. We assume the existence assertion.

The manuscript uses a totally imaginary number field K, a finite extension of the rationals with no real embedding. We may adjoin √(−1). Why? In the trace step of Section A.6 one lift is singled out above each chosen complex embedding. Its conjugate lies over the other embedding. Over a real embedding the two could lie over the same one. This explains the choice in that proof. A variant over real fields may still be possible.

A place v specifies an absolute value. Complete K for that distance to get K_v. At a finite place over p use the extension of the usual p-adic absolute value. At an infinite place choose one complex embedding from its conjugate pair and use the usual modulus.

![One rational place can have several places of K above it. Their weights sum to one.](figures/places31.svg)

Write n_v for the local degree divided by the degree of K over the rationals. The local degree is the dimension of K_v over the corresponding completion of the rationals. These weights sum to one above each rational place.

Write F_v(T) for the Euclidean length of the coefficient list at infinity and its largest absolute entry at a finite place. Operator norms use these same choices. The bases are part of the data.

## The comparison theorem, first part

The manuscript asserts the existence of one geometric tensor functional H over K. For every positive real λ and every place v it also gives a probability law on local tensor functionals P_v over K_v. One law at a place serves all the tensors. A local reading can depend on which functional is drawn.

Both readings are finite for nonzero tensors and take the value minus infinity at zero. Both add on grouped tensor products. Moving a leg of dimension q by distance d raises either reading by at most d log q.

![Direct sums use normalized mean width for H and at finite places. At infinity the scale increases by half of lambda.](figures/scales31.svg)

H ignores nonzero scalar multiplication, scales linearly under positive dilation of the placement and cannot increase under restriction. Each P_v gives a nonzero scalar c the reading λ log |c|_v. A map at a single point with operator norm at most one cannot raise P_v.

The table gives the scale for the soft maximum on direct sums. In particular a shared binary label at distance one has geometric reading log 2. Its reading at infinity is (1 + λ/2) log 2. The extra term is λ log √2, the ordinary contribution of its two unit entries.

## The comparison theorem, second part

For every nonzero placed tensor T over K the manuscript gives two inequalities. First, each local reading is bounded above.

> P_v(T) ≤ H(T) + λ log F_v(T).

Then average each reading over its law. Write E for this expectation. The weighted differences obey

> Σ_v n_v (E P_v(T) − H(T)) ≥ 0.

The subtraction occurs inside the sum. Almost all terms are nonpositive and convergence is part of the assertion. A single shortfall is possible. The total cannot be negative.

### Operations with extra legs

A uniform bound measures the increase on every nonzero input even when extra legs are attached and left untouched. If a K-linear operation L increases H uniformly by at most a, its uniform increase in P_v is at most a + λ log ‖L‖_v.

### Technical scope

The laws are translation invariant in the placement plane and Borel for pointwise convergence. The individual rules hold throughout their supports. The exponential of P_v is continuous in the coefficients. At infinity P_v is plurisubharmonic, a complex analytic condition imposing a submean inequality along complex lines. We will use only the elementary rules in the examples.

## Testing the statement

For a nonzero scalar c the unit has geometric value zero by product additivity. Scalar invariance gives H(c) = 0. Each local reading is already fixed. Thus the weighted sum becomes λ times the number-field product formula in logarithmic form and is zero.

For c = 12 we can check this directly. The weights over a rational place sum to one. The contributions divided by λ are log 12, −2 log 2 and −log 3. They add to zero.

![The contributions of 12 at the infinite place and the primes two and three sum to zero after grouping by rational place.](figures/twelve31.svg)

Read the integer matrix of page 658 over K, say the rationals with √(−1) adjoined. Keep the sites a unit apart. The Smith operations and their inverses still have integral entries, hence norm at most one at every finite place. They preserve P_v. At λ = 1 the direct sum rule gives L_p at every place above p. Their weights sum to one, so we count L_p just once.

Try those row operations at infinity. Can a move which shortens the list be an isometry there?

## Two diagonals for one board

Set p = 2. Our rows are (1,1) and (1,3). Their squared lengths add to twelve. After the two subtractions we have a diagonal board with squared length five. We have caught the very operation that the real ruler detects.

The board is symmetric. Its eigenvalues solve x² − 4x + 2 = 0. Both are positive, so perpendicular unit eigenvectors give the singular directions as well.

![Both diagonals give product two. Only one preserves the sum of squares.](figures/diags31.svg)

| Moves | Diagonal | Squares | Product |
| --- | --- | --- | --- |
| Integer | 1 and 2 | 5 | 2 |
| Orthogonal | 2 ± √2 | 12 | 2 |

Why does the product escape? Both changes have determinants of absolute value one on either side. The whole square survives even when the sum of the squared sides changes.

At infinity use unitary changes of basis. Each and its inverse has norm one. Transposing the second map to act on the second leg still gives a unitary map. Delete the empty rows and columns by coordinate projections. Insert them again by coordinate inclusions. Neither journey can increase the reading.

The diagonal that remains is a direct sum of scalars. We can finally apply the addition rule.


## A price that cannot vary

### Result 31.1    The two diagonals

Assume the rules on pages 661–662. Put the sites a unit apart. For any matrix of positive rank r over K let b_i be the positive singular values at infinity and the absolute values of the nonzero local Smith entries at a finite place. Use s = 1 + λ/2 at infinity and s = 1 elsewhere.

> H = log r,     P_v = s log Σ_i b_i^(λ/s).

Indeed, unrestricted basis changes reduce the board to r ones for H. At a finite place clear denominators, take Smith form over the valuation ring, then undo the common scalar. The basis changes and their inverses have integral entries. They contract the maximum norm. Remove the zeros as before.

Each surviving scalar reads λ log b_i. Divide by s, exponentiate, add, take the logarithm and multiply by s. Every allowed choice gives the same answer. At λ = 1 our two readings at two and at infinity are

> log(1 + 1/2),     (3/2) log(u^(2/3) + v^(2/3)),

where u and v are the two roots on the preceding page. At every other rational prime we get log 2. Where can the money to meet the loss at two come from?


## Keep one minor in sight

Collect all minors of order r into one list C. At infinity the sum of their squares in modulus is the product of the squared singular values. Apply Cauchy–Binet to the induced map on r-dimensional volumes, which has just one nonzero singular value.

At a prime, each new minor is an integral combination of the old ones by the same expansion. Apply the inverse moves too. The largest absolute value is unchanged, and on the diagonal only one minor survives. Thus at every place

> F_v(C) = b₁ … b_r.

The arithmetic mean of the r powers in Result 31.1 is at least their geometric mean. Taking logarithms gives

> P_v − log r ≥ (s − 1) log r + (λ/r) log F_v(C).

### Result 31.1 continued    The surplus

Write h(C) = Σ_v n_v log F_v(C). The weights at infinity sum to one. Adding gives

> Σ_v n_v (P_v − H) ≥ (λ/2) log r + (λ/r) h(C).

Keep a single nonzero minor in every maximum and Euclidean length. Its weighted logarithms sum to zero. Hence h(C) ≥ 0. For the displayed diagonal formulas this proof of the inequality needs no existence theorem.


## What an extra column buys

Take two rows (1,0,1) and (0,1,1). Cover the last column. Uncover it and calculate the three signed areas in column order.

![The three maximal minors have squared length three and no common prime.](figures/areas31.svg)

| Columns | 1, 2 | 1, 3 | 2, 3 |
| --- | --- | --- | --- |
| Area | 1 | 1 | −1 |
| Square | 1 | 1 | 1 |

At every finite place the list has length one. At infinity it has length √3. Our guaranteed surplus has risen by (λ/4) log 3 above the term for rank alone. We can see the increase even before diagonalizing the board.

Could it be larger still? The row Gram matrix has diagonal entries two and off-diagonal entries one. Its eigenvalues are three and one. The two positive singular values differ, so the arithmetic mean beats the geometric mean strictly at infinity.

For the opposite estimate put θ = λ/(2 + λ). Concavity gives mean of (b_i²)^(θ) at most (mean of b_i²)^(θ). Take logarithms and use sθ = λ/2. We recover P at infinity at most log r + λ log F at infinity. At a prime simply bound every b_i by the largest.

One board has settled the price at every place. Try adding a third player.


## How far apart are the three lamps?

Write W for the sum of the three addresses 100, 010 and 001, each with score one. Put the players at three sites S. Let ℓ be the greatest distance between two sites and W(S) the normalized mean width of the set.

### Result 31.2    Under the geometric rules

> ℓ log 2 ≤ H(W) ≤ W(S) log 2.

Choose the longest pair. Keep only digit zero at the remaining site. The surviving board has ones on the other diagonal and rank two. The unused leg now has dimension one. Move it to either endpoint for a cost of d log 1 = 0. Dilation gives the lower bound.

For the upper bound take the cube of the arrow e_(0) + t e_(1) by tensor multiplication. Subtract the cube of e_(0). Call the result f(t). Its constant term has vanished and its first coefficient is W.

Multiply n copies. To make degree n we must take the first term every time. We can recover that coefficient by interpolation at 3n + 1 distinct values of t, since the degree is at most 3n.

Each sample expands into at most 2^n simple terms. Absorb the interpolation weights into one leg. A shared label with (3n + 1)2^n choices can supply the entire sum by sending each choice to its three factors. Thus nH(W) is at most W(S) times the logarithm of that count. Divide by n. The extra log(3n + 1)/n disappears.


## What a straight line hides

Let the middle player walk along a unit thread between the other two. Diameter and width both stay at one. The bounds have met.

![The middle player moves while the extreme sites remain one unit apart.](figures/thread31.svg)

### Result 31.3    One price and two minima

The shared label D with lamps 000 and 111 reads log 2, just as W does here. Yet their least possible squared lengths, understood as infima under separate real determinant-one moves, are two and zero respectively.

Give digit zero a multiplier t > 0 and digit one its reciprocal at every desk. Every lamp of W receives t twice and its reciprocal once. The squared bill is 3t². Let t decrease to zero.

For D let the two columns of the move at desk i be paired. Write x_i for their inner product. Their lengths have product √(1 + x_i²) by the unit area condition. The sum of the squares of the two product lengths is at least twice their product. The cross term can cost at most 2|x₁ x₂ x₃|.

In the product of the three factors 1 + x_i², the terms 1, x₁², x₂² x₃² and (x₁ x₂ x₃)² cover (1 + |x₁ x₂ x₃|)² by the arithmetic–geometric mean. The bill is at least two. The identity attains it.

Only the common price needs the geometric rules.

## Workshop    /    Follow the readings

### 1    One cut

On page 648 keep only the first row of each board. Find both ranks. Then restore both rows and keep only columns 12 and 21. Which board can still report a nonzero rank?

### 2    Equal readings

A cut gives rank three on X and two on Y. Find its reading on the direct sum of two copies of X and on the grouped product of X with Y. Can equality of these readings alone prove equivalence?

### 3    A moving leg

Two points carrying a shared label of eight choices are three units apart. Move one point a unit toward the other. Find the loss in the geometric reading, in bits. Compare it with the movement bound.

### 4    A thin triangle

Take three collinear points at coordinates 0, 2 and 5 along a line. Compute their normalized mean width directly from the projection rule. What happens when the middle point moves to 4?

## Workshop    /    Find the missing loss

### 5    Same rank at the prime

Compare the diagonal matrices (1, 3) and (1, 9). Compute their ranks modulo 3 and their local scores at 3. Which loses more? Does the loss double?

### 6    Sharp at every step

Take M equal to six times the two by two identity. Compute the total finite loss, the Smith bound and the Frobenius bound on page 659. Which inequalities become equalities?

### 7    A change of scale

Use the direct sum rule on a shared label of four choices at two points a distance three apart. Find H and the readings at a finite and an infinite place for λ = 2. Compare the gap at infinity with λ log F_v.

### 8    The wrong order of operations

A reader proposes to sum all the local readings and then subtract the sum of the geometric readings. Try this for the two by two identity at distance one. Why is page 662 written differently?

## Worked solutions    /    Cuts and positions

### 1    One cut

Both first rows are nonzero and have rank one. On columns 12 and 21 only W retains a nonzero row.

### 2    Equal readings

The answers are 3 + 3 and 3 × 2. Each is six. One common reading cannot certify equivalence in general, as D and W show.

### 3    A moving leg

The price falls from nine bits to six. The loss of three bits attains the bound, applied to the reverse move.

### 4    A thin triangle

Every projected interval has the same extremes as for the segment from 0 to 5. Its normalized width is five in either arrangement.

## Worked solutions    /    Local losses

### 5    Same rank at the prime

Both ranks are one. The scores are log(4/3) and log(10/9). The losses are log(3/2) and log(9/5). The second is larger but less than double the first.

### 6    Sharp at every step

The losses at 2 and 3 are log 2 and log 3. Their sum is log 6. Both upper bounds equal log 6, since Δ = 36 and ‖M‖ = 6√2.

### 7    A change of scale

H and the finite reading equal 3 log 4. The infinite reading is 4 log 4. The gap is log 4, equal to twice log 2.

### 8    The wrong order of operations

Each finite reading is log 2. The weights sum to one over each prime, so the two proposed sums diverge. Their termwise differences vanish at every finite place.

## What we can take with us

A cut rank is a spectral point. A shared choice on two points at unit distance has geometric reading equal to the logarithm of its rank. At a prime the same matrix can carry less, and the Smith factors tell us how much less in our example.

The matrix loss bound was elementary. The examples do not establish the existence assertion of Theorem A.1.

### Notes and sources    /    Project argument, unrefereed

Theorem A.1 is quoted. Results 31.1–31.3 are unrefereed project arguments under the indicated rules.

[37] Arithmetic tensor geometry, 11 December 2026. See the definition following Strassen and the section on modular comparison. The normalized mean width gives a segment its length.

[38] Adelic comparison for tensors and Hodge filtrations, 11 December 2026, Section A.1, Theorem A.1. Pages 660–663 report the statement and illustrate it. The authors’ formalization notes for family 382 exclude the general tensor bounds from the listed comparator statements.

[39] Don Gunter, Taking Arithmetic Tensor Geometry Apart. The matrix example and the loss inequality on pages 658–659 were suggested by this exposition through the project review. We gave a proof using a single minor.

On [page 973 (Chapter 46)](46-travel.md) we shall price the same triangle in bits. Will we need the comparison across all places to do it?

We began with two tensors that every cut priced alike. How much information can a polynomial retain when the allowed changes must preserve volume?
