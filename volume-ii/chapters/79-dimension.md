# The dimension we actually need

## A shelf of eight places

Take the two scores √3 and one. Four copies give sixteen addresses. Can we keep nine tenths of the squared length on a shelf with eight places?

![Four copies sorted by number h of the smaller letter.](figures/ledger79x1.svg)

| h | Addresses | Square each | Running weight |
| --- | --- | --- | --- |
| 0 | 1 | 81 | 81 |
| 1 | 4 | 27 | 189 |
| 2 | 6 | 9 | 243 |
| 3 | 4 | 3 | 255 |
| 4 | 1 | 1 | 256 |

We need at least 231 units out of 256. The first five addresses give 189. Three more bring us to 216. We are short. Five more after the first five give 234 and suffice.

A shelf whose address takes three bits can hold eight places. Our ten entries require four address bits. We have discarded six entries and saved no whole address bit.

## Stop in the middle of a layer

At n visits the layer with h small letters has C(n,h) entries of squared score 3^(n−h). We know their order of preference. Use a running shortage R. To keep 99 percent, start with 99 · 4^n and price every entry at one hundred times its square.

If a whole layer is insufficient, deduct its price and go on. Otherwise divide R by the price of one entry and round up. Stop.

![The last selected layer divides into a retained prefix and a discarded remainder. All earlier layers are full.](figures/last79.svg)

We need only one binomial coefficient at a time. [Page 1438 (Chapter 77)](77-crowd.md) gives the next by multiplication and exact division. The largest integers grow in number of digits. We have avoided a list of 2^n separate scores.

## What a hundred visits buy

Keep 99 percent throughout. The last column is the smallest number of binary digits that can name any one retained position in a compact list. A list of length one needs none.

![Exact stopping layers and binary address widths. Counts on the last two lines are rounded.](figures/ledger79x3.svg)

| Visits | Last h | Entries kept | Bits |
| --- | --- | --- | --- |
| 4 | 3 | 15 | 4 |
| 8 | 5 | 205 | 8 |
| 16 | 8 | 37547 | 16 |
| 32 | 14 | 1089021565 | 31 |
| 64 | 24 | 5.2782 × 10¹⁷ | 59 |
| 100 | 35 | 2.1371 × 10²⁷ | 91 |

At a hundred visits the full list has about 593 times as many entries. Yet H is about 0.811278 bits. Substituting 100H for the logarithm of the count would suggest a saving by a factor near 480000.

Both computations use the same shares. The theorem says that the error in the logarithm divided by n tends to zero. A difference of ten bits in the logarithm itself buys a factor of a thousand.

## Where the extra places went

At a hundred visits the mean number of small letters is twenty-five. The variance is 100 · (1/4)(3/4). A layer ten places above the mean is a little over two root mean square widths away.

![The distribution of weight at a hundred visits peaks near twenty-five. The shelf extends into layer thirty-five.](figures/hundred79.svg)

One word in layer thirty-five weighs only 1/3¹⁰ as much as one word in layer twenty-five. To buy the same additional weight there, we must pay for 59049 times as many entries.

This explains how a relatively small tail of the squared length can occupy a very large part of the shelf. Ask for another decimal place of accuracy and the shelf may have to grow again.

## Three different invoices

Suppose the receiver knows the two scores, the number of copies and the rule for ordering ties. Which items need sending?

![The same experiment with three different contracts.](figures/ledger79x5.svg)

| Contract | Item counted |
| --- | --- |
| List of retained scores | One value per retained address |
| One selected address | Index within a known list |
| Repetition instruction | Seed and repetition count |

The last contract can specify the entire tensor exactly. It can also require a great deal of work before the receiver has every entry in hand. Under the first contract an unfamiliar support may itself be expensive. There are C(D,k) possible sets of k places among D.

To name an arbitrary such set by a fixed length binary message we need at least log C(D,k) bits. There must be a different message for every possible set. The number of bits for numerical precision remains a further question.

## The width of a domain

Suppose a device has B binary switches for addresses. It has 2^B places. We can freely assign a retained value to each place and both parties know the assignment. Write B_n for the fewest switches needed at fixed loss ε.

> log N_n ≤ B_n < log N_n + 1.

### Result 79.1    A threshold for the address space

Divide by n. The limit of B_n/n is H. If a device offers at most Rn switches with R below H, its best retained fraction tends to zero by the rival argument of Chapter 78. Above H we can retain a fraction tending to one.

At the threshold the limiting rate alone does not decide a finite budget. For the turned relation 2n switches hold everything. What fraction could we keep if we took away a single switch? Would its absence appear in the limiting rate?

## Where did the last bit go?

Let the same sixteen words return, with a demand for 99 percent. The denominator is 256. How many units can we afford to lose? Two, since three already cost more than one percent.

We may discard the lone word of weight one. The next cheapest word weighs three. We must stop. Suppose we relax the contract by very small amounts.

![The address length drops only when the shelf crosses a power of two.](figures/trial1450.svg)

| Allowed units lost | 1 | 4 | 13 | 40 |
| --- | --- | --- | --- | --- |
| Words kept | 15 | 14 | 11 | 8 |
| Address bits | 4 | 4 | 4 | 3 |

Moving from eleven words to eight gives back three words of weight nine. The lost bill rises from thirteen to forty. Only now can a binary address lose a digit.

A fixed width of three bits can carry eight names. To see that forty really is necessary, keep the five heaviest words and three of the next six. Their weight is 81 + 108 + 27 = 216. Any replacement is an exchange for an equal or lighter word.

We have had three stopping points in one calculation. The error takes an integer step, the word count changes, and sometimes the width of an address changes too.

## Workshop    /    A finite order

### 1    Buy another layer

For four visits find the least count for 95 percent. How many slots on a shelf of sixteen remain free?

### 2    The eighth visit

Verify the second line of [page 1461 (Chapter 79)](79-dimension.md) without listing individual words. How many members of layer five must be purchased?

### 3    Two addresses

Suppose a list of 205 entries is known to both parties. How many fixed-length bits name one entry? How many name an ordered pair if the pair is coded as one item?

### 4    A support bill

Among sixteen positions keep ten. Find the minimum whole number of bits to distinguish all possible supports of this size. Compare with sending ten separate four-bit addresses.

## Workshop    /    What is stored?

### 5    The missing switch

Solve the question on [page 1464 (Chapter 79)](79-dimension.md). Generalize to the loss of j switches with j fixed and then with j equal to the integer part of √n.

### 6    Two kinds of error

The omitted coordinates consume squared error fraction 1/100. Each of k retained entries is rounded with absolute error at most a. For a unit input, how small should a be to guarantee total squared error at most 2/100?

### 7    No solution printed    /    The partial layer

Explain how to recover the word at a given index within a layer in dictionary order. Use the count of completions starting with the first letter. Prove that the procedure always terminates.

### 8    Investigation    /    A budget at the boundary

Use the integer recurrence for successive powers of two up to 512 visits. Compare the address widths at 90 percent and 99 percent. Try dividing the excess over nH by √n.

## Worked solutions    /    A finite order

### 1    Buy another layer

The target is 243.2. The first eleven positions give 243, just short. A twelfth gives 246. Four slots remain free.

### 2    The eighth visit

The first five layers, numbered zero to four, have 1 + 8 + 28 + 56 + 70 = 163 addresses. Their squared weights are 6561, 17496, 20412, 13608 and 5670. The sum is 63747. The target is 64880.64. Each entry in layer five contributes 27. Forty-two supply 1134, just enough. We retain 205.

### 3    Two addresses

One needs eight bits. The ordered pair has 42025 possibilities, between 32768 and 65536. Sixteen bits are necessary and sufficient. Pairing saves nothing here.

### 4    A support bill

C(16,10) = 8008. This lies above 4096 and below 8192, so thirteen bits suffice by enumeration and twelve cannot suffice. Separate addresses use forty bits.

## Worked solutions    /    What is stored?

### 5    The missing switch

Every occupied share is 1/4^n. Removing one switch halves the size of the shelf and exactly half the squared length fits. Removing j leaves the fraction 1/2^j when j ≤ 2n.

For fixed j the rate is still two. For the integer part of √n the rate also tends to two but the retained share tends to zero. Thus three outcomes at the same rate include exact recovery, fixed loss and almost total loss.

### 6    Two kinds of error

The rounding error is supported inside the shelf and the omission error outside. Their inner product vanishes. The sum of squared errors is at most 1/100 + ka². We can take a = 1/(10√k).

If every entry has a rounding error of this magnitude, we use the full allowance. As the shelf grows, the error permitted at an individual entry falls. Treating each stored score as an exact real number had concealed this price.

## Who names the addresses?

The answer to a question about domain size depends on what a domain element must name. Under our rule the retained addresses belong to a particular coordinate system. To use a smaller shelf we might change the coordinates before deciding what to keep.

Write the two scores √3 and one on a piece of squared paper. Draw the arrow from the origin. Turn the paper until the arrow is horizontal. How many places does the arrow now occupy?

### Notes and sources    /    Classical

The finite table uses only integer arithmetic. The accompanying compression checks implement the stopping rule. The limiting argument is Chapter 78 applied to a binary address space. No assertion about elapsed computation time follows from these counts.

If a turn of the paper can do this much, what became of our lower bound?
