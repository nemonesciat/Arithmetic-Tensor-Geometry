# What can two errors buy?

## The lamp that reads three, again

A lamp ought to read zero. It reads three. The inspector with a ruler allows one unit of error. The inspector with a grid accepts any multiple of four. On [page 317 (Chapter 15)](15-split.md) we persuaded them to share the discrepancy.

> 3 = 4 + (-1).

This time it matters which side of the ledger we put the answer on. Call the target Y and the proposed output Z. The difference we want is target less output.

![The proposed score three moves four units left and one unit right to reach zero.](figures/ledger47.svg)

> 0 = 3 + (-4) + 1.

The grid correction can be huge. The step left for the ordinary inspector can be small. Repeat over all entries. Which of these inspectors will notice if we have used a very cheap construction to imitate an expensive target?

## Two lamps share one allowance

Take the two by two identity Y. Put a 3 at the upper right of a copy of Y to make Z. Use a correction of -4 there. One unit remains. Put another 3 at the lower left and repeat.

![One and two off-diagonal errors after grid correction.](figures/two47.svg)

The ordinary lengths of the residuals are one and √2. The target has length √2. The relative errors are therefore 1/√2 and one.

Every wrong lamp passed the same individual inspection. The combined test saw the difference. The Euclidean length here belongs to a list of four entries. In Chapter 46 we measured distances between sites in the plane. Moving the two sites farther apart changes the price of their wire. It does nothing to this four-entry calculation.

From now on write G for the grid correction and L for the ordinary residual.

> Y = Z + G + L.

## Which number needs a denominator?

Let b be a nonnegative integer. The entries of Z must be integers divided by two to the power b. Let q be a positive integer. Every entry of G must be an integer multiple of two to the power q.

These conditions apply to the total output Z and the separate correction G. We may have used several constructions to produce Z.

![Two fractional summands combine to give an integer output.](figures/denom47.svg)

For instance 1/8 and 7/8 need three denominator bits individually. Their sum needs none. Charging three bits to the sum would spoil a useful estimate.

Our targets have integer entries. Once Z and G have been chosen, L automatically lies on the same fine grid as Z. There is no requirement that L be a multiple of the coarse spacing.

Watch the fraction

> β = b / (b + q).

With q fixed it approaches one as we allow more denominator bits. With b fixed it approaches zero as the coarse spacing grows.

## A single wrong lamp among many

Take one shared binary label at three sites. On n copies group the factors at each site. Each site can now display a binary string of length n. We light the entries where all three strings agree.

![The number of all entries, the number of lit entries and the squared length for repeated binary labels.](figures/lit47.svg)

There are two to the power 3n entries. Only two to the power n are lit. Each lit score is one. The squared length counts the lit entries. The length takes a square root.

An ordinary residual of one at a single address therefore has relative length

> 1 / √(2^n).

At ten copies we get 1/32. Suppose instead we allow sixteen such mistakes at distinct addresses. Their squared lengths add. The relative error becomes 4/32. What if all sixteen fall on the same lamp with the same sign? Now we pay 16/32.

## The estimate from the manuscript

Fix a finite set S of at least two distinct planar sites. Put R equal to its diameter and Δ equal to half the perimeter of its hull, with the segment convention on [page 973 (Chapter 46)](46-travel.md). Take a product Y of shared labels in the standard bases. Let D count every entry of Y, zeros included.

Use the supremum P of the complex measurements on [page 974 (Chapter 46)](46-travel.md). [Page 982 (Chapter 46)](46-travel.md) compares them with Chapter 31. For a split as on pages 984-985 put

> r = ‖L‖ / ‖Y‖,       α = log(1 + 3r),

> t = α + β,       β = b / (b + q).

### Result 47.1    The perturbation estimate

When t is strictly less than one, the planar two-error theorem of reference 3 gives

> (1 - t)(P(Y) - P(Z)) ≤ t R log D + Δ log 3.

All logarithms are binary. The length is the Frobenius length. There is no ordinary upper bound on G in the hypotheses.

This inequality is the research input to the chapter. We shall derive its consequences, calculate when they have force and keep track of what they leave open.

## Try the inequality before trusting it

Put the sites at the corners of a unit equilateral triangle. For the n-copy target of page 986 we have R = 1, Δ = 3/2, log D = 3n and P of the target equal to 3n/2.

Take integral output, q = 2 and one unit of residual after correction. At n = 10 we get

> t = log(35/32),       about 0.1293.

The most price we could have lost is bounded above by

> (30t + 1.5 log 3) / (1 - t).

This is about 7.18. We started at fifteen. The theorem guarantees a remaining price above 7.8. The constants matter at this size.

![Bounds for a unit residual on successively larger targets.](figures/bounds47.svg)

Try n = 2. The residual is now half as long as the target. The logarithm exceeds one. We have lost permission to use the inequality. That tells us about the estimate. It does not produce a cheap construction.

## Give each copy its share of the loss

Return to a fixed product Y. Write D for its number of entries. For n copies the number of entries multiplies to D^n. Every compatible H has value n w(Y) there. The norm of the target is the nth power of its original norm.

At stage n write t for that stage's error parameter and Z for the total output. Divide the inequality on page 987 by n and rearrange.

> w(Y) - P(Z)/n ≤ (t R log D + Δ log(3)/n)/(1 - t).

Suppose the relative ordinary errors tend to zero and b/q tends to zero. Both pieces of t tend to zero. Eventually the denominator is positive and tends to one. The right side tends to zero.

Given any positive allowance ε, every sufficiently late output must therefore have price per copy at least w(Y) - ε.

We needed no monotonicity in n. An occasional bad stage is allowed early. Infinitely many late failures by a fixed amount are excluded.

## Return the bill to an actual wire supply

Suppose the output at stage n is the sum of m local restrictions of wire products at our sites. Write B for the largest weighted wire length among those input products. From [page 975 (Chapter 46)](46-travel.md),

> B/n ≥ P(Z)/n - Δ log(m)/n.

Let log(m)/n tend to zero. Combine this with page 989. For every positive ε and every sufficiently large n, at least one input product must then have weighted length at least

> n(w(Y) - ε).

![The two deductions from the target price to one actual product.](figures/loss47.svg)

The expensive product may be different at different stages. The conclusion is about the largest price among the alternatives. It gives no lower bound of that size for each alternative.

We have reached the claim previewed in Volume I. The cut proof there concerned a single exact network. Here we have allowed sums and two simultaneous errors, at the cost of borrowing the stability theorem.

## An audit with actual entries

It is easy to invent small values of t and forget to supply the arrays. Let the target be the common binary label on the unit triangle, repeated n times. Choose an unlit address. Let E have a single one there.

Take Z equal to the target plus 3E. Take G equal to -4E and L equal to E. At every other address leave the target alone. This is exactly the ledger on page 983.

### Give the output a construction

Supply the target on a two-edge tree using n bits along each edge and the local equality filter. This costs 2n. Add 3E as a second term. It is a single product of three local vectors and needs no shared bit.

The output is integral. Two terms suffice. The relative error tends to zero. The lower bound on the largest price per copy tends to 3/2. Our construction spends two.

Between those numbers is a question the calculation did not answer. A lower bound does not build a network that attains it.

## Three ways to lose a hypothesis

Keep the target on the unit triangle. Make three separate changes to our experiment.

![Each row alters one part of the asymptotic argument.](figures/fail47.svg)

If b and q grow together with b = q, the fraction β stays at one half. No amount of repetition removes that half from our estimate.

If L has one unit error at every lit address, its relative length is one. Absolute size per lamp did not tell us the relative size of the whole list.

Finally build the target itself as the sum of its individual lit entries. Each is a simple tensor costing zero. We used two to the power n terms. The charge for choosing among them is exactly 3n/2. It pays the entire bill.

The last case is an actual counterexample to dropping the growth condition on the number of terms. The first two cases only identify gaps in our deduction.

## A question we are entitled to ask

Consider the one-entry residual on page 991. If instead we add the absolute values of all errors, the unit residual is divided by two to the power n. Under the largest-entry ruler it is divided by one.

![One unit of error at stage ten under three relative measurements.](figures/meters47.svg)

So the same arrays qualify under one notion of vanishing relative error and fail under another. We cannot change the norm in the research theorem by changing its letter.

Cover the names of the three rulers. What experiment would let us recognize the Euclidean one?

We could demand invariance under every Euclidean turn. That would rather give away the game. Is there an experiment involving only sums, differences and independent copies that lets us find the square root before drawing a circle?

## Workshop    /    Audit the errors

### 1    A legal split

The target is one. The output is 33/4. Use b = 2 and q = 3. Find the smallest absolute residual. Compute β. Does the estimate on page 987 apply to this one-entry relative error, even if the placement has positive diameter?

### 2    A threshold

For integral output find the exact condition on the relative residual r for t to be less than one. Repeat for b = q.

### 3    Empty space

A common label has d settings at k sites. Give the number of all entries, the squared length and the ratio of these numbers. Which of the three enters the logarithm beside the diameter?

### 4    Intermittent mistakes

At stage n let the residual have one unit at each of M different addresses on the target of page 986. Give a necessary and sufficient condition on M for the relative Frobenius error to tend to zero.

## Workshop    /    Price a construction

### 5    A smaller menu

At stage n allow at most two raised to the floor of √n terms. Bound the menu charge per copy on the unit triangle. Does the conclusion on page 990 still apply under its other hypotheses?

### 6    A long wire

Place two sites five units apart. The target shares eight settings. Take integral output and zero ordinary residual. Apply the finite estimate to n copies with one input product. How large must n be for the guaranteed price per copy to exceed fourteen?

### 7    A false bargain

A construction of the repeated binary label on the unit triangle uses only wire products of length at most n. Assume both error conditions hold. Prove that log(m)/n must eventually be at least 1/3 - ε for every positive ε.

### 8    Change the placement

Move the third site in problem 7 to the midpoint between the first two. Can a single exact product now have cost n? Write its local map. Explain why the preceding obstruction disappears.

## Worked solutions    /    Audit the errors

### 1    A legal split

Target less output is -29/4. The closest multiple of eight is -8, leaving 3/4. The fraction β is 2/5. Even α alone is log(13/4), greater than one. The estimate does not apply.

### 2    A threshold

For b zero we need 1 + 3r less than two, hence r less than 1/3. For b = q we need α below one half, giving r less than (√2 - 1)/3. Equality fails the strict hypothesis in each case.

### 3    Empty space

There are d^k entries and d lit entries. The squared length is d. Dividing the count of all entries by this squared length gives d^(k-1). The diameter multiplies the logarithm of the full count, k log d. A sparse array still pays for its ambient dimensions in this estimate.

### 4    Intermittent mistakes

The squared relative error is M divided by two to the power n. It tends to zero exactly when that ratio tends to zero. Taking a square root does not change whether a nonnegative sequence tends to zero.

## Worked solutions    /    Price a construction

### 5    A smaller menu

The charge per copy is at most 3/(2√n). It vanishes, so the conclusion applies. The number of alternatives can exceed every fixed power of n.

### 6    A long wire

The target has weight 5 log 8 = 15. With t zero the guaranteed price per copy is at least 15 - 5 log(3)/n. We need n greater than 5 log 3, approximately 7.925. Eight copies suffice for this particular guarantee.

### 7    A false bargain

The menu inequality bounds P(Z)/n above by 1 + (3/2) log(m)/n. Eventually page 989 bounds it below by 3/2 - (3/2)ε. Subtract one and divide by 3/2. The construction must be paying for a large choice among terms.

### 8    Change the placement

Put an n-bit wire on each half of the segment. The midpoint sends equal pairs of strings to their common string and unequal pairs to zero. The total is n. The hull is a unit segment, so the common binary label now costs only one per copy. The former excess of half a unit has vanished.

## Which part of the proof used the square?

Keep the sixteen separate mistakes of page 986. The grid inspector sees exactly the same entries whatever ordinary ruler we bring. Add absolute values and the fraction is 16/1024. Take the largest entry and it is one. All three rulers multiply on independent copies. Only one counted the sixteen mistakes as four.

### Notes and sources    /    Quoted result

[3] OpenAI, Arithmetic tensor geometry, 11 December 2026. The theorem entitled Planar spectral functionals and the two-error bound and the corollary Lower bound per copy are the sources for pages 987-990. We stated the estimate and proved the deduction from it. The stability estimate itself is not proved here.

For the earlier grid model see [page 319 (Chapter 15)](15-split.md). There we could choose centers entry by entry. Here the proposed output must have a common construction by local maps. The example on page 991 supplies one. The estimate applies to every admissible split, including ones we do not know how to find.

Give two lamps scores of three and four. The three rulers on page 993 will disagree. Can we decide between them without measuring a diagonal?
