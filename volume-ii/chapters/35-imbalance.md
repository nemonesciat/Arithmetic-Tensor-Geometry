# The cost of imbalance

## Which switch would you choose?

You may adjust one of three switches. You can turn its two slices, squeeze them and turn again. Your aim is to leave as little squared length as possible. Here is the entire array. The first digit chooses a row, the second a column and the third a board.

![Two boards with rows (1, 1), (1, 2) and (−1, 2), (−1, 1).](figures/boards35.svg)

Each board weighs seven. Both rows taken across the two boards also weigh seven apiece. The columns are another matter. The first column gives four entries of magnitude one. The other gives two ones and two twos.

If we bet on the second switch, we can start saving immediately. The lighter column weighs 4 and the heavier one weighs 10. A small squeeze in the right direction brings them closer.

Before choosing, ask what a turn could reveal about those two apparently even contests. The answer will decide our first move. It will also suggest a rule for choosing every move that follows.

## What a pair of scales can miss

The bars show how the total squared length S = 14 splits at each switch. The left portion counts entries with digit 1 in the chosen place. The right portion counts those with digit 2.

![The first and third bars split evenly at seven. The middle bar splits at four and ten.](figures/blind35.svg)

Hold the first digit fixed. Read each row from the first board and then the corresponding row from the second. Call the resulting lists U and V. Their overlap is

> U · V = 1 + 2 + 1 + 2 = 6.

For two lists of squared length seven the largest possible overlap is seven. These rows point nearly the same way. Their difference must be short. Indeed, subtracting one from the other gives (0, 1, 0, −1).

Try the third switch. The two entire boards have overlap −1 + 2 − 1 + 2 = 2. Equal weights have concealed two very different angles.

For the columns the overlap is 1 + 2 − 2 − 1 = 0. We have now collected enough information to choose.

## Give the two slopes one reading

Write a and c for the two weights at a switch and b for the overlap. The two probes on [page 742 (interlude after Chapter 34)](34b-motion.md) gave slopes 2(a − c) and 4b. Take half the ordinary length of that pair of slopes. Call the result g, the gap.

> g² = (a − c)² + 4b² = S² − 4 det G.

Here G is the Gram matrix, with trace S = a + c and determinant ac − b². Every switch has the same trace. Each partitions the same eight squares.

![The three Gram determinants are 13, 40 and 45. The squared gaps are 144, 36 and 16.](figures/scores35.svg)

The first switch wins the contest of slopes. Its gap is 12. The other two give 6 and 4. A turn can trade a difference of weights for an overlap while leaving g unchanged.

There is a simpler way to see what g measures. Turn until the slices are perpendicular, as on [page 703 (Chapter 33)](33-balance.md). The overlap now vanishes. The gap is exactly the difference between the heavier and lighter weights in those axes.

## From a slope to a saving

Suppose the two weights after the turn are P and Q. Their sum is S and their product is det G. Chapter 33 gave the smallest possible sum after the squeeze. Write L for this lower limit.

> L = 2√(det G),          L² + g² = S².

All quantities here are nonnegative. At a fixed S, the largest gap gives the smallest L. This tells us which switch can save the most in one move, even when a turn is needed to expose the difference.

![Teal lengths left after the best move and rust lengths saved, all measured from the same total of fourteen.](figures/savings35.svg)

The first switch leaves 2√13. The second would have left 2√40. A choice based on the visible weights alone would have saved about 1.35 when nearly 6.79 was available.

For independent slices the lower limit is attained. With dependent slices and S positive, L is zero. No invertible change reaches it. We shall give this case its own instruction before running the procedure.

## Making the winning move

The two row lists have equal weights. A turn through an eighth of a revolution therefore makes their sum and difference perpendicular. The table gives the lists before dividing by √2.

![The sum of the row lists has squared length 26. The difference has squared length 2.](figures/pair35.svg)

Use (U + V)/√2 and (V − U)/√2 in that order. The signs make the determinant of the turn positive. The new weights are 13 and 1. Their difference is the predicted 12.

Multiply the first new row by t and the second by 1/t. Equality of the final weights requires 13t² = 1/t². Thus t² = 1/√13. Each row now weighs √13.

To keep the arithmetic legible, take the common factor t/√2 outside both rows. The first list inside the brackets is U + V. The other is (V − U)/t², or √13 times the difference. This gives the two boards on the next page.

## A different switch takes the lead

Every entry displayed below still carries the common factor t/√2. Squared lengths and dot products therefore carry the common factor 1/(2√13). Leave it outside until we have compared all three gaps.

![The boards after the first move with the common multiplier removed. The lower right entries are opposite square roots of thirteen.](figures/next35.svg)

In these units the first switch has weights 26 and 26 with zero overlap. Its gap has fallen to zero. The columns have weights 8 and 44. Their overlap is 6 − 6 = 0, so their gap is 36.

Each board weighs 26. The overlap between boards is −4 + 9 − 13 = −8, giving a gap of 16. We choose the second switch next.

### A useful check on the scale

Restore the common factor to the total. The squared length is 52/(2√13) = 2√13, just as predicted. The first switch has no saving left at this instant. We saw on [page 721 (Chapter 34)](34-scaling.md) how easily another adjustment can change that verdict.

## A fraction with no units

For a nonzero tensor divide the gap by S. Call the resulting fraction r. If every entry is multiplied by ten, the weights, overlaps and gaps all grow by a factor of one hundred. The fraction remains the same.

Divide the identity on page 751 by S². The relative gap and the fraction of squared length retained are the legs of a right triangle with hypotenuse one.

> r² + (L/S)² = 1.

![A unit radius with horizontal component four fifths and vertical component three fifths.](figures/circle35.svg)

A relative gap of 4/5 leaves 3/5 of the old squared length. The fraction saved is 2/5. The gap and the saving measure different things.

For an example, take two perpendicular lists of weights 9 and 1. Their gap is 8 and their total 10. After balancing they weigh 3 each. We have saved 4 out of 10, exactly as the triangle predicts.

## Why the square returns

When r is small, the vertical leg of the triangle is very nearly one. Subtracting it from one gives the saving. Multiply top and bottom by the sum of the two quantities to obtain

> 1 − √(1 − r²) = r² / (1 + √(1 − r²)).

The denominator lies between one and two. Hence the best fractional saving lies between r²/2 and r². In the last row of the table the best saving is a limiting value.

![The quadratic lower bound compared with the best fractional savings for five relative gaps.](figures/bound35.svg)

A relative gap of one fifth gives a saving just over two percent. Halving a small gap roughly quarters the saving available. The exact identity also explains why. As r tends to zero, the denominator tends to two.

This is a statement about one adjustment. To put the estimate to work over a long run, we must decide which switch to revisit and what to do if no best move exists.

## A rule that always has a next step

At a nonzero array compute all three gaps. If they vanish, stop. Otherwise choose a largest gap, taking the first in case of a tie. Turn that pair of slices until they are perpendicular.

If both slices are nonzero, equalize their weights by the determinant-one squeeze. If one is zero, multiply the occupied slice by 1/√2 and the empty one by √2. This halves S. The relative gap in this case is one, so the guarantee r²/2 still holds.

![Illustrative squared lengths if every step saved one fifth of the current reading.](figures/steps35.svg)

The sketch shows what a repeated fixed percentage would do. Our percentages can change at every step. Write R for the largest of the three relative gaps at the present array. The actual decrease obeys

> S before − S after ≥ S before × R²/2.

A greedy rule chooses the best immediate opportunity. It makes no promise about the fewest moves to a target. We can still prove where the readings end up.

## Two possible endings

Our squared lengths decrease and are bounded below by zero. They approach a limit, say B. If we stop, imagine repeating the final reading forever. Consecutive readings now approach the same B, so their difference tends to zero.

Suppose B is positive. Every reading is at least B. The previous estimate says that each decrease is at least B times R²/2. Since the decreases tend to zero, R must tend to zero too.

![Absolute gaps vanish in both cases. Relative gaps must vanish when the squared length has a positive limit.](figures/fork35.svg)

If B is zero, every gap tends to zero because g is at most S. The shares can still keep moving, as on [page 728 (Chapter 34)](34-scaling.md). If B is positive, the absolute gaps also tend to zero because g is at most R times the initial squared length.

The eight entries stay bounded. Choose a convergent subsequence as on [page 717 (Chapter 33)](33-balance.md). Every gap is a continuous function of the entries. Its limit is zero, so the limiting array is balanced and has squared length B.

We have found a balanced limit along a subsequence. We have yet to identify its reading. Could a different strategy finish lower?

## When the area bound is exact

On [page 689 (Chapter 32)](32-polynomials.md) we proved 4|Δ| ≤ S². To identify B we will show that every balanced real two by two by two array gives equality. This is where the size of our boards matters.

Take a balanced array. By the turn on [page 688 (Chapter 32)](32-polynomials.md) we can arrange that the coefficient of xy in det(xU + yV) vanishes. Keep those two slices. Now turn rows and columns to make U diagonal, allowing signed entries.

![A diagonal first board U and a general second board V. The letters here denote individual entries.](figures/diagonal35.svg)

To see why the second operation is possible, turn the columns of U until they are perpendicular. Rotate the plane of their values so that the first points along the first axis. If the first column is zero, align the second with the second axis instead.

Row and column turns act on both boards and preserve the determinant polynomial. All the turns preserve balance. On the switch being turned a scalar Gram matrix stays scalar, and on the other switches the turns preserve dot products.

## The diagonal entries must agree in size

Use the letters in the diagram on page 758. Balance between boards gives U · V = 0. The vanished mixed coefficient gives another equation. In order they read

> xr + yu = 0,          yr + xu = 0.

Suppose x² and y² differ. The coefficient matrix of this pair has determinant x² − y², so r and u must both be zero. Read the row weights and the column weights across the two boards. Balance requires

> x² + s² = y² + t²,

> x² + t² = y² + s².

Adding gives x² = y² after all. That contradiction proves the two diagonal entries have equal magnitude.

### The second board

The two rows of U therefore have equal weight and zero overlap. Subtract their contributions from the balanced row totals. The two rows of V must also have equal weight and zero overlap.

Each board weighs S/2 by balance in the third switch. Its two perpendicular rows therefore each weigh S/4. Their lengths are both √(S/4), so the absolute area of each board is S/4. This includes the zero array.

## A destination known at the start

With the mixed coefficient gone, the discriminant is −4 det U det V. Each absolute determinant is S/4. Thus a balanced array satisfies |Δ| = S²/4.

### Result 35.1    The minimum from the discriminant

Every move in our procedure preserves Δ. It is a polynomial, so the balanced subsequence limit on page 757 has the same Δ as the original array. Its squared length B must satisfy

> B = 2√|Δ|.

![Predictions for two diagonal lamps, W, the four lamps from Chapter 33 and the opening example.](figures/finish35.svg)

Chapter 32 says no allowed move can take S below this value. Our rule approaches it. We have therefore found the infimum over the whole orbit. Another strategy might arrive sooner, but it cannot finish lower.

For the opening boards the polynomial is x² − 2xy + y². Its discriminant vanishes. A succession of reversible changes drives the squared length to zero. No finite one can erase the original array.

## Workshop    /    Choosing a move

### 1    Two conflicting reports

Two switches on the same array have Gram data (a, b, c) equal to (8, 0, 2) and (5, 4, 5). Which switch has the larger visible difference of weights? Which should we choose between the two? Find both savings.

### 2    Recover the weights

After a turn makes the slices perpendicular their total weight is 26 and their gap is 24. Find the two weights, the Gram determinant and the least possible total. What fraction of the original total can be saved?

### 3    Take the second step

On page 753 the column weights in the displayed units are 8 and 44. Find the least squared length after adjusting that switch, restoring the omitted scale. Check that it is below 2√13.

### 4    A different run of W

On W, start with equal weights. Break the first tie in favor of the first switch. After that adjustment the ledger reads (2, 1, 1). Which switches can the greedy rule choose next? With the stated tie rule, which one follows? Compare the next two rows with [page 722 (Chapter 34)](34-scaling.md).

## Workshop    /    What can be promised?

### 5    A budget for large corrections

Start at squared length 100. Every time the largest relative gap is at least 1/2 the saving is at least one eighth of the current reading. Could there be twenty such steps if a preserved discriminant of 25 prevents the squared length from dropping below 10?

### 6    The missing slice

Start with a single unit lamp at 111. Apply our rule five times. What are S, the largest absolute gap and the largest relative gap? Compare with the different squeeze on [page 733 (Chapter 34)](34-scaling.md).

### 7    The sign of the discriminant

Use the boards with rows (1, 0), (0, 1) and (0, −1), (1, 0). Check balance, compute det(xU + yV) and verify the formula on page 760. Why are the absolute value signs necessary?

### 8    A stopping certificate

At some point S = 10 and Δ = 16. How much more squared length could any succession of moves possibly save? Compare that information with knowing only that each relative gap is at most 1/5. What does the gap estimate alone say about the next move?

## Worked solutions    /    Choosing a move

### 1    Two conflicting reports

The first visible difference is 6 and the second is zero. The determinants are 16 and 9. The first switch can leave 8, saving 2. The second can leave 6, saving 4. We prefer the second.

### 2    Recover the weights

Add and subtract the sum and difference equations. The weights are 25 and 1. The determinant is 25. The least total is 10, so we save 16/26 = 8/13 of the original.

### 3    Take the second step

The columns are perpendicular. In the displayed units their best sum is twice √352. Restore the multiplier 1/(2√13) to obtain √(352/13). Its square is less than 52, the square of the previous reading.

### 4    A different run of W

In ledger units the first gap is zero. The other two are both 2, since a solitary 1 faces a pair weighing 3. Either would do. Our rule chooses the second switch, giving (2, 3, 1).

Now the solitary numbers 2, 3 and 1 face pairs weighing 4, 3 and 5. The gaps are 2, 0 and 4. The third switch wins and gives (2, 3, 5). Both rows agree with the cyclic procedure.

## Worked solutions    /    The guarantees

### 5    A budget for large corrections

Each large correction leaves a factor at most 7/8. The intervening steps cannot increase S. After twenty large corrections the total would be at most 100 times the twentieth power of 7/8, about 6.92. This contradicts the lower bound 10.

### 6    The missing slice

Every switch has a single occupied slice. Each step halves S. After five steps S and every absolute gap equal 1/32. Each relative gap is still one. On [page 733 (Chapter 34)](34-scaling.md) we halved the entry itself, so each step quartered the squared length.

### 7    The sign of the discriminant

Each cut has two disjoint lists of weight two. The determinant polynomial is x² + y², with discriminant −4. The squared length is 4, exactly twice √4. A negative discriminant is compatible with a real balanced array.

### 8    A stopping certificate

The infimum is 2√16 = 8. The remaining saving has supremum 2. In contrast, with relative gaps at most 1/5 the bound on page 755 limits the next single saving to at most 10/25 = 0.4. The gaps will change after that move. A bound on one step alone gives no such budget for the entire future.

## Two ways to measure what remains

At the opening array we could read a saving of almost 6.79 from a pair of rows. The discriminant told us that all 14 units of squared length could eventually be surrendered. These statements answer different questions.

One needs the current Gram matrices. The other uses a number carried unchanged through every move. When both are available, we can choose a direction and judge how much work remains.

### What scaling can tell us

Write B for the infimum of squared length under independent real determinant-one moves. Compare a two by two matrix M with a two by two by two tensor T.

> B(M) = 2|det M|          B(T) = 2√|Δ(T)|.

For the matrix, treat its rows as two slices. Their area is |det M|. The one-switch argument on page 751 gives the first formula, since a move on the other side also preserves this area. The tensor formula took us all the way to page 760.

Double every entry. Every possible squared length quadruples, so its infimum quadruples too. The matrix determinant grows by a factor of four. The tensor discriminant grows by sixteen. Taking its square root restores the factor of four.

If B is a constant times a power of the absolute discriminant, this test forces the power to be one half. It cannot tell us that such a formula exists or that the constant is two. Those conclusions came from proving the area bound and showing we can approach it.

## Three views of the same number

Return to the four lamps on [page 712 (Chapter 33)](33-balance.md). At each switch the two slices are perpendicular and weigh 17 and 2. All three Gram determinants therefore equal 34. Yet the absolute discriminant is 16.

The squeeze in all three slots changes the four scores to √2 apiece. Each slice now weighs 4. Each Gram determinant has fallen to 16. The discriminant has stayed fixed throughout.

### Why the readings meet

At any balanced array of squared length S, each Gram matrix is (S/2)I. Its determinant is S²/4. The equality proved on page 760 identifies that number.

> det G₁ = det G₂ = det G₃ = S²/4 = |Δ|.

The starting array already had three equal Gram determinants. What balance adds is equality of the two weights and zero overlap within each switch. That is why the common reading now recovers the invariant.

### Notes and sources    /    Derived here

For alternating minimization see reference 41 on [page 695 (Chapter 32)](32-polynomials.md). For minimum vectors see reference 42 on [page 717 (Chapter 33)](33-balance.md). We use the real determinant-one action and the discriminant convention of Chapter 32.

The one-switch estimate uses two slices. The equality proof on pages 758 and 759 also needs two by two boards.

The infimum B still makes sense in larger dimensions. How could we tell whether it is positive without a formula for it?
