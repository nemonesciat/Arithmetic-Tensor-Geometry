# Completing the rational numbers

## A number delivered in installments

A friend has chosen a number. You may ask for its remainder upon division by 2, then by 4, then by 8, and so on. Here are the first seven replies.

![Successive powers of two and the remainders one, one, five, five, twenty-one, twenty-one and eighty-five.](figures/reply3.svg)

You might guess 85. Your friend replies that the next two answers are 85 and 341. You cross out your guess. Has your friend changed the number?

### A test for honesty

Divide each new answer by the preceding modulus. You recover the preceding answer every time. We call such a list compatible.

There is a pattern. Start with 1 and keep adding successive powers of 4. Each new term leaves all earlier replies undisturbed. In Chapter 1 we found the 2-adic limit of these sums. It was −1/3.

What could it mean for −1/3 to have remainder 85 modulo 128?

## What is the remainder of a fraction?

If 85 is the answer, multiplying by 3 should give the remainder of −1. In fact 3 × 85 = 255, just one short of twice 128.

To find the remainder of a/b modulo 2^k, with b odd, find the number r from 0 through 2^k − 1 for which

> br − a is divisible by 2^k.

Then |r − a/b|₂ ≤ 1/2^k. This description depends only on the value of the fraction. It gives the usual remainder when b = 1.

### Why is there always one answer?

Multiply the entire row of possible remainders by b and reduce again. Could two answers coincide? If 2^k divides b(r − s), all k factors of two must come from r − s. Two different entries of the row are too close in ordinary distance for this.

Every output is different. The outputs fill a row of exactly the same size, so every target occurs once. Reducing a solution to a smaller modulus still solves the smaller problem. The answers automatically fit together.

## When the digits settle down

Suppose we stop guessing the destination. Can we recognize a list of approximations that is making progress just by comparing its terms?

A sequence is Cauchy if, for every positive tolerance, there is a stage after which every pair of terms is within that tolerance. The stage may depend on the tolerance.

![Rows of partial sums stabilize in each fixed column of remainders. Shaded entries are permanent.](figures/settle3.svg)

The rows come from adding powers of 4. Down any fixed column, the entries eventually stop changing. Further powers are divisible by the modulus at the top.

### Two ways to say the same thing

For integers, agreement modulo 2^k means distance at most 1/2^k. These bounds become smaller than any positive tolerance. So being Cauchy says exactly that every fixed column eventually settles down. It gives no deadline by which all columns must have settled.

## An address with growing gaps

Switch on the binary positions numbered 0, 1, 4, 9, 16 and so on through the squares. Position j contributes 2^j. Our successive approximations are

> 1,   3,   19,   531,   66 067,   …

![The lit binary positions are perfect squares. The gaps between consecutive lit positions grow.](figures/sparse3.svg)

Write S(n) for the sum through position n². After that position, the next change is at (n + 1)². Put M = 2^N with N = (n + 1)² for the size of that next addition.

All later sums agree with S(n) modulo M. As M grows without bound, this proves the sequence is Cauchy.

### A wager

Suppose someone offers a single fraction a/b, with b positive, as the limit. Keep a and b fixed. How large can the ordinary integer bS(n) − a be, compared with M?

## Too small to be a multiple

Fix n for a moment. If the proposed limit is correct, a sufficiently late sum is within 1/M of a/b in the 2-adic distance. It is also within 1/M of S(n). By the strong triangle inequality,

> |S(n) − a/b|₂ ≤ 1/M.

Multiplying by b cannot increase the reading, since b is an integer. Thus M divides the integer bS(n) − a.

### Change rulers

Even if every position through n² were lit, the sum would be less than twice its last power of two. Meanwhile the next square is 2n + 1 positions farther on. Hence

> S(n)/M < 2/2^(2n+1) = 1/4^n.

The ordinary ratio (bS(n) − a)/M tends to zero since b is fixed and a/M tends to zero. It is eventually positive because S(n) grows without bound.

We have made a positive integer smaller than 1. The proposed fraction cannot exist. Our Cauchy sequence has no rational limit.

## Give the whole path a name

The missing address has already told us everything a remainder test could ask. Let us take the entire compatible list as a number in its own right.

A 2-adic integer is a list with one entry r(k) for each k ≥ 1. The entry lies between 0 and 2^k − 1 inclusive. Reducing r(k + 1) modulo 2^k must give r(k). Two lists are equal exactly when every entry agrees. We write Z₂ for the set of these lists.

![The paths of five, minus one, minus one third and the square-position example at seven resolutions.](figures/lists3.svg)

### A familiar inhabitant

The list for −1 always gives the largest possible remainder. Every new bit is 1. A negative number has appeared among lists whose entries are all nonnegative.

Every ordinary integer has a list. Distinct integers give distinct lists because a fixed nonzero difference cannot be divisible by every power of two.

## Arithmetic one column at a time

Add two lists by adding their entries in each column and reducing by that column’s modulus. Multiply in exactly the same way.

![Adding one to the path for minus one gives zero at every resolution.](figures/carry3.svg)

Could a carry spoil an earlier answer? Replacing an integer by another with the same remainder changes it by a multiple of the modulus. Adding the same integer to both leaves the difference alone. Multiplying both by the same integer leaves the difference divisible by the modulus. We may reduce before or after doing arithmetic.

This proves that the new lists are compatible. It also explains why the ordinary laws of arithmetic carry over. For example, both sides of the distributive law agree in every column, so they are the same list.

### Check the fraction

Triple the row for −1/3 on page 48. In every column we get the row for −1. The congruence on page 44 has become an exact equation.

## How far apart are two paths?

Start at the root. Each choice writes one binary digit, beginning with the units digit. If two paths agree for exactly k choices before separating, set their distance equal to 1/2^k. A split at the first choice gives distance 1. Identical paths have distance zero.

![Five and twenty-one agree through modulus sixteen and split at modulus thirty-two.](figures/split3.svg)

Write |x|₂ for the distance from x to zero. Subtracting two paths gives zero in precisely the columns where they agree. Thus d(x,y) = |x − y|₂, extending the distance of Chapter 1.

### The triangle rule survives

If x and y agree for at least k choices, and y and z do too, then x and z agree for at least k. Take k to be the shorter of the two shared lengths. This proves the strong triangle inequality. If both lengths are infinite all three paths coincide.

## Every Cauchy sequence arrives

Take a Cauchy sequence of paths. Focus on the column modulo 8. Eventually all paths in the sequence give the same answer there. Record it. Do the same for every column.

### Do the recorded entries fit together?

Take any two consecutive columns. Go far enough down the sequence that both have settled. The two recorded entries occur together in that row. They must be compatible because the row is a path.

### Result 3.1    Completeness of the p-adic integers

We have constructed a single path x. For any k, once column k settles, every later row agrees with x through that column. Its distance to x is at most 1/2^k. The rows converge to x.

A space in which every Cauchy sequence converges to a point of the space is called complete. We have proved that Z₂ is complete.

### How many ordinary integers are nearby?

Take the entry r(k) of x and use it as an ordinary integer. Its path agrees with x through column k. So do all the integers r(k) + t × 2^k for integer t. Every path is approximated arbitrarily closely by ordinary integers. We say they are dense in Z₂.

## Who has a reciprocal?

Try solving ux = 1 in Z₂. In the very first column, an even u gives zero whatever x may be. An odd u passes that test. Can it pass every test?

![Inverses of three at successively higher resolutions, with products one more than a multiple of the modulus.](figures/inverse3.svg)

At each level use the odd entry of u as the multiplier on page 44. Exactly one entry solves the problem. When we reduce a solution by one level, it is still a solution there. Uniqueness makes the answers compatible.

So every odd path has a reciprocal. Such an invertible element is called a unit. In particular, every ordinary fraction with odd denominator belongs to Z₂.

### What is still missing?

Twice any path begins with zero. We cannot yet divide 1 by 2. Completing the integers has supplied many new points while leaving out one of the simplest fractions.

## The first light in a product

Multiplying a binary expansion by 2 shifts each bit up one position and inserts a zero at the beginning. This works column by column. A digit shifted beyond the last visible place has no effect on that column.

![Doubling thirteen moves its lit positions one place to the right when the units position is printed first.](figures/shift3.svg)

The entire infinite path loses no digits. We can undo the shift on any path beginning with zero by removing that zero.

Every nonzero path therefore has a unique expression 2^k u where k counts the initial zeros and u is odd. Its reading is 1/2^k.

### Multiply two paths

Odd times odd is odd, as the first column shows. The product of 2^k u and 2^j v begins with exactly k + j zeros. In particular the product is nonzero, and

> |xy|₂ = |x|₂ |y|₂.

The same formula holds if either factor is zero. We have recovered the multiplication rule for an entirely new collection of numbers.

## Room to the left of the units digit

Allow a finite number of positions below the units place. In symbols we admit all fractions x/2^m with x in Z₂ and m a nonnegative integer. This is the set Q₂ of 2-adic numbers.

To compare x/2^m and y/2^n, bring both to denominator 2^(m+n). They agree exactly when 2^n x = 2^m y. Extra shifts never change this test because shifting is injective.

### A field

Add using a common denominator. Multiply numerators and denominators separately. Replacing a fraction by 2x/2^(m+1) leaves the results unchanged after clearing denominators. Any two equivalent forms can be shifted to a common form, so these operations are well defined. The familiar arithmetic laws follow by clearing denominators.

Every nonzero element is 2^j u for some integer j, now possibly negative, and an odd unit u. Its reciprocal is 2^(−j) times the reciprocal of u. A commutative number system with these arithmetic laws and division by every nonzero element is called a field.

## The completion of the rationals

Put |x/2^m|₂ = 2^m |x|₂. A common shift of numerator and denominator leaves this unchanged. Clearing denominators now gives the strong triangle inequality and multiplication rule from those on Z₂. The elements of reading at most 1 are exactly Z₂, by the first-light description.

Every rational belongs to Q₂. Factor its denominator into a power of two and an odd number. The odd part is invertible. This inclusion preserves readings by the same factor count as in Chapter 1.

### One shift for a whole sequence

In a Cauchy sequence, choose a tail whose terms are within 1 of its first term a. Every term of this tail has reading at most the larger of 1 and |a|₂. Multiply the entire tail by a single power of two large enough to bring that bound down to 1.

The scaled tail is still Cauchy and now lies in Z₂. It converges by page 51. Dividing back scales every distance by a fixed factor, so the original sequence converges too.

Finally, approximate x in x/2^m by ordinary integers and divide them by 2^m. This gives arbitrarily close rationals. A complete space containing a dense copy of the rationals with their chosen distance is a completion.

## Can a square root appear?

The square-position path gave us a new number. Can a familiar polynomial lead us to another one? Try x² = 17. No rational square equals 17. In a square the exponent of the prime 17 is even, even when the square is a fraction.

Start with x = 1. Its square already agrees with 17 modulo 8. We want one more correct bit at a time.

### A surprising place to make the correction

Suppose x is odd and its square agrees through modulus 2^k, with k ≥ 3. Compare x with x + 2^(k−1). The change in the square is

> 2^k x + 2^(2k−2).

The second term is divisible by 2^(k+1) because 2k − 2 ≥ k + 1. The first term is an odd multiple of 2^k. Thus the change flips precisely the next bit of the square among the first k + 1 bits.

Keep x if the bit is right. Otherwise add 2^(k−1). Why did we reach back one place?

## An exact answer from corrections

Changing x by 2^k would change the square by a multiple of 2^(k+1), leaving the bit we need untouched. Reaching back one place gives us control.

![Correcting the trial root of seventeen one bit at a time, beginning at one and reaching one hundred and five modulo the precision indicated.](figures/lift3.svg)

At each step the change in the root is divisible by 2^(k−1). All future changes are divisible by that same power. The trial roots are Cauchy. Call their limit u in Z₂.

### Does the equation survive?

Fix any column. Eventually the trial roots agree there with u, and their squares agree there with 17. Arithmetic in that column gives u² equal to 17 there. Since the column was arbitrary, u² = 17.

Compare the real and 2-adic solutions. The real positive root can be singled out by order. Here every correction is divisible by 4. Our root has remainder 1 modulo 4, and its negative has remainder 3. These are the only roots, since (x − u)(x + u) = 0 forces one factor to vanish.

## Workshop · read an infinite address

### 1   The wrong reply

A friend reports 1, 3, 3, 11, 19 at moduli 2, 4, 8, 16, 32. Find the first impossible step. Keeping the earlier answers, give every legal replacement for the offending reply.

### 2   A fraction on the tree

Find the first six entries of the path for 2/5. Verify them by multiplication. How many initial choices does this path share with the integer 10?

### 3   A path with a rhythm

Beginning at the units position, repeat the three bits 1, 1, 0 forever. Call the resulting path x. Shift it three places and compare. Which rational number have you written?

### 4   A path without a partner

Replace the squares on page 46 by the positions 1, 2, 4, 8, 16, … . Explain why the path exists and why it cannot be rational. Identify exactly where the size of the gaps enters the proof.

## Workshop · what survives a limit?

### 5   One shift

A Cauchy sequence has a tail whose first term is 3/8. Every member of the tail is within distance 1 of that term. What is the smallest nonnegative integer m such that multiplying the tail by 2^m brings it into Z₂?

### 6   A failed square root

Can an element of Q₂ have square 5? First bound the reading of a possible root. Then try a small modulus. Explain why checking only modulo 4 would have been misleading.

### 7   A stable measurement

Let x be nonzero. Show that any sequence converging to x eventually has exactly the same reading as x. What happens for a sequence tending to zero?

### 8   A matrix at every resolution

The two rows of a matrix are (1,2) and (2,1). Can it recover an unknown pair of 2-adic integers from its two outputs? Solve for inputs that give (1,0). Check your answer modulo 8. What would go wrong with the rows (1,1) and (1,3)?

## Worked solutions    /    digits and gaps

### 1   Reduce before accepting

The first four replies fit. But 19 reduces to 3 modulo 16, where 11 was promised. The legal choices modulo 32 are 11 and 27.

### 2   Divide by an odd number

The entries are 0, 2, 2, 10, 26, 26. Multiplying by 5 gives 0, 10, 10, 50, 130, 130. Each reduces to 2 in its column, with 2 itself reducing to 0 in the first. Agreement with 10 lasts four choices. The difference 2/5 − 10 = −48/5 has reading 1/16.

### 3   Shift and subtract

Multiplication by 8 inserts three zeros before the repeating pattern. Fill the first two with ones by adding 3. This gives x = 3 + 8x, hence x = −3/7. Division by 7 is allowed because it is odd.

### 4   A long silence

Each column settles once the lit positions pass it. If the last lit position used is j, the partial sum is less than 2^(j+1). The next power added is 2^(2j). Their ratio is less than 2^(1−j), which tends to zero. The positive-integer contradiction on page 47 applies unchanged.

## Worked solutions    /    units and recovery

### 5   Three places

The first term has reading 8. Every other term in the tail has reading 8 by the unequal-side rule. Three shifts bring the reading to 1. Two leave it at 2.

### 6   Squares modulo eight

The root would have reading 1 since its squared reading is 1. It would be odd. The four odd remainders 1, 3, 5, 7 all square to 1 modulo 8. None gives 5. Modulo 4 we would see 5 and 1 as identical.

### 7   Inside the last fork

Eventually the distance to x is strictly less than |x|₂. The distance to zero must then equal |x|₂ by the triangle rule. At zero there is no positive threshold to use. The sequence of powers of two tends to zero with a different reading at every step.

### 8   Undo the measurement

For outputs a = x + 2y and b = 2x + y, subtraction gives 3x = 2b − a and 3y = 2a − b. Division by 3 works in every column. For (1,0) we obtain (−1/3, 2/3), or (5,6) modulo 8. The outputs 17 and 16 reduce to 1 and 0.

With the second matrix the outputs differ by 2y. They must have the same parity, so (1,0) is impossible.

## What a determinant can tell us

The two matrices in the workshop have determinants −3 and 2. Both are nonzero. Over Q₂ either measurement can be undone. Over Z₂ the second one misses half the output pairs already at the first fork.

There is a question here that we could hardly have asked when we began with a ruler. Which changes of coordinates preserve every level of agreement between two lists of measurements?

Try the first matrix on two inputs whose difference has at least one odd coordinate. Could both output differences be even? Now shift both input differences by the same power of two. What happens to the first place where the inputs disagree?

### Notes and sources    /    Classical

[1] J.-H. Evertse, p-adic numbers, Chapters 1 and 2. Compare the strong triangle inequality and the construction of the p-adic field with the path construction here.

[2] Keith Conrad, The p-adic Expansion of Rational Numbers. The repeating pattern in Problem 3 is an example of the general connection between rational numbers and eventual periodicity.

[4] Andrew V. Sutherland, MIT 18.785, Lecture 8, §8.1 (2021). See the discussion of completions for a general account of the passage from a metric space to a complete one.
