# Almost all the length

## A scale for the small print

Write down the shares of the first check using three labels A, B and E. Under each share write the number of bits we would charge for narrowing a strip to that fraction. We are switching from natural logarithms to logarithms to base two throughout Part IX. Divide the old charges by the natural logarithm of two.

![Two light letters each cost exactly two more bits than the heavy one.](figures/ledger78x1.svg)

| Letter | Share | Charge in bits |
| --- | --- | --- |
| A | 1/6 | 2.585 |
| B | 1/6 | 2.585 |
| E | 2/3 | 0.585 |

The entries in the last column are rounded. Their differences are exact. Trading E for A divides a word’s share by four. It adds two to the charge.

On a long receipt the prices add. The weights multiply. Now the location of a word on the receipt tells us how much it weighs.

## Why entropy appears twice

Write L_i = −log p_i for the charge. A letter with zero share can be set aside. For an address w of n letters, let S(w) be the sum of its charges and P(w) its squared share. Then

> P(w) = 2^(−S),       H = sum of p_i L_i.

Select addresses in proportion to their shares. Each position supplies the average charge H. This is the entropy of Chapter 68 in bits. Here the same numbers that determine the prices determine how often the prices are paid.

For the three visitors a word with h light letters costs n log(3/2) + 2h. Put h = n/3. Its charge per position is

> H = log(3/2) + 2/3.

The exact mean need not be a possible individual reading. In a single visit neither kind of ticket costs that much.

## Make the band again

Let V be the average of (L_i − H)² with weights p_i. We use V for a variance here. The number of occupied letters is finite, so V is finite.

Subtract H at each position. The cross terms between distinct positions disappear for exactly the reason on [page 1439 (Chapter 77)](77-crowd.md). Thus the average square of S/n − H is V/n.

![A shrinking interval about the mean charge per letter. Its total squared share approaches one.](figures/band78.svg)

Call a word typical for tolerance t if its charge per letter lies between H − t and H + t, endpoints included. Write b for the share outside. Each outside word contributes more than t² times its weight to the average squared departure.

> b ≤ V/(nt²).

Nothing about the argument required equal probabilities for the two light letters. We can now leave the three drawers behind.

## The upper shelf

For the moment put every typical word on the shelf. Forget everything else. How many positions must we supply?

Each typical word has charge at most n(H + t). Thus its weight is at least the reciprocal of 2 raised to that power. Put s = n(H + t). If there are M typical words, their combined weight obeys

> M / 2^s ≤ 1.

![A unit strip can hold only finitely many pieces if each has a prescribed minimum width.](figures/pack78.svg)

We can therefore hold the entire typical set in at most 2^s places. The squared error fraction is b. For fixed t we can make b smaller than any prescribed positive ε by taking enough copies.

Our shelf may be foolish. It throws away even a very heavy word if that word falls below the lower price limit. Could a more careful selection change the exponential rate?

## Give the rival first choice

Offer a rival every advantage. She may take the largest shares first. In particular she may take every heavy exception. All the exceptions together weigh only b.

If she succeeds in keeping share 1 − ε or more, at least 1 − ε − b of that share comes from typical words. Each of these weighs at most the reciprocal of 2 raised to n(H − t). Her shelf therefore needs at least

> (1 − ε − b) 2^r,       r = n(H − t),

places when the parenthesis is positive.

![Two uses of the same band.](figures/ledger78x5.svg)

| Question | Individual share used | What follows |
| --- | --- | --- |
| Can we fit them all? | Smallest allowed | Upper count |
| Can we keep fewer? | Largest allowed | Lower count |

The lower argument applies even to a list whose retained scores have been recalculated. At every omitted address the whole original score is missing.

## Close the two shelves

Let N_n abbreviate N for n copies at the fixed tolerance ε. Choose n large enough that b is smaller than both ε and (1 − ε)/2. Take logarithms of our bounds and divide by n.

> H − t + log[(1 − ε)/2]/n ≤ (log N_n)/n ≤ H + t.

The last charge on the left tends to zero. Now let the half-width t decrease to zero.

### Result 78.1    The coordinate rate

For every fixed nonzero finite real tensor, in the given product coordinates and at every fixed squared loss strictly between zero and one,

> lim (log N_n)/n = H(p).

If V is zero all positive shares are equal and the band holds every occupied address. The proof includes this case.

In the first drawing the rate is about 1.252 bits. In the turned drawing it is two. Which answer would we have got if we had insisted on keeping everything?

## Sixteen words on a shelf

Take a heavy letter of share 3/4 and a light one of share 1/4. Put four letters in a word. A particular word of share 27/256 seems a reasonable representative. How many words can we safely price at that rate?

Arrange the tickets by the number of light letters. Keep the denominator 256 off to one side.

![A word and its entire layer have different prices.](figures/trial1439.svg)

| Light letters | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| One word | 81 | 27 | 9 | 3 | 1 |
| Whole layer | 81 | 108 | 54 | 12 | 1 |

The average number of light letters is one. A word in that layer costs log(256/27) bits, exactly four times the entropy. Yet all four such words together carry only 108/256 of the weight.

Give the typical band zero width. In four visits we have failed to collect even half. In five visits the average light count is 5/4 and the shelf is empty.

In the proof we fixed a positive tolerance per visit before letting the number of visits increase. That order of instructions gave a growing room in which a crowd could gather. What would happen if the total tolerance stayed below half the gap between two charges?

## Workshop    /    Prices of words

### 1    The first check

Compute V exactly for the three shares of [page 1447 (Chapter 78)](78-almost.md). Use only the price difference.

### 2    Zero letters

Give a unit vector with five positions, two occupied, whose charge is constant. Find N_n exactly at loss 1/10.

### 3    A guarantee

Take the first check with n = 10000 and t = 1/10. Is the upper shelf proved sufficient for loss one percent? Express its length bound as a power of two.

### 4    Change the logarithm

Restate Result 78.1 in the units of Chapter 68. Does a change of units change the number of drawers?

## Workshop    /    A rival shelf

### 5    A rate below H

Give the rival at most 2^a positions with a = n(H − 2t) for a fixed t with 0 < 2t < H. Prove that even her best retained share tends to zero.

### 6    No losses allowed

Find the rate for ε = 0. Prove exactly when it agrees with the answer for positive fixed ε.

### 7    No solution printed    /    A moving target

Allow loss 1/√n. Use a shrinking band to prove that the same entropy rate still holds.

### 8    Investigation    /    One very rare letter

Give one of two letters share 1/n on trial n and repeat this changing distribution n times. What share does the all-common word receive? Which hypothesis of our result has changed?

## Worked solutions    /    Prices of words

### 1    The first check

The charge is a constant plus twice a light indicator. Subtracting its mean removes the constant. Squaring the multiplier gives four. [Page 1439 (Chapter 77)](77-crowd.md) gives V = 4 · 2/9 = 8/9.

### 2    Zero letters

Use (1,−1,0,0,0)/√2. Every occupied word weighs 1/2^n. Take the least integer at least 9 · 2^n / 10. All zero positions can stay closed.

### 3    A guarantee

We get b ≤ 8/900, less than 1/100. The count is at most 2^s, where s = 10000(H + 1/10). Rounding the exponent upward gives 13517.

### 4    Change the logarithm

Multiplication by the natural logarithm of two converts bits to natural units. Both the logarithm of the count and H acquire this factor. The integer count was obtained by sorting and adding shares. It is unchanged.

## Worked solutions    /    A rival shelf

### 5    A rate below H

The exceptions contribute at most V/(nt²). Each selected typical word contributes at most 2 raised to −n(H − t). Multiplying by the allowed count bounds their total by 2^(−nt). Both terms tend to zero.

This gives more than the failure to reach one particular tolerance. Almost the whole squared length must be lost at any fixed rate strictly below H.

### 6    No losses allowed

With d occupied letters every one of the d^n products is nonzero. The rate is log d. Let u be uniform on those d letters. The relative entropy K(p,u) is log d − H. Chapter 68 shows that equality requires p = u and suffices.

Thus the first relation jumps from about 1.252 to about 1.585 bits when the very last error is forbidden. The second relation experiences no jump. Both hidden zeros in the first relation were omitted before counting d.

## Almost every drawer can close

If H is less than log d, choose t smaller than the difference. Even the upper shelf then takes a fraction of the occupied drawers that tends to zero. Its retained squared length tends to the whole.

For a single shelf sequence achieving the limiting rate and vanishing loss, use t = n^(−1/4). The outside share is at most V/√n. The lower estimate at any fixed allowance eventually applies as well.

### Notes and sources    /    Classical

This is the finite independent source argument called asymptotic equipartition. The two shelf estimates are the direct and converse arguments for fixed-length source coding. Our operational count refers to coordinate support. The unit called a bit measures its logarithm.

We have found the growth of a count. How much of a storage device does that count actually buy?
