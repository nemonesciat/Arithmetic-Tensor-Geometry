# One direction at a time

## Three lamps on a dimmer

At the start all three lamps have weight one. Six adjustments later a record of their weights reads 8, 13, 21. Yet by then even the brightest lamp weighs less than half what it did at the start.

Return to W. Its only nonzero entries are ones at the addresses below. Read the three digits from left to right. The highlighted digit tells us which switch stands at 2.

![The lone 2 occupies the first, second and third positions in turn. Each starting weight is one.](figures/start34.svg)

Throughout this chapter the weight of a lamp is the square of its entry. Adding the weights gives the squared length of the tensor. We shall call that sum S.

The record 8, 13, 21 gives a ratio. To recover the readings of the lamps we need one more number. We shall keep it in a separate column and see exactly where it comes from.

## A switch divides the lamps

Hold the first switch at 1. Two lamps remain in view. Move it to 2 and the remaining lamp appears. Here and in the next grouping diagram the number below each address gives its relative weight.

![The first digit splits the addresses into 121 and 112 on one side and 211 on the other.](figures/split34.svg)

The two slices are perpendicular. After we remove the first digit, the pair occupies positions 21 and 12 on one board. The solitary lamp occupies 11 on the other. No position contributes to their dot product.

So the first Gram matrix is diagonal, with entries 2 and 1. The very same reasoning applies to either of the other switches. Any two addresses in W differ in two places. Erasing one digit can never make them coincide.

A diagonal squeeze merely multiplies entries. All three dot products will therefore stay zero throughout our experiment. We need only compare the two diagonal weights at each switch.

## The fourth root in the dimmer

Multiply entries in position 1 by t and those in position 2 by 1/t, with t positive. The two factors multiply to one, as Chapter 32 requires. The weights acquire the squares of these factors.

> 2t² = 1/t²          gives          t⁴ = 1/2.

There are two square roots to take. The first tells us how to scale the weights. The second tells us how to scale the entries themselves.

![The two old slice weights 2 and 1 become the same geometric mean.](figures/root34.svg)

The pair now weighs √2 in total. Each of its lamps weighs 1/√2. The solitary lamp weighs √2 all by itself. In the original address order 211, 121, 112, our readings are

> (√2, 1/√2, 1/√2) = (2, 1, 1)/√2.

The first switch is balanced. The squared length has fallen from 3 to 2√2. We made the largest individual lamp brighter in the course of dimming the whole array.

## A repair that comes undone

Try the second switch. The common divisor √2 applies to every lamp, so we can temporarily leave it off the ledger. Keep the addresses fixed and group them by their middle digit.

![The second digit now puts weights 2 and 1 together opposite weight 1.](figures/second34.svg)

The new pair weighs three times as much as the solitary lamp. Both members of the pair receive the same multiplier. They must therefore keep their two-to-one ratio. Once they balance the solitary lamp, the proportions in address order have to be

> (2, 3, 1).

Look back at the first switch. The solitary 2 now faces a pair weighing 3 + 1. Our first equality is gone.

This is the difficulty in alternating between directions. No adjustment ever changes an address. Yet the lamp we just brightened belongs to a different pair at the next switch.

## The addition hidden in the rule

The third switch isolates the last lamp. Its two companions weigh 2 and 3 in our ledger. Their ratio stays fixed, and the new solitary weight must match their sum. Write 5 in the last place.

![Six successive replacements in fixed address order give 8, 13 and 21.](figures/cycle34.svg)

Read just the newly written numbers. We get 2, 3, 5, 8, 13, 21. After the first two moves the untouched positions always contain the last two numbers written. The next move writes their sum over the oldest number.

This is the Fibonacci recurrence, starting with 1 and 1. The order of the switches matters. Repeating the same switch immediately would simply reproduce the equality we had just obtained.

We have explained every integer in the ledger. We still owe an account of the light.

## Recovering the scale

Suppose the solitary number is a and the two companions are b and c. Write d for the common divisor of the three weights, so the solitary lamp really weighs a/d. Put p = b + c.

The pair receives a weight factor u and the solitary lamp its reciprocal. To make the two sides equal we need

> pu = a/u,          so          u = √(a/p).

The two companions now weigh bu/d and cu/d. Since a/u = pu, the solitary lamp weighs pu/d. In the new ledger we replace a by p and divide all three numbers by the new divisor

> d/u = d √(p/a).

Here is a way to remember the entire calculation. Replacing a by p multiplies the product abc by p/a. The square of our divisor changes by exactly the same factor. Both start at one. They must stay equal.

> Actual weights = (a, b, c)/√(abc).

This shortcut uses the particular ledger we started with. Doubling every number in a row would preserve the proportions but spoil the shortcut. The rule that keeps the two companions unchanged fixes our choice of representative.

## Two rulers for one experiment

Read each row twice. First add the three integers. Then divide that sum by the square root of their product. The final column gives S to three decimal places.

![Rows zero through four show the growing divisors and decreasing squared lengths.](figures/scale34.svg)

After three moves the sum in the ledger is 10. The squared length is 10/√30, about 1.826. The length itself is the square root of that answer, about 1.351.

### The sixth adjustment

The ledger now reads 8, 13, 21. Its product is 2184. The largest actual weight is 21/√2184, about 0.449. We can check the opening claim without trusting a decimal.

> 42² = 1764 < 2184,          so          21/√2184 < 1/2.

In fact the total squared length has already fallen below one. The three lamps together weigh less than any single lamp did at the start.

## Watching the two readings separate

The two columns below show the same steps. Each column keeps its own ruler fixed from top to bottom. The longest bar on the left represents 42 ledger units. The longest on the right represents 3 units of squared length. The numbers down the left count adjustments.

![Steps 0, 1, 3, 5 and 6. The left bars grow to 42 while the right bars shrink from 3 to less than 1.](figures/rulers34.svg)

Every bar on the right is a scaled copy of its partner. Thus the fraction occupied by each color agrees across a row. What changes is the conversion between the two rulers.

After a move, the solitary lamp occupies exactly half of either bar. If we cropped each bar and stretched it to fill the page, that equality would still be visible. All evidence of the fall in total weight would disappear.

We need a proof that the right-hand bars shrink all the way to zero. A decreasing sequence alone gives no such guarantee.

## The saving on a single move

Let P and Q be the actual positive weights of the two slices. The new weights Pu and Q/u have product PQ whatever positive u we choose. Their sum is smallest when they agree.

> Pu + Q/u − 2√(PQ) = (√(Pu) − √(Q/u))².

At equality each side weighs √(PQ). The drawing compares the old and best possible sums for three different pairs. The dark bars show the new sums.

![Old sums 2, 3 and 4 beside the new sums 2, 2.83 and 3.46.](figures/drop34.svg)

Subtract the best sum from the starting sum. The amount saved is exactly

> P + Q − 2√(PQ) = (√P − √Q)².

The square measures the disagreement between the two slice lengths. Equal lengths offer no saving here. Perpendicularity is why we can settle this particular step without first turning the slices.

## A fixed fraction disappears

At the first move the pair weighs twice as much as the solitary lamp. At the second it weighs three times as much. From then on the solitary number is the oldest of three consecutive Fibonacci numbers. Each of its companions is at least as large.

Thus the ratio r of pair to solitary weight is always at least two. The common divisor cancels. The fraction of S left after a move is

> 2√r / (1 + r) ≤ 2√2 / 3.

To check the inequality, square both positive sides and clear the denominators. What remains is (2r − 1)(r − 2) ≥ 0.

![The first thirteen squared lengths, starting at step zero, drawn on one scale.](figures/bound34.svg)

### Result 34.1    Geometric decay under repeated moves

The bound is strictly below one. Every two moves leave at most 8/9 of the preceding squared length. After 2m moves we have S at most 3 times the mth power of 8/9. This tends to zero. The intervening values lie between their neighbors.

## What keeps moving?

Every squared entry is at most S, so the tensor tends to zero entry by entry. Yet a reader who sees only the proportions will keep seeing movement.

Give each row the same total width. The dot marks halfway. On successive steps a different color takes exactly half.

![The half share passes from 211 to 121 to 112 across steps four, five and six.](figures/chase34.svg)

Suppose the three shares approached a fixed list. The first share is exactly 1/2 every third step. Its limit would have to be 1/2. So would the limits of the second and third shares. Together they would add to 3/2, although every row sums to one.

The shares cannot converge. The tensor does. At zero there is no longer a total by which we can divide to obtain shares.

This is the boundary we met on [page 717 (Chapter 33)](33-balance.md). Every finite move is invertible. None sends W to zero. We now have an explicit sequence that gets arbitrarily close.

## When the rule needs help

Try the first switch on three familiar arrays. Each has perpendicular slices. A zero slice counts as perpendicular to every slice.

![The first switch on D, W and a single lamp shows three different outcomes.](figures/stop34.svg)

For D the two lamps are at 111 and 222. Every switch already passes the test. For W we can balance any chosen switch exactly, and our cyclic procedure never stops.

With a lone unit lamp at 111 the proposed equation is u = 0/u. No positive u works. A perfectly legal adjustment still exists. Halve the occupied entry and double the empty slice. Repeat. We can approach the best length without ever solving even the first balancing equation.

### Beyond three lamps

For a general array we may also need the turn from Chapter 33 to make a pair of slices perpendicular. The Fibonacci argument relied on the addresses in W and our cyclic order. It gives no general convergence theorem for alternating adjustments.

## Workshop    /    The moving half

### 1    Read a board

List the remaining two digits of the three addresses of W after you remove the middle digit. Separate them according to the digit you removed. Why is the off-diagonal Gram entry zero even if the three lamp entries change sign?

### 2    Adjust an entry

Two perpendicular slices have weights 9 and 4. The first receives the entry multiplier t and the second its reciprocal. Find t, the best total squared length and the saving.

### 3    The seventh step

Start at the end of the table on page 722. Which number changes next? Find the new divisor and the squared length. Check by computing the geometric mean of the previous two slice weights.

### 4    An idle move

Starting at W, use switches 1, 2, 2, 3. Write down all four rows of the ledger. Which part of the proof on page 727 fails for this order?

## Workshop    /    A second proof

### 5    Remove the large product

Immediately after a move the ledger, in some order, is (b + c, b, c). Express S² using only 1/b and 1/c. Give a second proof that W tends to zero under cyclic adjustments. Remember what S measures.

### 6    A stopping rule

A program stops when the absolute difference of the two slice weights is less than one thousandth for every switch. Show that it will stop on W. Does this guarantee that all three solitary lamps have shares close to one half? Give a numerical obstruction.

### 7    Another beginning

Use the same three addresses with starting weights 4, 1, 1. Start the ledger at these numbers with divisor one. Balance the first switch. What is the new divisor? Repair the square-root shortcut on page 723 for this starting row.

### 8    The empty board

A single lamp at 111 has weight one. At each visit to the first switch multiply its entry by 1/2 and the empty slice by 2. After how many visits is the squared length first below one thousandth?

## Worked solutions    /    The moving half

### 1    Read a board

Removing the middle digit leaves 21 and 12 from addresses 211 and 112, both in the first slice. The second slice has only 11 from address 121. At every position at least one factor of the dot product is zero. Signs cannot alter that.

### 2    Adjust an entry

Solve 9t² = 4/t². We obtain t² = 2/3 and t = √(2/3). Both new weights are 6. The sum falls from 13 to 12, saving (3 − 2)² = 1.

### 3    The seventh step

Replace 8 by 13 + 21 = 34. The divisor is √9282 and S = 68/√9282. Before the move the two weights were 8/√2184 and 34/√2184. Twice their geometric mean is 2√(272/2184). Both answers are positive and their squares equal 136/273.

### 4    An idle move

The rows are (2, 1, 1), (2, 3, 1), (2, 3, 1) and (2, 3, 5). On the repeated visit the pair and the solitary lamp both weigh 3 in ledger units. The ratio is one. We cannot promise the stated loss at every move if we allow such repetitions.

## Worked solutions    /    A second proof

### 5    Remove the large product

The sum of the ledger entries is 2(b + c). Divide its square by their product to obtain

> S² = 4(b + c)/(bc) = 4/b + 4/c.

Both companions tend to infinity. Indeed, each new Fibonacci number is at least twice the one two places earlier. Thus S² tends to zero. This is the fourth power of the tensor length, so the length also tends to zero.

### 6    A stopping rule

Every absolute difference is at most S. Eventually S itself falls below the threshold. Yet one of three shares adding to one must be at most 1/3. Its distance from 1/2 is at least 1/6, however small the total becomes.

### 7    Another beginning

Replace 4 by 2. The divisor becomes √(2/4) = 1/√2. The ratio of the squared divisor to the product stays at its initial value 1/4. Hence the divisor is √(abc)/2 throughout this run.

### 8    The empty board

Each visit quarters the weight. Four visits leave 1/256. Five leave 1/1024, the first reading below 1/1000.

## Choosing the next switch

On W the address pattern told us what to do next. For a larger array we may have no such guide. Imagine instead that we inspect all three Gram matrices before choosing a move.

A natural first guess is to compare the two diagonal entries of each matrix. Recall the repeated boards on [page 696 (Chapter 33)](33-balance.md). Their lengths agreed exactly, yet a turn could empty one of them. A sensible comparison must include the overlap.

### Notes and sources    /    Derived here

The method of adjusting one factor while keeping the others fixed is called alternating minimization. See reference 41 on [page 695 (Chapter 32)](32-polynomials.md) for tensor scaling and its connection to the null cone. The three-lamp calculation here is a worked example with a prescribed order of moves.

The ledger records relative squared entries. Dividing by the sum to form shares is a separate operation performed by the observer. It is never one of the determinant-one moves in the proof.

On page 726 the saving was a square we could read from two perpendicular slices. Can we predict that saving directly from a Gram matrix before we even know which way to turn?
