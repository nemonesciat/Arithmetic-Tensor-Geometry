# How small can a large number be?

## A road leading back to zero

Write a 1 on a strip of paper. Double it. Double the answer. Keep going until you run out of room.

> 1,    2,    4,    8,    16,    32,    64,    …

Each new mark belongs twice as far from zero as the last. Soon you need a longer strip. Given any distance at all, eventually every new mark will lie beyond it.

Now give the same list to a second observer. Here is the drawing that comes back.

![The same five numbers are placed on two scales in opposite orders.](figures/road.svg)

Both observers put 1 exactly one unit from zero. They agree that zero is the only number at distance zero. They even agree that doubling always changes a distance by the same factor.

The drawings use different scales. The first observer needs more paper. The second could continue forever within one unit.

What could the second observer be measuring?

## A machine with one button

Feed the machine a nonzero integer. Its button divides by two. If the answer would leave a fraction, the button locks. The machine records the number of successful presses.

![Forty and twenty-four each take three steps to reach an odd number.](figures/press.svg)

The machine stops at 5 on the first run and at 3 on the second. The two runs take the same number of steps. We shall keep only the step count.

### Turn the count into a length

Start a pointer at 1. Every successful press halves the reading. After three presses the pointer stands at 1/8. Write R for this reading.

> R(40) = R(24) = 1/8.

Every odd integer gives 1, even a very large one. Changing the sign leaves the count alone. Zero needs a rule of its own. We could divide it forever, so we put R(0) = 0.

Before reading on, find R(12), R(48) and R(49). Which two of these integers are nearest to one another on an ordinary number line?

## Two numbers with the same reading

The answers are 1/4, 1/16 and 1. On the usual number line 48 and 49 sit side by side. How far apart should they be on the new ruler?

We have a reading from zero. To measure the gap between two numbers, move one of them to zero by subtracting it from both. This suggests a rule.

> d(a,b) = R(a − b).

Now return to the two runs on page 6. Both numbers gave 1/8. If we subtract the readings we get zero. If we measure the difference we get

> d(40,24) = R(16) = 1/16.

### The distinction was there all along

On an ordinary number line, −3 and 3 are both three units from zero. Their distance apart is six. Two readings from the origin need not tell us the distance between their owners.

For 48 and 49 the new distance is R(−1) = 1. For 48 and 16 it is R(32) = 1/32. A difference of thirty-two has made two numbers especially close.

The drawing on page 5 shows distances from zero. We cannot use the gaps between its marks to measure arbitrary pairs.

## A neighborhood of five

Which integers lie within distance 1/4 of 5, including the boundary? The difference from 5 must survive at least two presses. Thus it must be a multiple of four.

> …,  −7,  −3,  1,  5,  9,  13,  17,  …

Tighten the requirement to 1/8. Half the addresses drop out.

![Integers from zero through fifteen, with nested highlights for agreement with five modulo two, four and eight.](figures/neighbors.svg)

The cover follows 5 through five successive choices. At each fork the old remainder splits into two possibilities. The first fork separates even from odd.

### The general rule

For an integer k ≥ 0, distance at most 1/2^k means the difference is divisible by 2^k. In the language of remainders, the two integers agree modulo 2^k. Equal inputs pass every test because every positive integer divides zero.

To get strictly closer than 1/8, what is the next test? Try it on 13 and 21 before turning the page.

## A condition on multiplication

For 13 the difference from 5 is 8. It sits precisely on the boundary. For 21 the difference is 16. It passes the next test, agreement modulo 16.

So far we have described a curious sorting device. Can we predict what it does to a product without running the product through the machine?

Take 12 and 40. Strip off the factors of two and leave the odd parts visible.

![The factors of two in twelve and forty join to give five factors in their product.](figures/product.svg)

Their odd parts multiply to 15, which is still odd. The product has exactly five factors of two. Its reading is 1/32, the product of 1/4 and 1/8.

### Why no factor can be hiding

Every nonzero integer can be written as a power of two times an odd integer. In a product the exponents add. The remaining odd parts cannot produce an extra two. Since the pointer halves at each press,

> R(ab) = R(a) R(b).

If either input is zero, both sides are zero. Thus multiplication by a fixed nonzero integer scales every distance by the same positive factor.

## What addition guarantees

A product lets us count every factor of two. Addition occasionally hides some. Start with two numbers that both survive at least three presses.

> 24 + 40 = 8 × 3 + 8 × 5 = 8 × 8.

The sum survives six presses. Could we have guaranteed six just from the two original counts? Compare 24 + 56 = 80. Here the sum survives only four.

### Keep what the two inputs share

Suppose the smaller count is k. We can take a factor of 2^k out of both terms, so the sum survives at least k presses. It may survive many more. If the terms cancel exactly, the reading is zero.

The smaller count gives the larger reading. Translating the guarantee from counts to lengths reverses the comparison.

> R(a + b) ≤ max(R(a), R(b)).

If either term is zero the inequality holds with equality. This deals with every pair of integers.

### Try to defeat it

Take a number with reading 1/4 and another with reading 1/16. Can their sum have reading 1/8? The inequality allows it. We will find out on page 12 whether the arithmetic does.

## Does it deserve to be a distance?

A distance should vanish exactly when the two objects agree. It should give the same answer in either order. And a trip by way of a third point should never shorten the direct distance.

Our rule d(a,b) = R(a − b) passes the first two tests. The difference vanishes exactly for equal inputs, and changing its sign has no effect on the reading.

### Travel through a third point

Insert b between a and c by writing

> a − c = (a − b) + (b − c).

Apply the addition rule of page 10 to these two pieces.

> d(a,c) ≤ max(d(a,b), d(b,c)).

The larger of two nonnegative lengths is at most their sum. The ordinary triangle inequality follows. We have proved something stronger along the way. The direct distance can never exceed even the longer leg of the detour.

### A trip with many stops

If every step has length at most 1/16, the first two together move us at most 1/16 from the start. Combine that trip with the third step, then the fourth. Any finite number of such steps leaves us within 1/16 of the start.

On the ordinary line, sixteen steps of length 1/16 can take us a full unit. Here every integer step of that size is a multiple of 16. So is their sum.

## When the larger reading wins

Return to the challenge on page 10. A reading of 1/4 means four times an odd number. A reading of 1/16 means sixteen times an odd number. Write the sum as

> 4u + 16v = 4(u + 4v).

An odd number plus an even number is odd. The button locks after two presses. The sum has reading exactly 1/4.

![Two pairs are compared. Unequal readings force the larger output while equal readings can shrink.](figures/sums.svg)

### Result 1.1    Dominance of the larger distance

Suppose R(a) > R(b). We already know R(a + b) ≤ R(a). If the sum were strictly smaller, write a = (a + b) − b. Both terms on the right would have readings smaller than R(a). Page 10 would make their sum smaller too, a contradiction.

Thus unequal readings force the larger one to survive. Cancellation that reduces the larger reading requires a tie.

For our particular machine, two equal nonzero readings always shrink on addition. After the common factors of two come out, the remaining odd numbers add to an even number. Remember this detail when we change machines.

## A fraction enters the machine

Half a unit on the ordinary line ought to raise a question. Our machine starts at 1 and only moves down. Where can it put 1/2?

If we want multiplication to keep its rule, the equation 2 × (1/2) = 1 decides the matter.

> R(2) R(1/2) = 1,       R(1/2) = 2.

Dividing by two has to undo a press. The pointer may travel above 1 after all.

![The reciprocal pairs one eighth and eight, one quarter and four, and one half and two have reciprocal readings.](figures/reciprocal.svg)

### A rule we are forced to try

For integers a and b with b nonzero, define

> R(a/b) = R(a) / R(b).

For instance, R(3/8) = 1 divided by 1/8, which is 8. Try 6/16. Its numerator now contributes 1/2 and its denominator contributes 1/16. The answer is still 8.

Why should every way of writing the fraction give the same reading?

## One number, many descriptions

Suppose a/b = c/d, with b and d nonzero. Then ad = bc. Applying the integer product rule gives

> R(a) R(d) = R(b) R(c).

Both denominator readings are positive. Dividing by their product proves the fraction rule gives one answer, whichever description we choose.

### Check multiplication

Write the product as ac divided by bd. The integer rule applies separately to the top and bottom. The result is R(a/b) times R(c/d).

### Check addition

Over the common denominator bd, the new numerator is ad + bc. Page 10 bounds its reading by the larger of R(a)R(d) and R(b)R(c). Divide both by R(b)R(d). We obtain

> R(a/b + c/d) ≤ max(R(a/b), R(c/d)).

Signs and zero behave as before. Consequently the distance proof on page 11 works word for word on all rational numbers. The argument on page 12 using only the ruler comes with it.

These are the tests for an absolute value. The reading is nonnegative, detects zero exactly, multiplies on products and satisfies the triangle inequality. We have even proved the stronger maximum bound.

We are ready to give our ruler its name.

## The 2-adic absolute value

Our ruler is called the 2-adic absolute value. The customary notation for R(x) is |x|₂. The count behind the reading has its own name, the 2-adic valuation, written v₂(x).

Every nonzero rational number has a description

> x = 2^k u/v,       u and v odd integers.

Here v is nonzero and k can be negative. Strip the factors of two from the numerator and denominator and subtract their counts. This determines k uniquely, since two different exponents would make an odd product even after clearing denominators.

> v₂(x) = k,       |x|₂ = 2^(−k).

![Three fractions with their signed counts and positive readings.](figures/valuation.svg)

For zero use |0|₂ = 0. It is customary to write v₂(0) = +∞ since zero passes every divisibility test. This symbol records a convention. We never have to divide by infinity.

The distance d₂(x,y) = |x − y|₂ is an ultrametric. This means it obeys the stronger triangle inequality of page 11.

## What was special about two?

Try a machine that divides by six whenever it can. Neither 2 nor 3 permits a single press. Yet their product permits one. Giving each press a factor of 1/6 would yield

> R(2) R(3) = 1,       R(6) = 1/6.

This breaks multiplication. The same trap catches every composite button m. Write m = ab with both positive factors strictly between 1 and m. Neither is divisible by m.

### Give the button a prime

For a prime p, two integers indivisible by p have a product indivisible by p. This is Euclid’s lemma. Indeed both residues have inverses, so their product has one too. Thus the counts add in a product. The common-factor proof for addition still works, as does the extension to fractions.

For nonzero rational x let vₚ(x) count the factors of p upstairs minus those downstairs. Write k = vₚ(x). The usual p-adic absolute value is

> |x|ₚ = p^(−k),       |0|ₚ = 0.

The larger reading still wins when the two readings differ. But a tie need no longer cause shrinkage. For p = 3 the numbers 1, 1 and their sum 2 all have reading 1.

## A choice hidden in the pointer

The machine needed a prime button. Did it have to halve the reading every time it divided by two?

Try multiplying the reading by 1/4 instead. The step count has not changed. Each new reading is the square of the old one, even for fractions with negative counts.

![Two calibrations compared at four powers of two. Equal divisibility tests receive different numerical radii.](figures/calibrate.svg)

Squaring preserves order on nonnegative numbers and preserves products. In particular it carries a maximum to the maximum of the squares. The stronger triangle inequality survives.

### What changes and what stays

The integers agreeing with 5 modulo 8 used to form a closed ball of radius 1/8. With the new calibration the same set has radius 1/64. The numerical labels changed together.

Any fixed factor strictly between zero and one works in place of 1/2. For the prime p we adopt 1/p. Later we shall compare readings at different primes, and the choice of units will matter.

Try squaring ordinary distance on the line. Test a trip from 0 to 2 by way of 1.

## The last digit of an infinite sum

Write down the successive totals of the powers of two, beginning with 1. In ordinary arithmetic they grow without bound.

> 1,    3,    7,    15,    31,    63,    …

Add one to each total. The opening sequence reappears, beginning at 2. If S(n) is the sum of the first n terms, doubling the sum and subtracting the original cancels all but the endpoints.

> S(n) = 2^n − 1.

![The first five partial sums are one short of powers of two. Their distances to minus one decrease by halves.](figures/limit.svg)

The 2-adic distance from S(n) to −1 is exactly 1/2^n. Given any positive tolerance, choose n large enough that this is smaller. Every later sum is closer still.

Thus the series 1 + 2 + 4 + 8 + … converges to −1 in the 2-adic distance. In the ordinary distance the series diverges. We added exactly the same finite lists both times. The two limits are judged by different tests.

The totals in binary begin 1, 11, 111, 1111. Read −1 modulo 8, then modulo 16. Which final digits does it share with every sufficiently late total?

## Put one error in a tensor

Return to the simplest wire of Volume I. Two sites must agree on a bit. Its table is the identity matrix of side two. With n copies each site holds a string of n bits. There are 2^n strings. Order them alike at both sites. A pair of strings gives a 1 only if every bit agrees. This makes the table an identity matrix of side 2^n.

Each diagonal entry is 1. The squared Frobenius norm is the sum of the squares of all entries, so it is 2^n. Call this table T.

![A side-four identity matrix with one highlighted entry and a second table containing only the error at that address.](figures/wire.svg)

Add 1 to the first diagonal entry. The error table E has just one nonzero entry, a 1. Its Frobenius norm is 1. Relative to T the error has size

> ‖E‖ / ‖T‖ = 1 / √(2^n).

This tends to zero. What if an inspector asks whether every error entry is divisible by two? The single 1 fails that test at every size.

We now have a ruler that says exactly how badly it fails.

## Two inspectors at the same table

For an integer error table E let M(E) be the largest 2-adic absolute value of any entry. A single large reading matters, however many zeros surround it.

> M(E) ≤ 1/2^q

means exactly that every entry is divisible by 2^q, for any integer q ≥ 0. This follows entry by entry from page 8. It includes the zero table.

### Change the size of the one error

Use eight tensor copies. The target has 256 ones and Frobenius norm 16. Put a single error of size a in the first diagonal position.

![Single errors one, sixteen and two hundred fifty-six compared using relative Frobenius size and maximum two-adic size.](figures/inspect.svg)

The first row passes a relative tolerance of 1/8. The last passes divisibility by 256. No row passes both.

In the two-error problem introduced on page 59 of Volume I, the two allowances apply to separate arrays whose sum is the discrepancy. A table comparing two tests on one array does not settle that problem. It explains why we need to keep both measurements available.

## Workshop • near and far

### 1   One more press

Put 5, 13, 21 and 37 on an ordinary line. Order the last three by increasing 2-adic distance from 5. Which ones are in the closed ball of radius 1/16 about 5? Which are strictly inside?

### 2   An invisible translation

A student claims that shifting every address by 7 changes the distances because odd numbers become even. Give a pair whose individual readings both change. Prove that no distance between two addresses changes.

### 3   A sum with a secret

Find |12 + 40|₂ without first adding. Then find two integers of reading 1/4 whose sum has reading 1/64. Can two integers of different readings have sum zero?

### 4   A rational reading

Compute the readings of 45/28 at the primes 2, 3, 5 and 7. Multiply the four answers. What happens if you include the ordinary absolute value of the fraction in the product?

Before drawing a conclusion from one fraction, try replacing 45/28 by 11/2. Which prime did our original list miss?

## Workshop • what is forced?

### 5   Two calibrations

Squaring ordinary distance fails a test on page 17. Exhibit the failure. Prove that raising every distance of an ultrametric to a fixed positive real power preserves the strong triangle inequality.

### 6   A different destination

Write S(n) for the first n terms of 1 + 2 + 4 + … as on page 18. What is the remainder of −1 modulo 2^k between 0 and 2^k − 1? When does S(n) first share it? Now find the 2-adic limit of the first n terms of 1 + 4 + 16 + … .

### 7   Can both inspectors be satisfied?

Keep the target on page 20 and allow any integer error table. Require every error to be divisible by 8 and the relative Frobenius error to be strictly below 1/2. Can a nonzero error pass both?

What changes if equality is allowed? What if we keep the strict inequality and use ten tensor copies?

### 8   The missing side

Three points A, B and C satisfy d(A,B) = 1/4 and d(B,C) = 1/16 in our new distance. Determine d(A,C). Does an ordinary line permit the same answer with these two given distances?

## Worked solutions    /    reading differences

### 1   A nested neighborhood

The differences from 5 are 8, 16 and 32. Nearest first, the order is 37, 21, 13. Of these three, 37 and 21 are in the closed ball. Only 37 is strictly inside. The center itself is of course at distance zero.

### 2   A common shift

Use 1 and 3. Both readings begin at 1. Their shifted values 8 and 10 have readings 1/8 and 1/2. But the difference is still −2. In general (a + 7) − (b + 7) = a − b. Applying any one ruler to these identical differences gives identical distances.

### 3   Design the cancellation

The readings of 12 and 40 are 1/4 and 1/8. The larger survives, so |12 + 40|₂ = 1/4. To force a tie, choose 4 and 60. Each is four times an odd number, and their sum is 64. Unequal readings give a positive maximum, which rules out sum zero.

### 4   The missing prime

Write 45/28 = (3² × 5)/(2² × 7). The four readings in order are 4, 1/9, 1/5 and 7. Their product is 28/45. Including the ordinary reading gives 1. For 11/2 the same four primes give product 2. The ordinary reading brings that to 11. The omitted prime 11 supplies a factor of 1/11.

## Worked solutions    /    what the ruler permits

### 5   Squaring a distance

On the ordinary line the squared direct distance from 0 to 2 is 4. The two squared legs through 1 add to 2. For an ultrametric, apply the increasing function t raised to the positive power r to the inequality on page 11. It preserves the maximum, symmetry and the zero test.

### 6   A second series

The remainder is 2^k − 1, a string of k binary ones. For positive k, S(n) first has those last k digits at n = k and keeps them thereafter. The other finite sum is (4^n − 1)/3. Its difference from −1/3 is 4^n/3, with 2-adic reading 1/4^n since 3 is odd. The limit is −1/3.

### 7   A sharp threshold

One nonzero multiple of 8 forces Frobenius norm at least 8. Relative to 16 this is at least 1/2, so only zero passes the strict test. A single 8 attains equality. With ten copies the target norm is 32. A single 8 now gives 1/4 and passes even the strict test.

### 8   The missing side

Write A − C = (A − B) + (B − C). The readings differ, so the larger wins. The answer is 1/4. On an ordinary line the two possibilities are 3/16 and 5/16. Neither is 1/4.

## A triangle without a drawing

Draw a triangle with sides 3, 4 and 5. On an ordinary sheet of paper you can do it with a ruler and compass.

Now imagine you receive three distance readings from a machine like ours. You need only two unequal readings to predict the third. The calculation in Problem 8 tells you how.

### A question to carry forward

Could three distinct points ever give three different distances? Could the two shorter sides agree while the longest stands alone? Put your finger on the longest side and try the detour through the opposite corner.

### Notes and sources    /    Classical

[1] Jan-Hendrik Evertse, p-adic numbers (2011), section 1. Compare the absolute value axioms and the prime-based construction with pages 9–16.

[2] Keith Conrad, The p-adic Expansion of Rational Numbers. For a second route from remainders to infinite expansions, compare the examples with page 18.

[3] OpenAI, Arithmetic tensor geometry, 11 December 2026 edition, introduction. This is the research context for pages 19–20. The two tables are elementary examples. The general two-error lower bound is outside this chapter.
