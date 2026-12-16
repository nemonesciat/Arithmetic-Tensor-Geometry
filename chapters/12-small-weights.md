# How small can the weights be?

## Can we improve a correct answer?

On page 174 we drew a parabola through five points and a vertical line through the sixth. Multiplying the equations gave a cubic that vanished at all six points.

> (x² − y)(x − 3) = x³ − 3x² − xy + 3y.

The largest coefficient in absolute value is 3. Could we manage with 2? Could we write an equation using only zeros, ones and minus ones?

![The five points on the parabola and the point (3,8) on a vertical line. The second factor can describe any line through the last point.](figures/pencilline.svg)

Keep the first factor for now. The second factor only has to vanish at (3, 8). Why insist on a vertical line? Try finding small integers a, b and c with

> 3a + 8b + c = 0.

That one equation will let us improve the cubic. Proving that we have the best answer will take more work. Someone might find a better cubic that uses neither of our factors.

## Three different questions

Here are three tasks that might all be described as solving an equation.

### Given the points, find an equation

The entries of our evaluation table are known. The weights are unknown. Even a column containing x³ is just a column of numbers once the inputs are fixed. The unknown weights enter linearly. We can use elimination, as on page 164.

### Given the equation, find points

Fix the weights instead. Now x and y are unknown. For the equation y = x² we can choose any rational x and square it to find y. A general cubic need not offer such a recipe.

### Given the points, find an economical equation

Return to the first problem and insist on integer weights. Among nonzero answers of total degree at most three, minimize the largest absolute coefficient after collecting like terms. We will call this number the height of the chosen coefficient list.

Why insist on integers? If arbitrary rational weights were allowed, we could divide the entire list by a million. The zero set would be unchanged. We could repeat this forever without reaching a smallest positive size.

We have fixed the coordinates, the monomial columns and the degree limit. Height depends on those choices. From here on we keep them fixed unless we explicitly change the problem.

## Tilt the line

Start with 3a + 8b + c = 0. If b = 1, can two copies of 3 get us close enough to 8? Yes. The difference is 2. Take a = −2 and c = −2.

> 8 − 2 × 3 − 2 = 0.

Our new line is y = 2x + 2. Multiply its equation by the old parabola factor.

![The line y equals twice x plus two meets the final point (3,8). The five fixed points stay on the parabola.](figures/tiltedfit.svg)

> (x² − y)(y − 2x − 2)

> = x²y − 2x³ − 2x² − y² + 2xy + 2y.

Every coefficient has magnitude at most 2. The old answer had four nonzero terms. This one has six. We saved on the size of the coefficients and spent more terms.

### What would count as a better answer?

Integer height is a whole number. A nonzero answer has height at least 1. We now have only one possibility left to rule out. Before doing so, let us see why a general method for finding weights might miss this improvement.

## A line of solutions with wide gaps

Consider two columns with one entry each, 101 and 100. A cancellation is a pair of integers u and v satisfying

> 101u + 100v = 0.

Reduce the equation modulo 100. Since 101 leaves remainder 1, u must be a multiple of 100. Write u = 100k. Substitution gives v = −101k.

![The integer solutions at multiples minus one, zero and one of the vector (100, minus 101) are separated along a single line.](figures/widekernel.svg)

The smallest nonzero height is 101. Replace the row by (1, 1) and the smallest height drops to 1. Both matrices have rank one. Both leave one free weight.

### From a line to a lattice

With real weights the entire line is available. With integer weights we may use only the regularly spaced dots. These dots form a one-dimensional lattice. The shortest nonzero arrow along the line now has somewhere definite to end.

Rank told us how many directions were available. It gave us no bound on the spacing of the dots. What else could we measure?

## Make two readings agree

Take the row (2, 3, 4, 5). Let each of its four weights be either 0 or 1. There are 16 possible lists. The smallest reading is 0. The largest is 14. That leaves only 15 possible integer readings.

![Two different binary lists, (1,0,0,1) and (0,1,1,0), both give seven. Their difference gives zero.](figures/sameanswer.svg)

At least two lists have to agree in their reading. Otherwise we would have to fit 16 different answers into 15 places. This is the pigeonhole principle.

Call the two lists u and v. Their difference w = u − v is nonzero because the lists differ. Its entries belong to {−1, 0, 1}. Its reading is zero because subtraction cancels their equal readings.

> 2 − 3 − 4 + 5 = 0.

### A change of target

We wanted one list with a zero reading. We looked for two lists with equal readings instead. This let us count possible answers without knowing in advance which reading would be repeated.

One row gave us a single reading. What happens when we have to satisfy two rows at once?

## Two readings make a label

Use five switches, each set to 0 or 1. The first row counts how many of the first three switches are on. The second counts how many of the last three are on. The middle switch belongs to both groups.

![Two rows (1,1,1,0,0) and (0,0,1,1,1) share the third switch. A grid shows sixteen possible label positions.](figures/labelgrid.svg)

Each count belongs to {0, 1, 2, 3}. Record the pair of counts as a single label. There are at most 4 × 4 = 16 labels. There are 32 switch settings.

Try 00100 and 10010. Both have label (1, 1). Subtracting the second setting from the first gives

> (−1, 0, 1, −1, 0).

Check that both rows give zero on this list. It would have been useless to find a pair agreeing on the first row and a different pair agreeing on the second.

Some labels are impossible. For example, (3, 0) would require the middle switch to be both on and off. Counting extra labels weakens our estimate, but we still have more inputs than places to put them.

## How wide is one row?

Allow each trial weight to be any integer from 0 through B. Here B is a positive integer. After subtracting two trials each weight lies between −B and B. So the final height is at most B.

Try a row with mixed signs, (3, −2, 4), and set B = 2.

![The negative term can reach minus four. The positive terms can reach fourteen. Including both endpoints gives nineteen integer positions.](figures/rowspan.svg)

The smallest reading is −4. The largest is 14. There are at most 14 − (−4) + 1 = 19 integer readings. The extra one includes both endpoints.

### A rule for any row

A positive entry a can contribute anything from 0 to Ba in steps of a. A negative entry contributes from Ba up to 0. In either case its interval has width B times the absolute value of a.

Let S be the sum of the absolute values of the entries in the row. Adding the widths gives BS. The interval therefore contains BS + 1 integers.

In our example S = 9. There are 3³ = 27 trial lists and at most 19 readings. Before turning the page, can you find a cancellation of height at most 2?

## An elementary form of Siegel’s lemma

Take an integer matrix M with m rows and n columns, where n is larger than m. Let S be the largest of the row sums of absolute values. Choose a positive integer B.

### Count the trial lists

Each of the n positions has B + 1 choices, from 0 to B inclusive. This gives (B + 1)^n trials. A superscript on a parenthesis raises the entire group to that power.

### Count the possible labels

A label consists of all m readings. Page 185 gives at most BS + 1 choices for each. Thus the number of labels is at most (BS + 1)^m. Whenever

> (B + 1)^n > (BS + 1)^m,

two different trials have the same label. Subtract them to get a nonzero integer column w of height at most B with Mw = 0.

### Why some B always works

For B at least 1 we have BS + 1 ≤ B(S + 1). It is therefore enough that B^n exceed B^m times (S + 1)^m. Divide by B^m. The condition becomes

> B^(n − m) > (S + 1)^m.

The exponent n − m is positive. Increasing B eventually works. The strict inequality is convenient, and often generous. This is a counting proof of a basic version of Siegel’s lemma. [14]

## The value of extra columns

Imagine two tables. Each has two rows, and each row has sum of absolute values at most 9. One table has three columns. The other has six. Use the sufficient condition at the bottom of page 186.

![Two rows and three columns require B greater than 100 by the coarse test. With six columns the same test only requires the fourth power of B to exceed 100.](figures/extrachoices.svg)

In the first table n − m = 1. We can use B = 101. In the second, n − m = 4. We can use B = 4 because 4⁴ = 256.

These are guarantees. Neither calculation says that a smaller answer is impossible.

### Why keep the row sizes fixed?

Adding new monomials can make the readings much larger. At the point (3, 8), the y column contributes 8 to its row sum. The y² column contributes 64 and y³ contributes 512.

More columns give the weights more freedom. Larger entries give the readings more places to go. We have to count both effects. Our six-point puzzle lets us compare them with actual numbers.

## The cost of a general guarantee

Use all ten columns through degree three in the order

> 1, x, y, x², xy, y², x³, x²y, xy², y³.

At (3, 8) their values are 1, 3, 8, 9, 24, 64, 27, 72, 192 and 512. Adding gives 912. The other five rows are much smaller.

![Row sums of absolute values at the six points are 155, 10, 1, 10, 155 and 912 in order.](figures/sixwidths.svg)

Keep the separate row sizes in our counting proof. The two rows of size 155 give at most (155B + 1)² pairs of readings. Including the other rows gives at most

> (155B + 1)² (10B + 1)² (B + 1) (912B + 1)

labels. Compare that with (B + 1)^10 trial lists.

### Try B = 215

The number of trials exceeds 221 followed by 21 zeros. The label bound is less than 218 followed by 21 zeros. A collision is certain. We have proved a height bound of 215 without using the arrangement of the dots.

On page 181 a single line gave us height 2. The count would also work for other tables with the same row sizes. The line took advantage of exactly where our six dots sit.

## Can we actually find the weights?

Suppose someone hands you a list of ten integers and claims it works. Check that the list is nonzero, check its height and take six dot products. Even a very complicated search can leave a short answer to verify.

Finding a list from scratch gives us choices.

### Eliminate first

The first six columns of our table are independent. Give the four cubic columns trial weights. Their contribution to the six readings is now known. The first six weights have a unique job. They must cancel those readings.

Solve the same six-by-six system with a new right-hand side each time. You can reuse the row operations. Reject a solution if any weight is fractional or too large.

![With height one, testing ten weights takes 59,049 possible lists. Testing four free weights leaves 81 lists, each requiring a solve.](figures/searchcount.svg)

For height 1 each free weight has three choices. The search shrinks from 3^10 lists to 3⁴ assignments followed by exact solves. The all-zero assignment gives the trivial solution.

### Guess and check

A pattern in the dots might suggest a promising line. A computer might propose a candidate. Either way the same six dot products check it. Finding one good answer still leaves open whether a better answer exists.

## How could a cubic hide?

We will rule out height 1 by hand. This proof must include every cubic of degree at most three, even one we would never think to guess.

Suppose P has coefficients in {−1, 0, 1} and vanishes at all six points. Put y = x² and call the resulting polynomial R(x). The ten columns turn into powers of x. Group them as on page 116.

![The ten monomials become powers zero through six after substitution. Two terms each can contribute to powers two, three and four.](figures/powercollect.svg)

Look at x³. It can come from xy or from x³ itself. Its collected coefficient has magnitude at most 2. The same holds for x⁴ because it comes only from y² and x²y.

### Five roots return

R vanishes at −2, −1, 0, 1 and 2. Factoring out each root as on page 133 gives a common product

> T(x) = x(x² − 1)(x² − 4) = x⁵ − 5x³ + 4x.

The degree of R is at most six. After removing the five factors, at most a linear expression can remain. Thus R(x) = (ux + v)T(x). This includes the possibility R = 0 by taking u = v = 0.

## The coefficient that cannot fit

Expand just the terms we need.

> (ux + v)T(x)

> = ux⁶ + vx⁵ − 5ux⁴ − 5vx³ + 4ux² + 4vx.

The top two coefficients show that u and v are integers, since every coefficient of R is an integer. Now look two places lower.

![The coefficients of powers four and three must be multiples of five. Only zero fits between minus two and two.](figures/fivegap.svg)

The coefficient of x⁴ is −5u. Its magnitude is at most 2. The only multiple of 5 that fits is zero, so u = 0. The coefficient of x³ forces v = 0 the same way.

### What did we just prove?

R is the zero polynomial. Consequently P vanishes at every point (x, x²), even though we only required it to vanish at five points of the parabola.

Five roots did not exceed our degree allowance of six. The additional restriction came from the small integer coefficients. We used the locations of the roots to force a multiple of 5, then used size to force that multiple to be zero.

We still have to use the sixth point.

## The last dot decides

Look back at the groups on page 190. Since R is identically zero, each group of coefficients sums to zero. Every term alone in its group disappears. Each pair must have opposite weights.

![The paired differences are x squared minus y, x cubed minus xy, and x squared y minus y squared. Each has the same factor x squared minus y.](figures/threepairs.svg)

The surviving differences share the factor x² − y. Thus we have proved that any candidate of height at most 1 has the form

> P(x, y) = (x² − y)(ax + by + c),

with a, b and c each in {−1, 0, 1}. This time the line was forced upon us.

At (3, 8) the first factor is 1. The second must vanish. If b were 1 or −1, the term 8b would have magnitude 8. The other two terms together have magnitude at most 4. So b = 0.

Now 3a + c = 0 forces a = 0 and then c = 0. Only the zero polynomial remains.

### The optimum

No nonzero answer has height 1. Page 181 gave an answer of height 2. The minimum is exactly 2.

We found a line by guessing. We proved optimality by showing that every better answer would have to contain a line of an impossible kind.

## What changes with rational points?

Take the point (1/2, 1/3). To build its quadratic row, put both inputs over 6. The arrow (1, x, y) becomes (6, 3, 2) divided by 6. Its tensor square has denominator 36.

![Multiplying the evaluation row by 36 gives the integer row 36, 18, 12, 9, 6 and 4.](figures/clearrow.svg)

Multiplying a row by a nonzero number preserves the condition that its reading be zero. Each rational point can have its own denominator. We can clear one row at a time and then use the integer counting argument.

### Can we make the bound worse on purpose?

Multiply the integer row above by 100. Every zero reading stays zero. The sum of the absolute values of its entries grows from 85 to 8,500. Our count now allows many extra readings, even though all the actual readings are multiples of 100.

Before estimating, divide each nonzero integer row by any factor common to all its entries. This preserves the exact kernel and can improve the estimate. A zero row imposes no condition and can be dropped.

Once again the cost we prove depends on how faithfully we count the available possibilities.

## Workshop • build a short relation

### 1   Mixed signs

Return to the row (3, −2, 4). Find a nonzero integer cancellation of height at most 2. Then show that height 1 is impossible.

### 2   Is the counting test necessary?

For the row (1, 1) and B = 1, count the binary trial lists and possible readings. Now try (1, 2). In which case does a height-one relation exist? What if the row is (2, 2)? Does our upper bound on the number of labels always detect a collision?

### 3   The denominator matters

For the point (2/3, 1/6), clear the quadratic evaluation row using the method of page 193. Find a linear polynomial that vanishes there with integer coefficients of height 4 or less. Can you find one of height 2?

### 4   Shift the last point

Leave the first five points on their parabola and move the last to (3, 4). Find a cubic of height 1 vanishing at all six. Why does this settle the minimum immediately?

### 5   A question about direction

A nonzero integer relation of height at most 3 has ten entries. What upper bound does that give for its squared Euclidean length? Could a list of height 4 have smaller squared length than some list of height 3?

## Solutions • small boxes

### 1   Try the even entries together

The weights (0, 2, 1) give 0 − 4 + 4 = 0. To rule out height 1, suppose 3a − 2b + 4c = 0 with all three weights in {−1, 0, 1}. The last two terms are even, so a is even. Only 0 fits. Now b = 2c forces b = c = 0.

### 2   Count actual answers as well

For (1, 1) the four binary lists give 0, 1, 1 and 2. We have four trials and three possible readings. The relation (1, −1) has height 1.

For (1, 2) the four readings are 0, 1, 2 and 3 in some order. There is no collision. In fact any cancellation has first weight equal to minus twice the second. The smallest nonzero height is 2.

For (2, 2) our interval contains five integers from 0 to 4. Four trials do not exceed five. Yet the only readings are 0, 2 and 4, and the middle value occurs twice. The relation (1, −1) still works.

Dividing the row by 2 takes us back to the first experiment. Improving the count can be as simple as noticing a common factor.

## Solutions • a change of ruler

### 3   Clear the square

The integer arrow is (6, 4, 1). Its square gives the collected row (36, 24, 6, 16, 4, 1). The equation x − 4y = 0 works. For height 2 try x + 2y − 1 = 0. Its reading after clearing is 24 + 12 − 36 = 0.

### 4   A different last point

The line y − x − 1 = 0 contains (3, 4). Multiply by x² − y. The resulting terms are x²y, −x³, −x², −y², xy and y. Their coefficients all have magnitude 1. No nonzero integer list can do better.

### 5   A long list of small entries

Ten entries each contribute at most 9 to the squared length. The total is at most 90. A list consisting of a single 4 and nine zeros has squared length 16. Ten copies of 3 have squared length 90. The two rulers can disagree about which list is shorter.

### Further reading

[14] E. Croot, “An Outline of the Thue-Siegel Theorem,” section 4.3.2. Compare the pigeonhole argument for small coefficients with the counting proof on page 186.

### A question to carry forward

The integer solutions sit on a lattice inside the real kernel. Can the volume of one repeating cell tell us when a box must contain a nonzero solution?
