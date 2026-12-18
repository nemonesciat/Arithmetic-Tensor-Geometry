# One account for all places

## Where the largest entry lives

Take the step 4/17 from page 422. Put the list (1, 4/17) on each of three switches and multiply the chosen entries. Leave the second product disconnected for a moment.

At 000 the reading is 1. At 111 it is 64/4913. Which of those two entries is larger?

![The ordinary maximum occurs at the all-off corner. At the prime seventeen the maximum moves to the opposite corner.](figures/corners21.svg)

By ordinary size the first wins. At the prime 17 the second wins. Each switch turned on introduces another factor of 17 into the denominator. At the prime 2 the same move makes the reading smaller.

The product formula says that a fixed nonzero rational number has absolute values whose product is 1. Here we have changed which number we follow.

That change is exactly what makes height interesting.

## Follow a row, then a column

Group the eight addresses by the number of switches on. Let P(t) be the pure table formed from three copies of (1, t). The table below lists all the different readings for P(4/17).

![Each row of absolute values multiplies to one. The column maxima multiply to 4913.](figures/places21.svg)

Follow the last row across. Its three sizes multiply to 1. Every prime omitted from the display gives size 1 for this entry. The same argument works for every row.

Now take the largest size in each column. We get 1, 1 and 4913. Their product is 4913.

### A second calculation

Multiply every entry by 4913. The different entries become

> 4913,    1156,    272,    64.

The first and last have no common prime. The resulting integer list is primitive. Its largest absolute entry is 4913. Chapter 5 gave us two ways to compute the same height. Both have just worked on an eight-entry table.

## What height remembers

For any nonzero rational table X, let M at a place mean the largest absolute value of an entry there. A place is the ordinary absolute value or the absolute value at a prime. Write H(X) for the product of these maxima over all places.

Only finitely many factors differ from 1. Clear denominators and remove any common integer factor. In the resulting primitive list every prime sees a maximum of 1.

### Result 21.1    Projective height and the missing scale

Multiplying the entire table by a nonzero rational number multiplies every local maximum by the absolute value of that number there. The product formula makes the extra factors cancel.

![The factor seventeen eighths changes all three local maxima while leaving their product unchanged.](figures/scale21.svg)

The second row prices the first piece of the centered recipe C(4/17). Its coefficient is 17/8. Its height is still 4913.

Height records ratios between entries. If we want to know how much one piece contributes at a particular lamp, we must keep the scale as well.

## Three independent choices

Consider a pure product X made from the lists (1, r), (1, u) and (1, v). At a chosen place select the larger absolute value in each list. The three choices meet at an actual address.

![At the prime two the first and third on entries win. At the ordinary place the second on entry wins.](figures/choice21.svg)

No entry can exceed the product of the three maxima, and the chosen address attains it. Multiply this equality over all places. The calculation on page 99 now gives

> H(X) = H(1, r) H(1, u) H(1, v).

Here H(1, r) is the height of the two-entry list (1, r). If r = a/b is in lowest terms with b positive, this height is the larger of |a| and b. In particular, it is at least b.

For P(4/17) we get 17 times 17 times 17. The first two switches explain two factors of 17. The third supplies the last.

## A square in the answer, a cube in each piece

Take a nonzero step t = a/b in lowest terms with b positive. Let L be the larger of |a| and b. In the centered recipe the two pieces are separate scalar multiples of P(t) and P(-t). Both have height L^3.

After addition, only three entries equal to 1 and one entry equal to t^2 remain nonzero. Multiply by b^2 to clear the denominators. The resulting nonzero entries are b^2, b^2, b^2 and a^2. They have no common prime.

> H(C(t)) = L^2.

![For steps four seventeenths and four over 101 the height of each piece is the cube of the denominator and the answer has its square.](figures/powers21.svg)

The error alone has just one nonzero entry. As long as t is nonzero its projective height is 1. Every such error points in the same direction, however much its size changes.

### Which price should we watch?

For the rest of this chapter we shall record the two heights separately and multiply them. This choice lets us collect the price of each switch across both pieces. We shall also see why the two individual bills can be very different.

## Set the accuracy tests

Let X and Y be any two pure rational products on three switches. We want X + Y to resemble the three single lamps W.

Earlier we bounded the Frobenius norm of the whole error. Here E bounds the ordinary absolute value of each entry separately, with 0 < E ≤ 1/16. Next choose a whole number N greater than 1. Require every error to be divisible by N in the following sense.

![Seventy-two specifies three digits at two and two digits at three.](figures/tests21.svg)

For each prime power in the factorization of N, the error must vanish modulo that power. For a fraction in lowest terms this says that its numerator is divisible by N and its denominator is prime to N. Zero passes automatically.

### Our running example

Set E = 1/16 and N = 16. The step 4/17 works. Its single error is 16/289, smaller than 1/16 since 256 is smaller than 289. Its denominator is odd.

We know exactly what that particular construction costs. How much height must every successful pair bring to the task?

## Ask one switch for its two ratios

Hold the first switch off and read the board A. Turn it on and read B. As on page 410, our target boards have rows (0, 1), (1, 0) for A and (1, 0), (0, 0) for B.

Pick any prime dividing N. The first board has unit determinant there. Both products contribute when the first switch is off. Call their ratios of on weight to off weight r and s.

![The same two rank-one boards enter the off slice and the on slice with different weights.](figures/ratio21.svg)

The proof on page 411 gives the identity

> det(B - zA) = det A times (z - r)(z - s).

At each prime power dividing N, page 412 tells us that both r + s and rs vanish modulo that power. Thus both quantities pass the full divisibility test for N.

We have information about the numerators of these two numbers. To learn about their denominators we now look at the same determinant with the ordinary ruler.

## How small are the coefficients?

Name the entries of the two boards as shown. The three highlighted entries are within E of 1. Every other entry is within E of zero.

![A has rows a,b and c,d. B has rows e,f and g,h. The letters b,c,e are highlighted.](figures/letters21.svg)

The absolute value of det A is at least (1 - E)^2 - E^2. Indeed, bc is at least (1 - E)^2 and |ad| is at most E^2. This leaves 1 - 2E, at least 7/8.

The constant term of det(B - zA) is eh - fg. Its absolute value is at most (1 + E)E + E^2, or E + 2E^2.

### The term containing z

Expand (e - za)(h - zd) - (f - zb)(g - zc). The coefficient of z is

> -ed - ah + fc + bg.

In three products a number near 1 meets a number near zero. In ah both factors are near zero. The total absolute value is at most 3(1 + E)E + E^2, or 3E + 4E^2.

## Find a nonzero witness

Divide the determinant polynomial by det A. The constant term becomes rs and the linear coefficient becomes -(r + s). Our estimates on page 430 give

> |rs| at most 2E,     |r + s| at most 4E.

For the second estimate, 3E + 4E^2 is at most 13E/4. Dividing by 7/8 gives 26E/7, less than 4E. The first estimate follows by replacing 3E + 4E^2 with E + 2E^2.

### Why keep both numbers?

If r and s are opposites, their sum vanishes. If one is zero, their product vanishes. A zero tells us nothing about the size of a denominator.

![The centered recipe has zero sum. The one-sided recipe has zero product. The other quantity survives in each case.](figures/witness21.svg)

The multipliers are distinct by page 410. They cannot both be zero. So we can always choose a nonzero number w from rs and r + s.

It is divisible by N and its ordinary absolute value is at most 4E. We have found a single rational number that answers to both kinds of measurement.

## A denominator shared by two lists

Write r = a/b and s = c/d in lowest terms with b and d positive. Both candidates for w can be written over the denominator bd.

> rs = ac/(bd)     r + s = (ad + bc)/(bd).

Suppose the chosen nonzero witness reduces to the fraction m/n with n positive. Cancellation can make n smaller than bd. It cannot make n larger.

![A witness numerator is at least N in magnitude. The denominator is caught between N divided by four E and the original product bd.](figures/bound21.svg)

Since N divides m and m is nonzero, its absolute value is at least N. Since |m|/n is at most 4E, we must have n at least N/(4E).

Each list height covers its own denominator. We conclude that

> H(1, r) H(1, s) is at least N/(4E).

For E = 1/16 and N = 16 this is 64. We have charged only the first switch. Two more switches remain.

## Three views of the same pair

Hold the second switch still instead. The three single lamps are symmetric, so the target boards have the same pattern. The error requirements also hold after the addresses are reordered.

Apply the argument again, then repeat it for the third switch. We may use a different witness each time. Write X1, X2 and X3 for the three lists of X, and likewise for Y.

![Each row pairs the heights from one switch. Each column collects the three factors of one product height.](figures/collect21.svg)

All off weights are nonzero by the argument on page 429 applied in each direction. Divide each list by its off weight. This changes each whole product by a scalar, leaving its height unchanged.

Reading down the columns now gives H(X) and H(Y) by page 426. Reading across gives three copies of the bound on page 432. Both readings multiply the very same six numbers.

### Result 21.2    The two inspectors and the product of heights

> H(X) H(Y) is at least (N/(4E))^3.

At least one of the two heights must reach the square root of this bound. Nothing in the argument requires the two heights to be equal.

## How much room remains?

For four binary digits and ordinary error at most 1/16, the previous page says that the product of the heights is at least 64^3. At least one piece therefore has height at least 512.

The centered step 4/17 gives two heights of 4913. Could we shift much of that burden onto a single product?

![The two recipes meet identical tests. One has equal heights and the other has a piece of height one.](figures/bills21.svg)

Try the one-sided recipe Q(16/257). Its paired errors are 16/257 and its triple error is the square of that fraction. All pass both tests.

One piece points along P(0) and has height 1. The other has height 257^3. The product of the heights is smaller here than for the centered construction, yet the larger individual height is far greater.

### A choice with consequences

Minimizing the larger height and minimizing their product are different objectives. These examples compare two designs. We have not determined the exact minimum of either objective.

## A whole family of tests

Choose an integer n at least 4. Ask for agreement modulo N = n^2 and ordinary error at most E = 1/n^2.

The lower bound for the product of the heights becomes

> (n^4/4)^3 = n^12/64.

Choose the centered step n/(n^2 + 1). Its numerator and denominator are coprime. The squared step is less than 1/n^2 and its numerator is n^2. Both tests pass.

![When n doubles, the lower bound grows by a factor of 4096. The explicit upper bound has the same leading power.](figures/growth21.svg)

Each piece has height (n^2 + 1)^3. The product is (n^2 + 1)^6. Since n^2 + 1 is at most twice n^2, this is at most 64 times n^12.

The bounds disagree about the constant. They agree on the power twelve. Three switches each charge a factor of order n^4 across the pair of products. That is where the exponent comes from.

## Workshop    /    Following the maxima

### 1    A change of address

Use the three lists (1, 1/2), (1, 3) and (1, 1/4). Find a maximizing address at the ordinary place, at 2 and at 3. Compute the height in two ways.

### 2    A large coefficient

Multiply the whole table in problem 1 by 6. What happens to its maxima at those three places? Why does their product stay the same?

### 3    The height of a single error

A table is zero except for the value 12/35 at 110. Find its ordinary maximum and its maxima at 2, 3, 5 and 7. Compute the height. Would replacing 12/35 by a million change the height?

### 4    Two primes together

Require three correct binary digits, two correct ternary digits and ordinary error at most 1/25. Find N. Test the centered step 12/61. Compute the height of each piece and of the resulting table.

## Workshop    /    Pricing the pair

### 5    A witness that disappears

For the step 4/17 find both multipliers of the first switch for C(t) and Q(t). Which witness in each case is zero? Which construction passes the tests on page 428?

### 6    A smaller constant

Suppose neither multiplier is zero for any of the three switches. Improve the bound on page 433 by using only the product witness. By what factor does the resulting bound improve?

### 7    Which bill is smaller?

For the family on page 435 try Q(n^2/(n^4 + 1)). Check both tests. Compare its product of heights with that of the centered construction. Which has the smaller maximum height?

### 8    Can all the weights stay simple?

Fix N = 16 and let the ordinary allowance E decrease toward zero. Suppose someone offers a sequence of successful devices in which all six list directions have height at most 100. Show where the claim breaks down. Could larger scalar coefficients alone save it?

## Worked solutions    /    1 through 4

### 1    A change of address

Ordinarily choose 010 to get 3. At 2 choose 101 to get size 8. At 3 choose 000 to get size 1. The first and third switches can be set either way at 3. All other maxima are 1. The height is 24. The three list heights are 2, 3 and 4, again giving 24.

### 2    A large coefficient

The three scale factors are 6, 1/2 and 1/3. The new maxima are 18, 4 and 1/3. They multiply to 24 because the scale factors multiply to 1.

### 3    The height of a single error

In the order requested the maxima are 12/35, 1/4, 1/3, 5 and 7. The product is 1. Replacing the nonzero entry by any other nonzero rational number only rescales the table. Its height remains 1.

### 4    Two primes together

N is 8 times 9, or 72. The error 144/3721 has numerator divisible by 72 and denominator prime to 72. Since 25 times 144 is 3600, it passes the ordinary test too. Each piece has height 61^3 = 226981. The sum has height 61^2 = 3721.

## Worked solutions    /    5 through 8

### 5    A witness that disappears

For the centered construction the ratios are 4/17 and -4/17. Their sum vanishes. The product is -16/289. For the one-sided construction the ratios are 4/17 and zero. Only the centered construction passes. The paired readings of Q(t) fail both tests.

### 6    A smaller constant

The product witness has magnitude at most 2E. The same denominator argument gives N/(2E) for each switch. Each of three factors doubles, so the bound improves by a factor of eight.

### 7    Which bill is smaller?

The step is below 1/n^2 and its reduced numerator is n^2. Its square also passes. The heights are 1 and (n^4 + 1)^3. Their product is smaller than (n^2 + 1)^6 because n^4 + 1 is smaller than (n^2 + 1)^2. The centered device wins on maximum height because n^2 + 1 is smaller than n^4 + 1.

### 8    Can all the weights stay simple?

For one switch the two list heights multiply to at most 10000. Page 432 requires at least 4/E. The offer fails as soon as E falls below 1/2500. Scalar coefficients do not change the list directions or their ratios.

## What the account leaves out

For every nonzero rational table we can multiply its largest local readings. For a pure table we can do the multiplication one list at a time. These two facts let us charge a single pair of products for three different views of the same approximation.

The unusual step was to choose a witness. The sum of the two ratios may vanish. Their product may vanish. They cannot both vanish in a successful device. We could change witnesses without changing which two denominators had to pay.

### Back to multiplication

For the three lamps, holding one switch still gave us two boards. Taking a determinant turned their relative position into a quadratic with two roots.

In two-by-two matrix multiplication, one input has four entries. Freeze that input and the remaining operation sends a four-entry list to another four-entry list. It too has a determinant.

What does that determinant see? Start with a matrix that sends two different vectors to the same place. Ask what it does to each of the two columns of its partner.

There is a reason to expect the same loss twice.

### Notes and sources    /    Derived here

[7] Z. Gao, An Introduction to Diophantine Geometry, §1.2. Compare the projective height in Chapter 5. Here the entries form a single coordinate list, even when different entries attain the local maxima.
