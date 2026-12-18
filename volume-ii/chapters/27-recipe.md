# Which errors can seven products correct?

## One wrong entry

Imagine a multiplication device that passes every test modulo 2. At the next digit we find a mistake. In the lower left output, the coefficient of ae is 2. It should be zero.

Can we repair just that entry by changing the next digits of the seven products?

![In the lower left output a single coefficient of two must be removed.](figures/fault27.svg)

Here a is the upper left entry of the first matrix and e is the upper left entry of the second. To isolate the mistake, set both to 1 and every other input to zero.

There are 84 coefficient digits available for repairs. There are only 64 positions to get right. It seems we have room to spare.

Keep the starting digits fixed at those of Strassen’s recipe. We shall see that the proposed mistake tells us something surprising about the device itself.

## An address for every test

Write the rows of the first matrix as (a, b) and (c, d). Write the rows of the second as (e, f) and (g, h). The output rows are (P, Q) and (R, S).

An address such as aeR asks how much of ae goes to R. Use one board for each output. A row selects a left entry and a column selects a right entry.

![Four boards show the eight unit coefficients of ordinary matrix multiplication.](figures/target27.svg)

We keep the right entries in the column order e, g, f, h of Chapter 23. The outputs follow the order P, R, Q, S. The left entries run a, b, c, d.

There are 4 × 4 × 4 = 64 addresses. Exactly eight should receive a 1. For instance, R = ce + dg. Its two occupied addresses are ceR and dgR.

A single input experiment with a = e = 1 and all other entries zero reads four addresses at once. Doing this for all sixteen input pairs checks the entire bilinear rule.

## Read one product as a box

Here is Strassen’s recipe from [page 356 (Chapter 17)](17-seven.md) with every minus sign replaced by a plus sign. At our starting precision they have the same meaning. The last column lists all destinations of each product.

![The seven products reduced modulo two, with the affected output positions.](figures/recipe27.svg)

Product 2 reads c + d on the left, e on the right and sends its answer to R and S. It reaches exactly four addresses.

> ceR,       ceS,       deR,       deS.

Imagine choosing one letter from each column of its row. Every possible choice contributes once. At an address reached by several products we add the contributions modulo 2.

For the next digit we must remember every possible coefficient, including those currently zero. Each product has three lists of four coefficients. Seven products therefore have 84 places where a digit can change.

## Change a single digit

Keep product 2 in view. Add 2a to its left reading. Its other two lists still select e and the destinations R and S. The change in the final answer is 2ae in R and 2ae in S.

![The change creates two marked positions, aeR and aeS, on different boards.](figures/pair27.svg)

Divide the change by 2 and read it modulo 2. We get a 1 at each marked address. Call this a move. A move is one column of the Jacobian described on [page 540 (Chapter 26)](26-lifting.md).

If we make several changes at once, terms involving two new digits carry a factor 4. They disappear modulo 4. The moves therefore add independently at this precision.

Two marks at the same address cancel. We can use this move to repair aeR, but it also changes aeS. Can we keep passing the unwanted mark along until it disappears?

## The first obstruction

In any move, one of the three lists supplies a single chosen letter. The other two lists keep their old letters. The number of marks is the product of their two lengths, counting only the letters present.

![Each move has either two or four marks. The number depends on which list changes.](figures/size27.svg)

Every row on page 543 has at least two lists containing two letters. At least one of those lists remains intact. Every move therefore makes an even number of marks.

Overlaps remove marks in pairs. Any sum of moves still has even weight, where weight means the number of marked addresses.

### The answer to the opening puzzle

A demand consisting of aeR alone cannot be met. In fact, no choice of second digits above this particular starting recipe can produce just that one error. The exact signed recipe gives one correct choice. Any other choice differs from it by a sum of moves.

If a device really does show the lone error, we should check our assumptions about its wiring or its starting digits.

## Two positions that never light

Try to mark bfR. One move can supply a missing letter in one list. The other two letters must already occur together in some row of the recipe.

![The rows containing b, f and R form three disjoint sets. The same is true of c, g and Q.](figures/silent27.svg)

No row supplies even two letters of bfR. The same inspection rules out cgQ. Neither position can ever be marked by a move.

This gives us a second kind of obstruction. A request for bfR and cgQ has even weight, yet it cannot be met.

### What remains to prove

Delete the two inaccessible addresses. We have 62 left. Can we make every even pattern on those 62?

We could reduce a board with 64 rows and 84 columns. Instead we shall build a way to light any two of the remaining addresses together. Then we can group any even request into pairs.

## Pass a mark along

Choose aeR as a home address. Call an address reached when we know how to mark just that address and home together. Home itself counts as reached because two marks there cancel.

We have already reached aeS. For a second move add 2e to the right reading of product 3. Its left reading is a, and its destinations are Q and S.

![The two moves share aeS. Adding them leaves only aeR and aeQ.](figures/pass27.svg)

The shared mark at aeS cancels. We have now reached aeQ.

A path need not correspond to a new physical wire. It is a list of coefficient changes that we make together. The intermediate marks disappear in the sum.

If we reach x and y separately, add their two constructions. The two home marks cancel. We can now mark x and y together, even if no individual move joins them.

## Give every move a number

We will need a compact way to check a long construction. Give each product twelve consecutive move numbers. Within each block use the following order.

![The offsets in every block follow a b c d, then e g f h, then P R Q S.](figures/key27.svg)

For product j add 12(j − 1) to the position in this list. Thus move 13 changes the coefficient of a in product 2. Move 29 changes the coefficient of e in product 3. Those are the two moves on page 547.

### Try move 61

Subtract 60. This is the first position of product 6. Replace its left reading by the single letter a for the purpose of computing the change. The right reading e + f and the sole destination S give aeS and afS.

We already have aeS, so afS is reached. By the same rule move 65 reaches ceS. Check it against the sixth row on page 543.

For a move we always use the original two unchanged lists. Products of corrections belong to a later digit.

## One new address at a time

A move with two marks can take us from a known address to a new one. A move with four marks can do the same job if three of them are already reached.

Suppose the four marks are x, y, z and w. We know how to pair each of x, y and z with home.

![Add three home pairs to a four-mark move. Each old mark occurs twice and home occurs three times.](figures/four27.svg)

Add all four constructions. The three known addresses cancel. Home occurs three times, leaving one copy. The result is precisely home paired with w.

### A rule for checking the next pages

Write down the addresses already reached. Expand the proposed move using page 543. Cross out its known addresses. When exactly one address remains, add that address to the list.

This argument uses parity twice. The old marks cancel in pairs, and the odd number of home marks leaves one behind.

## Watch four marks do the work

The first three rounds use only moves with two marks. Start with home. Each round may use everything reached in earlier rounds.

![The first three rounds grow the list from one address to ten.](figures/start27.svg)

| Round 1 | Round 2 | Round 3 |
| --- | --- | --- |
| 13 aeS | 29 aeQ | 15 ceR |
|  | 61 afS | 24 deS |
|  | 65 ceS | 31 afQ |
|  |  | 36 ahS |
|  |  | 63 cfS |

Look now at move 12. It changes the destination S in product 1. The two unchanged readings are a + d and e + h. Its four marks are

> aeS,       ahS,       deS,       dhS.

The first three have appeared. The fourth has not. By page 549 the move reaches dhS.

Notice how little of the large Jacobian we have had to hold in mind. For this step we needed one row of the recipe and three entries of our list.

These three pages give the entire construction. Each entry pairs a move number with the one new address it reaches. A reader can check any entry without repeating the search that found it.

## From ten addresses to thirty

Read each column downwards. Complete the entire fourth round before using its results in the fifth.

![Round four adds seven addresses, round five adds five, and round six adds eight.](figures/middle27.svg)

| Round 4 | Round 5 | Round 6 |
| --- | --- | --- |
| 12 dhS | 41 deP | 1 aeP |
| 16 deR | 46 dgR | 4 dhP |
| 25 ahQ | 49 ahP | 21 ceP |
| 48 dgS | 59 bhQ | 33 afP |
| 60 bhS | 84 bgS | 40 dgP |
| 64 dfS |  | 50 bhP |
| 68 chS |  | 73 agP |
|  |  | 77 beP |

For instance, move 84 acts on S in product 7. Its four marks are bgS, bhS, dgS and dhS. The last three arrived together in round four. That leaves bgS for round five.

Move 1 acts on a in product 1. It marks aeP, aeS, ahP and ahS. The last missing helper, ahP, arrived with move 49. Thus aeP enters in round six.

### Keep a running count

Starting with home, the first three rounds gave 1 + 1 + 3 + 5 = 10 addresses. The next three bring that number to 30. None of these addresses is bfR or cgQ.

## From thirty addresses to sixty-two

Three rounds remain. The same rule applies. All the helpers for each column are already present before that column starts.

![The last three rounds add ten, twelve and ten addresses.](figures/end27.svg)

| Round 7 | Round 8 | Round 9 |
| --- | --- | --- |
| 2 beS | 10 ahR | 18 cgR |
| 3 chP | 11 deQ | 19 cfR |
| 6 agS | 14 beR | 23 ceQ |
| 7 dfP | 20 chR | 26 bfQ |
| 37 agR | 28 dfQ | 27 cfQ |
| 44 dhR | 30 agQ | 34 afR |
| 52 dhQ | 43 dfR | 38 bgR |
| 53 beQ | 51 chQ | 47 dgQ |
| 69 cfP | 62 bfS | 54 bgQ |
| 74 bgP | 66 cgS | 58 bhR |
|  | 75 cgP |  |
|  | 79 bfP |  |

Try the last entry of round nine. Move 58 is the tenth position of product 5, so it changes the destination R. The two readings a + b and h give ahR and bhR. Move 10 supplied ahR in round eight.

We have reached 30 + 10 + 12 + 10 = 62 distinct addresses. The two exclusions on page 546 account for the entire remainder.

### How to use the list

For any requested address, look up the move that first reached it. Replace the other marks of that move by their earlier constructions. Each lookup goes back at least one round, so this process terminates. If the same move appears twice, omit both copies.

## A complete test for one digit

Let B be a requested binary change in the multiplication table. The starting recipe is the one on page 543. All 84 coefficient digits may vary independently.

![Two fixed zero positions and one parity test decide whether a request can be met.](figures/test27.svg)

A change is possible exactly when it is zero at bfR and cgQ and its total weight is even.

Necessity came from the sizes of the moves and the two missing addresses. For sufficiency, pair the requested marks in any order. The construction on pages 550–552 supplies a way to make each pair. Adding these constructions gives B.

### What the test measures

If we already have a proposed lift, subtract its table from the desired table, divide by the old modulus and reduce modulo 2. The result is the demand B. We can do this only if the tables already agree at the old precision.

This test applies at every binary step whose seven products have the same starting digits. The demand must be computed afresh at each step.

## Why the rank is 61

There are 62 usable addresses. Prescribe any bits at the 61 addresses away from home. The bit at home is then forced by even parity.

![Each nonhome address has a separate pair with home. Its own coordinate distinguishes it from every other pair.](figures/basis27.svg)

Our count depends on every entry in the nine rounds. The program check.py verifies the 61 moves, round by round, starting at aeR. That gives 62 addresses including home.

### Result 27.1    The rank of the first variation

The 61 home pairs are independent. To see this, look at a nonhome address. Exactly one pair contains it. If a sum of pairs vanishes, the coefficient of that particular pair must vanish too. Repeat for all 61.

The pairs also span the entire image by page 553. Thus the binary Jacobian has rank 61.

### A count of demands

There are eight times as many binary patterns on 64 addresses as there are attainable patterns. Each of the two fixed zeros costs a factor of two. Even parity costs one more.

This fraction describes the space of all demands. Errors produced by changing a copy of a correct recipe already satisfy special relations.

## Twenty-three free digits

Our Jacobian has 84 columns and rank 61. The kernel therefore has dimension 23. For every attainable demand the solutions form a translated copy of this kernel, just as on [page 531 (Chapter 26)](26-lifting.md).

> 2^(23) = 8,388,608.

These are choices of the next coefficient digits. Several choices may describe the very same multiplication rule.

![Two scaling freedoms per product account for fourteen of the twenty-three independent directions.](figures/free27.svg)

Here a, b and c denote the three whole lists of a product. To see one freedom, add a to the first correction and b to the second. The output change acquires two copies of a ⊗ b ⊗ c, which cancel modulo 2. We may also pair the first list with the third.

These two changes are independent because one changes the second list and the other changes the third. Different products use separate coefficients. This accounts for fourteen independent directions.

There are nine more dimensions to explain. Before asking where they come from, let us actually lift the recipe.

## Where the minus signs went

Start with the printed plus signs on page 543 and use the ordinary integer 1 for every active coefficient. Now compute modulo 4. Terms that cancelled modulo 2 can leave a 2 behind.

![Twelve addresses occur twice in the unsigned recipe. The eight correct addresses occur once.](figures/error27.svg)

For example, aeS occurs in products 1 and 6. In the signed recipe product 6 reads c − a on the left. That minus sign is invisible modulo 2. Modulo 4 it turns the unwanted sum 1 + 1 into 1 − 1.

The twelve errors avoid both forbidden positions and their number is even. The test guarantees a correction before we choose any signs.

### A known route

We have the luxury of knowing the signed formula already. Its signs will give one particular solution of the correction system. Once we have that solution, any of the kernel changes on page 555 may be added.

## Six moves repair twelve errors

To turn 1 into −1 modulo 4, add 2. Find every negative coefficient in the three lists of the original recipe on [page 356 (Chapter 17)](17-seven.md).

![Six sign changes in the left, right and output lists. Each row shows the two addresses toggled by the move.](figures/signs27.svg)

Each row changes two addresses. Together the rows cover the twelve errors on page 556 exactly once.

The resulting coefficients are still written using nonnegative digits. A 3 in one of those positions represents −1 modulo 4. At the next level, 7 represents −1 modulo 8. Continuing with all higher binary digits equal to 1 gives the signed formula as a path.

### A distinction about precision

We have exhibited one path that continues forever. The number on page 555 counts choices at one step. To know how many of those choices continue, we must examine more than the rank at the starting point.

## Workshop    /    Follow the marks

### 1    A product with four destinations?

A student reads product 1 and counts four input pairs. How many output addresses does the product reach? How many marks does move 10 make? List them.

### 2    Two tests

For each request decide whether it can be met. The first asks for aeR, aeS and afS. The second asks for aeR and cgQ. The third asks for afS and ceS. Give explicit moves for the third request.

### 3    Reach a fourth corner

Use only moves 12, 13, 24, 36, 61 and 65 to pair dhS with home. Check the cancellations directly.

### 4    The smallest possible change

Can one move mark aeR and aeQ together? Prove your answer and give a shortest construction for this pair.

## Workshop    /    Count the choices

### 5    Forget one reading

Suppose the observer records all the changes except aeR. How many different records are possible? How would the observer recover the missing bit for an attainable request?

### 6    Lock one coefficient

Forbid move 1. Must the rank drop? Use the first product’s scaling freedom to express move 1 as a sum of other moves. Count the remaining choices for any attainable demand.

### 7    A single damaged sign

Starting with the signed recipe, change the right reading of product 4 from g − e to g + e. Which two output coefficients change, and by how much? Give a repair modulo 4. Does adding the same amount once also repair the integer formula?

### 8    What changes at three?

Use the signed formula modulo 3. Show that bfR and cgQ still cannot change at the next digit. Find a move whose entries have nonzero sum modulo 3. Which part of our binary argument has failed?

## Worked solutions    /    1 through 4

### 1    A product with four destinations?

Product 1 has two destinations for each of four input pairs, so it reaches eight addresses. Move 10 selects only R. It marks aeR, ahR, deR and dhR.

### 2    Two tests

The first request has odd weight. The second contains an inaccessible address. The third passes both tests. Move 61 marks aeS and afS. Move 65 marks aeS and ceS. The two copies of aeS cancel.

### 3    Reach a fourth corner

Move 12 supplies aeS, ahS, deS and dhS. Move 24 cancels deS and adds ceS. Move 36 cancels ahS and adds afS. We still have aeS, ceS, afS and dhS.

The two extra marks ceS and afS require attention. Move 61 removes afS and aeS. Use move 65 to replace ceS by aeS. Move 13 then replaces aeS by aeR. Only home and dhS remain.

### 4    The smallest possible change

A move covering exactly aeR and aeQ must keep the destination pair R, Q together. No row on page 543 has that pair. A change to an output list selects just one destination. Thus one move cannot work. Moves 13 and 29 suffice.

## Worked solutions    /    5 through 8

### 5    Forget one reading

There are 61 freely chosen bits and two fixed zeros among the recorded positions. The number of records is 2^(61). The missing bit is 1 exactly when the recorded weight is odd. The number of possible records is unchanged.

### 6    Lock one coefficient

In product 1 the left list is supported on a and d. The right list is supported on e and h. The scaling change therefore uses moves 1, 4, 5 and 8. Their sum is zero, so 4, 5 and 8 together replace move 1. The rank stays 61. There are 83 − 61 = 22 free digits, giving 2^(22) choices.

### 7    A single damaged sign

Product 4 sends d(g − e) to P and R. Both deP and deR increase by 2. Adding 2 to the coefficient of e again repairs the recipe modulo 4. Over the integers this gives a coefficient of 3 where we wanted −1. Subtracting 2 from the damaged coefficient repairs it exactly.

### 8    What changes at three?

The two inaccessible addresses were excluded by missing letters. Changing signs never supplies a missing letter. But move 29 keeps the reading a and the two positive destinations Q and S. Its two entries sum to 2, nonzero modulo 3. Cancellation in pairs no longer gives our binary condition. We have not determined the rank at 3 by this argument.

## What if a minus sign can be heard?

Return to the signed recipe of Chapter 17. To try the test at three, put these weights on the three lists in the orders a,b,c,d and e,g,f,h and P,R,Q,S.

> (1,−1,1,−1)     (1,1,−1,−1)     (−1,1,−1,1)

Multiply the three weights at each address. Our old parity test has acquired signs. To see why, take the dot product of each factor of a product with its own list. For instance a + d receives 1 − 1 = 0.

![At least two factors of every product pair to zero.](figures/signs27test.svg)

| Product | Left | Right | Output |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 |
| 3 | 1 | 0 | 0 |
| 4 | −1 | 0 | 0 |
| 5 | 0 | −1 | 0 |
| 6 | 0 | 0 | 1 |
| 7 | 0 | 0 | −1 |

Change just one factor. At least one untouched zero remains in the product of the three readings. The weighted sum therefore kills every derivative column, even before reduction.

Two other tests read bfR and cgQ. At aeR neither of these sees anything, while the signed test reads one. The three independent tests leave at most 61 directions.


## Can the rank fall at some other prime?

### Result 27.2    The signed recipe

The 64 by 84 derivative has rank 61 over every field. All its nonzero integer Smith factors are one.

Lay out the growth tables on pages 550–552. Begin at aeR. Each time a new address arrived we used a column touching that address and no later one. Restore the signs. Every occupied position in a derivative column is a product of two signed units. The occupied positions are exactly the old ones.

Omit the home row. Keep each arriving row and the column that brought it. Read the resulting square from the bottom. There are only zeros below the diagonal, and on it each entry is one or minus one. We have found a minor of order 61 with determinant of absolute value one. This meets the ceiling and settles the Smith factors.

### A repair by hand

Suppose the demand passes all three tests. Clear the last row by its column, then the preceding row, all the way home. Nothing can be left except a possible discrepancy at aeR. Its weight is one. Since the weighted test still reads zero, that discrepancy vanishes too.

Even over a composite modulus we divided only by units. Over the field of three elements a successful demand has 3^(23) answers, one for each choice on the unused columns. We have repaired one digit. Which of those answers will permit another?

This is a project argument, unrefereed. The tables give the certificate independently of a numerical rank calculation.

## A change shared by several products

Write the two input matrices as X and Y. Insert an invertible matrix G between them and give the seven products the inputs XG and G^(-1)Y. The result is still XY.

For example, add twice the first column of X to its second column. At the same time subtract twice the second row of Y from its first row. Write the original columns as u, v and the original rows as s, t.

> u(s − 2t) + (v + 2u)t = us + vt.

The two extra pieces cancel. Modulo 2 the inputs look unchanged. At the next digit several readings change together. The identity holds over the integers, so these changes come with a continuation to every precision.

We have seen how to count motions that work for one digit. Which motions arise from identities that keep working?

### Notes and sources    /    Project argument, unrefereed

[27] V. Strassen, Gaussian Elimination Is Not Optimal. We use the ordering of the seven products on [page 356 (Chapter 17)](17-seven.md).

[33] Charlotte Vermeylen, Tensor Methods: Fast Matrix Multiplication and Rank Adaptation, p. 80. Compare the Jacobian rank discussion there with the direct binary construction in this chapter.
