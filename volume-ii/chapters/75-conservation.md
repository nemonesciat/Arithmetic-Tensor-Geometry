# The conservation law

## Set the two cubes on the same table

The white and ochre cubes have discriminant −3. Divide the real minimum squared length by two. The resulting price is √3 for either cube. What will the finite inspectors pay?

![One prime separates the two products.](figures/ledger75x1.svg)

| Cube | Real | At two | At three | Other primes | Product |
| --- | --- | --- | --- | --- | --- |
| White | √3 | 1 | 1 | 1 | √3 |
| Ochre | √3 | 4 | 1 | 1 | 4√3 |

Away from two both displays on [page 1398 (Chapter 74)](74-pencils.md) are integral. Only at three can the discriminant permit any improvement. There it has valuation one. To move every entry inward a whole step we would need at least four.

Equal prices at three do not mean equal orbits. Write f = x² + xy + y². In 4f = (2x + y)² + 3y² the nonzero terms have opposite valuation parity. For f to be a unit the first term must be a unit and the second divisible by three. Thus every unit value of f is 1 modulo 3. The ochre pencil 2f(x,y/2) has unit values 2 modulo 3. No invertible change of variables can equate these value sets.

The product formula for a rational number has never failed us. Which rational number were we multiplying here?

## Let each inspector bring the directions

![The row player, the three players and the discriminant use different permissions.](figures/ledger75prices.svg)

| Reading | At p | Real normalization here |
| --- | --- | --- |
| c | Row player only | Divide by row count |
| C | All players over the base field | Divide by two for cubes |
| G | Allow finite extensions | Compare with cube C at ∞ |
| I | Invariant bound | Square root of size of Δ |

Write Δ for the nonzero discriminant of a rational binary cube. Put C∞ = cap(T)/2. By Chapter 35 this is √|Δ|. By [page 1388 (Chapter 73)](73-field.md) the geometric price G_p is √|Δ|_p.

> C∞ ∏ G_p = 1.

Square the left side. Each prime in the numerator of |Δ| is canceled by its own absolute value. Each prime in the denominator is canceled in the opposite direction. The positive square root leaves one.

![At the real place a factor of square root of three is paired with its reciprocal at three. Two has no geometric charge.](figures/product75.svg)

On the previous page the inspector at three ought to have returned 1/√3 for this calculation. Neither cube could reach that size with whole steps. The inspector at two had an additional difficulty with the ochre cube.

## Keep the excess

At p let m be the largest least valuation attainable by legal moves over the original local field. This integer exists. We have a starting position and an upper bound. A nonempty set of integers bounded above has a greatest element.

Divide v_p(Δ) by four, writing 4k + r with 0 ≤ r < 4. Put j = k − m. It is a nonnegative integer. Then

> C_p / G_p = p^(r/2) p^(2j).

The first factor would remain if every whole step permitted by the quartic could be taken. The second counts the further steps we could not take.

![The two places in the ochre example.](figures/ledger75x3.svg)

| Prime | k | r | m | j | Ratio |
| --- | --- | --- | --- | --- | --- |
| 2 | 0 | 0 | −1 | 1 | 4 |
| 3 | 0 | 1 | 0 | 0 | √3 |

At all but finitely many primes the starting entries are integral and Δ is a unit. There both charges vanish in logarithms.

## What the product has to look like

Put d equal to the sign of Δ times the product of p^r over the primes. Put a equal to the product of p^k. Thus Δ = d a⁴, with d a signed integer free of fourth powers and a a positive rational. Put N equal to the product of p^j.

### Result 75.1    The arithmetic price of a binary cube

> C∞ ∏ C_p = √|d| N².

Here N is a positive integer. Multiply the ratios on [page 1411 (Chapter 75)](75-conservation.md) and use the geometric product. This proves the formula even with denominators in the starting cube.

The formula tells us something quite specific before we have solved any of the difficult local minimizations. Once the fourth powers are removed, all further disagreement comes in perfect squares. Even the discriminant and one pencil together can miss a factor. White and grey on page 1408 give the same answers to both questions.

### Which primes can enter?

The project note on local costs gives a further rule, still unrefereed. N is square-free. An odd prime can enter only when the quadratic extension is unramified and nonsplit and r = 0. In that case it enters exactly when some pencil has odd valuation on its nonzero values. This test also works at inert two when r = 0.

At ramified two something different happens. If r = 1, removing the fourth power leaves a discriminant congruent to 2 modulo 4. No integral pencil can have it. Both 2 and 32 force the extra step, whichever cube we choose.

## Could a minus sign slip through?

A product of one forces |d| = N = 1. If d is negative, then Δ = −a⁴. At two we have k = v₂(a). Since j is zero there is a position with every valuation at least k.

Divide all entries of that position by a. We now have an integral cube at two with discriminant −1. The discriminant of an integral pencil is zero or one modulo four. Minus one is three. This disposes of the negative sign.

Conversely if Δ = a⁴, the discriminant splits at every prime and each valuation is divisible by four. [Page 1387 (Chapter 73)](73-field.md) gives j = r = 0 everywhere.

### Result 75.2    Equality

For a rational binary cube of nonzero discriminant the product of the original local costs, including the normalized real cost, equals one exactly when Δ is a positive rational fourth power.

## The square we knew before

Compare four cubes. In the first two rows the numbers name the scores of opposite lamps.

![Four global products broken into their fourth-power-free and extra factors.](figures/ledger75x6.svg)

| Cube | Δ | d | N | Product |
| --- | --- | --- | --- | --- |
| 1 and 5 | 25 | 25 | 1 | 5 |
| 1 and 25 | 625 | 1 | 1 | 1 |
| White | −3 | −3 | 1 | √3 |
| Ochre | −3 | −3 | 2 | 4√3 |

If the price at two falls by one available step of valuation, the largest size is divided by two. The squared price is divided by four. That is the square in N².

Another square led us here. When two opposite real lamps balance, the sum of their squares is twice their product in absolute value. The discriminant is the square of that product. These squares enter at different stages. We would lose the accounting by treating them as a single coincidence.

## Keep the excess once more

Take natural logarithms of Result 75.1.

> log(C∞ ∏ C_p) = ∑ (r/2) log p + 2 ∑ j log p.

Return to the inequality of [page 1321 (Chapter 68)](68-entropy.md). There too we kept the excess at each desk. There the desk compared two distributions of shares. Here it counts missed steps.

![Two additive accounts. One measures a discrepancy between shares, the other the number and size of missed steps.](figures/charges75.svg)

There is a useful test of the distinction. For the white cube at three the residue r is one before we have chosen any distribution. Calling that charge an entropy would leave us with no answer to a simple question. Whose frequencies are being compared?

To see entropy again we can return to the visitors and let them come more than once.

## A ticket with more than one address

Buy n tickets at the printer of Chapter 68. Use the shares 3/4 and 1/4. Any particular list with h visits to the smaller pile has width

> (3/4)^(n−h) (1/4)^h.

For n divisible by four set h = n/4. Every such list has width exp(−nH), where H is the entropy of the original shares. Their disjoint strips fit inside the original unit strip. Hence their number is at most exp(nH).

Could most of the strip belong to lists with other counts? The binomial groups have successive mass ratio (n − h)/(3(h + 1)). It is greater than one at h = n/4 − 1 and less than one at h = n/4. The mass rises up to the chosen group and falls thereafter. Its mass is at least 1/(n + 1).

> exp(nH)/(n + 1) ≤ number of lists ≤ exp(nH).

Take logarithms and divide by n. The very same H is now the rate of growth of a count of addresses.

## Workshop    /    The product

### 1    A negative valuation

For opposite lamps 1 and 1/5 find d,a,N and the product. Verify the calculation directly at five.

### 2    A forbidden sign

Use the cube of [page 1403 (Chapter 74)](74-pencils.md) with c = 4. Find d and N. Locate the entire excess.

### 3    Common denominators

Multiply a rational cube by t, a nonzero rational. Prove that d and N remain unchanged. What happens to a?

### 4    The two colors again

Double the white and ochre cubes. Recompute the entire product for each using the new real and two-adic sizes. Check whether the integral examples still distinguish the two products.

## Workshop    /    What grows with repetition?

### 5    The fourth visitor to the printer

Take n = 4 on [page 1416 (Chapter 75)](75-conservation.md). Compute the width of one list in the chosen group, the total mass of the group and the ratio of the upper bound on the count to the true count.

### 6    Other proportions

Let the smaller pile have rational share b between zero and one half. For n with nb integral prove the rate statement of [page 1416 (Chapter 75)](75-conservation.md) with this new share.

### 7    Worked return    /    The invariant alone

For a homogeneous integral invariant F of degree d with F(T) nonzero and |F(X)| ≤ L ‖X‖^d over the reals, prove that real capacity times the product of the unnormalized squared local minima is at least L^(−2/d). State the group and integrality assumptions you need.

### 8    Return in Chapter 77    /    A new visitor

Return to the five measurements of Chapter 66. For n independent visits, group addresses with the same counts. Which groups carry the largest total squared length? What changes if a single address is measured with a different gain?

## Worked solutions    /    The product

### 1    A negative valuation

The discriminant is 1/25. Write −2 = 4(−1) + 2. Thus d = 25, a = 1/5 and N = 1 by splitting. The real price is 1/5. At five the best least valuation is −1 and the cost is 25. The product is five.

### 2    A forbidden sign

We have Δ = −16 and d = −1. At two the best valuation is zero although k = 1. Hence N = 2. No other prime contributes. The real price is four and every finite cost is one.

### 3    Common denominators

The discriminant acquires t⁴. Each k increases by v_p(t), leaving r unchanged. Multiplication commutes with the moves and increases m by the same amount. Thus every j stays fixed. Only a changes, by the factor |t|.

### 4    The two colors again

Both real prices become 4√3. At two the costs become 1/4 and one. Other finite prices stay one since two is a unit there. We recover √3 and 4√3. Restricting the starting displays to integer entries does not remove the distinction.

## Worked solutions    /    What grows with repetition?

### 5    The fourth visitor to the printer

A list with one visit to the smaller pile has width 27/256. The exceptional visit has four possible positions. The mass is 108/256. The upper bound is the reciprocal width, 256/27. Dividing by four gives 64/27.

### 6    Other proportions

Let h count visits to the pile of share b. A list at h = nb has width exp(−nH) with H = −b log b − (1 − b) log(1 − b). The ratio of the next group mass to the present mass is

> (n − h)b / [(h + 1)(1 − b)].

At h = nb − 1 this is greater than one. At h = nb it is less than one. The ratio decreases with h. Thus the group has greatest mass, at least 1/(n + 1) and at most one.

Divide these bounds by the common width. After taking logarithms and dividing by n the gap is log(n + 1)/n, which tends to zero along the allowed multiples. Both bounds give H.

## One number no desk can change

### Return to problem 7

Let T have rational entries. At each completion let the special linear groups in the chosen slots act separately. Take a homogeneous polynomial F of degree d > 0 with integer coefficients, invariant under all these moves, with F(T) nonzero.

Use the infimum of the squared length in each orbit, without any divisors. At infinity use Euclidean length and suppose |F(X)| ≤ L ‖X‖^d with L positive. Every point of our orbit must pay at least

> (|F(T)|/L)^(2/d).

At a prime use the maximum absolute entry. Each coefficient costs at most one. The strong triangle inequality bounds the whole polynomial by the largest term, hence by the dth power of that maximum. The squared bill here is at least

> |F(T)|_p^(2/d).

Outside finitely many primes T has integral entries and F(T) is a unit. The original board supplies an upper bound of one and the second display supplies the matching lower bound.

Multiply. All readings of the same rational number cancel by the product formula. The product of the squared infima is at least L^(−2/d). No move had to attain an infimum.

If the polynomial acquires a multiplier under a move, check that multiplier first. The proof needs it to be one on the allowed groups. This argument uses no existence assertion from Chapter 31.

## Where should the fifth visitor stand?

Before the turn the fifth report was the average of two others. Afterwards it was indispensable. Take the two primitive relations on [page 1289 (Chapter 66)](66-fifth.md). Square the entries and divide by their sum. Ignore the empty positions.

> Before      (1/6, 1/6, 2/3)          After      (1/4, 1/4, 1/4, 1/4).

The height fell from √6 to two. The entropy rose from log 3 − (log 2)/3 to log 4. We lost length and spread what remained more evenly.

Take n copies of the relation itself. The squared shares multiply. After the turn every one of the 4^n surviving addresses carries exactly the same share. Before the turn one address alone carries (2/3)^n. Even this largest share tends to zero.

### Notes and sources    /    Project argument, unrefereed

The local calculation and the invariant bound are project arguments, unrefereed.

The product for binary cubes with nonzero discriminant completes the comparison of [page 1258 (interlude after Chapter 63)](63b-places.md). The count on [page 1416 (Chapter 75)](75-conservation.md) is the two-letter case of the method of types.

If a tensor is repeated many times, can a small part of the long list of coordinates carry almost all the squared length? And whose choice of coordinates should we use?
