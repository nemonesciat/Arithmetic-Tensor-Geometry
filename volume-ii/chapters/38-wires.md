# What the wires remember

## Two zeros that mean different things

Here are two four-switch tensors in the square arrangement of [page 788 (Chapter 37)](37-certificates.md). A blank square means zero. Each board gives the same answer to the opposite-pair test.

![A zero board and a diagonal board with scores one, one, one and minus one.](figures/twin38.svg)

On the left there are no lamps. On the right the two opposite products are −1 and 1. Their sum vanishes. Yet the second board has determinant −1, so its squared length can never fall below four.

Suppose we had found the pair sum but had never thought of flattening a tensor into a square. How might we discover a stronger test?

We shall draw two copies of a tensor and connect corresponding slots. Then we shall add two more copies. A change in the pattern of connections will distinguish these boards. With a little more work the wires will give us the entire determinant, including its sign.

## A wire with a direction

A wire will do one small calculation. Read a digit at its tail and another at its head. If they agree, return zero. If they differ, return a sign. Call the result [i, j] when the digits are i and j in that order.

![The inputs 11, 12, 21 and 22 give zero, plus one, minus one and zero respectively.](figures/bracket38.svg)

The rule is just the difference j − i for these two digits. Reversing the wire reverses the sign. What makes this particular rule useful?

Put a two-entry list u at the tail and another list v at the head. For each choice of digits multiply the selected entries by the wire weight and add all four results. Only two survive.

> u(1)v(2) − u(2)v(1) = det[u  v].

A determinant-one change applied to both lists leaves this answer alone. The arrow records which column comes first. An ordinary dot product would instead keep the two equal-digit choices. The distinction will matter at every connection.

## How to read a closed drawing

Put a copy of T on each side. Join the first slots, the second slots, the third slots and the fourth slots. Each arrow points from the first copy to the second. The drawing shows one possible choice of addresses.

![Copy one uses 1212 and copy two uses 2121. The four wire signs are plus, minus, plus and minus.](figures/two38.svg)

For this choice, multiply the two scores T(1212) and T(2121). Multiply again by the four wire weights. Two minus signs cancel. This choice contributes the product of the scores with a plus sign.

Repeat for every ordered choice of two addresses and add. Once every slot has been paired, no digit is left for the reader to supply. The drawing returns a single number. Summing over paired positions in this way is a contraction.

There appear to be 16 × 16 choices. After we pick the first address, however, only one second address can contribute. Every digit has to change. We have come back to opposite lamps.

## Why a factor of two appears

Take the pyramid from Chapter 37, page 787. A wire contributes a minus sign exactly when the first copy supplies a 2 and the second a 1. Thus the number of minus signs is the number of twos in the first address, provided every wire survives.

![Four nonzero ordered contributions from the five lamps add to six.](figures/signs38.svg)

| Copies read in order | Wire signs | Contribution |
| --- | --- | --- |
| 1111, 2222 | + + + + | 2 |
| 2222, 1111 | − − − − | 2 |
| 1212, 2121 | + − + − | 1 |
| 2121, 1212 | − + − + | 1 |

The lamp at 1112 has no lit opposite. The remaining four choices contribute six. In Chapter 37 the pair sum H was three. We have counted each pair twice, once in each order.

Reversing all four wires contributes four changes of sign. The product keeps its sign. For every four-switch tensor the answer from the drawing is therefore 2H.

### Remove a slot

Try the construction with three binary switches. The reversal now contributes three minus signs. The two orders have equal score products and opposite signs. The entire drawing vanishes for every tensor.

A rule can preserve a number perfectly and still tell us nothing. We need a way to change the drawing without losing the preservation law.

## Why a whole drawing survives

Make any even number of copies. At each slot pair up all the copies, using each once. Connect only positions belonging to the same slot. Different slots may choose different partners.

Think of operating on the first slot. Every wire in that slot has the same mixing matrix M at both ends.

![The wire reads the same determinant on u and v as on Mu and Mv when the determinant of M is one.](figures/local38.svg)

Fix all digits in the other slots. Each copy now supplies a two-entry list. The first-slot wires split those lists into disjoint pairs. Summing over the two digits at each pair gives its determinant. Since the pairs share no copies, the full sum over the first slot is a product of those determinants.

Each determinant survives M. The other wire weights are fixed during this calculation. Multiply by them and sum over the remaining digits. The final answer survives as well.

Repeat for any slot. We have a recipe for invariant polynomials with integer coefficients. Each copy contributes one score to a term, so a nonzero reading from four copies has degree four.

## Three ways to pair four copies

Number the copies 1 through 4. Here these numbers name copies, while the digit at any port is still either 1 or 2. Always direct a wire from the smaller copy number to the larger.

![A joins 1 to 2 and 3 to 4. B joins 1 to 3 and 2 to 4. C joins 1 to 4 and 2 to 3.](figures/routes38.svg)

A crossing joins nothing. Only the dots are endpoints. For a list x of four digits, one supplied by each copy, let A(x) be the product of the two wire weights in the first row. Use B(x) and C(x) for the other rows.

> A(x) = [x₁, x₂] [x₃, x₄].

For instance, give the copies the digits 1, 1, 2, 2. The first row pairs equal digits and gives zero. Both remaining rows give one.

The choice of the first partner determines the last pair. There are exactly three possibilities. With four slots we can write a complete drawing as a word of four letters.

## Change just two rows

Read each panel from top to bottom, one row per slot. Hold the same copy number as you read down a column. Its four digits together select one score. All four copies use the same original tensor.

![AAAA repeats the same two isolated pairs. ABBA links all four copies by using a different pairing for its middle slots.](figures/four38.svg)

Write W(AAAA) for the sum prescribed by the first drawing. Copies 1 and 2 have no connection to copies 3 and 4. We may perform the two sums separately and multiply.

> W(AAAA) = (2H)².

Squaring a known answer cannot distinguish the opening boards. In the second drawing, start at copy 1. An A wire reaches copy 2. A B wire from there reaches copy 4. A further A wire links copies 3 and 4. The four scores can no longer be summed in two separate pairs by this argument.

Does the new drawing actually distinguish the boards? We can answer that with just four surviving choices.

## Follow one lit address

Suppose the flattened board is diagonal, with scores a, b, c and d at 1111, 1212, 2121 and 2222. On each copy the third digit must repeat the first and the fourth must repeat the second.

For ABBA each repeated digit must obey both A and B. If copy 1 supplies a 1, copies 2 and 3 must supply a 2 and copy 4 must supply a 1. Starting with 2 reverses all four digits.

![Starting from 1111 forces the four addresses 1111, 2222, 2222 and 1111.](figures/test38.svg)

The lists 1221 and 2112 both give −1 under A and under B. Four such signs multiply to one. The first address determines the other three. Starting at either end of the a,d pair contributes a²d². The other two starts give b²c² each.

> W(ABBA) = 2(ad)² + 2(bc)².

For the signed board on page 807 this is four. For the empty board it is zero. Cancellation hid the two products from H. Our new wiring squares them separately before adding.

## One drawing too many

Three pairings per slot suggest 81 four-letter words. Some give the same information. A short identity already reduces the list.

To obtain any nonzero pairing on four digits we need two ones and two twos. Otherwise every pairing contains a repeated digit on some wire. Exchanging all ones and twos reverses two wire signs, leaving their product unchanged. That leaves three rows to check.

![For 1122, 1212 and 1221 the last column B minus A agrees with C.](figures/agree38.svg)

| Digits | A | B | C | B − A |
| --- | --- | --- | --- | --- |
| 1122 | 0 | 1 | 1 | 1 |
| 1212 | 1 | 0 | −1 | −1 |
| 1221 | −1 | −1 | 0 | 0 |

> C(x) = B(x) − A(x).

Substituting this identity in any slot replaces a drawing containing C by the difference of two drawings. All the other slots stay as they were. Repetition leaves at most sixteen words using only A and B.

This is the two-dimensional determinant relation behind the impossible shadows of Chapter 6. Here each digit names a coordinate vector, and the bracket measures the signed area of a pair of those vectors.

We can put the subtraction to another use. It will give us a way to recognize when all four rows of the large board are different.

## Make an exchange change the sign

Write down four row addresses, one per copy. Call the list of their first digits x and the list of their second digits y. Define

> E(x, y) = A(x)B(y) − B(x)A(y).

Exchange the first two copies, moving both digits of each address together. A reverses its first wire and changes sign. B becomes C, which equals B − A. The table records the three neighboring exchanges.

![The outer exchanges send A to minus A and B to B minus A. The middle exchange swaps A and B. Each reverses E.](figures/alternate38.svg)

| Exchange | New A | New B | Effect on A B − B A |
| --- | --- | --- | --- |
| 1 and 2 | −A | B − A | Reverses sign |
| 2 and 3 | B | A | Reverses sign |
| 3 and 4 | −A | B − A | Reverses sign |

For the first exchange the new expression is

> −A(x)(B(y) − A(y)) + (B(x) − A(x))A(y).

The two A(x)A(y) terms cancel. What remains is −E. The last exchange works the same way. The middle exchange simply swaps A and B.

Any rearrangement can be made by neighboring exchanges. E therefore behaves like the sign in a determinant expansion. We need one value to determine its orientation.

## Fix the orientation

Put the row addresses in the usual order 11, 12, 21, 22. Their first digits read 1122. Their second digits read 1212. Use the pairing table on page 815.

![For the ordered list the first digits give A zero and B one. The second give A one and B zero.](figures/order38.svg)

| Pair list | Digits | A | B |
| --- | --- | --- | --- |
| First positions | 1122 | 0 | 1 |
| Second positions | 1212 | 1 | 0 |

We obtain E = 0 × 0 − 1 × 1 = −1. An even permutation still gives −1 and an odd permutation gives 1.

If two row addresses agree, exchanging those copies leaves the list unchanged. The exchange also reverses the sign, since a swap of any two positions takes an odd number of neighboring swaps. The only possibility is E = 0.

We have constructed a test with two functions. It rejects repeated rows and attaches a sign to every ordering of four distinct rows.

Use the very same test on the last two digits of the copies to check the columns. Each test starts with a minus sign on the usual order. When we multiply the row and column tests those two minus signs cancel.

## Two tests on the same four copies

For every ordered choice of four addresses multiply the four scores by the row test and the column test. Add all results. Call the sum J. We shall count it twice.

First expand the product of the two tests. Each contributes AB minus BA on its two slots. Distributing gives

> J = W(ABAB) − W(ABBA)

>     − W(BAAB) + W(BABA).

![The two drawings ABAB and ABBA use the same first two rows and exchange the last two pairings.](figures/double38.svg)

Exchange the names of copies 2 and 3 throughout a drawing. The A and B patterns trade places without reversing any arrow. The sum cannot change, since we are only renaming the four choices of address. Thus W(BABA) equals W(ABAB), and W(BAAB) equals W(ABBA).

> J = 2(W(ABAB) − W(ABBA)).

We used the fact that all four copies contain the same tensor. For four different inputs a renaming would also permute the inputs.

## Where the twelve comes from

Count J again. Only choices using all four rows and all four columns survive. Hold the rows in the usual order. Each ordering of the columns gives four entries, one per row and one per column. The product of the tests is the sign of that column ordering.

Summing over columns gives the determinant D of the flattened board. If we first exchange two rows, the determinant from the column sum reverses sign. The row test supplies a second reversal. We still get D.

![Every ordering of the four rows contributes D after summing over the columns. All twenty-four give 24D.](figures/count38.svg)

| Rows in order | Column orders | Signed sum |
| --- | --- | --- |
| 11, 12, 21, 22 | 24 | D |
| 12, 11, 21, 22 | 24 | D |
| All 24 orders | 24 each | 24D |

All 24 row orders contribute equally. Thus J = 24D. Compare with page 818 and divide by two.

### Result 38.1    The difference of two contractions

> W(ABAB) − W(ABBA) = 12D.

For the signed diagonal board, D = −1 and W(ABBA) = 4. So W(ABAB) must be −8. A closed drawing can have a negative reading. Its arrows carry signs.

Even the divisibility has an explanation. On integer arrays the difference of the two sums is always divisible by twelve, however irregular the entries.

## Return to the pyramid

On [page 800 (Chapter 37)](37-certificates.md) we left the capacity of our five-lamp example between 6 and 20/3. Every invariant we have just built survives each allowed move. Which lamp could disappear without disturbing those readings?

Repeat only the first squeeze on [page 799 (Chapter 37)](37-certificates.md). The four diagonal scores are now √2, 1, 1, √2. Their squares alone add to 6. The extra score at 1112 is √2. This time leave the shear aside.

Use factors s and 1/s on the second switch and the reciprocal factors 1/s and s on the fourth, with s positive.

![The two digits agree at each diagonal address. Only 1112 receives the extra multiplier s squared.](figures/fade38.svg)

The second and fourth digits agree on the diagonal. The two factors cancel. At 1112 the second digit is 1 and the fourth is 2, so both supply s. The extra score becomes √2 s².

We have found a family of legal moves that can dim the extra lamp as much as we wish. The following page explains why every closed pairing had already lost sight of it.

## A lamp no closed drawing can see

Follow the squared length along the new path. It is 6 + 2s⁴. No positive s in this family removes the last lamp completely.

![As s halves, the extra squared weight falls by a factor of sixteen. The total approaches six.](figures/end38.svg)

Chapter 37 used H = 3 to prove that no allowed move could bring the squared length below 6. The path approaches 6, so the capacity is exactly 6.

### Read the wires directly

In any contributing choice of addresses, every wire uses a 1 and a 2. Thus each slot must supply exactly half ones and half twos across the copies. In particular the second and fourth slots must supply equal numbers of twos.

Every diagonal lamp contributes equally to those counts. The extra lamp contributes one more 2 to the fourth slot than to the second. No occupied address compensates for it. A surviving term cannot use the extra lamp even once.

The same mismatch that let us dim the lamp has excluded it from every closed pairing. This argument applies to any even number of copies.

## Workshop    /    Tracing a wire

### 1    Reverse the arrows

On a four-switch tensor the two-copy drawing gives 2H. Reverse just one wire. What does the new drawing give? What if two wires are reversed?

### 2    The other two pairings

For the list 2121 compute A, B and C directly from the arrows. Check C = B − A. Explain why the list 2111 gives three zeros.

### 3    Start at a different corner

In the ABBA drawing of page 814 start the first copy at 1212. Write all four addresses in order. Verify the sign and give the resulting monomial in a, b, c and d.

### 4    A reading with no new information

A drawing uses B at every slot. Describe its two independent pairs of copies. Without expanding its terms, find W(BBBB) in terms of H. What is W(CCCC)?

## Workshop    /    What the wires miss

### 5    A divisibility check

An integer tensor gives W(ABBA) = 10. A calculation reports W(ABAB) = 28. Can both numbers be correct? What value of W(ABAB) would be required if D = 2?

### 6    Count the choices

For four copies and four slots there are sixteen digits to choose in a direct expansion. If the drawing is fixed, how many independent digit choices remain after every wire has been required to give a nonzero weight? Count before checking which tensor entries vanish.

### 7    The pyramid again

Use the pyramid scores on [page 787 (Chapter 37)](37-certificates.md). Calculate W(AAAA), W(ABBA) and W(ABAB) without listing the sixteen-digit choices. Which step lets you ignore the extra lamp?

### 8    Put in the opposite

Add a sixth lamp of score one at 2221 to the original array. Can the counting obstruction on page 821 still exclude 1112? Find the new pair sum H. What happens to the sixth lamp under the second and fourth switch adjustment alone?

## Worked solutions    /    Tracing a wire

### 1    Reverse the arrows

Reversing one arrow negates its bracket, so every term changes sign. We get −2H. A second reversal restores 2H. This is one reason to specify the direction convention even when only magnitudes will eventually be used.

### 2    The other two pairings

For 2121 the A wires both read 21 and give a product of 1. B has equal ends on each wire, giving zero. C reads 21 and 12, giving −1. Indeed, 0 − 1 = −1. For 2111 there is only one 2. The wire without it must have two ones.

### 3    Start at a different corner

The four addresses are 1212, 2121, 2121, 1212. In the first and third slots the copies read 1221. In the second and fourth they read 2112. Each slot gives −1, so the product of signs is positive. The scores give b²c².

### 4    A reading with no new information

B pairs 1 with 3 and 2 with 4. Each independent pair gives 2H. The product is 4H². C pairs 1 with 4 and 2 with 3, again giving 4H². The drawn crossings for B contribute no extra factor.

## Worked solutions    /    What the wires miss

### 5    A divisibility check

The difference is 18. It cannot equal twelve times an integer. With D = 2 we would need 10 + 24 = 34.

### 6    Count the choices

There are eight wires. Pick a digit at each tail. Its head must then take the other digit. The wires have distinct endpoints, so there are 2^8 = 256 choices, down from 65,536. Zero entries may eliminate many more.

### 7    The pyramid again

The opposite sum is H = 3, so W(AAAA) = 36. Page 821 excludes the extra lamp from every surviving term. On the original diagonal, ad = 2 and bc = 1. The calculation on page 814 gives W(ABBA) = 2(4 + 1) = 10. Since D = 2, the other reading is W(ABAB) = 10 + 24 = 34.

### 8    Put in the opposite

The new address supplies the missing excess in the second slot. In fact the two-copy drawing now uses the pair 1112 and 2221. Its contribution to H is −1, so H falls from 3 to 2. The new lamp receives the multiplier 1/s². The move that dims 1112 now makes 2221 grow. This rules out that particular route to the old limiting board.

## What a closed drawing guarantees

We began with a local rule for two digits. Each arrow measured a signed area after summation. Putting the arrows together produced polynomials that survive every allowed move. Changing the partners recovered a determinant that had originally appeared to require a different construction.

Even a large collection of such readings can have a common blind spot. The last lamp on page 820 disappears from every one of them. The limit argument gives a second explanation. Any continuous invariant has the same value all along the path and therefore at its endpoint in the orbit closure.

### Notes and sources    /    Derived here

For the four binary slots and their polynomial invariants see Luque and Thibon, reference 43 on [page 806 (Chapter 37)](37-certificates.md). The wire weights here are the entries of the alternating determinant form. Our factor of twelve uses the copy order, address order and arrow directions fixed in this chapter.

We have constructed a family of invariants. We have not proved that every invariant polynomial can be expressed by such drawings. Nor does failure to find a nonzero reading at one degree establish collapse.

For a surviving term the occupied addresses have to share each slot evenly. Can we find out whether such a sharing is possible before choosing any wires at all?
