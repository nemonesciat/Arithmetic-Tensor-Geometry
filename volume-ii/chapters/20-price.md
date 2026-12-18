# The price of cancellation

## The cost of a dark lamp

Here P(t) and Q(t) name whole tables. In Chapter 17, P and Q named individual output entries. At address 000 our three switches should give zero. One product contributes 1/8. The other contributes -1/8. Connect them and the lamp goes dark.

Under the ordinary absolute value each contribution is small. Under the 2-adic absolute value each has size 8.

![Two contributions have opposite signs and the same 2-adic size. Their sum is zero.](figures/dark20.svg)

Now inspect the other seven addresses. The three single switches read 1, the three pairs read zero and the triple reads 16. The entire device agrees with the desired pattern modulo 16.

To see four correct binary digits in the answer we have allowed three powers of 2 in the denominators of the pieces.

Could a more ingenious choice of two products get by with two powers? The search includes every rational list on each switch. Even the two products need not resemble one another.

## A price we can compare

Call the target W. As on page 380, it has a 1 at 100, 010 and 001 and zero elsewhere. Choose a prime p and a positive integer k. We want a sum of two pure rational tables that agrees with W modulo p^k at all eight addresses.

This means that every error divided by p^k is p-integral. The sum itself must be p-integral. The summands may have denominators divisible by p.

### Count the powers needed to clear them

The cost d is the smallest nonnegative integer for which multiplying both tables by p^d makes every entry p-integral. Inspect the tables separately, before adding them.

![At the prime two the displayed denominators require zero, two and three clearing powers.](figures/clear20.svg)

An odd denominator costs nothing at the prime 2. A denominator of 40 costs three powers because 40 is 8 times 5.

Moving a scalar from one list to another inside a product leaves its table unchanged. That freedom cannot change this cost. Changing the two products themselves might.

## Two ways to buy four digits

Let P(t) use the list (1, t) on each switch. At an address with j switches on it reads t^j, with the all-off reading always 1.

Recall the two recipes from Chapter 13.

> Q(t) = (P(t) - P(0))/t

> C(t) = (P(t) - P(-t))/(2t)

![Both devices agree with W modulo sixteen. They pay different prices at the all-off address.](figures/recipes20.svg)

For Q(16) the paired switches give 16 and the triple gives 256. At 000 each piece needs four powers of 2 cleared.

For C(4) the paired switches cancel. The triple gives 16. Each piece needs only three powers cleared. This is the device on page 406.

In both recipes all entries of the numerator tables are integers and 000 contains a 1 in each. So the denominators we see there really do measure the full cost.

## A staircase at every prime

For k correct digits, let h be the smallest integer with 2h at least k. Thus h is half of k rounded up. Set t = p^h in the centered recipe.

Its only error is t^2 at 111. This is divisible by p^k. The two tables each have denominator 2t at 000.

![Clearing costs for one through six digits with the centered recipe and with the one-sided recipe.](figures/stairs20.svg)

At an odd prime the factor 2 is a unit. The cost is h. At the prime 2 the cost is h + 1.

For just one binary digit this is wasteful. The one-sided recipe Q(2) already works at cost 1.

### The question of necessity

Each bar height in the chart counts clearing powers. Each value comes from a particular construction. We must still rule out every cheaper construction. To do that we shall give up the equal lists on the three switches and keep only the assumption that there are two products.

## Hold the first switch still

Read the proposed sum with the first switch off and then on. Call the two boards A and B. Rows belong to the second switch and columns to the third. The boards below give their required remainders modulo p^k.

![The first target slice is the exchange matrix. The second has only the upper left entry occupied.](figures/boards20.svg)

The determinant of A agrees with -1 modulo p^k. It is a unit, so A has rank two over the rationals. Both products must contribute to it. A single product would give a board of rank at most one.

Write U and V for the two contributions to A. Turning on the first switch multiplies each board by a rational number. Call these multipliers r and s. They exist because the off weights are nonzero.

> A = U + V         B = rU + sV.

The required boards are independent even modulo p. Indeed, their upper left and upper right entries form a two-by-two array with unit determinant. So A and B are independent over the rationals too. In particular r and s cannot be equal.

## A determinant finds the multipliers

Subtract z times the first board from the second. Let z vary. The result is

> B - zA = (r - z)U + (s - z)V.

At z = r the first contribution disappears. At z = s the second disappears. In either case the board left behind has determinant zero.

![Substitution of either multiplier leaves a single rank-one board.](figures/roots20.svg)

The polynomial D(z) = det(B - zA) is quadratic. To get the coefficient of z^2 we must choose the term from -zA twice in each diagonal product. The result is det A.

We have two distinct roots and the leading coefficient. They determine the entire quadratic.

### Result 20.1    The multipliers as roots of a pencil

> D(z) = det A times (z - r)(z - s).

The two multipliers were hidden inside a proposed construction. We have recovered them, up to their order, from its eight final readings.

## What the target tells the roots

Start with the exact target boards on page 410. Subtract z times the first from the second.

![The determinant of the target board with rows one, minus z and minus z, zero is minus z squared.](figures/double20.svg)

The target determinant is -z^2. In the proposed device every board entry agrees with its target modulo p^k. Each coefficient of the determinant is made by sums, differences and products of these entries. So the coefficients agree to the same precision.

Divide by det A, which agrees with -1 and is a unit. The resulting polynomial has leading coefficient 1. Its other two coefficients agree with zero modulo p^k.

> (z - r)(z - s) = z^2 - (r + s)z + rs.

Thus both r + s and rs are divisible by p^k in the sense of page 407.

### A small precaution

We compared coefficients directly. Testing a polynomial at all residues can miss a coefficient. For example, z^2 - z gives zero at both residues modulo 2, although its leading coefficient is 1.

## How close must the roots be?

We know the sum and product of the two multipliers are divisible by p^k. We claim that each multiplier separately is divisible by p^h, where h is half of k rounded up.

Suppose r has valuation a below h. Then a is below k. Write

> s = (r + s) - r.

The first term has valuation at least k. The second has valuation a. When valuations differ, the lower one wins. Hence s also has valuation a.

![For five required digits a hypothetical valuation of two forces the product to have valuation four.](figures/short20.svg)

The product rs now has valuation 2a, strictly below k. That is impossible. The same reasoning applies with the names exchanged. A zero multiplier already satisfies every divisibility requirement.

Since both r and s are divisible by p^h, their difference is as well. At an odd prime this is the bound we need.

## The extra binary digit

Take p = 2 and k = 4. Both multipliers are divisible by 4. Their sum is divisible by 16. What does this tell us about their difference?

> r - s = 2r - (r + s).

Both terms on the right are divisible by 8. The two multipliers therefore agree modulo 8, even though we have only proved that each agrees with zero modulo 4.

![The residues four and twelve modulo sixteen agree modulo eight and differ modulo sixteen.](figures/gap20.svg)

### The general count

For k at least 2, adding 1 to the rounded half h gives at most k. The term 2r is divisible by 2^(h+1). The sum r + s is divisible by 2^k. Their difference is divisible by 2^(h+1).

For k = 1 we only know that the difference is even. The multipliers 2 and 0 in Q(2) show why another digit cannot be demanded.

The factor of 2 that cost us a digit in the centered construction has reappeared in the proof that every construction must pay it.

## Where the denominator hides

Solve the two board equations on page 410 for U. Subtract s times A from B. The contribution V cancels.

> U = (B - sA)/(r - s).

Look at the upper left entry. There B agrees with 1 modulo p and A agrees with zero. We now know that s is p-integral. The numerator is therefore a unit at precisely the address 000 where our original lamp was dark.

![A unit numerator divided by the root difference gives the off contribution of the first product.](figures/unit20.svg)

If the difference r - s has valuation g, the entry of U at this address has valuation -g. Exchange the roles of r and s to get the same conclusion for V.

Every other numerator entry is p-integral. Turning on the first switch only multiplies U and V by the p-integral numbers r and s. No other address can require more clearing powers.

> The cost is exactly the valuation of r - s.

Our first inspection of a single dark lamp was enough. The determinant explains why that particular lamp always sees the whole cost.

## The least possible cost

For the three single lamps, require k correct digits at a prime p. Allow any two pure rational products. Let h be half of k rounded up.

![The minimum cost for odd primes and for two, with the exception at one binary digit.](figures/optimum20.svg)

### Result 20.2    The least clearing cost at one prime

At odd primes the minimum is h. At 2 it is h + 1 for k at least 2, and 1 for k = 1.

### Why these are minima

Pages 413 and 414 force this much divisibility in the difference of the two multipliers. Page 415 turns that divisibility into a denominator in each product. Page 409 supplies constructions attaining the bounds.

For the opening puzzle, four binary digits require three clearing powers. At 000 each product has 2-adic size at least 8. Their sum has size at most 1/16. It can even be zero.

### Scope

The target, the number of products and the coordinate lists used to read the eight entries are fixed here. With three products the target itself is available at cost zero. The bound measures the price of insisting on two.

## The same calculation in a mirror

For the centered construction the boards are especially simple. The first is the exact exchange board. The second has diagonal entries 1 and t^2 and zero elsewhere.

> det(B - zA) = t^2 - z^2.

Its roots are t and -t. Their difference is 2t. We can now read the individual contributions at 000 straight from the diagram.

![Two roots at opposite steps, a squared residual and reciprocal contributions.](figures/mirror20.svg)

Under ordinary absolute value, halving a positive real step quarters the error and doubles each contribution in magnitude. Under the p-adic absolute value, multiplying the step by p divides the error size by p^2 and multiplies each contribution size by p.

For positive t, one step moves toward zero on the ordinary number line and the other moves away. The same formulas govern the two calculations.

We have proved optimality for the clearing cost at one prime. We have made no claim here about the best ordinary approximation. The next question is what happens when a single rational step must answer to several rulers at once.

## Workshop    /    Reading the price

### 1    A different ruler

At 000 the two pieces of C(9) contribute 1/18 and -1/18. Find their sizes at 2 and at 3. How many correct digits does the whole device achieve at 3? Does it achieve even one at 2?

### 2    Spend a fixed amount

You may clear at most four powers of the chosen prime from each product. How many correct digits can two products achieve at 5? How many at 2? Give steps that attain both answers.

### 3    An odd number of digits

A student wants five digits at 3 and uses C(27). How many digits does the student actually obtain? Could two products give exactly five correct digits at the same cost? Try changing the scale of the entire answer.

### 4    Recover the roots

Let A be the exchange board and let B have rows (1, 0) and (0, 81). Find the determinant polynomial and the two multipliers. Recover the two contributions at 000.

## Workshop    /    Testing the argument

### 5    A noncentered pair

Set r = 3 and s = 6. Form (P(r) - P(s))/(r - s). Find the readings for zero, one, two and three switches on. How many digits agree with W at 3? Is the cost optimal?

### 6    A tempting division

Someone argues that if r + s and rs are divisible by 16, then r and s must each be divisible by 8. Find a counterexample. Which quantity really is forced to be divisible by 8?

### 7    A denominator out of sight

Use C(4) and multiply the first list of its first product by 1/32. Multiply the second list of that product by 32. What happens to its cost? Why is it important that we priced the entries of each pure product?

### 8    A pair inside a larger device

Suppose two rational products are part of a longer sum. Restrict each of the three lists of each product to two chosen positions. If the sum of the restricted pair agrees with W modulo 32, what must be true of the original pair? Would agreement of the entire longer sum suffice?

## Worked solutions    /    1 through 4

### 1    A different ruler

Since 18 is 2 times 9, the pieces at 000 have size 2 at the prime 2 and size 9 at the prime 3. The sole error is 81. It gives four correct digits at 3. It is odd, so the answer fails even the first binary test.

### 2    Spend a fixed amount

At 5 the rounded half of k can reach 4, so k can reach 8. Use C(625). At 2 the rounded half can reach only 3 once k is at least 2. Thus k can reach 6. Use C(8). In each case the next digit would require a fifth clearing power.

### 3    An odd number of digits

The error is 729, which is 3^6. Multiply the entire answer by 1 + 3^5. Absorb that factor into one list of each product. Each single lamp now errs by exactly 3^5. The triple error remains divisible by 3^6. The multiplier is a unit at 3, so the cost stays at three powers.

### 4    Recover the roots

The determinant is 81 - z^2. Choose r = 9 and s = -9. At the upper left the numerator in the formula for U is 1 and the denominator is 18. The other contribution is -1/18 because their sum must be zero.

## Worked solutions    /    5 through 8

### 5    A noncentered pair

The constant readings cancel. The singles read 1. The pairs read r + s = 9. The triple reads r^2 + rs + s^2 = 63. Both 9 and 63 have valuation 2 at 3. The gap is -3, so the cost is 1. This attains the minimum for two digits.

### 6    A tempting division

Take 4 and -4. The sum is zero and the product is -16. Neither number is divisible by 8. Their difference is 8, exactly as the argument on page 414 requires.

### 7    A denominator out of sight

Every contribution is multiplied by the product of 1/32 and 32, which is 1. The cost stays at three powers. We could make the first list look arbitrarily expensive by moving even more powers between lists.

### 8    A pair inside a larger device

Restriction preserves the product form. For five binary digits the rounded half is three, so both products must need at least four clearing powers at the chosen all-off address. That entry already occurs in each original product.

Agreement of the full sum does not suffice. Three integral products can give W exactly. No pair in that description needs any clearing powers.

## One step under two rulers

Take t = 4/17. The error of the centered device is 16/289. At the prime 2 it has size 1/16. In ordinary arithmetic it is a little larger than 1/20.

Replace 17 by 101. The binary accuracy stays put. The ordinary error falls to 16/10201.

### Where did the change go?

At 000 the two contributions now have ordinary magnitude 101/8 instead of 17/8. Under the 2-adic ruler both still have size 8.

There is another change. Inspect the error at the prime 101. Before the replacement its size was 1. Now its size is 10201.

This last reading is easy to miss if we decide in advance to watch only the ordinary absolute value and the prime 2.

### A question to carry forward

For a single nonzero rational number the product formula accounts for every place. A tensor has many entries. The entry with the largest reading at one place may be quite different from the entry with the largest reading at another.

Can we still keep one account for all the places when the object we are pricing is a whole product table?

### Notes and sources    /    Derived here

[23] V. de Silva and Lim, Propositions 4.6 and 4.9. Compare the growth of the real components in Chapter 13 with the powers of a prime needed to clear denominators here.
