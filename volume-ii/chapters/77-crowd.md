# The most crowded layer

## The drawer that wins every contest

Take six copies of the first check. EEEEEE beats any other address. Its squared score is 4096. Six copies have squared length 46656. The winner holds less than a tenth.

Allow exactly one E to be replaced. There are six places to do it and two letters, A and B, that can come in. Each replacement divides the squared score by four. The twelve new addresses together carry three times the winner’s weight.

![Six slots offer twelve changes of one letter. The twelve lighter addresses outweigh the largest by three to one.](figures/first77.svg)

Make one more replacement. We can almost count the new addresses by repeating the same argument. What will we count twice?

## The order of the replacements

After the first change there are five positions left and two choices at each. We seem to have twelve times ten possibilities. But changing the first position and then the last gives the same word as changing the last and then the first. Divide by two.

![Six visits. Each row groups addresses with h light letters.](figures/ledger77x2.svg)

| h | Addresses | Square each | Total |
| --- | --- | --- | --- |
| 0 | 1 | 4096 | 4096 |
| 1 | 12 | 1024 | 12288 |
| 2 | 60 | 256 | 15360 |
| 3 | 160 | 64 | 10240 |
| 4 | 240 | 16 | 3840 |
| 5 | 192 | 4 | 768 |
| 6 | 64 | 1 | 64 |

At two replacements we have the heaviest layer. At four replacements we have the most crowded. At zero we have the heaviest individual. Three sensible questions have returned three different addresses on the same scale.

## Read the table sideways

Keep n visits. Call A and B light letters. For h light letters choose their positions, then fill them independently. We use C(n,h) for the number of h-element subsets of n positions.

> Count = C(n,h) 2^h,      square each = 4^(n−h).

Divide their product by 6^n. The layer receives the share

> M_h = C(n,h) (1/3)^h (2/3)^(n−h).

Look at the two coefficients. A and B together held two sixths on our first slip. E held four sixths. We could have drawn a light or heavy ticket independently at each visit with those probabilities.

We shall use probability to count squared length. We have made no assumption about a visitor choosing an address at random.

## Where the weight turns

Count pairs consisting of an h-element subset and one marked position outside it. Alternatively start with h + 1 positions and mark the one just added. The counts agree.

> C(n,h)(n − h) = C(n,h + 1)(h + 1).

Hence the next weight divided by the present weight is

> M at h + 1 divided by M at h = (n − h) / [2(h + 1)].

![Counts and squared weights of the seven layers of six visits, each divided by its own maximum.](figures/peak77.svg)

When n = 6 the ratios begin 3, 5/4, 2/3. The rise ends exactly where we found it by addition. For n = 3m the ratio exceeds one at h = m − 1 and falls below one at h = m. It decreases throughout. The peak is at m.

## A center of gravity

Draw one of the addresses with probability equal to its squared share. Put a mark X_i equal to one if position i is light, zero otherwise. The total h is the sum of the marks.

Take an average by multiplying each possible answer by its share and adding. We write E in front of brackets for this average. The letter E on a slip keeps its old meaning.

> E[h] = n/3.

Subtract 1/3 from each mark. Its new average is zero. Its average square is 2/9, since the two possible deviations are 2/3 and −1/3 with weights 1/3 and 2/3.

For distinct positions the average product of the deviations factors into the product of their averages. The shares multiply independently. Each cross term disappears.

> E[(h − n/3)²] = 2n/9.

We have just used the Pythagorean theorem in a room whose coordinates are entire words.

## How wide is the crowd?

Take the square root. The typical scale of displacement, measured by root mean square, is √(2n)/3. The center grows like n. The width grows like √n.

![The width of the fraction h divided by n decreases with repetition.](figures/ledger77x6.svg)

| Visits | Center | Width in places | Width as fraction |
| --- | --- | --- | --- |
| 18 | 6 | 2 | 1/9 |
| 72 | 24 | 4 | 1/18 |
| 288 | 96 | 8 | 1/36 |

### Result 77.1    The cost of a departure

For any positive t the share with |h/n − 1/3| at least t is at most 2/(9nt²).

Indeed on that part of the list the squared fractional departure is at least t². Multiply by the share of that part. The product cannot exceed the average squared fractional departure, 2/(9n).

So we may count addresses in a narrow band and still capture nearly all the length. But how many addresses fit inside such a band?

## Workshop    /    Seven layers

### 1    The second total

Add the address column and the total column on [page 1436 (Chapter 77)](77-crowd.md). Predict both answers before adding.

### 2    Two peaks

Take n = 8. Find all heaviest layers using ratios. Where does the most crowded layer lie?

### 3    A short shelf

For six copies keep at least three quarters of the squared length. Find the least count, allowing the last layer to be split.

### 4    A fairer ticket

Give the two light letters scores one each and the heavy letter score √2. Compute the new layer weights and their center.

## Workshop    /    The width of the crowd

### 5    Nine hundred visits

Use Result 77.1 at n = 900 and t = 1/10. What lower bound do we have for the share inside the band? What happens if we halve t?

### 6    Keep the cross term

Repeat the two-position variance calculation if the second letter must be exactly the first. Keep the old distribution at the first position. Which step of [page 1439 (Chapter 77)](77-crowd.md) fails?

### 7    No solution printed    /    A moving band

Set t = n^(−1/4). Prove both that the fractional band narrows to zero and that the share outside tends to zero. Could our estimate establish both claims with t = 1/√n?

### 8    Investigation    /    A different center

Assign scores 1, 2 and 3. Can one count alone determine the price of a word? Draw a table with two independent counts for n = 5 and locate the heaviest groups.

## Worked solutions    /    Seven layers

### 1    The second total

Each of six positions has three choices. There are 729 occupied drawers. Squared lengths multiply to 46656. The two sums give these numbers, or use the binomial expansions of (1 + 2)⁶ and (4 + 2)⁶.

### 2    Two peaks

The weight ratio equals one when 8 − h = 2(h + 1), at h = 2. Layers two and three tie. For counts alone the ratio is 2(8 − h)/(h + 1). It equals one at five. Layers five and six tie for the largest count.

### 3    A short shelf

The target is 34992. The first three layers give 31744 from 73 entries. The shortage is 3248. Fifty more entries give 3200. We need fifty-one, making 124 drawers.

### 4    A fairer ticket

Each kind now has half the squared length. The layer weight is C(n,h)/2^n. The center is n/2 since each indicator has average one half.

## Worked solutions    /    The width of the crowd

### 5    Nine hundred visits

The bound on the outside is 2/81. The inside has weight at least 79/81. Halving the tolerance quadruples the upper bound on the outside to 8/81. At four times the original number of visits the narrower band would have the original guarantee.

### 6    Keep the cross term

Call the first centered indicator Y. The second is also Y. Their sum has average square four times E[Y²], giving 8/9. The independent answer was 4/9.

The two cross terms now add to 4/9. Although each centered indicator has average zero, their product is a square with positive average. Having the same one-position shares in two experiments does not determine a joint array.

In the weighted inner product obtained by averaging products, the two indicators now point along the very same line. The root mean square width doubles when we repeat the same mark twice.

## Move a single visitor

Return to the printer of Chapter 75. Delete letters of weight zero. For positive squared shares p_i summing to one, the pile with counts h_i summing to n weighs n! times the product of p_i^(h_i)/h_i!. Transfer one count from i to j. Only two factorials change. New weight divided by old is

> h_i p_j / ((h_j + 1)p_i).

If every permitted transfer has ratio at most one, could a long journey still win? Pick any rival. Send counts only from positions with a surplus over that rival to positions with a deficit. Donors only shrink. Receivers only grow. Each ratio is at most its value at departure. Multiply along the route. This proves the test, ties included.

![Four visits with squared shares four fifths and one fifth have two heaviest piles.](figures/gains77.svg)

| Light count | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Words | 1 | 4 | 6 | 4 | 1 |
| Mass × 625 | 256 | 256 | 96 | 16 | 1 |

Begin with equal amplitudes and double the first. The first share becomes 4/5. One heavy word now ties four lighter words. Double a measured report instead, keeping its old relation intact, and its coefficient must be halved. The winning end changes places.

A gain on one completed word can split a pile. Which step of the argument then loses its meaning?

## A new perpendicular

For lists of real readings f and g on the occupied addresses, multiply each reading by the square root of its address share. The ordinary dot product of the resulting lists is the average of fg.

Thus the vanished cross terms on [page 1439 (Chapter 77)](77-crowd.md) are actual right angles. A square root has put the weights into the arrows. This time we introduced the weights ourselves by squaring an arrow in the first place.

### Notes and sources    /    Classical

The estimate on [page 1440 (Chapter 77)](77-crowd.md) is Chebyshev’s inequality proved in the finite case. Chapter 75 used the largest binomial layer to bound a count from below. Here we needed control of all the weight beyond a chosen distance.

What one-position reading could we add along a word to find its share, even with a hundred different kinds of letters?
