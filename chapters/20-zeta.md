# How much weight lies on each circle?

## Two lists that thin out

Put a weight of 1 at the first positive integer. At the second put 1/2, at the third 1/3, and keep going. On a second line put the squares of those weights.

![Rows show the fractions one through one sixth and their squares.](figures/lists20.svg)

Imagine collecting weights from left to right. Stop at 4. The first total is 25/12, already a little above 2. The second is 205/144, a little below 1.5.

The next weight on either line will eventually be smaller than any positive amount you specify. Does that mean the entire collection beyond some point must also be small?

### A wager

Someone offers to pay you the first million weights on either line. Clearly you would take the first line. Now suppose you must pay out every remaining weight on the line you choose, forever.

Would a reserve of one million units be enough? On one line even that reserve is too small. On the other a single unit would be generous.

We will settle both claims with the same grouping trick. Then we will take the trick to the square grid on page 288.

## What does an infinite sum mean?

Start with a line of weights. The sum of the first N is called a partial sum. Write it as S(N). We say the series converges to A if we can meet the following challenge.

> Choose any positive tolerance. Find a stopping place beyond which every partial sum stays within that tolerance of A.

The challenger can ask for a millionth or a billionth. We get to move our stopping place in response. One lucky stop proves very little.

### A first example

Start with 1/2. Add 1/4, then 1/8, then 1/16. Each payment fills half the remaining gap to 1.

![A unit strip is filled in halves, quarters, eighths and sixteenths. One sixteenth remains after four steps.](figures/gap20.svg)

After N payments the gap is 1/2^N. Ten payments leave 1/1024, less than one thousandth. Every later gap is smaller still. We can make the gap as small as we please by continuing to double the denominator.

We call A the sum of the series. Once we know it exists, A − S(N) is the tail after N. The word tail will always include every omitted term.

## When a ceiling is enough

Suppose every weight is nonnegative. Each partial sum is at least as large as the previous one. If they all stay below some fixed ceiling, must they converge?

Yes. Use completeness of the real line again, as on page 90. Every nonempty set of real numbers bounded above has a least upper bound. It is the lowest ceiling that works, allowing equality.

### Why the lowest ceiling works

Call that ceiling A. Pick a tolerance, say 1/100. Lower the ceiling to A − 1/100. Some partial sum must break the lowered ceiling. Otherwise A was never the lowest.

![Partial sums climb above a lowered ceiling and stay in the strip under the least upper bound.](figures/ceiling20.svg)

From that moment on, every total lies above A − 1/100 and at or below A. The very same argument works for every positive tolerance. That is convergence.

### A useful division of labor

To prove convergence we only need to produce some ceiling. Finding the exact sum may be much harder. For the reciprocal squares a ceiling of 2 will do.

## A debt that never ends

Return to the weights 1/n. The series is called the harmonic series. Take the first weight by itself. Group the rest into blocks of two, four, eight and so on.

![Three blocks start at 2, 4 and 8. The number of terms doubles while a lower bound per term halves.](figures/blocks20.svg)

A block beginning at m contains the terms from 1/m through 1/(2m − 1). There are m terms. Even the smallest exceeds 1/(2m). So the block contributes more than

> m × 1/(2m) = 1/2.

After twenty such blocks the total exceeds 11, counting the initial 1. After two million blocks it exceeds a million. We can begin this argument beyond any fixed cutoff, including the first million payments.

### The trap

Individual weights shrink toward zero. Each time they shrink by about half, we collect twice as many of them. No finite ceiling survives.

The harmonic series diverges. Can you see what changes if we square the individual weights before adding them?

## The same blocks with lighter weights

Keep precisely the same blocks. This time the largest weight in a block starting at m is 1/m². With m terms the whole block contributes at most

> m × 1/m² = 1/m.

![Blocks beginning at 1, 2, 4 and 8 have upper bounds one, one half, one quarter and one eighth.](figures/light20.svg)

Include the initial weight as a block of size one. Our ceilings are now 1, 1/2, 1/4, 1/8 and so on. The first is 1 and all the rest sum to 1 by page 333.

Every finite partial sum is covered by a finite number of complete blocks. Thus 2 is a ceiling for every partial sum, including those that stop inside a block. Page 334 proves convergence.

### How much is left?

Begin a fresh set of blocks at any positive integer M. Use M terms, then 2M terms, then 4M terms. The very same calculation gives

> total from M onward ≤ 2/M.

If we have already collected a million payments, take M = 1,000,001. Less than two millionths remain. That settles the wager on page 332.

## A number with a guarantee

Suppose we want the sum of the reciprocal squares within one hundredth. Page 336 lets us start the tail at 201 and get a bound of 2/201. We can save about half the work by making the gaps cancel.

For n at least 2, compare the weight with the drop between two consecutive reciprocals.

> 1/n² < 1/((n − 1)n) = 1/(n − 1) − 1/n.

Write down the first three drops after position 10. Look for a positive copy of each negative fraction.

> (1/10 − 1/11) + (1/11 − 1/12) + (1/12 − 1/13).

Only 1/10 − 1/13 survives. This is called a telescoping sum. For payments from N + 1 through K the drops add to 1/N − 1/K. All such finite tails are below 1/N, so the entire remaining tail is at most 1/N.

### Try a calculator

The first ten reciprocal squares add to 1.5497677… . The full sum therefore lies between 1.5497 and 1.6498. After 100 terms the remaining uncertainty is at most 0.01.

We did the cancellation on a finite list first. This small change in the order of the argument will matter again.

## Give the exponent a name

Let s be a real number. At each positive integer n put weight 1/n^s. Where this series converges, we write its sum as ζ(s). The Greek letter ζ is called “zeta.”

> ζ(s) = 1 + 1/2^s + 1/3^s + 1/4^s + …

This is the series for the Riemann zeta function. So far we know what happens at s = 2 and at the boundary s = 1. What about halfway between them?

### Read the fractional exponent

A power of one half means a square root. At s = 3/2 the denominator is n times √n. For instance 4 raised to 3/2 is 4 × 2 = 8.

In a block starting at m we have m terms, each at most 1/(m√m). Their sum is at most 1/√m. Start at 1 and double m each time. The bounds begin

> 1,   1/√2,   1/2,   1/(2√2),   1/4,   …

The bound halves every two blocks. The terms in odd positions sum to 2, and the even positions give another copy scaled by 1/√2.

The same plan works for a real exponent just a hair above one. We will need the geometric series with a ratio other than one half.

## How much shrinking is enough?

Choose a fixed number r strictly between zero and one. Write a finite sum G starting with 1 and ending at r^k. Multiply the entire sum by r. Watch what happens when we subtract.

> G = 1 + r + r² + … + r^k.

> rG = r + r² + … + r^(k + 1).

Everything inside cancels. The two ends give

> G = (1 − r^(k + 1))/(1 − r).

### Why does the last power disappear?

Write 1/r = 1 + h with h positive. Multiplying out k copies of 1 + h gives at least 1 + kh. We can choose all ones, or choose h from exactly one of the k factors. All the other contributions are nonnegative.

So r^k is at most 1/(1 + kh), which eventually falls below any positive tolerance. Consequently the sum of all the powers starting with 1 is 1/(1 − r).

### A familiar subtraction

Look back at page 321. We multiplied by a rotation and subtracted. There the final power returned exactly to 1, giving cancellation. Here the last power tends to zero, leaving a finite sum in the limit. The algebra was the same. The endpoint made the difference.

## The boundary at one

Take s greater than 1. We take real powers of positive bases, with their ordinary rules, as background. Page 450 says more. In particular powers of the same base multiply by adding exponents, and a positive power of 2 exceeds one.

In the block starting at m the total weight is at most

> m/m^s = 1/m^(s − 1).

Doubling m multiplies this bound by r = 1/2^(s − 1). This ratio is strictly between zero and one. Starting at m = 1, all our block bounds together sum to 1/(1 − r) by page 339. We have a finite ceiling.

![As s increases from one to two, the ratios of successive block bounds go from one to less than one.](figures/ratio20.svg)

### What about the other side?

For s at most one and n at least one, n^s is at most n. Every weight is at least as large as the matching harmonic weight. Page 335 rules out convergence.

> For real s the defining series converges exactly when s > 1.

This is a statement about the series. Giving a function values beyond the region where a particular formula works is a separate question. No extension is needed in this chapter.

## Exchange the line for a grid

Place a dot at each integer pair (x, y) except the origin. Write n = x² + y². Give the dot weight 1/n^s. As on page 288, we divide the total by four to count each group of quarter turns once.

![The first square border contains four axis points with squared length 1 and four corners with squared length 2.](figures/border20.svg)

For now take s = 2. On the first square border four dots have weight 1 and four have weight 1/4. After division by four the contribution is

> (4 × 1 + 4 × 1/4)/4 = 5/4.

### Your turn on the next border

Look at the square with corners (±2, ±2). It has four axis points, four corners and eight other points. List the three squared lengths. Remember to square each squared length again for the denominator when s = 2.

This time two different ways of collecting the dots suggest themselves. Circles keep the weight constant. Square borders make the number of dots easy to predict. We will use both.

## A first total by circles

On the second border the axis points have squared length 4. The eight points like (2, 1) have squared length 5. The corners have squared length 8. After division by four we get

> 1/16 + 2/25 + 1/64.

Together the two borders contribute 2253/1600, or 1.408125. Could we have counted by squared length from the start?

![For squared lengths 1 through 10 the representation counts and their quotients by four are shown.](figures/count20.svg)

Recall that r₂(n) counts signed, ordered pairs. Write c(n) = r₂(n)/4. Chapter 17 showed that c(n) counts nonzero Gaussian ideals of norm n. Call the weighted sum Z(s) for short. Its first contributions are

> Z(s) = 1 + 1/2^s + 1/4^s + 2/5^s + …

The term for 3 vanishes because its circle is empty. This is the Dedekind zeta series for the Gaussian number field. The ordinary ζ(s) gives every positive integer coefficient one.

We have a list of coefficients. Before treating the infinite expressions as totals we must settle convergence and justify collecting the dots in different orders.

## How heavy is a square border?

On border k at least one coordinate has absolute value k. The other ranges from −k to k. Along each of the four sides take the first corner and skip the last. We count 2k dots per side, or 8k altogether.

![On border three the axis point has squared length nine and the corner has squared length eighteen.](figures/extremes20.svg)

The squared length n lies between k² and 2k². For s positive the heaviest dot has the smallest denominator. To bound the entire border from above, pretend all its dots are that heavy. Divide by four as usual.

> border weight ≤ 8k/(4 k^(2s)) = 2/k^(2s − 1).

### At s = 2

This gives the bound 2/k³ that appeared on page 288. For k = 2 it says the second border weighs at most 1/4. The exact contribution on page 342 is about 0.158. A rough upper bound is doing its job.

Now try s = 1. Our upper bound becomes 2/k. Does a diverging upper bound prove that the actual sum diverges?

## A ceiling and a floor

A diverging upper bound is inconclusive. Even 1/k² lies below 2/k, and the reciprocal squares converge. To prove divergence we need enough weight from below.

### Above one

When s > 1, the exponent 2s − 1 is also greater than one. The sum of our border bounds is 2ζ(2s − 1), finite by page 340. This supplies a ceiling for all square totals.

### At one

The lightest dots on border k are its corners, where n = 2k². At s = 1 even these dots have weight 1/(2k²). Give every dot that smallest weight. After division by four we still get

> border weight ≥ 8k/(4 × 2k²) = 1/k.

The harmonic series forces divergence. For smaller s every dot is at least as heavy as it was at one.

### Why did the boundary stay at one?

The grid gave us a growing number of dots per border. It also changed the size in the denominator from a distance to a squared distance. At the boundary the two effects leave a harmonic contribution.

For the grid weighted by ordinary distance instead, which exponent would give the very same weights as s = 1 here?

## Can the circles and squares disagree?

For s > 1 let A be the limit of the totals over growing squares. Keep the factor of one quarter throughout. The sum by circles through squared length N counts a disk of radius √N. Can it approach a different answer?

![A square of half-width k sits inside a disk of radius square root of two times k, enclosed in a larger square.](figures/nesting20.svg)

Every finite disk fits inside some square. Since weights are positive, every disk total is at most A. The disk totals increase and have a limit B by page 334. Thus B is at most A.

Conversely, a square with corners (±k, ±k) fits inside the disk through squared length 2k². So every square total is at most B. That gives A at most B. We have proved A = B.

The same containment shows that unbounded square totals force unbounded disk totals. Thus the series with coefficients c(n) has exactly the boundary we found by borders.

On page 344 the answer was an exponent of two on ordinary distance. A squared distance to the first power is an ordinary distance squared.

## Put a price on the missing dots

At s = 2 stop just before border M. Page 343 bounds each remaining border k by 2/k³. Use blocks again. The first block contains M borders, each contributing at most 2/M³.

> first block ≤ 2/M².

Doubling the starting index quarters this bound. By page 339 the entire omitted weight is at most

> (2/M²) × 1/(1 − 1/4) = 8/(3M²).

### Try it on a very small picture

We counted borders 1 and 2 exactly on page 342. The first missing border is 3. Even without adding another dot we know

> 1.408125 ≤ Z(2) ≤ 1.408125 + 8/27.

The interval is wide. We can narrow it as much as we want. Taking M = 17 makes the error at most 8/867, less than one hundredth. That means including borders through 16.

### Keep the two questions separate

The square through border 16 contains every point with squared length at most 256. It also contains some points farther away. The error estimate belongs to the whole square. We cannot quietly use it for a sum cut off at squared length 256.

## Workshop • control the tail

### 1   The first omitted term

Collect the first 49 reciprocal squares. Give an upper bound for what is left using blocks, then another using telescoping. Which is smaller?

### 2   Close to the boundary

At s = 5/4 what happens to the ordinary block bound after four doublings? Use this to give a ceiling for ζ(5/4) without estimating any fourth roots on a calculator.

### 3   A weight made from distance

Give each nonzero integer dot weight 1/d^p, where d is its ordinary distance from the origin and p is real. For which p does the sum converge? Would omitting the division by four change your answer?

### 4   A circle split across borders

Two dots, (5, 0) and (4, 3), have equal squared lengths. Which border contains each? Find all the signed, ordered points with that squared length. How much do they contribute together to Z(2)?

### 5   A tighter guarantee

Use page 346 to find the smallest positive integer M for which the stated tail bound is strictly less than 1/1000. What is the last border you actually have to count?

## Solutions • bounds and borders

### 1   The first omitted term

The first missing term has index 50. The block estimate gives 2/50 = 1/25. The telescoping estimate starts with the last included index and gives 1/49. The second bound is smaller.

### 2   Close to the boundary

At s = 5/4 the bound for a block starting at m is 1/m^(1/4). Four doublings multiply m by 16. The fourth root of 16 is 2, so the bound halves.

The first four bounds are each at most one. Their sum is at most 4. The next four have total at most 2, then 1 and so on. A ceiling is 8. We have proved a bound using only the exact fourth root of 16.

### 3   A weight made from distance

Since d² = x² + y², raising d² to the power p/2 gives d^p. Apply the border result with s = p/2. The condition p/2 > 1 is equivalent to p > 2. Multiplication of all the totals by four changes neither convergence nor divergence.

### 4   A circle split across borders

The points lie on borders 5 and 4 respectively. Subtract 0, 1, 4, 9, 16 and 25 in turn from 25. The square remainders come from subtracting 0, 9, 16 and 25. There are four axis points and eight signed arrangements of 3 and 4. Their total after division by four is 3/625.

## Solutions • how far is far enough?

### 5   A tighter guarantee

We want 8/(3M²) below 1/1000. All quantities are positive, so multiplying through gives

> 8000 < 3M².

At M = 51 the right side is 7803. At M = 52 it is 8112. Thus the first omitted border can be 52. We count through border 51.

This is the first choice certified by our estimate. The true tail might already be small enough at an earlier stop.

### A different way to collect the weights

Take four terms of the ordinary series, those at 1, 2, 3 and 6. Their total factors.

> 1 + 1/2^s + 1/3^s + 1/6^s = (1 + 1/2^s)(1 + 1/3^s).

On the right we decide separately whether to include a factor of 2 and whether to include a factor of 3. Multiplication makes all four combinations. Think back to page 43, where two short lists supplied a longer list of products.

What is missing if we want to reach 12? We have to allow a second factor of 2. To reach 5 we need a new list altogether.

Can we recover every positive integer exactly once by making a list for each prime? And if we can, what justifies multiplying infinitely many lists?

That is the question behind the Euler product.
