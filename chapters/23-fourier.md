# Can waves reconstruct a list?

## Five lamps behind a screen

Five lamps sit around a ring. Number them 0 through 4, starting on the right and moving counterclockwise. Each has a brightness of 0, 1, 2, 3 or 4 units. Two lamps may have the same setting. A lamp set to zero is dark.

![Five covered lamps on a ring are labeled zero through four. The first measurement gives total brightness ten.](figures/lamps23.svg)

A screen hides the settings. A measuring device reports a total brightness of 10. Could all the lamps be equally bright? Could one be dark?

Both are possible. The lists (2, 2, 2, 2, 2) and (4, 4, 2, 0, 0) give the same total. We need a measurement that treats different positions differently.

### What we are allowed to measure

Inside the device each lamp supplies an arrow whose length is its brightness. We can tell the device which directions to use. It adds the five arrows and reports just the final horizontal and vertical coordinates.

We get four more readings. None of them switches off a lamp. Can we recover the five settings in their original order?

## Five instructions for the hands

Recall the notation on page 311. The unit arrow E(t) starts on the right and turns counterclockwise through t full turns. Negative t means clockwise. A whole turn leaves the arrow unchanged.

Choose a step number k. Start lamp 0 pointing right. Moving from each lamp to the next, advance by k fifths of a turn. Lamp j therefore points along E(jk/5).

![Five rows of five unit hands show the directions for steps zero to four. Column zero always points right.](figures/hands23.svg)

Each row is one instruction. The picture shows directions only. Inside the device the lamps stretch the arrows to their individual lengths before addition.

### Read one column

Follow lamp 2 from top to bottom. Its turn counts are 0, 2/5, 4/5, 6/5 and 8/5. Remove whole turns and you get all five directions in a different order.

Now follow lamp 0. What makes that column special? Predict what would happen to each column if we added the five rows.

## The readings arrive

Write b(j) for lamp j’s brightness. Write F(k) for the final arrow reported at step k. For example the second row of the diagram, step 1, gives

> F(1) = b(0) + b(1)E(1/5) + b(2)E(2/5) + b(3)E(3/5) + b(4)E(4/5).

Here are all the measurements. Each coordinate has been rounded to the nearest thousandth. The total at step zero is exact.

![Rows zero through four give horizontal readings 10, 2.5, 2.5, 2.5, 2.5 and vertical readings zero, 0.812, minus 3.441, 3.441, minus 0.812.](figures/readings23.svg)

### Why the mirror pairs?

Step 4 advances four fifths of a turn. That lands in exactly the same direction as stepping backward one fifth. Every arrow in row 4 is the reflection of its partner in row 1 across the horizontal axis. Their lengths agree because the brightnesses are real.

So F(4) mirrors F(1). Likewise F(3) mirrors F(2). In complex notation these pairs are called conjugates.

We can already see how the screen hides less than it seems. Add the five reported arrows. Which lamp did we just isolate?

## Recover the first lamp

Add the horizontal readings. They give 10 + 4 × 2.5 = 20. The vertical readings cancel in pairs. Divide by five to get the rightward arrow of length 4.

Why should 4 be the setting of lamp 0? Imagine saving all twenty-five arrows inside the device. We added them by rows and then combined the row totals. We could have added by columns first.

![The five column sums show five rightward copies of the first unit arrow and zero for every other column.](figures/column23.svg)

In column 0 all five arrows point right. Together they give five copies of b(0). The other columns have five equally spaced directions. Each column has a common brightness multiplying all its arrows, so its sum is still zero.

### A measurement we made ourselves

Averaging the five instructions has created a new instruction. It keeps lamp 0 at full strength and gives every other lamp weight zero. The device never had to look at lamp 0 by itself.

The calculation suggests b(0) = 4. We will check what rounding could have changed on page 398. First we need a way to keep a different column.

## Make lamp 2 stand still

To isolate lamp 2, turn each reported arrow backward by the very angle assigned to lamp 2 in that row. For row k the correction is −2k/5 turns.

We have only the row sum. Is that enough? Yes. A rotation of the sum gives the sum of the rotated arrows, as on page 318.

![After correcting each row, the third column points right throughout and each other column visits all five directions.](figures/align23.svg)

Lamp j started with jk/5 turns. After the correction it has

> jk/5 − 2k/5 = (j − 2)k/5 turns.

Lamp 2 now points right throughout. Lamp 3 advances by one fifth from row to row. Lamp 1 retreats by one fifth. All four unwanted columns cancel.

### The recipe

Rotate each row sum to undo the direction of the desired lamp. Add the corrected arrows. Divide by the number of rows.

Try the correction for row 3. Turning backward through six fifths lands in the same place as turning backward through one fifth.

## Try the arithmetic by hand

A turn through t turns sends the rightward unit arrow to some point (a, b) on the unit circle. Recall page 329. The same turn sends the upward unit arrow to (−b, a). So an arrow (x, y) lands at

> (ax − by, bx + ay).

For lamp 2 the corrections for steps 1 and 2 are −2/5 and −4/5 turns. Here are their unit arrows to six decimal places. You can use the table without a trigonometry course.

![Correction unit arrows for steps one and two have coordinates about (minus 0.809017, minus 0.587785) and (0.309017, 0.951057).](figures/turn23.svg)

For step 1 take x = 2.500 and y = 0.812 from page 393. The new horizontal entry is approximately

> (−0.809017)(2.500) − (−0.587785)(0.812) ≈ −1.545.

For step 2 we get approximately 4.045. The corrected mirror partners have the same horizontal entries and opposite vertical entries. The step-zero reading stays at 10.

> (10 + 2 × (−1.545) + 2 × 4.045)/5 = 3.

The displayed arithmetic points to brightness 3. The full precision calculation using the printed readings comes out just a little below 3.

## Lift the screen

Use the same correction for each target lamp. The table gives the horizontal parts of the corrected readings at steps 1 and 2. The last column uses the printed measurements on page 393 with the rotations evaluated before rounding.

![Five rows give the recovered brightness estimates 4, 0.999876, 2.999947, 0.000053 and 2.000124.](figures/recover23.svg)

To check any row, start with 10, add twice each middle entry to account for the mirror partners, and divide by five. The middle entries are rounded, so the last digit may differ.

### The candidate settings

> (4, 1, 3, 0, 2).

Their sum is 10. Lamp 3 appears to be dark. The tiny positive number in its row raises a question we cannot settle by staring at decimal places.

What if the settings could take any real value between 0 and 4? A very dim lamp might produce almost the same readings as a dark one. Our puzzle promised integer settings. To use that promise honestly we must know how far our estimates could be from the true values.

## How much could rounding hide?

Each coordinate error on page 393 has magnitude at most 0.0005. By the Pythagorean theorem the length of the error arrow is at most √2 times 0.0005, less than 0.001.

![An error square with coordinate bounds of one half of a thousandth sits inside a circle of radius one thousandth.](figures/error23.svg)

Each correction rotates the error arrow along with its reading. Its length stays the same. Even if all five errors pointed in exactly the same direction afterward, their sum would have length less than 0.005. Division by five brings the error below 0.001.

### Now use the promise

The estimates on page 397 are printed to six decimal places. Even allowing another 0.000001 for that display, each estimate is safely within half a unit of its true setting. Only one integer is possible in each case.

This certifies all five settings, including the zero. Here the rotation invariance of Euclidean length does a different job from the cancellation argument. It controls what happens when the data are imperfect.

The bound concerns the measured inputs and the final display. We used the full rotations for that calculation. The shorter arithmetic on page 396 was a hand check.

## Give the procedure a name

The list of readings F is the discrete Fourier transform of the brightness list b. Fourier is pronounced roughly “FOOR-ee-ay.” Discrete means that we are working with a list of separate positions.

For a ring of N lamps we number the positions and the instructions from 0 through N − 1. For each step k we use the same rule as before. Here is a compact way to write it.

> F(k) = Σ b(j) E(jk/N).

The capital Greek letter Σ means add. Here j runs from 0 to N − 1 while k stays fixed. Each term is a brightness times its assigned unit arrow.

### Read the list backward

To recover lamp m, rotate each reading backward by mk/N turns. Then average. In this sum k runs from 0 to N − 1.

> b(m) = (1/N) Σ F(k) E(−mk/N).

We use positive turns for the measurements and negative turns for recovery. Some books reverse both signs. What matters is that the signs oppose each other and the total scale factor is 1/N.

We tried five lamps. What if N is six and a column visits only three directions? What if two columns happen to repeat at different rates?

## Why recovery always works

Choose a target m. Follow just one lamp j through the whole procedure. At instruction k it contributes b(j) times E(jk/N). The correction adds −mk/N turns. The contribution to the corrected sum is therefore

> b(j) E((j − m)k/N).

When j = m, every hand points right. Averaging the N copies leaves b(m).

### Every other lamp

Let r = E((j − m)/N). Across the rows the multipliers are

> 1, r, r², … , r^(N − 1).

After N steps the turn count is j − m, a whole number. Thus r^N = 1. And r cannot equal 1 because j − m is a nonzero integer strictly between −N and N.

Page 321 showed that the sum of these powers is zero. This proof allows repeated directions. For example with N = 6 and j − m = 2, the hands go twice around a triangle.

### Put the contributions back together

The sums are finite. We can collect contributions lamp by lamp in any order. All unwanted lamps give zero and the target survives. This proves the inversion formula on page 399 for every positive N.

Nothing in the calculation required integer brightnesses. Exact readings even recover complex entries, interpreted as arrows that we rotate before adding.

## Three checks before moving on

### All lamps equally bright

If every entry is c, the total F(0) is Nc. Every other reading is zero by the same rotation argument. The inverse divides Nc by N and returns c at every position.

### One lamp at the starting point

If lamp 0 has brightness 1 and all others are dark, every reading equals 1. Now all the information is concentrated at one position in the original list and spread evenly over the readings.

![A constant list gives one nonzero reading. A single bright lamp at zero gives a constant list of readings.](figures/checks23.svg)

### Move that lamp one place

A single unit lamp at position 1 gives F(k) = E(k/N). Every reading still has length 1. Its direction now changes from row to row.

If someone recorded only the lengths, the last two experiments would look identical. The complete readings distinguish them.

This is why the measuring device behind our screen reported two coordinates. In general we need to keep track of phase as well as magnitude.

## A dot product for arrows

On page 400 we reversed the turns in one column. Why?

To conjugate a + bi, reflect its arrow across the horizontal axis. This gives a − bi. For a unit arrow it reverses the turn.

![An arrow and its mirror image have opposite vertical coordinates. Conjugating a unit arrow reverses the rotation.](figures/conjugate23.svg)

> (a − bi)(a + bi) = a² + b².

That gives squared length. Ordinary multiplication of z by itself would give the wrong answer already at z = i, whose square is −1.

### Make a list

To compare two lists of complex entries, conjugate each entry of the first list, multiply by the matching entry of the second, then add. This is the complex inner product in the convention we use here.

Compare a list with itself and the result is the sum of its squared lengths. For real lists conjugation changes nothing, so we recover the ordinary dot product.

Try comparing two columns on page 392.

## The Gram matrix returns

Let U be the square table of unit arrows. Its entry in row k and column j is E(jk/N). Multiplying U by the brightness column gives the readings.

Write U* for the conjugate transpose. Swap rows with columns and conjugate every entry. Here the star belongs to a matrix. On page 300 the star on a lattice meant its dual.

![For five lamps the complex Gram matrix has five on the diagonal and zero in every other entry.](figures/gram23.svg)

The entry of U*U in row m and column j compares columns m and j. This is exactly the sum of corrected turns on page 400 before dividing by N. The answer is N if m = j and zero otherwise.

> U*U = NI.

The columns are mutually orthogonal and each has length √N. In this notation our entire recovery argument fits on one line.

> U*F = U*Ub = Nb.

We began with a row of lamps and found a Gram matrix. It also explains why the procedure recovers every coordinate even when the number of positions is composite.

## Which length survives?

Our five settings were 4, 1, 3, 0 and 2. The sum of their squares is 30. The step-zero reading alone has squared length 100. Clearly the unscaled table U does not preserve length.

The Gram calculation tells us exactly how to repair the scale. Divide every entry of U by √N. Call the new table V.

> V*V = I.

A square complex matrix with this property is called unitary. It plays the role that an orthogonal matrix plays for real vectors.

### Follow the squared length

For a column x write x* x for its squared length. The star means conjugate transpose. Taking the conjugate transpose of a product reverses the order of the factors. This follows by writing each row against each column.

> (Vx)* (Vx) = x* V* Vx = x* x.

Thus the normalized readings preserve squared length. In terms of the original readings, the sum of their squared lengths is N times the sum of the squared input lengths. This is Parseval’s identity for our discrete transform.

For the five lamps that gives 5 × 30 = 150. The total reading used 100 of those units. How much of the original variation did the other four readings detect?

## Separate the average from the variation

The mean brightness is 10/5 = 2. Subtract it from each setting. The remaining list is (2, −1, 1, −2, 0). Its entries sum to zero. Its squared length is 10.

![The original list separates into the constant list of twos and deviations two, minus one, one, minus two and zero.](figures/mean23.svg)

The constant list contributes only to step zero, by page 401. The deviations contribute nothing to step zero because they sum to zero. The four other readings therefore come entirely from the deviations.

Their combined squared length is 5 × 10 = 50. The arithmetic agrees with the 150 − 100 left over on page 404.

### Why the split is exact

The constant list and the deviations have dot product zero. Multiplying the sum of the deviations by 2 still gives zero. The Pythagorean theorem therefore gives 30 = 20 + 10 in the original coordinates.

There is a small lesson here about which question we ask. The lengths of the nonconstant readings tell us how much variation there is. We needed their directions to discover where that variation occurs.

## Do the waves themselves separate?

Arrange six lamps as two rows of three. We can measure the three positions along each row with a three-step clock. Across the two rows we can keep their sum or take their difference.

![Two rows with values 1, 2, 3 and 4, 2, 0 have column sums 5, 4, 3 and column differences minus 3, zero, 3.](figures/grid23.svg)

Call the original rows A and B. First form A + B and A − B entry by entry. Now take the three-position Fourier transform of each new row. We have six readings.

### Undo the experiment

Recover the two short lists using page 400 with N = 3. Add those lists and divide by two to get A. Subtract the second from the first and divide by two to get B. Try it on the middle column.

### A tensor product of measurements

Each weight on the grid is a product of a vertical sign and a horizontal unit arrow. This is a tensor product of the two-position and three-position tables. Recovery works one direction at a time.

We specified a rectangular grid with separate row and column labels. Numbering the six lamps around a single ring would specify a different set of instructions. The order of the labels matters when comparing the two tables.

## Five lamps or a continuous curve?

Suppose the five lamp values were samples of a continuously varying signal around a ring. Would recovering all five samples tell us what happened between them?

Measure position x in turns around the ring. The five sample positions are j/5 for j = 0, 1, 2, 3, 4. Consider the waves E(x) and E(6x).

![The heights of one cycle and six cycles agree at the five sample positions around a ring unrolled into a line.](figures/alias23.svg)

At j/5 the turn counts differ by j. Every sampled arrow agrees. But at x = 1/10 the turns differ by one half, so the arrows are opposite.

### What did the inverse recover?

It recovered the complete list we supplied. Many continuous signals can give that same list. Page 313 called this ambiguity aliasing.

We can see the same effect inside the transform. Replacing the step k by k + N adds j whole turns at lamp j. It gives exactly the same instruction. Our N positions have only N distinct whole-number steps, however large a step we try.

To study waves between the dots, we will have to specify what information we have about the underlying curve.

## Workshop • find the hidden lamp

### 1   Recover a list of four

With our positive-turn convention a four-lamp ring gives the readings 8, 2 + 2i, 0 and 2 − 2i in that order. Recover the four brightnesses. Check their total and their squared length.

### 2   A step that repeats

On an eight-lamp ring we want position 1. Follow the contribution from position 5 after correction. List its eight unit multipliers. How many different directions appear? Why does the sum vanish?

### 3   Return to the bell

On page 390 we used three arrows to select multiples of three. Call the total weights of the three remainder classes A, B and C in the order 0, 1, 2. Apply the three-position transform to (A, B, C). Which average of the three readings recovers A? Express A as a theta value.

### 4   A shifted pattern

Move every lamp setting one place forward around the ring. The old setting at N − 1 moves to 0. Show that reading k is multiplied by E(k/N). What survives the shift?

### 5   Lose one reading

A four-lamp device loses the reading at step 2. Compare (2, 2, 2, 2) with (3, 1, 3, 1). Could the other three readings distinguish them? Find the missing reading for each list.

## Solutions • rotations and remainders

### 1   Recover a list of four

The four quarter-turn multipliers are 1, i, −1 and −i. For lamp 0 add the four readings and divide by four. The result is 12/4 = 3.

For lamp 1 the corrections are 1, −i, −1 and i. The two nonreal readings become 2 − 2i and 2 + 2i. The answer is again 3.

For lamp 2 the corrections are 1, −1, 1 and −1. The average is (8 − 4)/4 = 1. For lamp 3 the corrections are 1, i, −1 and −i. The two nonreal readings now have horizontal part −2 each. The answer is 1.

The list (3, 3, 1, 1) sums to 8 and has squared length 20. The readings have total squared length 64 + 8 + 0 + 8 = 80, four times as large.

### 2   A step that repeats

The corrected step is (5 − 1)/8 = 1/2 turn. The eight multipliers are 1, −1, 1, −1, 1, −1, 1, −1. Just two directions appear, four times each. Each pair cancels.

### 3   Return to the bell

All corrections for position zero are 1. The average of all three readings returns A. The positions are 3m, so the weight is q raised to 9m². Thus A = θ(q⁹). The three class totals exist because the positive line series converges.

## Solutions • lost information

### 4   A shifted pattern

An entry formerly at position j now contributes with turn count (j + 1)k/N instead of jk/N. The extra k/N turns are the same for every entry. At the wrap from N − 1 to 0 we can discard k full turns.

The whole reading therefore rotates by k/N turns. Its length survives. This works for every list, so the lengths alone cannot usually locate the starting point of a pattern.

### 5   Lose one reading

The first list is constant. Its readings are (8, 0, 0, 0). The second list differs from it by (1, −1, 1, −1). At step 2 the alternating multipliers turn this difference into four copies of 1. The other three steps give zero on the difference.

The second set of readings is (8, 0, 4, 0). The missing measurement was precisely the one that could distinguish these two patterns.

### A question to carry forward

Take five equally spaced samples of a curve on a ring. Now take ten, then twenty. At step zero divide the total by the number of samples to get an average. What might that average approach?

Try the same experiment after rotating each sample through an angle that depends on its position. To understand the result we will need a way to add contributions from an entire interval. Our first example will be an area we can already find with a ruler.
