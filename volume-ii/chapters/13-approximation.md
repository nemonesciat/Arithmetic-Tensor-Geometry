# Exact and approximate reconstruction

## The lamp that stays dark

Set t = 1/100 in the device on page 273. Leave all three switches off. The lamp stays dark, just as it should. Now disconnect the second component.

The score jumps to 100.

![At the all-off address one component gives 100 and the other gives minus 100. The sum is zero.](figures/dark13.svg)

Reconnect it. Change t to 1/10000 and run the same test. The complete device still reads zero. This time disconnecting the second component exposes a score of 10000.

Meanwhile the largest unwanted score of the complete device has fallen from 1/100 to 1/10000.

### Two questions about size

How small can the error become? How large must the pieces become to achieve it? The dark lamp lets us see the second question even where the error itself is always zero.

We use real lists and Euclidean length to study limits. The exact rank of our example is the same over the rationals and the reals. Every construction admits rational choices.

## Eight readings at once

Recall the target W. A switch in position 1 is off and a switch in position 2 is on. We want a score of 1 when exactly one switch is on and 0 otherwise.

Put the list (1,t) on each switch. Call the resulting pure tensor P(t). Every switch that is on contributes a factor of t. Write 211 for (2,1,1) and similarly for the other addresses.

At t = 0 only the first address survives. For t different from zero form the difference quotient

> Q(t) = (P(t) - P(0)) / t.

This is a sum of two pure tensors. Absorb 1/t into the first list of P(t) and -1/t into the first list of P(0).

![The eight triples fall into four groups of sizes one, three, three and one.](figures/groups13.svg)

At (2,1,1) the score is (t - 0)/t = 1. At (2,2,1) it is t²/t = t. The other readings follow by counting switches in exactly the same way.

## How far away is the answer?

Here are the two slices of Q(t). The third switch selects the board. On each board the first switch chooses the row and the second chooses the column.

![The first slice has rows 0,1 and 1,t. The second has rows 1,t and t,t squared. The four errors are marked.](figures/errors13.svg)

The three desired ones are exact. The all-off zero is exact. Three entries are wrong by t and one by t². To measure the Euclidean distance between arrays, square all eight differences, add and take the square root.

> ‖Q(t) - W‖² = 3t² + t^4.

At t = 1/100 the largest individual error is 0.01. The distance is about 0.01732 because several entries contribute.

For |t| ≤ 1 we have t^4 ≤ t². Thus the distance is at most 2|t|. Given any positive tolerance, choose a positive t below both 1 and half that tolerance. The whole array is then within the requested distance.

The choice can be made after someone names the tolerance. That is the force of “arbitrarily close.”

## A race with no winner

Imagine a contest. Each entrant may submit a sum of at most two pure tensors. The smallest Euclidean distance to W wins.

Take any entry and call its distance d. Page 266 rules out d = 0, even with real coefficients. Page 276 gives a new entry at distance less than d/2. Every entrant can be beaten.

![Distances along the positive ray accumulate at an open endpoint. The dots show possible distances from a sequence of trials.](figures/race13.svg)

The infimum of the distances is zero. A minimum would be a distance actually achieved. There is no minimum here.

### Where does the limit live?

Each of our eight readings has a perfectly ordinary limit. Together they give the array W. What fails is the expectation that the limit must still belong to the collection of arrays built from two pieces.

A set is closed if every convergent sequence of its members has its limit in the set. The tensors of rank at most two in this little space fail that test.

## Border rank

The real border rank of an array is the least number r for which arrays of real rank at most r can come arbitrarily close to it. We use Euclidean distance throughout this definition.

We have proved that W has border rank at most two. Could one piece do the job?

Keep the third switch off. The required board is the first slice on page 265. Its determinant is -1. The corresponding slice of every pure tensor has determinant zero.

![The determinant of the target board is minus one. A rank-one board has determinant zero.](figures/minor13.svg)

If a sequence of pure tensors approached W, the four entries of that slice would approach the four target entries. Products and differences pass to the limit. The determinants would have to approach -1 while remaining zero.

This proves both prices exactly.

> border rank(W) = 2          rank(W) = 3.

For the five lamps these prices coincide. The error threshold on page 268 rules out even approaching the diagonal pattern with four pieces.

## A tangent made of two points

Think of P(t) as a moving point in the space of eight readings. It stays among the pure tensors. To see its motion on paper, keep only the readings at (2,1,1) and (2,2,1). Its shadow is the point (t,t²).

![Two secants of the parabola through the origin have slopes one and one half. The tangent at the origin is horizontal.](figures/tangent13.svg)

The chord from P(0) to P(t), divided by t, gives Q(t). In the drawing its two coordinates are (1,t). As t shrinks to zero the direction settles to (1,0).

### Result 13.1    A two-point limit for the tangent

The drawing shows only two coordinates. Page 276 controls all eight. By the definition of a derivative we have proved

> P'(0) = W.

A path made entirely of pure tensors has a velocity of rank three. The velocity records the three ways to change just one list while leaving the other two at their starting values.

## Can we keep the pieces small?

Our formula uses two contributions of size 1/|t| at the dark lamp. Perhaps a different pair could approach W while keeping both component lengths below a fixed ceiling.

To investigate, start with one pure tensor a ⊗ b ⊗ c. If it is nonzero, divide each list by its length. The resulting unit lists u, v and w give

> a ⊗ b ⊗ c = s (u ⊗ v ⊗ w),

where s = ‖a‖ ‖b‖ ‖c‖ is the length of the whole component. The equality of lengths follows by expanding the three sums of squares and multiplying. For a zero component take s = 0 and any unit lists.

![Reciprocal changes to two factors leave the product of the three lengths fixed.](figures/normalize13.svg)

This removes a distraction. A list can be made huge by shrinking a partner. The length s is immune to that trick.

With a ceiling M on each component, its scale lies between 0 and M. Every coordinate of every unit list lies between -1 and 1. We have put all the numbers describing the pair inside a bounded box.

## A return to nested intervals

We need one fact about a sequence of points in a bounded box with finitely many coordinates. We can select an infinite subsequence that converges. Here is the argument in a square.

![Repeatedly quarter a square and retain a smaller square containing infinitely many terms.](figures/nested13.svg)

Cut both sides in half. Some smaller square contains infinitely many terms, since four finite collections could supply only finitely many. Keep such a square and repeat inside it. Boundary points may belong to several closed squares. Choose any qualifying square.

Select one term in each retained square, always later in the sequence than the preceding choice. There are infinitely many indices available at every step.

The retained intervals in each coordinate are nested and their lengths tend to zero. Completeness of the real line supplies a common point in each coordinate. All later choices stay in each earlier square, so the selected points converge to that common location.

For more coordinates bisect every interval. The number of boxes at one step may be large. All we need is that it is finite.

## Both pieces must grow

Suppose a sequence of two-piece sums approaches W. Write the sums as U + V, with U and V varying along the sequence.

Imagine that infinitely often both lengths are at most M. Keep just those trials. Normalize the pieces as on page 280 and place the two scales and all six unit lists side by side. Each trial gives one point in a box of fourteen real coordinates.

By page 281 some subsequence of these points converges. Along it, each entry of each piece is a product of converging numbers. The limiting lists and scales therefore give two pure products, possibly zero, whose sum is W.

Page 266 forbids this. For every fixed ceiling, only finitely many trials can keep both pieces beneath it.

### Could one stay small?

The sums approach W, so their lengths stay bounded by some number C. By the triangle inequality,

> ‖V‖ ≤ ‖U + V‖ + ‖U‖ ≤ C + ‖U‖.

If U stayed below a fixed ceiling infinitely often, both pieces would be bounded on those trials. Interchange U and V to get the other half of the argument.

Each component length must tend to infinity. The particular address where a large score appears need not be the same in every construction.

## Approach from both sides

We know the pieces must grow. Can we get better accuracy from pieces of roughly the same size? Instead of comparing P(t) with P(0), use two points equally far from zero.

> C(t) = (P(t) - P(-t)) / (2t).

![Subtracting the negative step erases the constant and quadratic readings, leaving the linear and cubic ones.](figures/center13.svg)

At an address with two switches on, both products give t². Subtraction erases that error completely. At three switches on we have t³ and -t³. Division by 2t leaves t².

Write Z for the unit tensor at (2,2,2). The entire calculation fits in one line.

> C(t) = W + t² Z.

At t = 1/100 the Euclidean error is now exactly 1/10000. Each component has length (1 + t²)^(3/2) / (2|t|), since each of its three unscaled lists has length √(1 + t²).

The remaining error occupies one known address. That is enough structure to try something quite different.

## Use the error twice

Take two perfectly ordinary steps, 1 and 2. Neither is small. Page 283 gives two exact equations.

> C(1) = W + Z          C(2) = W + 4Z.

Multiply the first by 4 and subtract the second. The unwanted terms disappear. Three copies of W remain.

![The weights four thirds and minus one third preserve the target coefficient and kill the error coefficient.](figures/weights13.svg)

> W = (4C(1) - C(2)) / 3.

No limiting operation occurred. At every correct light the score is (4 - 1)/3. At the troublesome last address it is (4 - 4)/3.

### The bill

Each sampled array costs two pure terms, so this recipe uses four. We already know how to use three. For one copy the new construction loses.

What if we repeat the problem many times and pay for the extra samples just once across all the rounds?

## One dial for the error

To keep the powers readable, name the error coefficient u and write

> H(u) = W + u Z.

When u is a nonzero rational square, say u = t², we can build H(u) with two rational pieces using page 283. H(0) is the expensive answer we want. This distinction will matter.

Play two rounds with the same u. As on page 263, group the first player's two settings together, then the second player's and the third player's. Write X * Y for this grouped product of two arrays.

> H(u) * H(u) = W * W + u M + u² Z * Z,

where M = W * Z + Z * W. The mixed term records the two possible rounds in which the error occurred.

![The four terms from two rounds carry powers zero, one, one and two of the same parameter.](figures/mixed13.svg)

Every entry is a polynomial of degree at most two in u. We want its constant term. All entries share the same three possible powers, even though their coefficients differ.

## Three samples for two rounds

Suppose a score follows the rule f(u) = a + bu + cu². We can read it at 1, 4 and 9. These are squares, so all three two-piece recipes are available.

Try the following weights. Each row shows what they do to one basic polynomial.

![At sample points 1,4,9 the numerators of the weights are 15, minus 6 and 1 with common denominator 10.](figures/three13.svg)

The constant row survives with total weight 1. Both higher powers disappear. Distributing the weights over a + bu + cu² gives

> f(0) = (15f(1) - 6f(4) + f(9)) / 10.

Apply this same recipe at every address of the two-round game. We recover W * W exactly. Each sample expands into four pure products after grouping. Three samples therefore give an upper bound of twelve pieces.

Playing separately uses nine. We are still behind. Before trying more rounds we need to know how many samples the general recipe requires.

## A weight for each sample

Let f be a polynomial of degree at most n. Choose n + 1 distinct positive squares as sample points. To understand how to assign weights, look again at 1, 4 and 9.

Build a polynomial that is 1 at the first point and 0 at the other two. The zeros tell us which factors to use. The desired 1 tells us how to scale them.

> L(u) = (u - 4)(u - 9) / ((1 - 4)(1 - 9)).

![A quadratic through the values one, zero and zero at 1,4,9 takes the value three halves at zero.](figures/lagrange13.svg)

At zero its value is 36/24 = 15/10. We have just rediscovered the first weight on page 286.

For each sample point s, form L(s,u) by multiplying (u - v)/(s - v) over all the other sample points v. There are n factors and no denominator vanishes. At s all factors are 1. At any other sample point one factor is zero.

## Why the weights work

For each sample s multiply its reading f(s) by its polynomial L(s,u). Add these products to make a new polynomial g(u).

At any sample point, all but its own term vanish. Thus g and f agree at n + 1 points. Both have degree at most n.

### Could they disagree in between?

If the difference were nonzero, each distinct root would remove one degree by factoring out the corresponding linear factor. After at most n such removals we would reach a nonzero constant, with no roots left. There are too many points of agreement.

Consequently g = f everywhere. In particular, we can recover f(0) by weighting each reading f(s) by L(s,0) and adding. This is Lagrange interpolation.

### One recipe for the whole array

In n rounds use H(u) in every round. Each entry is a product of n expressions of degree at most one. Its degree is at most n. Its constant term is the entry obtained by playing W in every round.

The weights depend only on the sample locations. We can multiply entire sampled arrays by those weights and add them. There is no separate charge for each address in our count of pure terms.

## The first win in this count

Let r(n) denote the exact rank of n copies of W grouped by player. At each sample, every round offers a choice of two pure terms. Expanding all rounds gives 2^n choices.

Each choice is still pure after grouping. The first player takes the product of the selected first lists on the n letters of an address. The other two players do the same with their own lists. Multiply one player's list by the sample weight to absorb it.

With n + 1 samples the resulting exact bound is

> r(n) ≤ (n + 1) 2^n.

![Counts for separate constructions and interpolation cross at four rounds, where 80 is less than 81.](figures/bill13.svg)

Four rounds give 80 terms instead of 81. We have proved a saving. We have not proved that 80 is optimal, or that no other method could save earlier.

The gain comes from sharing the parameter. Giving each round its own interpolation would charge for the extra samples over and over.

## A floor for every power

Can cleverer methods drive the price per round below two? Return to the two independent replies on page 265.

For the last two players use the setting pair (1,1) to request the first player's reply (0,1). Use (1,2) to request (1,0). Each question singles out one setting.

![Choosing one of two questions in each of two rounds singles out all four first-player words.](figures/words13.svg)

To single out the word (2,1), ask (1,1) in round one and (1,2) in round two. The product score is 1 only for that word.

In n rounds we can request every one of the 2^n words this way. Their unit reply lists are independent. Each pure component in a grouped decomposition supplies only multiples of one fixed first-player list, however complicated that list may be.

We have our lower bound.

> 2^n ≤ r(n) ≤ (n + 1) 2^n.

## Three prices for one pattern

Take n-th roots in the bounds on page 290.

> 2 ≤ r(n)^(1/n) ≤ 2 (n + 1)^(1/n).

For any fixed h > 0, the expansion of (1 + h)^n includes the term n(n - 1)h²/2. For large enough n this term alone exceeds n + 1. Thus the n-th root of n + 1 eventually lies between 1 and 1 + h. It tends to 1.

The exact price per round, measured by the n-th root, tends to two. This limit is the asymptotic rank for the grouped product.

![Exact rank is three, real border rank is two, and the limiting root of the exact grouped ranks is two.](figures/prices13.svg)

The last two answers agree here for a reason we can point to. Our approximations follow a polynomial rule. Interpolation turns that rule into exact constructions with a factor of only n + 1 in the count. Independent replies supply the matching floor.

We have used rational constructions and a lower bound valid even over the reals. The limiting exact price is therefore two over either field.

## The approximation workshop

### 1    An error budget

Use the one-sided recipe Q(t) at t = 1/10. Find its largest individual error and its squared Euclidean error. Repeat for the centered recipe C(t). What does each component of C(t) contribute at the all-off address?

### 2    No escape by rescaling

A pure tensor has lists (3,4), (0,2) and (1,0). Write it in the normalized form of page 280. Multiply the first list by 100 and the second by 1/100. What changes in the normalized description?

### 3    A closed door

A two-by-two board is within 1/4 of the first slice of W in every entry. Prove its determinant is negative. What does this tell you about approximating W with a single component?

### 4    The two stubborn readings

Keep only the readings at (2,1,1) and (2,2,2) along P(t). Sketch the resulting curve. What does the centered quotient give in this shadow? Explain why centering leaves an error here.

## From estimates to exact answers

### 5    Choose different samples

Read H(u) at u = 4 and u = 9. Find weights which recover W. Give the two values of t needed for the centered constructions. Count the resulting pure terms.

### 6    Recover a missing score

An entry is known to be a polynomial of degree at most two. Its readings at 1, 4 and 9 are 6, 33 and 158. Recover the reading at zero. How would you change the polynomial to preserve all three observations while changing that answer if the degree restriction were removed?

### 7    Six rounds

Compare the counts for six rounds played separately, in two blocks of three using interpolation on each, and with a single shared parameter. Give a lower bound as well. Which of these numbers, if any, have we proved is the exact six-round rank?

### 8    A different ruler

Take t = 1/2^m for positive integers m. In C(t) the only error is t². Find its ordinary and 2-adic absolute values. Now choose a rational sequence of nonzero steps for which that error tends to zero under both rulers. Hint. A denominator can be large and odd.

## Worked solutions    /    1 through 4

### 1    An error budget

The three errors of size 1/10 and the single error of size 1/100 give maximum 1/10 and squared distance 301/10000. Centering leaves maximum 1/100 and squared distance 1/10000. At the dark address P(t) and P(-t) both give 1. Their scaled contributions are 5 and -5.

### 2    No escape by rescaling

The lengths are 5, 2 and 1. The scale is 10 and the unit lists are (3/5,4/5), (0,1) and (1,0). The rescaled lengths are 500, 1/50 and 1. Their product is still 10. All three unit lists are unchanged because the scale factors are positive.

### 3    A closed door

Each diagonal entry has absolute value at most 1/4, so their product is at most 1/16. Each off-diagonal entry is at least 3/4. Their product is at least 9/16. The determinant is at most -8/16. A single pure component has determinant zero on this slice and cannot attain that accuracy.

### 4    The two stubborn readings

The curve is (t,t³). Subtracting the values at opposite steps and dividing by 2t gives (1,t²). The cubic term changes sign, so subtraction doubles it. This is exactly the last error found on page 283.

## Worked solutions    /    5 through 8

### 5    Choose different samples

The weights must add to 1 and must give 0 when multiplied by 4 and 9 respectively and added. They are 9/5 and -4/5. Use steps 2 and 3. Two pure terms per sample give four in all.

### 6    Recover a missing score

Page 286 gives (15 x 6 - 6 x 33 + 158)/10 = 5. Add any nonzero multiple of (u - 1)(u - 4)(u - 9). The three readings stay fixed, but the new term contributes -36 times that multiple at zero.

### 7    Six rounds

Separate play gives 3^6 = 729. Two interpolated blocks give 32² = 1024. Sharing one parameter costs at most 7 x 64 = 448. The independent replies give 64 as a lower bound. These arguments leave the exact rank undetermined.

### 8    A different ruler

The ordinary error is 1/4^m. Its 2-adic size is 4^m because the denominator contains 2m factors of 2. Instead take t = (2/3)^m. The ordinary size of t² is (4/9)^m and its 2-adic size is 1/4^m. Both tend to zero.

One more ruler changes the picture again. How large is that same error at the prime 3?

## Where the bill went

The last exercise shrinks the error at two places at once. For t = (2/3)^m the remaining error is a single nonzero rational number. Its three interesting sizes are

![The ordinary size is four ninths to the m, the 2-adic size is one fourth to the m and the 3-adic size is nine to the m.](figures/places13.svg)

Every other prime gives size 1. Multiply the displayed sizes. We are back at the product formula on page 76.

There are now two different costs to keep track of. Even in ordinary geometry the two pure components must become large as their sum approaches W. In arithmetic geometry the small rational error itself can acquire a large size elsewhere.

The first conclusion is general for W. The second calculation uses one rational family. For a general array, different entries may carry the largest error at different places. How should we measure them together?

### Notes and sources    /    Classical

[23] V. de Silva and L.-H. Lim, Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem (2008), Propositions 4.6 and 4.9. The bounded-box argument treats the two-component case directly.

[24] M. Christandl, A. K. Jensen and J. Zuiddam, Tensor Rank Is Not Multiplicative under the Tensor Product (arXiv 1705.09379, 2017). We use their interpolation method with the centered family and group the slots by player.
