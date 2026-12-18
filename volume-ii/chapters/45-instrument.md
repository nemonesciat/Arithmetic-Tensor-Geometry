# When the instrument goes silent

## A second look at the unit square

Take two copies of the identity board. On the first put a finger at the top left. Follow both wires. Your other finger lands at the bottom right. Two plus signs. Now begin at the bottom right. Two minus signs.

![The two orders give the same product.](figures/fingers45.svg)

Suppose we had written down only the first answer. On this particular board we should have obtained one, exactly the reading we wanted at the end of Chapter 44. Have we been wasting half our time?

Try the board with both rows equal to (1, 1). The first product still gives one. The determinant gives zero. Keeping one convenient term has spoiled the test.

There is nevertheless a way to save the factor of two. The interesting question is when to take it out.

## Divide before putting in the board

Give the upper row the names a, b and the lower row c, d. Leave the four letters independent. Read all four possible starting addresses.

![The four signed products collected by monomial.](figures/collect45.svg)

The two-copy reading is 2ad - 2bc. Every coefficient is even. We can divide the polynomial by two while all the scores are still letters. The resulting polynomial has integer coefficients.

Now compare two instructions. First read modulo two and then divide. Or first divide the integer coefficients and then read modulo two.

In the first instruction the unit board and the empty board have already given the same answer. No operation on that one answer can tell us which board we used. The second instruction preserves the determinant.

Go back to the two orders on [page 888 (Chapter 42)](42-wires.md). There, reversing three wires gave opposite signs. Here two reversals gave equal signs. At the prime two these quite different ways of getting zero have become indistinguishable.

## How much belongs to the instrument?

Take a nonzero polynomial with integer coefficients. Collect like products. Call the positive greatest common divisor of the remaining coefficients its content. After dividing by the content we call the polynomial primitive.

> 6x² - 9xy + 3y² = 3(2x² - 3xy + y²).

At a prime p the exponent of p in the content is the least exponent among the nonzero coefficients. It measures how many factors of p we can remove without knowing the input.

![The factors visible before and after a board is supplied.](figures/content45.svg)

For the two-copy drawing its content is two. On a diagonal board with entries 1 and 12 the reading is 24. One factor of two belongs to the drawing. Two more remain in the determinant of the board.

Over the reals dividing an invariant by a positive integer preserves invariance and its zero set. At a prime we must keep track of which integer polynomial we chose.

## An instrument with no common factor

Try a different test. Give it a single integer x and let it read

> x² - x.

Its coefficients are 1 and -1. There is nothing to remove. Yet the answer is even for every integer x. The two available residues have conspired against us.

![The test vanishes on both settings modulo two and misses one setting modulo three.](figures/field45.svg)

There are two possible meanings of a zero polynomial in an experiment. Every coefficient may have vanished. Or the polynomial may give zero at every input we have available. On a small field those statements differ.

### Result 45.1    A degree test for nonvanishing

Here is a useful safeguard. A nonzero polynomial of degree less than p in one variable cannot vanish at all p residues. A polynomial of degree r over a field has at most r distinct roots unless it is zero. Each root lets us divide out a linear factor.

What should the degree condition say if we have a whole board of variables?

## Cover one dial

Suppose a polynomial over the field of p residues has degree less than p in each variable separately. Suppose it reads zero at every setting.

Cover the last dial. Fix the other settings. As the last dial runs through its p values we get a polynomial in one variable with too many roots. Every coefficient of that polynomial is zero at the fixed settings.

Remove the cover. Each coefficient is itself a polynomial in the other dials. It vanishes at every setting of those dials. Repeat until we have no variables left. All the original coefficients were zero.

### A distinction worth testing

The determinant of a two by two board has total degree two. Its degree in each of its four entries is only one. Even at the prime two the argument works. A nonzero coefficient guarantees some board on which the answer survives.

That word some cannot be dropped. We could have a perfect instrument and be holding the wrong board.

## Did the ring cost us twelve?

The six-chair ring on [page 917 (Chapter 43)](43-chairs.md) gave 12 times a product of five scores. Is twelve the content of the entire drawing?

The calculation on that page had already put eleven of the sixteen scores equal to zero. Erase enough terms from a polynomial and the greatest common divisor of the coefficients can grow.

![Two polynomials that agree on the horizontal axis have different contents.](figures/erase45.svg)

To see what the ring really does, give the first two digits the job of naming a row and the last two the job of naming a column. We have a four by four matrix X. A double wire takes 11 to 22 and 12 to 21, with signs plus and minus respectively. The reverse journeys have the same signs. Call this signed permutation J.

Go round the ring. Each chair contributes X or its transpose according to our direction of travel. Each edge contributes J. Closing the walk sums over the starting digit pair again. That is a trace.

## A smaller board answers

Choose the starting direction so that we cross the row wires first. After two chairs we are back on the column side. Our two-chair step is

> M = transpose(X) J X J.

The last J prepares the next step. Three such steps close the ring, giving the trace of the cube of M. Here the trace means the sum of the diagonal entries. Expanding the three matrix products sums over exactly the six edge labels.

Put unit scores at 1111 and 2222 only. There is an easier check than multiplying matrices. Around the ring every chair must differ from its neighbor. There are two alternating seatings. Every double connection gives plus one. The answer is two.

So twelve cannot divide every coefficient. In fact the content is exactly two. Rotate any contributing seating by three chairs. The partners still lie on double edges, but the two kinds of edges trade places. We need a different symmetry to pair equal terms.

Try reflecting the ring in a line through the midpoints of two opposite edges.

## A mirror without a fixed seating

The mirror leaves the types of the two crossed edges unchanged and exchanges the other edges in pairs of the same type. A double wire can be read backwards with no change of sign.

![A reflection swaps the two ends of each edge crossed by the mirror.](figures/mirror45.svg)

A seating fixed by this reflection would give equal addresses to the two ends of a crossed edge. The two wires there would both fail. So every nonzero ordered term has a distinct partner with the same product and sign.

Every coefficient is even. The reading two on the previous board proves that no larger positive integer divides them all.

On the corner and four neighbors of Chapter 43 the primitive ring therefore reads six times the score product. The factor three was real on that family. It was never a universal property of the instrument.

## When two boards agree at a prime

If corresponding scores of two integer boards agree modulo m, every integer polynomial gives equal readings modulo m. For a product, replace the scores one at a time. Every change contains a difference divisible by m. Add the changes.

Run that reasoning backwards with caution. Two diagonal boards with diagonals (1, 1) and (-1, -1) have equal determinants but different entries modulo three.

![A determinant cannot locate the position of an error.](figures/congruent45.svg)

Even exact agreement of every invariant can miss a change of axes. Multiplying both rows by minus one is an allowed move. We have asked these instruments to ignore precisely that difference.

In Chapter 15 one inspector cared about every entry. The other inspector gathered errors across the entire board. How can we use an invariant without throwing away the information either inspector needs?

## Workshop    /    Test the instrument

### 1    A factor of six

Find the content of 12x² + 18xy - 30y². At (2, 1) separate the powers of two and three in the content from those left in the primitive reading.

### 2    A silent product

Give a primitive integer polynomial in one variable that vanishes at every residue modulo five. Can its degree be less than five?

### 3    Many dials

Take a polynomial over the field of two elements that uses each variable at most to the first power in every term. Suppose its only nonzero value is one at the all-one input. Determine the polynomial. Prove uniqueness.

### 4    The double wire

List the four columns of J in order 11, 12, 21, 22. Show that applying it twice gives the identity. Which ordinary lengths does it preserve?

## Workshop    /    Test the board

### 5    The ring at a prime

Give the corner and four neighbors unit scores. Compare the full ring and primitive ring modulo two, three and five. At which of these primes does taking out the content restore a nonzero reading?

### 6    A more revealing pair

Repeat problem 5 on the two opposite unit lamps of page 959. Why does the answer change?

### 7    A safe implication

Two integer boards differ by multiples of eight at every address. Their two-copy square readings differ by 16. Could their determinants differ by 4? Could they differ by 8? Exhibit a pair if possible.

### 8    A cheap change of basis

Give two integer square boards with identical readings under every determinant-one invariant, one with two nonzero entries and one with three. Can the extra entry be arbitrarily large?

## Worked solutions    /    Test the instrument

### 1    A factor of six

The content is six. The primitive reading at (2, 1) is 8 + 6 - 5 = 9. The full answer 54 has one factor of two and three factors of three. One of each came from the content. The remaining two threes came from the evaluation.

### 2    A silent product

Multiply x, x - 1, x - 2, x - 3 and x - 4. Its leading coefficient is one. Every input makes some factor zero. A lower degree would contradict the root count, since a primitive polynomial keeps at least one nonzero coefficient at five.

### 3    Many dials

The product of all the variables works. Subtract it from any other candidate. Each degree is still at most one. Page 957 says that a polynomial of these degrees vanishing at every setting has every coefficient zero.

### 4    The double wire

The columns are the fourth unit vector, the negative third, the negative second and the first. Each sign occurs again on the return trip. A signed permutation preserves every sum of powers of the absolute entries and their maximum. Here the square has no privileged role.

## Worked solutions    /    Test the board

### 5    The ring at a prime

The answers are twelve and six. Both vanish at two and three. At five the residues are two and one. Removing the content restores no missing reading on this board at these three primes.

### 6    A more revealing pair

The answers are two and one. At two only the second survives. Both survive at three and five. The smaller board detects the difference between the factor common to all coefficients and the extra factors on a chosen family.

### 7    A safe implication

The determinant difference is eight in the same order as the stated reading difference. Four is impossible. Use the identity and the diagonal board (1, 9), subtracting the former from the latter.

### 8    A cheap change of basis

Begin with the identity. Add m times its bottom row to its top row for any nonzero integer m. The new upper right entry is m. All our invariants keep the same reading. The ordinary squared length has risen from two to 2 + m².

## What did the inspector see?

Take the two boards from the last problem. If m is a multiple of eight the inspector working modulo eight sees no change. The ordinary inspector can see an arbitrarily large change. The invariant inspector sees no change for any m.

Let m run through 8, 64, 512. Watch just the new entry. Each step multiplies its ordinary size by eight and divides its size at two by eight. Their product stays one. We have met the conservation law of Chapter 4 inside a single moving entry.

Now watch the determinant. It stays one even before we compare places. The same board has given us two quite different reasons for a one.

### Notes and sources    /    Derived here

The wire rule is on [page 808 (Chapter 38)](38-wires.md). For the arithmetic of minors return to Chapters 23 and 24. The degree argument on page 957 is repeated univariate interpolation over a field. The proof of the ring content uses the indicated reflection and an integer evaluation. No classification of invariants over a finite field is assumed.

When we drew a wire on [page 916 (Chapter 43)](43-chairs.md), we never asked how long it was. In Volume I the very first bill for a wire depended on its length. How did the same word come to mean two such different things?
