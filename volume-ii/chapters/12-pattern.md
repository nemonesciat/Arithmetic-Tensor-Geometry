# The price of a prescribed pattern

## Five lights in the dark

Three people each turn a dial to a number from 1 to 5. A lamp should light when all three choose the same number. It must stay dark even when two agree and the third misses by just one.

![Five layers indexed by the third dial. In layer k only row k and column k meet at a lit cell.](figures/layers12.svg)

Each little board fixes the third dial at the indicated value k. Read the first dial down the rows and the second across the columns, starting at the top left. Try finding (2,2,3). On the third board the light lies one step below and one step to the right of that address.

There are five ones to produce. There are also 120 zeros to protect.

### A change in the rules

On page 234 we could choose whichever nonzero table gave us a short length. Here the table is settled before we begin. Our freedom lies in how we build it.

Can a single component help with several lights without spoiling the darkness between them?

## One component

Give each dial a list of five numbers. Call the lists a, b and c. Each dial selects one number from its own list. Multiply the three selected numbers to obtain the response.

> P(i,j,k) = a(i) b(j) c(k).

![The selected entries 2, minus 3 and 1 give a response of minus 6.](figures/dials12.svg)

This is the entry rule for a pure tensor a ⊗ b ⊗ c. We allow rational numbers, including negatives and fractions. The intermediate responses are scores. Only the final sum has to be a zero or a one.

Suppose this component contributes at (2,2,2) and (4,4,4). All six selected numbers are nonzero. Recombine them. At (2,4,2) the product is still nonzero. So it is at every one of the eight addresses made from 2 and 4.

### What could rescue the design?

A second component could give a score of the opposite sign where the first went wrong. It would be premature to charge one component for each light.

## Five pieces suffice

Write e₁ for the list (1,0,0,0,0). Move the 1 along to obtain e₂ through e₅. In a component using e₃ on all three dials, any choice other than 3 turns the product to zero.

![A unit list on each dial selects just the triple 3,3,3.](figures/single12.svg)

Build one such component for each number and add them. Call the required array D. Write F(t) for the component using the t-th unit list on every dial. Then

> D = F(1) + F(2) + F(3) + F(4) + F(5).

At a matching triple exactly one term contributes 1. Everywhere else every term vanishes. This checks all 125 entries at once.

### Which price are we paying?

The tensor rank of D is the smallest number of pure tensors whose sum equals D. We have proved rank(D) ≤ 5. List entries may be as large as we please. We charge one for each component, regardless of its length or the effort to evaluate it.

A four-piece design can use every trick allowed on page 254. How do we rule them all out at once?

## Ask five questions

Hold the second and third dials fixed at 3. Turn the first through all five settings. The answers, in order, are 0, 0, 1, 0, 0. We have read a whole column of the array.

Repeat for each matching pair. Write 11 for (1,1), 22 for (2,2), and so on. Arrange the five columns in order.

![The five matching pairs select the five columns of the identity matrix.](figures/probes12.svg)

The columns are independent. If a weighted sum of them is zero, its first entry tells us the first weight is zero. Each remaining entry gives the same verdict for its own weight.

Give each of the 25 pairs its own column. Turning two indices into one column label is the flattening from Volume I. The five chosen here already span the entire five-dimensional space of possible response lists.

What does the same test read from a single component?

## The limit of four

Fix any pair (j,k). A component answers with the list

> b(j) c(k) a.

Moving the two dials can stretch a, reverse it or erase it. Every answer still lies on the line spanned by a, provided a is nonzero.

![Three different pairs produce multiples of one list, including the zero list.](figures/line12.svg)

With four components, every answer is a combination of four fixed first lists. Even if we could choose the four weights freely for each question, their span would have dimension at most four.

Page 256 requires five independent answers. Four components cannot supply them. Together with the construction on page 255 this gives

> rank(D) = 5.

### Where did the cancellation go?

It was allowed throughout. Any two contributions may cancel in any coordinate. Their sum stays inside the same span. That is the feature of addition on which the proof rests.

## A surprise with two dials

Take just two dials, each with settings 1 and 2. We want the two-by-two identity matrix. One solution puts a single 1 in each diagonal position using two separate pieces.

Here is a second solution. Both pieces touch the upper right corner.

![Two pure matrices with opposite entries in the upper right add to the identity.](figures/two12.svg)

The first table is the column (1,0) times the row (1,1). The second is the column (-1,1) times the row (0,1). At the upper right we get 1 + (-1) = 0.

Two independent columns force a cost of at least two. Both designs reach it. In fact replacing the two upper right entries by t and -t works for any rational t. Check that each table still has rank one.

### Back to three dials

Could the five-piece solution on page 255 hide a similar freedom? Perhaps the pieces spread out across the boards and cancel so neatly that we never see the overlap.

## Keep the boards intact

This time hold just the third dial fixed. Each answer is a whole five-by-five matrix, called a slice. The target slices are the five boards on page 253. Denote them by E₁ through E₅.

A single component supplies the same board B at every setting k, multiplied by c(k). The entry of B in row i and column j is a(i)b(j). Here is a smaller example with a two-by-two board and three settings for the third dial.

![Three slices of one component are the same outer product scaled by 1, zero and minus 1.](figures/slices12.svg)

Suppose we have an exact solution with five components. Its five boards must span all five target slices. Those slices are independent since each has a 1 where all the others vanish.

The span of our five boards therefore has dimension at least five and at most five. It contains the entire space of diagonal matrices, which already has dimension five.

The two spaces must coincide. In particular, every component board is itself diagonal. No off-diagonal entry is available for cancellation.

## A diagonal board of rank one

There is one more restriction. Each board is an outer product. Could it occupy two different diagonal cells?

Suppose cells (2,2) and (4,4) are both nonzero. Then a(2), a(4), b(2) and b(4) are all nonzero. The two crossed cells are forced to be nonzero too.

![The two chosen diagonal cells force both crossed cells in their rectangle.](figures/cross12.svg)

This contradicts diagonality. Each of the five boards occupies at most one cell. None can be zero, since the five boards span a space of dimension five. No two can occupy the same cell for the same reason.

### The third list is forced

Consider the unique board occupying (3,3). If its entry there is u, then its third list must give 0, 0, 1/u, 0, 0. No other board can correct that entry at any setting.

The whole component is exactly e₃ ⊗ e₃ ⊗ e₃. The argument applies to every label.

## What freedom remains?

Every shortest decomposition has precisely the five pure tensors on page 255, in some order. We can still write the same pure tensor with different lists.

![Three rescalings by 2, minus 3 and minus one sixth keep the product equal to one.](figures/scale12.svg)

For example, put 2, -3 and -1/6 at the third positions of the three lists and zeros elsewhere. Their product at (3,3,3) is 1. Moving a factor between lists changes their individual lengths while preserving the entire component.

This is uniqueness up to permutation and rescaling. The proof also explains why a nonzero outer product supported at just (3,3) forces both of its lists to vanish away from 3. Any extra nonzero entry would meet a nonzero partner at 3.

### A limit on the conclusion

Allow six components and we can split the first term in two. Replace its first list e₁ by e₁ + e₂ in one copy and by -e₂ in the other. Keep the other lists unchanged. The unwanted response at (2,1,1) cancels exactly.

The word “shortest” here refers only to the number of pieces.

## Reading a device backwards

Suppose a pair of sensors has applied unknown invertible changes of coordinates to the first two dials. The third dial is untouched. Here are the two slices of a device with two settings.

![Two observed slices, one with identical rows and one with opposite rows.](figures/sensors12.svg)

The first board factors as the column (1,1) times the row (2,1). The second is the column (1,-1) times the row (1,3). We can recover the directions directly. Pick any nonzero column and any nonzero row of each board.

The recovered columns are independent, as are the two rows. Thus the device really can be obtained by invertible changes from the two-label diagonal pattern.

Could a different two-piece explanation fit the data? Undo the two changes in that explanation. Invertible maps take nonzero pure products to nonzero pure products, acting on their lists separately. We would have another decomposition of the original diagonal pattern.

The proof on page 260 works for two labels as well. It leaves exactly the same freedom to reorder and rescale. This is a small example of recovering hidden factors from measurements.

## Two rounds, one address

Return to five settings. Play twice. A player who chose 2 in the first round and 4 in the second now holds the address (2,4). Each of the three players holds one such address.

![The sequence 2 then 4 becomes a single address in a square of 25 choices.](figures/address12.svg)

Multiply the two rounds' scores. To score 1 the three first choices must agree, and the three second choices must agree. In other words, the three addresses must be identical.

This is the tensor square of D with the two slots belonging to each player grouped together. We allow a component to use an arbitrary list of 25 numbers for each player. Its score still multiplies the three selected numbers.

Even with this extra freedom the problem is the same diagonal problem with 25 labels. It costs exactly 25 components. Give each address its own term to attain the bound. Ask the 25 matching questions to prove it.

## No discount for repetition

With n rounds a player holds a word of length n. Each letter has five choices. Grouping by player again produces a diagonal tensor, this time with 5^n labels.

![The number of addresses and exact rank coincide for one, two and three rounds.](figures/orders12.svg)

### Result 12.1    The exact cost of repeated copies

Write d(n) for this grouped tensor rank. Every word needs its own independent answer, so

> d(n) = 5^n          d(n)^(1/n) = 5.

The argument on page 259 works for any number of labels. Even the optimal components are forced, one for each word.

### Two uses of repetition

In Chapter 11 the price was the length of a shortest nonzero lattice tensor. Here it is the number of pure pieces needed to reproduce a particular array. Taking roots lets us ask about the long run in both problems. It gives no reason for the answers to agree.

For this pattern the price per round is already settled in the first round. Should we expect the matching-question test to settle every pattern?

## Light exactly one switch

Give each player two settings, labeled 1 and 2. Call setting 2 “on.” Light the lamp precisely when one player is on. Call this new tensor W.

![At third setting 1 the off-diagonal cells are lit. At third setting 2 only the upper left cell is lit.](figures/switch12.svg)

Read the first board A. The third player is off, so the first two players must disagree. On the second board B the third player is on, so the others must both be off.

The three lit triples are (2,1,1), (1,2,1) and (1,1,2). A unit product for each gives rank at most three.

Try the questions from page 256. Fix the last two dials at (1,1) and then at (1,2). The replies are (0,1) and (1,0). Two components are necessary.

No more such questions can force a third independent reply. There are only two entries in a reply, whichever player we leave free. Is there a two-piece solution?

## A plane with only one useful line

Suppose two components suffice. Their two boards must span A and B. Since A and B are independent, the boards must themselves lie in the plane of combinations xA + yB.

![The combination has rows y,x and x,0. In the coefficient plane only the vertical line x equals zero survives the determinant test.](figures/plane12.svg)

Compute the determinant of the board on the left.

> y · 0 - x · x = -x².

An outer product has proportional columns or a zero column. Its determinant must vanish. Thus x = 0. Every nonzero outer product in the plane is a multiple of B.

Two boards chosen from that single line can never span the plane. Our proposed solution is impossible. We have proved

> rank(W) = 3.

The diagonal puzzle had enough rank-one boards to form a basis of its slice space. Here we found just one direction. That difference was invisible when we counted independent replies.

## Change the arithmetic

So far we have allowed rational entries. Would our proofs survive if every calculation took place modulo 2?

In this arithmetic 1 + 1 = 0. Two identical contributions erase each other. A proof based on positive scores would be in trouble.

![A comparison of the nonzero squares and their negatives for the two possible residues.](figures/mod12.svg)

The matching questions for D still return unit lists. Independence survives, and the five obvious components still work. For W the determinant on page 266 becomes x². Its only zero is still x = 0. The obstruction survives too.

### What was actually used?

We used linear combinations, dimensions, and the fact that a product of nonzero numbers cannot vanish. The arguments proving the two ranks work over every field. Individual examples involving division by 2 need not make sense in each one.

This is a statement about these particular arrays. In general, before asking for tensor rank, specify the field of allowed coefficients.

## A distinction we can measure

Imagine looking at a five-lamp device whose scores are only approximately right. From page 256 we can still extract a square table of five replies. Suppose each entry differs from its target by less than 1/5 in ordinary absolute value.

Could those columns be dependent? Suppose a nonzero list of weights makes their weighted sum zero. Divide all weights by the largest absolute weight. Now none exceeds 1 in absolute value, and some weight has absolute value 1.

![In the decisive row five errors, each strictly smaller than one fifth, cannot cancel a contribution of size one.](figures/budget12.svg)

Look in the row with that same index. The ideal identity matrix contributes exactly the chosen weight. The five weighted errors together have absolute value less than 1 by the triangle inequality. They cannot cancel it.

So even this imperfect device requires at least five pieces. Only 25 entries had to be checked.

What about W? Our proof demanded that certain determinants vanish exactly. How much of it survives a tiny error?

## The five-lamp workshop

### 1    A false positive

A pure component gives nonzero scores at (1,1,1), (3,3,3) and (5,5,5). How many addresses are forced to be nonzero? How many of these are dark in D? Can your lower bound be attained?

### 2    Fewer questions

A device is tested only at the five lit triples. Find a one-piece device that passes. Now suppose all 25 entries on page 256 are tested. Can a device of rank five pass and still give a wrong answer elsewhere?

### 3    A weighted diagonal

Replace the five target ones by 2, -1, 0, 7 and 3 in that order. Find the exact rational rank. Reduce every entry modulo 2 and find the new rank. Explain where the proof changes.

### 4    An obscured sensor

The first slice has rows (3,6) and (1,2). The second has rows (2,-2) and (4,-4). Recover two pure components and prove one cannot suffice.

## Test the proof

### 5    Repeat and regroup

Use the weighted diagonal in problem 3 over the rationals. Play three rounds, grouping the slots by player. How many addresses are possible? How many produce nonzero matching scores? Determine the grouped rank.

### 6    A second line

In the three-switch puzzle change the lower right entry of B from 0 to 1. The new board is the identity I. Over the rationals, find two independent rank-one boards in the span of A and I. Use them to reconstruct both slices. What changes modulo 2?

### 7    The missing endpoint

On page 268 can “less than 1/5” be replaced by “at most 1/5” in the independence argument? Subtract 1/5 from every entry of the five-by-five identity matrix. What happens when you add the columns?

### 8    Design a test

You can inspect only nine entries of a three-label device. You wish to certify that its rank is at least three if it gives the ideal answers. Choose your entries. Can your test also certify that the entire device is correct if you are promised rank three? Give evidence.

## Worked solutions    /    1 through 4

### 1    A false positive

Each list is nonzero at 1, 3 and 5. Taking all combinations forces 3³ = 27 nonzero scores. Only three are wanted, leaving 24 false positives. Use (1,0,1,0,1) on every dial to attain the bound.

### 2    Fewer questions

Three lists of all ones give a constant score of 1. For the stronger test start with D. In its first component replace the second list e₁ by e₁ + e₂. This adds just the triple (1,2,1). The last two indices there differ, so none of the tested entries changes. The five independent replies prove the modified device still has rank five.

### 3    A weighted diagonal

Over the rationals four diagonal weights survive. Absorb each into one list of its own term. Four independent nonzero replies force rank four. Modulo 2 the first weight also vanishes. The same proof gives rank three. The target itself changed under reduction.

### 4    An obscured sensor

Use first lists (3,1) and (2,4), second lists (1,2) and (1,-1), and third lists (1,0) and (0,1), respectively. Each component fills one slice. The slices are independent, since their first rows are nonproportional. One component would make both slices multiples of a single board.

## Worked solutions    /    5 through 8

### 5    Repeat and regroup

There are 5³ = 125 addresses. Each letter must avoid 3 to contribute a nonzero weight. That leaves 4³ = 64 independent nonzero replies. One weighted component per surviving address proves rank 64.

### 6    A second line

Take P = I + A and Q = I - A. Both have proportional rows and rank one. Recover A as (P - Q)/2 and I as (P + Q)/2. Use third lists (1/2,1/2) for P and (-1/2,1/2) for Q. Modulo 2 the determinant y² - x² of xA + yI vanishes only for y = x. One line cannot span the plane. Rank three suffices since A = (I + A) + I in this field and I splits into two unit boards.

### 7    The missing endpoint

In every row the sum is 1 - 5/5 = 0. The five columns add to zero. This defeats the independence test at equality. It says nothing by itself about the other entries of the tensor.

### 8    Design a test

Read all triples (i,j,j) for i and j from 1 to 3. The identity matrix certifies rank at least three. The modification in solution 2 works with three labels too. This test misses the wrong score at (1,2,1) even under the rank promise.

## How close can two pieces come?

Take the two settings of page 265. Start with the list (1,t) on each dial. Its pure tensor gives a score of 1 when nobody is on, t when one is on, t² when two are on and t³ when all three are on.

Subtract the unit product at (1,1,1). Divide the result by a nonzero t. Both operations together leave a sum of just two pure terms, since a scalar can be absorbed into one list.

![By number of switches on, the new scores are zero, one, t and t squared. The two errors shrink as t tends to zero.](figures/near12.svg)

Set t = 1/100. Then try 1/10000. Every wrong score can be made as small as we wish in ordinary absolute value. Yet page 266 proves that no pair of terms ever gives the exact answer.

Where is the cost hiding? Look at the two individual contributions at (1,1,1) before they cancel.

### Notes and sources    /    Classical

[21] T. G. Kolda and B. W. Bader, Tensor Decompositions and Applications (2009), Section 3. The diagonal example gives an elementary special case of uniqueness under Kruskal's criterion.

[22] V. de Silva and L.-H. Lim, Tensor Rank and the Ill-Posedness of the Best Low-Rank Approximation Problem (2008), Proposition 4.6. Compare the three-term example with W on page 265.
