# Repeating an imperfect construction

## The return of the dark lamp

There are two desired lights, at (1,1,1) and (2,2,2). Call their addresses A and B. The device gets both right. At one dark address X = (1,2,1) it gives 3. All five remaining scores are zero.

![The target and device agree at A and B. The extra address X carries three instead of zero.](figures/extra16.svg)

At modulus 4 the error 3 can be written as 4 - 1. The least ordinary cost is 1. A single round therefore passes with allowance 1.

Now play twice. Each player makes two choices, and the device multiplies its scores across the rounds. At the address XX it gives 9. The desired score is still zero.

Surprisingly, even 9 costs only 1 under the split rule. We can write 9 = 8 + 1. So where might the second round cause trouble?

## The four errors we nearly missed

Arrange the first round down the rows and the second across the columns. We can omit addresses that always give zero. Three choices remain in each round.

![A three-by-three product board has four correct ones, four scores of three and one nine. The reduced error board has four minus ones and one plus one.](figures/boards16.svg)

The upper left square contains the four correct ones. The last column and last row supply the wrong scores. There are four threes and one nine.

The raw squared error is 4 x 9 + 81 = 117. After taking nearest multiples of 4, each of the five wrong entries costs one squared unit. Page 321 proves that the best ordinary cost is √5.

The second round has produced five errors from one. Only one of them used the faulty address twice. The other four arose when a fault met a perfectly correct light.

## Every wrong word costs one

Play n rounds. A word is a list of n addresses, one per round. If any address lies outside A, B and X, both products vanish. Among the remaining words, the target gives 1 precisely when X never occurs.

Suppose X occurs k times, with k positive. The actual score is 3^k. The target gives zero. To price the error we need only its remainder modulo 4.

![Successive powers of three alternate between residue three and residue one modulo four.](figures/powers16.svg)

Since 3 differs from -1 by 4, raising both to the same positive integer power preserves their agreement modulo 4. Equivalently, multiply by 3 again and watch 3 and 1 alternate.

The shortest ordinary step is -1 for odd k and 1 for even k. Every wrong word costs exactly one squared unit, regardless of the size of the raw score.

How many such words are there?

## Count the words that survive

There are three choices per round for a nonzero device score. This gives 3^n words. Only two choices per round avoid X, giving 2^n correct lights. Subtract the latter collection from the former.

> Number of wrong words = 3^n - 2^n.

![In three rounds the 27 words separate into eight correct, twelve with one fault, six with two faults and one with three faults.](figures/count16.svg)

In each three-round board the row gives the second letter and the column gives the third, in order A, B, X. Check by a second count. One fault has three possible positions, with two choices at each remaining position. That gives 12. Two faults leave one good position with two choices, giving 6. Three faults give just XXX.

### Result 16.1    The cost of the missing words

The sum 12 + 6 + 1 is 19, exactly 27 - 8. Returning to Euclidean length, write c(n) for the least ordinary cost of the n-round discrepancy at modulus 4. We have proved

> c(n) = √(3^n - 2^n).

For three rounds this is √19. The nineteen remaining steps have equal magnitude even though the original scores range from 3 to 27.

## Relative to what?

The target in n rounds has 2^n ones. Its Frobenius norm is √(2^n). Divide the least ordinary cost by that length. Call the resulting relative cost b(n).

> b(n)² = (3/2)^n - 1.

![For one through four rounds the squared relative costs increase from one half through sixty-five sixteenths.](figures/relative16.svg)

A relative allowance of 1 accepts the first round. The second already requires more, since 5/4 exceeds 1. A growing allowance in absolute units may still be too small compared with the number of faults.

### A reason to keep both counts

Among all eight addresses of a single round only one is wrong. In n rounds the fraction of wrong addresses is (3^n - 2^n)/8^n. It tends to zero, since it is bounded by (3/8)^n.

The fraction of all addresses that are wrong tends to zero while the error relative to the desired signal grows without bound. The denominators answer different questions.

## Change one wire

Keep the same device and replace the extra score 3 by 4. Its raw error increases. What happens to the split cost?

Every wrong product now contains a factor of 4. Put the whole discrepancy into the divisible piece. The ordinary piece vanishes in every round.

What if the extra score is 2? A word with two or more faults gives a multiple of 4. A word with one fault gives 2 and costs four squared units.

![For three rounds an extra score of two leaves only the twelve single-fault words visible after reduction.](figures/wire16.svg)

Read the boards as on page 340. There are n choices for that single fault and two choices for each remaining letter. The squared cost is 4n 2^(n-1). Dividing by the target's squared length 2^n gives relative squared cost 2n.

For scores 2, 3 and 4 we have found three different behaviors. The number of factors of 2 in a fault determines how many times it must occur before it disappears modulo 4.

## A fixed rule for many rounds

For an extra integer score a and modulus m, let d(e) again mean the distance from e to a nearest multiple of m. A word with k faults costs d(a^k)² in squared units.

Choose k out of the n positions for the faults. Write B(n,k) for the number of such choices, the binomial coefficient. Each remaining position has two good letters. The contribution of the entire group is

> B(n,k) 2^(n-k) d(a^k)².

Add these quantities for k from 1 through n. This is an exact formula for the squared cost. Every word belongs to just one group.

### An early stopping rule

For modulus 8 and score 2 we can stop after k = 2. The third power is already divisible by 8, and every later power stays divisible.

For modulus 4 and odd score a, all powers remain odd, so every distance is 1. We recover the count on page 340 for every odd a.

The rule depends on a single faulty address and two unit scores. If different addresses carry different faults, the number of occurrences alone may no longer determine the product.

## The cost of the best proposal

Until now the device has been fixed. Its extra wire was a convenient way to study how errors travel. It was never necessary for producing the two desired lights.

Let us allow a completely new design for each number n of rounds. Each of three players has a word of length n over two settings. We demand 1 when all three words agree and zero otherwise. As on page 263, this is a diagonal tensor with 2^n labels.

A component may now use an arbitrary list indexed by whole words for each player. The three selected list entries are multiplied. Require the final scores to be integers and retain modulus 4.

![The four words of length two serve as labels on the matching-question board.](figures/labels16.svg)

With an ordinary allowance R, page 326 immediately gives the least number of components.

> max(0, 2^n - floor(R²)).

In this problem the designer controls the errors. A good construction can omit a few lights entirely. Can it change the exponential rate?

## A fixed fraction of the signal

Choose a relative allowance r between 0 and 1, strictly below 1. Hold it fixed while n grows. The ordinary allowance is R = r√(2^n).

Write L(n) for the minimum number of components under these rules. With r = 1/2 we can omit at most one quarter of the lights.

![At half relative allowance the first four rounds require two, three, six and twelve components.](figures/rank16.svg)

For general r the exact formula on page 344 gives

> (1 - r²) 2^n ≤ L(n) ≤ 2^n.

Take n-th roots. The fixed positive factor 1 - r² has n-th root tending to 1, by the argument on page 243 applied to its reciprocal. Thus the limiting price per round is 2.

The saving in the number of terms can grow without bound. For r = 1/2 it is 2^(n-2) when n ≥ 2. Its effect on the limiting root still disappears.

At r = 1 the empty sum passes. This is why the strict upper endpoint in our assumption matters.

## What if we repeat the saving?

Four labels with relative allowance 1/2 permit a three-term device. Keep three lights and omit the fourth. Use this same device in two independent blocks, multiplying its scores.

![Of sixteen desired lights nine survive the repeated three-out-of-four construction. Seven are missing. A fresh design needs twelve lights.](figures/block16.svg)

Now nine of sixteen desired lights survive. Seven are missing. The squared relative error is 7/16, exceeding the permitted 1/4. A fresh design for sixteen labels can omit only four.

The first block met its allowance. The second did too. Their product fails the same relative specification.

### Where Chapter 11 needs care

Our limit argument on page 243 depended on joining two valid constructions to obtain another valid construction at the product cost. Here L(2) = 3 and L(4) = 12. The inequality L(4) ≤ L(2)² would say 12 ≤ 9.

The limit on page 345 came from two direct bounds. Reusing the earlier proof without checking its joining step would have given a false inequality.

## The repetition workshop

### 1    Three faulty letters

In four rounds with extra score 3 and modulus 4, count the words with exactly three faults. What signed ordinary step remains at each? Find the total squared cost over all words by subtraction.

### 2    When is a larger score cheaper?

Use the same target, three rounds and modulus 4. Compute the squared split costs for extra scores 1, 2, 3 and 4. Which score has the largest raw squared error? Explain without expanding all the words.

### 3    One more factor of two

At modulus 8 and extra score 2, find the relative squared error in n rounds. Include both one-fault and two-fault words. Check n = 2 by listing the nonzero errors.

### 4    A small fraction of a large space

For the score 3 device, give a number of rounds for which fewer than one address in a hundred is wrong while the relative cost exceeds 2. Verify both inequalities with integers.

## What may be repeated?

### 5    A second measuring rule

Use the maximum norm for the ordinary piece, retaining modulus 4. For the score 3 device find the least cost and the target norm for every positive number of rounds. Does the relative cost still grow?

### 6    A fresh design

At n = 5 and relative allowance 1/3, how many components must a new design use? Give a construction and explain why the next smaller count fails.

### 7    Reuse a block

Suppose an exact diagonal target has N labels. A device keeps K of them and omits the rest, where 0 < K < N. Repeat the device in b blocks. Find its squared relative error and its limit. Can any fixed relative allowance below 1 accept every repetition?

### 8    A moving allowance

In the two-label game choose a different relative allowance r for each n by requiring r² = 1 - 1/2^n. Find the least number of components and its limiting n-th root. Which hypothesis of page 345 has disappeared?

## Worked solutions    /    1 through 4

### 1    Three faulty letters

Choose the one good position in four ways and its letter in two. The eight words each give 27, which is one below 28. The signed step is -1. The total squared cost is 3^4 - 2^4 = 65.

### 2    When is a larger score cheaper?

Odd scores give 27 - 8 = 19 squared units. Score 2 gives 4 x 3 x 4 = 48. Score 4 gives zero. In order the answers are 19, 48, 19, 0. Before reduction, every faulty word has score a^k for some positive k. All grow strictly as the positive score a increases. Thus 4 has the largest raw error.

### 3    One more factor of two

One fault gives squared cost 4 at n 2^(n-1) addresses. Two faults give 16 at B(n,2) 2^(n-2) addresses for n ≥ 2. Dividing the sum by 2^n gives 2n + 4B(n,2) = 2n². For n = 1 the second group is empty. At n = 2 four twos and one four cost 32 squared units. Division by 4 gives 8.

### 4    A small fraction of a large space

Take n = 5. There are 243 - 32 = 211 wrong words among 32768. We have 21100 < 32768. The relative cost exceeds 2 since 211 > 4 x 32.

## Worked solutions    /    5 through 8

### 5    A second measuring rule

Every faulty word leaves a step of magnitude 1. Some such word exists in every positive number of rounds. The maximum is 1 and the target maximum is also 1. The relative cost stays at 1.

### 6    A fresh design

There are 32 labels and 32/9 squared units available. Omit three lights and keep 29. With 28 terms the determinant argument forces at least four bad columns, which require at least four squared units. Since 36 > 32, this exceeds the allowance.

### 7    Reuse a block

Exactly K^b lights survive among N^b desired ones. All missing scores have discrepancy -1, with least step of magnitude 1. The squared relative error is 1 - (K/N)^b. It approaches 1 since K/N is strictly between zero and one. Every fixed allowance below 1 eventually fails.

### 8    A moving allowance

The squared ordinary allowance is 2^n - 1. All but one light can be omitted. The empty sum would omit one too many, so the minimum is exactly 1. Its root is 1. The positive factor 1 - r² from page 345 now shrinks exponentially. Its n-th root is 1/2 instead of tending to 1.

## What a repetition must preserve

The device on page 337 failed because multiplying its scores gave the faulty address many partners. The design on page 346 failed for the opposite reason. It omitted lights, and multiplication kept only those words for which every block survived.

Both effects could be seen by counting. We knew exactly which addresses were occupied. We also knew that each term used to construct the diagonal target lit just one address.

Now replace a list of separate lights by a table of products. To compute one entry of a matrix product, several pairs of inputs contribute to the same output. A useful intermediate product might serve several outputs at once.

Which questions could we ask of such a device to force independent replies? How much information about its wiring would survive the two error allowances?

### Notes and sources    /    Classical

[3] Arithmetic tensor geometry, introduction. Our grouped diagonal examples isolate a counting argument. A lower bound for a different target or a different class of constructions requires a separate proof.

[24] M. Christandl, A. K. Jensen and J. Zuiddam, Tensor Rank Is Not Multiplicative under the Tensor Product. Compare the distinction between keeping slots separate and grouping them. Page 346 concerns the additional requirement of a fixed relative allowance.
