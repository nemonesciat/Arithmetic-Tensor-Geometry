# The cost of error

## Which lamp is furthest off?

Two lamps that should be dark show faint readings. At the first we measure 2/15. At the second we measure 3/10. Everywhere else the device is correct.

![Two ordinary readings on one scale, with the second more than twice the first.](figures/lamps14.svg)

The second reading is larger. Now ask which fraction has a factor of 3 left in its denominator after cancellation. Only the first does. At the prime 3 the first lamp is the troublesome one.

At the prime 2 the distinction goes the other way. At 5 both denominators have exactly one factor of 5.

### One array, several answers

The last error on page 296 occupied a single address. We could follow the same number from ruler to ruler. Even with just two errors we have a choice to make.

Shall we follow each lamp separately and then keep the largest result? Or shall we keep the largest reading at each place and then multiply?

## Multiply across or down?

Let E be the array of actual scores minus desired scores. We can set aside the zero entries when taking maxima, since the two displayed errors are nonzero. Write Mₚ(E) for the largest p-adic absolute value of an entry. Use M(E) for the ordinary maximum of the absolute values.

![Two rows of local readings. Each row multiplies to one. The column maxima multiply to nine.](figures/inspect14.svg)

For instance, 2/15 has one factor of 2 upstairs and one factor each of 3 and 5 downstairs. This gives 1/2, 3 and 5 in the prime columns. Every unlisted prime gives 1 for both entries.

Multiply along either lamp's row. The product formula on page 76 gives 1. Keep the larger of these two products and we still have 1.

Now take the larger number in each column first. Multiplying the last row gives

> (3/10) x 2 x 3 x 5 = 9.

The two orders give different answers. What feature of the array have we just measured?

## The grid behind the fractions

Mark both readings on a number line divided into thirtieths. The first is four steps from zero, the second nine.

![Four and nine steps on the same grid, each step one thirtieth.](figures/grid14.svg)

The denominator 30 is the least common multiple of 15 and 10. No smaller positive integer clears both denominators. After clearing them we get the pair (4,9), whose entries have no common factor greater than one.

The largest ordinary reading was 9/30. The three prime maxima supplied precisely the factor 30 that converted it to nine steps.

### A familiar direction

Chapter 5 gave this number a name. The projective height of the direction [4 : 9] is 9. We have recovered it by applying the local tests to the error itself.

The height remembers the ratio of the readings. It forgets the spacing of this particular grid. To see why the distinction matters, try replacing both readings by one hundredth of their present values.

## Two integers behind an array

Take any nonzero finite array E of rational errors. We can lay out its entries in one long list. Keep their addresses so we can put them back.

Let D be the least positive common denominator. Multiply the list by D to obtain an integer list A. Let g be the greatest common divisor of the absolute values of its nonzero entries. Divide A by g to obtain a primitive list B.

> E = (g/D) B.

![Clearing the denominator gives eight and eighteen. Removing their common factor gives four and nine.](figures/primitive14.svg)

The picture starts with four times the original lamp readings. Clearing the denominator 15 gives (8,18). The common factor is 2, so the primitive list is again (4,9). The scale is now 2/15.

The integers g and D are coprime. If a prime divided both, dividing A and D by that prime would give a smaller common denominator.

Thus g/D is already in lowest terms. It is the scale that projective height discards.

## What the primes recover

Fix a prime p. Every entry of B is an integer, so each p-adic reading is at most 1. Because B is primitive, some entry escapes division by p. That entry gives exactly 1.

### Result 14.1    The common factor at each prime

The escaping entry may change with the prime. The maximum cannot change. From page 300 we obtain

> Mₚ(E) = |g/D|ₚ.

![For scale six thirty-fifths the primes two and three see the numerator, while five and seven see the denominator.](figures/scale14.svg)

A factor of p in D makes the reading larger than 1. A factor in g makes it smaller than 1. Since the two integers are coprime, these effects never compete at the same prime.

Multiply just the readings above 1. They recover D. Multiply just the readings below 1. They recover 1/g. All the prime readings together therefore give D/g.

For the first two lamps the readings above 1 were 2, 3 and 5. None was below 1. The grid spacing was 1/30.

## Two ways to measure the same grid

At the ordinary place we can keep the largest entry, or measure the Euclidean length of the entire list. For an array this length is the Frobenius norm. Keep the prime maxima unchanged in both cases.

Call their product over all primes F. Only finitely many factors differ from 1. Page 301 gives F = D/g. Since E = (g/D) B we obtain

> M(E) F = M(B)          ‖E‖ F = ‖B‖.

![The primitive point four nine sits on a square of radius nine and a circle of radius square root of ninety-seven.](figures/rulers14.svg)

For the original lamps the two heights are 9 and √97. The two axes record the first and second entries of B. Its tip touches the square at the top edge. The circle through that same tip has radius √(4² + 9²).

This is the choice of ruler we met on page 98. Either product forgets a common nonzero rational scale. Neither product alone tells us whether the actual error is small enough.

## How many lamps are wrong?

Suppose s entries of E are nonzero. This count is the size of its support. The primitive list B has the same support. Each occupied address contributes at least one full square to its squared length.

> ‖B‖² ≥ s.

Combine this with the grid spacing on page 300.

### Result 14.2    The cost of s nonzero errors

> ‖E‖ ≥ (g/D) √s.

![Three arrays on the same grid, with one, four and nine unit errors. Their lengths are one, two and three grid steps.](figures/support14.svg)

Equality holds precisely when every nonzero entry of B is 1 or -1. Opposite signs cannot reduce the sum of squares at different addresses. Cancellation at a single address has already taken place by the time we count the errors.

This gives a useful reversal. Given a bound on the total length and a minimum size for one nonzero error, we can bound how many addresses could be wrong.

## A tolerance that forces exactness

A measuring device reports rational scores on a grid of hundredths. The desired scores are integers. Every error is therefore an integer multiple of 1/100.

Suppose the Euclidean error is at most 0.019. Could four lamps be wrong?

![The minimum length for each support size crosses the allowed length between three and four lamps.](figures/threshold14.svg)

Four wrong lamps would cost at least √4/100 = 0.02. Three remain possible. Three scores off by one hundredth each have total length √3/100, which is less than 0.019.

Now lower the tolerance to strictly less than 0.01. A single error is too expensive. Every score must be exact.

### A boundary worth checking

“At most 0.01” would allow one wrong lamp. And without a grid restriction, even a very small positive tolerance permits a nonzero rational error. The arithmetic assumption is doing real work.

## A second inspection

A factory records errors in thirtieths. An inspector then requires every error to have 2-adic size at most 1/4. The ordinary grid and the prime test now constrain each other.

Write an entry as a/30 with a an integer. The denominator uses one factor of 2. To leave two factors of 2 upstairs after cancellation, a must supply at least three.

> 8 divides a          a/30 is a multiple of 4/15.

![Among consecutive thirtieths only every eighth position passes the test at two.](figures/sieve14.svg)

The new spacing is 4/15. The first positive survivor gives equality in the prime test. Its denominator is odd, and its numerator contains precisely two factors of 2.

At an ordinary Euclidean tolerance of 1/2, four nonzero survivors would already cost 8/15. Three at the minimum size cost 4√3/15, which is less than 1/2.

The grid was specified before the inspection. Its denominator need not be the least denominator of the errors that survive.

## When the grid is unknown

Suppose a nonzero error array has ordinary length at most 1/50 and largest 2-adic reading at most 1/4. No grid was specified. What common denominator must we be prepared to see?

By page 301 the reduced scale g/D has at least two factors of 2 in its numerator. Thus g ≥ 4 and D is odd. Even one wrong entry forces

> 1/50 ≥ ‖E‖ ≥ g/D ≥ 4/D.

So D ≥ 200. The first possible odd denominator is 201. A single entry 4/201 passes both tests, so this lower bound with the parity correction is sharp.

![The lower bound lands on two hundred. The first admissible denominator is two hundred and one.](figures/odd14.svg)

If four entries are wrong, their combined length costs at least 8/D. Now D must be at least 401. Four entries equal to 4/401 attain this first possible denominator.

A tolerance can impose a lower bound on the denominators needed to make an imperfect answer look convincing.

## A relative allowance

On page 20 the diagonal target had 256 ones and ordinary length 16. An allowance of one eighth of that length permits an error of length at most 2.

If the errors are integers, four entries of size 1 fit exactly. Five do not. If every entry must also be even, one error of size 2 consumes the whole allowance.

![The same squared budget of four can pay for four unit errors or a single error of size two.](figures/budget14.svg)

Replace the target by one with N ones and zeros elsewhere. Its length is √N. Let the relative allowance be r, so the error may have length at most r√N. Suppose every error entry is a multiple of a fixed positive step h.

With s wrong entries we need h√s ≤ r√N. Squaring and rearranging gives

> s ≤ r² N / h².

N counts the ones in the target. The wrong entries can occur anywhere, including positions meant to be dark. This is why an absolute error and a relative error can lead to very different conclusions as the target grows.

## Back to the three switches

The centered construction on page 283 gave C(t) = W + t² Z. Only the all-on address is wrong. Let t = a/b with positive coprime integers a and b.

There is one nonzero error, already in lowest terms. Its numerator is a² and its denominator is b². Its primitive list contains just one 1 among zeros. Both heights on page 302 are therefore 1, however small the step.

![For steps one half, one fourth and one eighth the error shrinks while the denominator grows. The height stays one.](figures/steps14.svg)

Take t = 1/100. The error is 1/10000, the smallest nonzero step on its actual grid. The height is unchanged from t = 1.

### An extra restriction

The denominator 201 on page 306 was possible for an arbitrary rational error. It is impossible for the nonzero error in this particular centered family. A reduced rational square has a square denominator. Our construction carries information that the general estimate never used.

## The price of a square

Impose the same two tests as on page 306, this time on the error t² of the centered construction. Its ordinary size must be at most 1/50. Its 2-adic size must be at most 1/4.

In lowest terms a must be even and b odd. Since a ≥ 2 we have

> b² ≥ 50a² ≥ 200.

The first odd b whose square reaches 200 is 15. The step t = 2/15 works. Its error is 4/225 and its 2-adic size is exactly 1/4.

![A single unrestricted rational error first passes at denominator 201. The centered square family first passes at 225.](figures/squares14.svg)

We have found the least possible error denominator for this family. To claim the same bound for every two-piece approximation to W we would need a reason that every such error obeys the square restriction. Our calculation supplies no such reason.

This is a recurring distinction. A construction tells us what we can achieve. Its special features can also limit what we can prove about everyone else.

## Which error gets repeated?

There is a tempting shortcut. If the error in one round is E, perhaps the error in two rounds is E ⊗ E. Test this with a single desired score of 1 and an actual score of 11/10.

The desired product is 1. The actual product is 121/100. The error is 21/100, although the product of the errors is only 1/100.

![A unit square, two strips of width one tenth and a corner of area one hundredth account for the product.](figures/strips14.svg)

For an array T, expand the product of T + E with itself and subtract the desired T ⊗ T. The discrepancy is

> T ⊗ E + E ⊗ T + E ⊗ E.

The two strips are the mixed terms. Grouping the slots by player rearranges the entries and leaves their lengths unchanged.

For W and its centered error the mixed terms occupy different addresses. We can compute their cost without an estimate.

## Seven places to go wrong

Write u = t². Label the three lit addresses of W by A, B and C. Use Z to mark the fourth address, where only the error contributes. Ignore the four addresses where both are zero.

In two rounds, use the first round to choose a row and the second to choose a column. The actual product has the following entries.

![Three correct addresses and one error address in each round give nine correct ones, six mixed errors and one squared error.](figures/rounds14.svg)

The nine ones agree with the target. Six wrong entries equal u. One equals u². Since no two of these seven entries share an address, the squared Frobenius error is

> 6u² + u^4.

The largest p-adic error is the larger of |u|ₚ and |u|ₚ². When |u|ₚ is below 1, a strip supplies the largest reading. When it exceeds 1, the corner wins.

At u = 4/9, the prime 2 sees a maximum of 1/4 on the strips. The prime 3 sees 81 at the corner. We have returned to the moving maximum of the first two lamps.

## The grid workshop

### 1    Follow the largest reading

Take the two errors 3/14 and 5/21. Find the ordinary maximum and the maxima at 2, 3 and 7. Multiply them. Recover the same result by clearing denominators and making the resulting list primitive.

### 2    Recover the scale

A nonzero array has prime maxima 1/8 at 2, 9 at 3 and 5 at 5. All other prime maxima equal 1. Find g and D. If exactly four entries are wrong, what is the least possible ordinary length? Give an array attaining it.

### 3    Exactness by inspection

Every entry is an integer multiple of 1/60. Require 3-adic size at most 1/9 in every position. Find the new spacing. If the total Euclidean error is at most 9/10, how many entries could be wrong? Assume at least four positions are available.

### 4    A relative allowance

A target has 1024 ones and zeros elsewhere. Every error is a multiple of 3. Find the largest possible support at a relative tolerance of 1/4. Give an example and check the next larger support.

## Test the limits of the argument

### 5    A second square test

Repeat page 309 with ordinary tolerance 1/100 and the same 2-adic tolerance of 1/4. Compare the least denominator for one arbitrary nonzero rational error with the least denominator for the centered family.

### 6    Two rounds at every place

In the example on page 311 take u = 4/9. Find the least common denominator of the seven wrong entries and the gcd after clearing it. Compute both heights on page 302 from the primitive list.

### 7    Three rounds

Continue with W + u Z for nonzero u. In three rounds, how many errors equal u, u² and u³ by construction? Find the squared Frobenius error. Explain why the total number of wrong entries is 4³ - 3³.

### 8    Two inspectors, two arrays

An integer discrepancy of 3 in one position fails both an ordinary allowance of 1 and a requirement of divisibility by 4. Can you write it as the sum of an integer of ordinary size at most 1 and an integer divisible by 4? Which step of the single-array argument would fail if applied to this split?

## Worked solutions    /    1 through 4

### 1    Follow the largest reading

The ordinary maximum is 5/21 since 3/14 = 9/42 and 5/21 = 10/42. At 2 the first entry gives 2. At 3 the second gives 3. At 7 both give 7. Other prime maxima equal 1. The product is 10. The primitive list (9,10) confirms it.

### 2    Recover the scale

The reading below 1 gives g = 8. The readings above 1 give D = 9 x 5 = 45. Four occupied entries cost at least (8/45)√4 = 16/45. Four copies of 8/45 attain the bound and have the required prime maxima.

### 3    Exactness by inspection

In a/60 the denominator consumes one factor of 3. To leave two factors upstairs we need 27 to divide a. The new spacing is 27/60 = 9/20. The tolerance is twice that spacing. Four entries at the minimum size fit exactly and five exceed it.

### 4    A relative allowance

The target length is 32, so the allowed length is 8. Each wrong entry consumes at least 9 of the 64 available squared units. Seven entries of size 3 cost 63 squared units. Eight would cost at least 72.

## Worked solutions    /    5 through 8

### 5    A second square test

For a general error the numerator has magnitude at least 4 and the denominator is odd and at least 400. The value 4/401 works. For a centered error the denominator must also be a square. The first admissible odd square is 21² = 441, achieved with t = 2/21.

### 6    Two rounds at every place

The six strip entries are 36/81. The corner is 16/81. Thus D = 81 and g = 4. The primitive list has six nines and one four. Its largest entry is 9 and its length is √(6 x 81 + 16) = √502.

### 7    Three rounds

With one Z choose its round in three ways and one of three lights in each remaining round. This gives 27 entries. Two Z factors give 3 x 3 = 9 entries. Three give one. The squared error is 27u² + 9u^4 + u^6. Of the 64 occupied addresses, 27 are correct. The other 37 are exactly the entries counted above.

### 8    Two inspectors, two arrays

Write 3 = -1 + 4. The ordinary test sees -1 and the divisibility test sees 4. The proof on page 305 required one and the same number to lie on the grid and pass the prime test before applying the ordinary bound to it. Here the two bounds concern different summands.

## A choice at every address

Return to the discrepancy 3. Draw the integer multiples of 4. Around each one shade the interval of ordinary radius 1.

![Intervals of radius one centered on multiples of four include three at the left edge of the interval about four. Two lies in a gap.](figures/gaps14.svg)

The point 3 lies at the left edge of the interval around 4. Its two pieces are now visible. The center supplies the divisible piece and the signed step from the center supplies the small piece. The point 2 falls in a gap.

With many addresses we must choose a center at each one. The steps then share a single Euclidean budget. Five separate steps of length 1 may each look affordable while together they cost √5.

In the next chapter we shall ask what remains of a prescribed tensor when we can pay for different pieces of its error in different ways.

### Notes and sources    /    Classical

[7] Z. Gao, An Introduction to Diophantine Geometry, Section 1.2. Compare the projective height on page 299 with the height of a rational point. We use products throughout.

[8] W. Gubler, Basic Properties of Heights of Subvarieties, Section 1.1. The local factors on page 301 are an elementary instance of the product formula approach to heights.
