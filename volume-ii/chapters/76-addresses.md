# Where did the length go?

## Five drawers

Give the five visitors a drawer apiece. Write the coefficients of their old relation on five slips. Close two drawers. Can we still see the whole relation?

![The coefficients of the two checks in address order.](figures/ledger76x1.svg)

| Check | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| Before | 1 | 1 | 0 | 0 | −2 |
| After | 1 | −1 | −1 | 1 | 0 |

Before the turn close C and D. After the turn we can close E for free. We must pay something for closing a second drawer.

Suppose the allowance for error is a quarter of the squared length. How many drawers can we now close in each case?

Hold on to the signs. We shall need them when we put the slips back.

## What goes missing

Cover a set of entries and invite a friend to fill the remaining places however she likes. In the covered places we must put zeros. Write x for the old list and y for the new.

> ‖x − y‖² = sum outside of x_i² + sum inside of (x_i − y_i)².

The second sum can be brought to zero. The first is beyond our friend’s reach. This little Pythagorean calculation settles the best choice once we know which drawers to open.

![Before the turn one heavy slip and either light slip retain five sixths. After the turn three slips retain three quarters.](figures/slips76.svg)

Before the turn two open drawers suffice. One would hold at most four sixths. After the turn we need three. That shorter arrow of [page 1422 (Chapter 75)](75-conservation.md) has become more expensive to keep.

## Buy the largest first

For a nonzero real list x call the share at i

> p_i = x_i² / ‖x‖².

Write N(x,ε) for the fewest coordinates needed to leave squared error at most ε‖x‖². Throughout take 0 < ε < 1 unless we specify an endpoint.

### Result 76.1    The best shelf

Sort the shares in decreasing order. Stop as soon as their sum reaches 1 − ε. The number taken is N(x,ε).

Indeed, if a retained share is smaller than an omitted one, exchange them. At fixed count this increases the retained sum. Sorting a finite list this way gives a best choice. Ties may offer several best shelves.

We have answered a question about real vectors by sorting a list of positive numbers after dropping zeros. How will the list behave when we double the experiment?

## Two letters on each drawer

Repeat the first relation twice. A drawer now has two letters. The score at AE is −2. At EE the score is four. Only A, B and E in either position give a nonzero entry.

![Squared scores of the nine occupied addresses. The total is thirty-six.](figures/ledger76x4.svg)

| First letter | A | B | E |
| --- | --- | --- | --- |
| A | 1 | 1 | 4 |
| B | 1 | 1 | 4 |
| E | 4 | 4 | 16 |

One drawer gives sixteen. We need twenty-seven. Two more give eight between them. A third additional drawer brings us to twenty-eight. Four of the twenty-five drawers suffice.

For the turned relation sixteen drawers carry a unit each. To keep three quarters we need twelve. But a moment ago three drawers sufficed for one copy. Why did three times three fail?

## Two promises made separately

Keeping three of four unit entries in each copy keeps nine of sixteen together. Each promise was met. Their joint promise was smaller than we intended.

![A four by four board with a three by three retained corner beside twelve retained entries in three complete rows.](figures/tiles76.svg)

More generally, the squared length of a tensor product is the product of the squared lengths. Expand the two sums and pair every entry of one with every entry of the other. The same calculation works on any rectangle of retained addresses.

> Joint retained share = (1 − ε₁)(1 − ε₂)

when the two actual losses are ε₁ and ε₂. Repeat the same small positive loss sufficiently often and almost nothing survives.

What would happen if we waited until all copies arrived before choosing the drawers?

## A very poor place to start

For n copies of the old relation the largest share is (2/3)^n. Every shelf holding at least three quarters therefore needs at least

> (3/4)(3/2)^n

drawers. Even our favorite drawer disappears into the crowd. At the other end we can keep all 3^n occupied drawers.

![Whole drawer bounds for three quarters of the old squared length.](figures/ledger76x6.svg)

| Copies | At least | At most |
| --- | --- | --- |
| 2 | 2 | 9 |
| 4 | 4 | 81 |
| 8 | 20 | 6561 |

We are a long way from an answer. Look again at the nine entries on [page 1426 (Chapter 76)](76-addresses.md). We had nine addresses to sort but only three different prices. What decided the price of a drawer?

Count its letters E. We can forget the order long enough to do the arithmetic.

## Two envelopes for the same shelf

Give a clerk both sets of slips from the beginning of the chapter. Seal them separately. Let the clerk choose three drawers before learning which envelope will arrive. Can we promise to lose at most a quarter either way?

To protect the first list we need E. Without it we lose four of six. We need one of A and B too. Open the second envelope. Its four occupied positions have equal shares. To keep three quarters we must have chosen three of those four.

![A third drawer cannot cover both lists at a quarter loss.](figures/trial1417.svg)

| Drawers | Before, kept | After, kept |
| --- | --- | --- |
| A B E | 6 of 6 | 2 of 4 |
| A B C | 2 of 6 | 3 of 4 |
| A B C E | 6 of 6 | 3 of 4 |

The first row keeps all six units in the first envelope. In the second it keeps only half. The first two rows each illustrate a failure. The argument above them rules out every arrangement of three. Four suffice.

Give the clerk one extra bit in advance, indicating which envelope is coming. We can meet the same allowance with at most three drawers. Would sending that bit be worth the trouble for one letter? What if the same envelope supplies a thousand visits?

## Workshop    /    Keeping a check

### 1    A different allowance

Find the least counts for both original relations when the permitted squared loss is one third. What happens just below that allowance?

### 2    Remember the sign

Keep A and E in the first relation. Replace the retained score at E by its absolute value. Find the new squared error relative to the original squared length.

### 3    The last tie

How many best shelves of four occupied addresses are there for the first relation repeated twice? Name one.

### 4    A fraction of a length

A reader asks for error in length at most one quarter of the original length, meaning ‖x − y‖ ≤ ‖x‖/4. Repeat the opening question.

## Workshop    /    Packing copies

### 5    One more visitor

For the turned relation repeated three times give the exact count at loss one quarter. Compare with keeping the three favorite positions independently each time.

### 6    Four copies

For the old relation repeated four times, find the first two groups of equal largest squared scores. Do they carry three quarters? Finish the count.

### 7    No solution printed    /    An exchange with a price

Suppose each address has its own positive integer storage cost. Find three addresses for which taking the largest share per unit price first fails at a fixed budget.

### 8    Investigation    /    A rectangle

For two copies with unequal positive shares, when can the best shelf be chosen as a rectangle? Try three shares on each side. Record the first count for which no rectangle can work.

## Worked solutions    /    Keeping a check

### 1    A different allowance

Before the turn E supplies two thirds. Afterwards two drawers supply only half and three supply three quarters. The counts are one and three. Just below the allowance they become two and three.

### 2    Remember the sign

We lose one unit at B. Changing −2 to 2 adds sixteen to the squared error. The relative loss is 17/6. A table of squared shares tells us where to look. It cannot restore the sign.

### 3    The last tie

Keep EE and any three of AE, BE, EA, EB. There are four choices of the omitted pair of letters. Each shelf retains 28/36. The best three drawers give only 24/36.

### 4    A fraction of a length

Squaring gives allowance 1/16. Even the smallest occupied shares, 1/6 and 1/4, exceed it. We must keep all three and all four occupied drawers respectively.

## Worked solutions    /    Packing copies

### 5    One more visitor

There are 64 equal shares. We need 48 of them. Keeping three positions on each visit gives only 27. The resulting error fraction is 37/64. To keep 48 we may allow all positions on the first two visits and three on the last.

### 6    Four copies

The total squared length is 6⁴ = 1296. The target is 972. The one address EEEE gives 256. With exactly three letters E there are four choices of the exceptional place and two choices of its letter. Each such address gives 64.

The subtotal is 768. With two letters E there are six choices of their positions and four ways of filling the other two. Each contributes sixteen. We need thirteen of the twenty-four since twelve give 192 and the shortage is 204.

The least count is 1 + 8 + 13 = 22. The last four units beyond the target come from the indivisibility of a drawer. We could not buy three quarters of the final entry.

## What we counted

A tensor power of a known list can be specified by the list and a repetition count. We have done something much more restrictive. We promised to put back a vector supported on the addresses we kept.

If the receiver knows the old relation, writing “take four copies” is a perfectly good instruction. If the receiver must open actual drawers and read scores there, twenty-two drawers may be necessary. Both answers belong in our account.

### Notes and sources    /    Classical

The original check equations are on [page 1289 (Chapter 66)](66-fifth.md). The optimality argument is the coordinate form of orthogonal projection followed by a finite exchange. Storage of addresses, precision of scores and the cost of reconstruction have yet to enter.

The heaviest drawer is easy to find. Is it anywhere near the drawers that carry most of the weight together?
