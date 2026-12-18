# At the boundary of an orbit

## The wrong way to count lamps

Light two opposite corners of a cube. Now light three corners, one step from a chosen corner along each edge. Every lit corner scores 1. Every other corner scores 0.

![Two switch cubes. D has the all-off and all-on corners lit. W has just the three neighbors of the all-off corner lit. Edges represent changing one switch.](figures/cubes30.svg)

Call the first array D and the second W. We use the switch convention of [page 275 (Chapter 13)](13-approximation.md). Each address has three digits, with 1 for off and 2 for on. The corner 111 is marked on both cubes.

D takes two pure terms. W takes three by [page 278 (Chapter 13)](13-approximation.md). Yet we can change the three coordinate systems of D reversibly and come as close to W as we please.

In the interlude a fixed line grew into a plane. This time the quantity that grows at the endpoint is the very cost we are trying to reduce. How could that ever save work?

## Three independent changes

Write e for the list (1, 0) and f for (0, 1). Then e ⊗ f ⊗ e lights only 121. Abbreviate this term to efe when the three positions are clear.

> D = eee + fff.          W = fee + efe + eef.

A move chooses three invertible real matrices A, B and C. Replace each term x ⊗ y ⊗ z by Ax ⊗ By ⊗ Cz and add the results.

![The same three maps act on both rows of a two-term decomposition. The columns are the three separate slots.](figures/slots30.svg)

For instance, the first column of A is Ae and the second is Af. Thus the two rows of the diagram tell us exactly which columns we are free to choose. Within each slot the two columns must be independent.

The move is well defined. Expand every list in e and f. The rule acts linearly on the eight elementary addresses, so any two descriptions of the same array give the same answer.

One pure term goes to one pure term. Applying the move to a shortest recipe cannot increase the number needed. Apply the inverse move to get the reverse inequality. Exact tensor rank is constant on the orbit.

## Where the two terms go

Choose t positive. Give the second and third slots identical instructions. Send e to p = e + tf and f to q = e − tf. Give the first slot the same columns with different multipliers.

![Columns of the three changes. The first slot supplies the signs and the divisor. The other two use p and q directly.](figures/maps30.svg)

The determinant of the columns p and q is −2t. Neither multiplier in the first slot vanishes, so all three changes are invertible.

Apply the first row of instructions to eee and the second to fff. Their sum is the centered expression from [page 283 (Chapter 13)](13-approximation.md).

> C(t) = (ppp − qqq) / (2t).

At an address with k switches on, the numerator is t^k − (−t)^k. When k is even it vanishes. For one switch on the quotient is 1. For three it is t². Writing Z = fff gives

> C(t) = W + t² Z.

## One light fades

The three intended lights are already at full brightness. The only unwanted light is at 222. Each time we halve t, its score falls to a quarter of its former value.

![Four switch cubes with the same three lit neighbors. The score at 222 falls from one to one quarter to one sixteenth and finally to zero.](figures/fade30.svg)

For every positive t we have a point in the orbit of D. Its distance from W is exactly t², since only one entry differs. For every positive tolerance we can make this distance smaller than the tolerance.

### A definition with a direction

We say X degenerates to Y if Y belongs to the closure of the orbit of X. Here we work with real arrays of fixed dimensions, independent invertible changes in each slot and ordinary entrywise limits.

We have proved that D degenerates to W. The endpoint itself need not be a legal move. Indeed, a legal move would preserve rank, and the ranks here are two and three.

## Could the lights travel back?

Rank alone has already surprised us once. We need a test that survives a limit. Hold the third switch fixed and write the two boards of an array as U and V. Mix them with weights x and y, then take a determinant.

> F(x, y) = det(xU + yV).

![The two boards for D and W and the determinant of their weighted sum. Rows index the first switch and columns the second.](figures/boards30.svg)

For D the mixture is diagonal with entries x and y. Its determinant is xy. For W the top row is (y, x) and the bottom row is (x, 0). The determinant is −x².

A product of two different linear factors has become a repeated factor. What would have to happen for a repeated factor to split apart?

## How a board changes

A move in the first slot multiplies each board on the left by A. A move in the second multiplies on the right by the transpose of B. Check this on a pure board made from lists u and v. The new board uses Au and Bv.

The third move mixes the two boards. If its rows are (a, b) and (c, d), the new first board uses aU + bV and the second uses cU + dV, before the other two changes.

![The new weights x and y feed two linear expressions. The old determinant is evaluated there and multiplied by the two determinant factors.](figures/mix30.svg)

Collect the coefficients of U and V. The determinant product rule now gives

> New F(x, y) = det(A) det(B) F(ax + cy, bx + dy).

Starting with W, every resulting determinant is a constant times the square of a linear expression. We still have to prove that the property we need survives a limit of such expressions. The individual changes might grow without bound.

## A test that cannot be crossed

Write the determinant polynomial as ax² + bxy + cy², using fresh letters for its coefficients. Form its discriminant

> Δ = b² − 4ac.

For a multiple k(rx + sy)² the coefficients are kr², 2krs and ks². Substitution gives zero. This calculation includes the zero polynomial.

![Three determinant polynomials with their coefficient triples and discriminants. The middle row is the centered family at positive t.](figures/disc30.svg)

Each coefficient comes from sums and products of entries of the boards. Therefore Δ is continuous in the tensor entries. It vanishes throughout the orbit of W and must vanish at every limit of that orbit. But for D it is 1.

The return journey is impossible.

### What stayed fixed?

The value of Δ can change. Its vanishing survives every invertible move, since multiplying a square by a scalar and changing its variables preserves the repeated form, and the move can be undone. Over the reals, a quadratic with Δ = 0 has this form by completing the square, including the case a = 0 when b must vanish.

## When every continuous invariant agrees

There is a trap in calling Δ an invariant without saying what we mean. Even the very simple move that multiplies the first slot by t scales the whole tensor X by t.

![Two rays of positive multiples of X and Y approach the zero tensor. Distinct directions are drawn schematically.](figures/rays30.svg)

For t positive this move is reversible. As t tends to zero, every entry tends to zero. Every orbit closure for our full group contains the zero tensor.

Let h be any real-valued continuous invariant on the whole tensor space. Along the ray we have h(tX) = h(X). At its endpoint we obtain

> h(X) = h(0).

This holds for every X. All such invariants are constant. Nevertheless, page 631 excluded a return from W to D.

We used a continuous polynomial whose zero set survives the moves. Its actual value was free to change. The difference between these two requirements is large enough to restore a direction to the journey.

## What a limit gives a computer

A machine asked for an exact zero at 222 will reject every positive t. A machine allowed to combine several runs can do something quite different.

Set u = t². Write H(u) = W + uZ. At any positive square u we can run the two-term recipe on page 627. In particular,

> H(1) = W + Z.          H(4) = W + 4Z.

![Four copies of the first output minus one copy of the second cancel the error. Three copies of the target survive.](figures/cancel30.svg)

Four times the first result minus the second gives 3W. Divide by three. There is no rounding and neither setting is small.

This uses four pure terms to recover an answer that takes three directly. The cancellation works. The saving has yet to appear. To find it we must arrange for many copies to pay for one interpolation together.

## A single dial for many copies

Use the grouped product from Chapter 13. In W * W the first player receives both first switches, the second both second switches and the third both third switches. Write W^(*n) for n copies grouped this way.

![Two triples regroup into three pairs. Each player keeps the same color from one round to the next.](figures/group30.svg)

Use H(u) in every copy with the very same u. On expanding, each copy contributes either W or uZ. A choice of k errors contributes the factor u^k. The largest possible exponent is n.

Thus each entry is a polynomial of degree at most n. Its constant coefficient comes from choosing W in every copy. The whole constant array is W^(*n).

By [page 288 (Chapter 13)](13-approximation.md), n + 1 distinct samples recover this coefficient. Choose the squares of 1 through n + 1. Each sample uses at most 2^n pure terms. A scalar interpolation weight can go into the first list of each term.

### Result 30.1    An interpolation bound for powers of W

> rank(W^(*n)) ≤ (n + 1) 2^n.

## The part of the argument that travels

Suppose a tensor X has a recipe of r pure terms. For every positive u suppose we can reach a tensor H(u) in its orbit, with entries polynomial in u of degree at most d and with H(0) = Y. It also suffices to reach H(u) at infinitely many distinct positive settings.

![For n copies the highest possible degree grows from d to nd. The number of settings is nd plus one and the term count at each is at most r to the n.](figures/general30.svg)

The same expansion gives degree at most nd. The same interpolation at nd + 1 settings gives

> rank(Y^(*n)) ≤ (nd + 1) r^n.

Take nth roots. For fixed d the factor (nd + 1)^(1/n) tends to 1, just as on [page 291 (Chapter 13)](13-approximation.md). The limiting cost per copy is at most r.

### What did the work?

A sequence of increasingly accurate readings by itself supplies no degree bound. The polynomial family supplies the finite rule for extracting an exact answer. The changes of basis themselves may have denominators. We need the degree bound on the resulting entries.

## Two copies deserve another look

The general method gives twelve terms for two copies of W. Playing the copies separately takes nine. On [page 289 (Chapter 13)](13-approximation.md) the first improvement over separate play arrived at four copies.

Can we improve on nine by looking directly at the paired addresses?

![Three by three choices of the winning player in each round. Equal winners give one double win. Different winners give two single wins.](figures/wins30.svg)

Give each player one of four labels. Use a for neither win, b for the first round only, c for the second only and d for both. If the first player wins twice the three labels are daa. If the first wins and then the second wins they are bca.

Three addresses are arrangements of aad. The other six are arrangements of abc. All nine have score 1. The other 55 addresses have score zero.

We are going to build the entire table with seven terms. For this smaller problem the useful information lies in which players can exchange roles.

## Make a cubic remember a table

Give all three players the same four weights a, b, c, d. Multiply the weights at each address and add, using the table scores as coefficients. Our nine addresses give the cubic

> 3a²d + 6abc.

![Three ordered addresses collapse to the monomial a squared d. Six collapse to abc. The multiplicities retain the common scores.](figures/cubic30.svg)

Usually this experiment forgets too much. The addresses aad and ada both contribute a²d. We would see only the sum of the scores for the three arrangements.

Here those scores are equal because exchanging whole players preserves the rule. Divide the coefficient by three to recover each one. For abc divide by six. For three identical letters there is just one address.

Hence two symmetric tables with equal cubics agree entry by entry. We work over the reals, where these divisions are legal. The same reasoning works over the rationals.

## A cube is one recipe

Take a linear expression L = a + b − c. Its coefficient list in our four positions is v = (1, 1, −1, 0). Put that list on all three players. Weighting each player by a, b, c, d gives the product L³.

![The same four-entry list supplies all three slots. A scalar multiplier may be put into the last slot.](figures/list30.svg)

Thus each weighted cube supplies one pure tensor. Every such tensor is symmetric, so the test on page 637 will certify the entire answer.

### Three cubes for a double win

Expand (d + a)³ and (d − a)³. Adding removes the terms odd in a. The result is 2d³ + 6a²d. It follows that

> 3a²d = ((d + a)³ + (d − a)³) / 2 − d³.

The extra d³ would pay for an impossible address where all three players won both rounds. The last term removes it exactly.

## Four cubes for separate winners

Use four choices of signs s and t. In each row cube a + sb + tc and multiply the result by st. Then divide the sum by four.

![Four rows of signed lists. The last column gives the multiplier on each cube before division by four.](figures/signs30.svg)

Consider a monomial containing j copies of b and k copies of c. Including the multiplier, its sign is s^(j+1) t^(k+1). If j is even, the rows with opposite s cancel in pairs. If k is even, the same happens with t.

To survive, j and k must both be odd. At degree three this forces j = k = 1 and leaves one a. Each row contributes 6abc after its sign is applied. Averaging keeps exactly 6abc.

Join these four cubes to the three on page 638. We have constructed W * W with seven pure terms. The next question concerns every possible recipe, even one whose three lists are entirely different.

## The seven actual multiplications

Let the first two players now supply different input lists x and y. A row v instructs us to read the dot products v · x and v · y, multiply them once, then send the result to the output list with weights λv.

![Seven coefficient rows in the order a,b,c,d, with their output multipliers.](figures/seven30.svg)

Try x selecting a and y selecting d. Only rows 1 and 2 contribute. Their products are 1 and −1. Half the first list minus half the second leaves (1, 0, 0, 0), as required for the address ada.

The proof by cubics already checked all 64 entries. This table explains how to run that proof as a bilinear computation. The price counts products of input-dependent readings. Forming the readings, multiplying by fixed constants and adding the outputs still take work.

## A board that refuses to shrink

Fix the first player’s weights to (a, b, c, d). Leave the second and third players free. Fill their four by four board from the nine winning addresses on page 636.

![The weighted board with first row d,c,b,a. Reversing its columns produces an upper triangular board with a on the diagonal.](figures/tri30.svg)

For example, at row b and column c the first player must supply a. At row a and column a the first player must supply d. Reverse the order of the columns. The result is triangular with four copies of a down the diagonal.

Whenever a = 1 this board has rank four, whatever b, c and d may be. Each pure term supplies at most one rank-one board after the first player is fixed. Therefore at least four terms must remain active for every choice with a = 1.

We can use the three free numbers b, c and d to silence three terms in any proposed recipe. Why can we be sure they silence three different terms?

## Three silent terms and four survivors

Consider the first-player readings of any exact recipe. Set a = 0. They are now linear functions of b, c and d. Together they must detect every nonzero triple.

Indeed, if they all vanished, the recipe would return a zero board. But the first row on page 641 contains d, c and b. A nonzero triple cannot disappear.

![Three independent readings are set to zero. The surviving terms must still build a rank-four board.](figures/silent30.svg)

The matrix of restricted readings therefore has rank three. Select three independent rows. Restore a = 1. The same three rows now have added constants, and their invertible three by three coefficient matrix lets us solve for b, c and d to make all three readings zero.

At least four other terms are needed. Together with the construction this proves

> rank(W * W) = 3 + 4 = 7.

No symmetry was imposed on the competing recipes. Even allowing different lists in every slot cannot lower the count.

## Workshop    /    Follow the boundary

### 1    Read a corner

Set t = 1/3 on page 627. Compute the two signed contributions at 111, 211 and 222. Which address exhibits the largest cancellation?

### 2    The missing coefficient

For H(u) = W + uZ, form the mixture xU + yV. Find its determinant and discriminant. Check the middle row of the table on page 631.

### 3    How much can an invariant tell us?

A colleague proposes the squared Euclidean length of an array as an invariant under the full group of page 626. Find a single move that disproves the claim. What if each of the three changes must be orthogonal?

### 4    The price of a higher degree

Suppose a three-term recipe moves through a polynomial family of degree two. At five copies, how many sample settings suffice? What upper bound does this give on the exact term count at the endpoint?

## Workshop    /    Seven products

### 5    A false cubic test

Build a nonzero table whose cubic is identically zero. Which assumption on page 637 does it violate?

### 6    A pair of single wins

Use page 640 with the first input selecting b and the second selecting c. Compute the four output coordinates. Explain them in terms of winners.

### 7    Silence three rows by hand

In the seven-row recipe set a = 1. Choose b, c and d to silence rows 1, 4 and 5. Evaluate the other four readings and compare with page 642.

### 8    Which construction should we run?

Compare three upper bounds for four copies and again for sixteen copies. Use separate rounds, pairs of rounds and the single interpolation dial. Does the smallest of your three answers prove optimality?

A further question to keep in mind is whether the method that wins for sixteen copies must be fastest on a particular machine.

## Worked solutions    /    1 through 4

### 1    Read a corner

At 111 the contributions are 3/2 and −3/2. At 211 they are 1/2 and 1/2. At 222 they are 1/18 and 1/18. The largest cancellation occurs at the all-off corner, where the total is exactly zero.

### 2    The missing coefficient

The first board is unchanged. The second gains u in its bottom right corner. The mixture has rows (y, x) and (x, uy). Its determinant is −x² + uy² and its discriminant is 4u. At u = t² this gives 4t².

### 3    How much can an invariant tell us?

Double the first slot of a nonzero array. All entries double and the squared length quadruples. An orthogonal change in one slot preserves the sum of squares along each line in that direction. Sum over the lines and repeat in the other two directions. The total stays fixed.

### 4    The price of a higher degree

Five copies have degree at most ten. Eleven settings suffice. Each uses at most 3^5 = 243 terms, so the total is at most 2,673. The estimate uses the same setting in all five copies of each run.

## Worked solutions    /    5 through 8

### 5    A false cubic test

Give aad score 1 and ada score −1, with zero everywhere else. Their contributions cancel for every common weight list. The scores change when we exchange the last two players, so this table lacks symmetry.

### 6    A pair of single wins

The first three rows vanish. In the last four the product is st, and the multiplier is st/4. We therefore average the four lists. The signs cancel and the result is (1, 0, 0, 0). Each of the first two players has won once. The last player must win neither round.

### 7    Silence three rows by hand

Row 1 forces d = −1. Rows 4 and 5 give 1 + b + c = 1 + b − c = 0, hence b = −1 and c = 0. Rows 2, 3, 6 and 7 then read −2, −1, 2 and 2. Exactly four survive.

### 8    Which construction should we run?

For four copies the counts are 81, 49 and 80. For sixteen they are 43,046,721, 5,764,801 and 1,114,112. These are upper bounds. Additional arithmetic and the cost of handling the coefficients may change the running times.

## Two ways to save products

At two copies a direct construction wins. At sixteen copies the interpolation construction gives the best of our three guarantees. The two methods answer different questions about the same tensor.

![Term counts for one, two, four and sixteen copies. Separate play, paired play and interpolation exchange places.](figures/bills30.svg)

The seven products on page 640 exploit the pattern of the nine addresses. The longer calculation exploits a polynomial path through an orbit. Its extra factor grows only linearly while the number of terms in separate play grows exponentially.

### Notes and sources    /    Derived here

[36] N. Yu, E. Chitambar, C. Guo and R. Duan, Tensor Rank of the Tripartite State W^(⊗n) (2010). Their two-copy result concerns the grouped product. Pages 637–642 give a real construction and a direct lower bound.

For interpolation see reference 24 on [page 296 (Chapter 13)](13-approximation.md). For a general tensor we may have no convenient path to try. Can we find a polynomial like the one on page 631 that rules out a proposed journey before we start?
