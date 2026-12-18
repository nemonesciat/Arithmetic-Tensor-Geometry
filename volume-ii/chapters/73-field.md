# What the field permits

## Two lamps and a missing mark

Put one and five at opposite corners of a cube. In one switch multiply the first setting by t and the second by its reciprocal. The two scores become t and 5/t. Over the reals we know where to stop.

> t² + 25/t² = 10 + (t − 5/t)².

At five the inspector watches the larger size. Put s = v₅(t). The two valuations are s and 1 − s. We want the smaller of these two numbers as large as possible.

![Two straight lines meet halfway between adjacent integer positions. The lower line gives the available valuation.](figures/half73.svg)

Again we know where to stop. The mark is missing. Is a simultaneous change at all three switches a way around the omission?

## The quartic keeps watch

Slice a cube T into two squares U,V. Expand

> det(xU + yV) = A x² + B xy + C y²,       Δ = B² − 4AC.

Changes of determinant one on the square leave the polynomial alone. Mixing the slices makes a determinant-one substitution. The discriminant stays fixed, as one sees by taking the determinant of the symmetric matrix with diagonal A,C and off-diagonal B/2.

The calculation takes place in characteristic zero, even at two. For estimates use the expanded formula. Every coefficient in the quartic in the eight entries is integral. If all entries have valuation at least m, then

> v_p(Δ) ≥ 4m.

No division by two occurs in this estimate. For the opposite lamps Δ = 25. At five the best whole m is at most zero. Doing nothing attains it.

## Three questions for one number

Fix a prime p. The cost of a position is the square of the largest entry size. All three switches may make determinant-one moves. The original local field is the completion of the rationals for the size at p. An extension allows more numbers as entries of the moves.

![Three quantities distinguished by the moves involved.](figures/ledger73x3.svg)

| Reading | What we do |
| --- | --- |
| I at p | Take the square root of the size of Δ |
| C at p | Minimize over the original local field |
| G at p | Allow every finite algebraic extension |

Use infima for the last two readings. Extend the absolute value so that p always has size 1/p. Then

> I_p ≤ G_p ≤ C_p.

The first inequality follows from the quartic estimate even with fractional valuations. The second follows by inclusion. A lower bound computed from a single polynomial is very inexpensive. How much work would it take to realize the number with actual moves?

## Finding the opposite lamps

Suppose Δ is a nonzero square in the working field. The pencil has two distinct singular directions. Indeed the quadratic factors into two distinct linear forms. If A vanishes one factor is y. Otherwise use the quadratic formula.

Choose one pair (x,y) from each direction as the rows of a change of slices. Divide the second row by the determinant to make the change legal. Each new slice has rank one. A zero slice would make the determinant polynomial a square times a constant.

![Two rank-one squares with independent left and right factors become opposite coordinate lamps.](figures/rank73.svg)

Write the slices as outer products. Their two left factors must be independent, since a common line would force every combination to be singular. The right factors are independent for the same reason.

## Keeping all three determinants

Put the two left factors in the columns of L. Multiplication by its inverse would send them to the two axes. Follow the inverse by the diagonal matrix with entries det L and one. The composite has determinant one and the two images still lie on the axes.

Do the same on the right factors. We have two opposite lamps with nonzero scores a,b. Their discriminant is (ab)². Write h = v_p(a) + v_p(b).

Shift the first valuation to floor(h/2) by a power of p in one switch and compensate on the other setting. The smaller valuation has reached the upper bound.

### Result 73.1    Split over the original field

> C_p = p^(−2k),       k = floor(v_p(Δ)/4).

Splitting was used to find directions. It need not supply the halfway mark.

## Making a mark

Adjoin a fourth root r of Δ for any nonzero discriminant. Its square provides a square root of Δ, so the preceding reduction applies. Now use t = r/a. The opposite scores become r and ab/r, which is r or −r.

> G_p = I_p = √|Δ|_p.

We have exhibited a finite field extension attaining the bound. Further extensions cannot improve it.

![Two kinds of additional freedom.](figures/ledger73x6.svg)

| Question | What suffices |
| --- | --- |
| Where are the lamps? | A square root of Δ |
| How do we balance them? | A square root of their product, up to sign |

For the original example one may adjoin a square root of five. Its valuation must be one half. More generally if the smallest positive step is 1/e, the integer e is the ramification index. A field with e = 1 is called unramified. It cannot supply a missing half step.

## When the two roots meet

What if Δ vanishes? If a slot has dependent slices, make one slice zero by a determinant-one change and shrink the other by t as t tends to zero. The empty slice can absorb any reciprocal stretch.

Suppose every slot has independent slices. The pencil cannot vanish identically. Otherwise two independent rank-one slices would have either a common left line or a common right line, by the outer product argument. Another slot would have dependent slices.

The nonzero quadratic has a repeated root in the original field. Take the singular slice there and put its single lamp at 11 by determinant-one moves. Write its score as a. The coefficient of xy in the new pencil is a times the 22 entry of the other slice. The repeated root forces this coefficient to vanish.

## Four places left

Interchange the slices with a sign so that the single lamp sits on the second slice. The possible addresses are now 111, 112, 121 and 211, with the slice address first.

![A corner and its three immediate neighbors have positive weights under the same squeeze.](figures/corner73.svg)

Use the diagonal entries t and 1/t at each switch. The corner receives t³. Each neighbor receives t. Take t through positive powers of p. Thus C_p and G_p are both zero when Δ is zero.

The argument never needed a new field. The first trouble therefore comes neither from a repeated root nor from the absence of an invariant. Look again at the two questions on [page 1388 (Chapter 73)](73-field.md). Could we lack directions even when the required valuation is a whole number?

## Workshop    /    Locating the minimum

### 1    Opposite fractions

At three take opposite scores 1/9 and 3. Find Δ, I at three, the best whole valuation and C at three.

### 2    A root at infinity

Take the pencil 6xy + 9y². Give two independent singular directions and a determinant-one change of slices using them.

### 3    Preserving the axes

The left factors are (1,2) and (3,1). Write down the corrected inverse on [page 1387 (Chapter 73)](73-field.md). Check its determinant and both images.

### 4    An odd score

For scores one and p⁵ determine the best valuation with steps one, one third and one half. Keep the absolute value of p fixed.

## Workshop    /    The field of the moves

### 5    A repeated root

Take slices with rows (1,0),(0,0) and (0,1),(1,0). Compute the pencil and exhibit a legal collapse over the original field.

### 6    The sixfold mark

For three square boards with P nonzero, adjoin a sixth root of P. Show that the local cost can reach |P|_p^(1/3). Use the two successive balances of Chapter 72.

### 7    No solution printed    /    The best grid bound

For a nonzero discriminant split over a field with step 1/e, give the precise rounded formula. Explain why the calculation works with negative valuations.

### 8    Investigation    /    The second question first

Try a nonsplit unit discriminant at two. Look for two pencils with the same discriminant for which the valuations of all nonzero represented numbers have opposite parities. What would that imply about the cost?

## Worked solutions    /    Locating the minimum

### 1    Opposite fractions

The product is 1/3 and Δ = 1/9. The lower bound is three. The average valuation is −1/2. Use t = 3 to reach valuations −1 and zero. The maximum size is three and the cost is nine.

### 2    A root at infinity

Take (1,0) and (−3,2). Their determinant is two. Replace the second by (−3/2,1). The new determinant is one, and substitution gives zero on either axis. This works even over the field at two, where the second row has a denominator.

### 3    Preserving the axes

The determinant of L is −5. Multiply the first row of the inverse by −5. The rows obtained are (1,−3) and (2/5,−1/5). The determinant is one. The images are (−5,0) and (0,1).

### 4    An odd score

The target is 5/2. On the three grids the largest available steps at or below it are 2, 7/3 and 5/2. Applying those shifts to the first score leaves the second at 3, 8/3 and 5/2 respectively.

## Worked solutions    /    The field of the moves

### 5    A repeated root

The determinant of the square with rows (x,y),(y,0) is −y². Put the second slice first and the negative of the first slice second. This interchange has determinant one. The addresses are 112, 121 and 211. Each entry acquires one power of t under the move on [page 1390 (Chapter 73)](73-field.md). Take t = p^n with n increasing.

### 6    The sixfold mark

Put w = v_p(P)/6. A sixth root supplies a step of valuation w, possibly negative. On the normal square the two diagonal valuations after elimination sum to 6w. Shift them to 3w each. The inverse transpose move needed to do this comes from a legal square player.

The least valuation of the board minors is now 3w. After elimination on the board desk the three valuations sum to 3w, so bring each to w. All shifts used are differences of available valuations. Undo the integral column assistants as on [page 1373 (Chapter 72)](72-digits.md). The squared maximum is p^(−2w), as claimed.

## Two gifts

A fourth root did two jobs. Its square separated the two singular directions. The root itself supplied the size required by the balance. For one and five the directions were already visible. We needed the second gift alone.

We have yet to see an occasion for the first gift alone. For that we should look for an example in which the ruler already carries the right mark.

### Notes and sources    /    Project argument, unrefereed

The pencil and the real minimum come from Chapter 35. The local question began in the interlude on pages 1256–1259. We use the usual extension of the p-adic absolute value to finite extensions and the discrete valuation there. The computations of the minima, including the collapse, were given above.

Can two cubes have exactly the same discriminant and still disagree about the cost at a single prime?
