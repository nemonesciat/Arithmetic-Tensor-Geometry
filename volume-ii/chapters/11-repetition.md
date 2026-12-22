# The cost of repetition

[Rank and iteration · four-page book insert](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/Rank-and-iteration.pdf) · [The sharp universal rank exponent](11a-universal-rank.md)

## A saving of one

Imagine that making two copies of something separately costs 1505. Making them together costs 1504. Is that enough of a saving to matter?

![Two nearly equal costs shown on a number line with consecutive marks 1503, 1504, 1505 and 1506.](figures/unit11.svg)

For the lattices in this chapter, cost means Euclidean length. Independent choices of arrows combine by tensor product, so their costs multiply. A saving on one pair can be used again on the next pair.

There is a catch. On page 224 the first arrow came from a lattice and the second came from its dual. If we want to repeat a single lattice, we owe ourselves an explanation of how to arrange the first saving.

### The plan

We shall recover two integer grids from Chapter 10, place them at right angles inside one larger grid, and find a short table in its tensor square. Then we shall ask how much of that saving survives when the number of copies is odd, or very large, or both.

## Bring back the two grids

Here are the facts we need from pages 218 to 223. In 1024 coordinates we found, by an existence proof, two full integer lattices P and Q. They have two special properties.

First, every nonzero arrow in either grid has squared length strictly greater than 1504. Because the entries are integers, its squared length is at least 1505.

Second, Q is the dual of P enlarged by a factor of 47. In symbols, Q = 47 P*. Take a basis of P and its dual partners as on page 216. Multiply each partner by 47. The new partners belong to Q.

![A basis paired with its dual sums to the identity. Scaling every partner by 47 scales the whole sum.](figures/partner11.svg)

Pair each basis arrow with its enlarged partner and add the resulting tables. The result is 47I, where I is the identity in 1024 coordinates. Its only nonzero entries are 1024 copies of 47.

> ‖47I‖ = 47√1024 = 47 × 32 = 1504.

We know where to find the cheap table. We still have two different grids.

## One lattice with two compartments

An arrow in our new lattice L is a pair (x,y) with x in P and y in Q. Write the coordinates of x first, followed by those of y. Either part can be zero. This construction is called an orthogonal direct sum.

![A two-dimensional example of the direct sum of the grids of multiples of two and three. Axes mark the two independent coordinates.](figures/split11.svg)

The drawing uses one coordinate per grid. The actual construction has 1024 in each, giving 2048 altogether. The same calculation works in both.

> ‖(x,y)‖² = ‖x‖² + ‖y‖².

A nonzero pair has at least one nonzero part. Its length is at least the smaller of the two shortest lengths. We attain that smaller length by taking a shortest arrow in the corresponding grid and putting zero in the other part.

Write a for the shortest nonzero length in L. In our large example a² ≥ 1505. Placing the grids side by side has introduced no unexpected short arrow.

## A table with one occupied corner

Take two arrows from L. Their outer product has four rectangular blocks. The row position tells us which part of the first arrow we used. The column position does the same for the second.

![The four blocks of a general product beside the single surviving block when the first arrow is (x,0) and the second (0,y).](figures/corner11.svg)

Choose (x,0) as the first arrow and (0,y) as the second. Only the upper right block survives. It contains exactly x ⊗ y.

Now do this for every pair used on page 232. The sum T has 47I in that corner and zero everywhere else. Adding zeros changes no length.

> T belongs to L ⊗ L          ‖T‖ = 1504.

Both inputs now come from the same lattice. A pure nonzero product of any two members of L has length at least a², hence at least 1505.

The zero blocks are important. They let the calculation from Chapter 10 survive unchanged inside the larger space.

## Four slots in a small square

There are two different operations in the last two pages. It is worth doing both with numbers small enough to see.

Take the direct sum of the multiples of 2 and the multiples of 3. A basis consists of A = (2,0) and B = (0,3). Its tensor square has four basis tables.

![Four two-by-two basis tables with one nonzero entry apiece, equal to 4, 6, 6 and 9.](figures/four11.svg)

By taking integer combinations, we may place any multiple of 4 in the first slot, any multiple of 6 in each off-diagonal slot and any multiple of 9 in the last slot. Each choice is independent.

The shortest nonzero table has length 4. We can occupy the upper right corner at cost 6, but the upper left corner is cheaper.

### What made the large example work?

The direct sum gives access to every corner. It promises no saving by itself. The essential extra fact on page 232 was that the mixed table already cost less than the square of the shorter minimum.

## Copies have addresses

Let L now be any Euclidean lattice of positive rank d. By the third tensor power we mean the lattice generated by products x ⊗ y ⊗ z with all three factors in L. The arrows can differ. Only the lattice is repeated.

Choose a lattice basis. At each position in a product choose one of its d basis arrows. For d = 2, three positions give eight addresses.

![A cube with the eight binary addresses of three slots. The first slot separates the two square faces.](figures/cube11.svg)

In the picture 0 selects the first basis arrow and 1 selects the second. The labels are addresses, so even 000 names a nonzero product.

For n positions the corresponding products form a lattice basis of the n-th power. Expanding each factor in the original basis gives integer coefficients. Independence follows by pairing with the corresponding products of dual partners. Each partner reads one coefficient and ignores all others.

### Two ways to see eight entries

A two-by-two-by-two array can be read as two square layers or as a table with two rows and four columns. Regrouping the slots only rearranges entries in perpendicular unit coordinates. The sum of their squares is unchanged.

## The inequality we inherit

Write a(n) for the shortest nonzero length in the n-th tensor power of L. Thus a(1) is the ordinary minimum. Set a(0) = 1 so an empty group of slots contributes a factor of one.

Take a shortest array U on m slots and a shortest array V on n more. Their tensor product belongs to the power on m + n slots. To see this, expand both in their product bases and concatenate each pair of addresses.

![Joining the addresses 10 and 011 gives the five positions of 10011.](figures/join11.svg)

### Result 11.1    Submultiplicativity under grouping

Each entry of U multiplies a whole copy of V. Summing squares gives ‖U ⊗ V‖ = ‖U‖ ‖V‖. We have found one nonzero candidate, so

> a(m + n) ≤ a(m) a(n).

This property is called submultiplicativity. Equality would say that separating the two groups costs nothing. A strict inequality means the best separate choices can be beaten by allowing a general sum across the division.

On page 234 we proved a(2) < a(1)² for a particular L.

## Reusing a saving

Take q copies of the table T from page 234 and tensor them together. We obtain a candidate on 2q slots of length 1504^q. The cheapest completely pure product on those same slots has length a(1)^(2q), at least 1505^q.

The ratio of the actual minimum to the pure minimum is therefore at most

> (1504 / 1505)^q.

![The upper bound on the relative length descends as the number of pairs increases, crossing one half.](figures/decay11.svg)

When q = 1504 the ratio is already less than one half. Take its reciprocal and expand (1 + 1/1504)^(1504). The constant term contributes 1. The linear term contributes another 1. All remaining terms are positive.

For an odd number of slots, append one shortest arrow. The numerator and the pure benchmark both acquire the same extra factor in this comparison.

The ratio tends to zero. Yet the exhibited length 1504^q grows. What, then, should we measure if we want to compare different numbers of slots?

## Back to the scale of one copy

If n equal factors have product a(n), how large is each one? Write r(n) for the positive n-th root of a(n). This is the length per copy on a multiplicative scale.

> r(n) = a(n)^(1/n).

To see why the root matters, imagine a supplier offering a single slot at cost 2 and a pair at cost 3. Costs multiply and an order must be filled exactly. Two singles cost 4, so we use as many pairs as possible.

![Orders from one to six filled with pairs and singles. The per-slot root dips and rises.](figures/orders11.svg)

The cost per slot drops from 2 to √3, then rises to the cube root of 6. The supplier's best costs obey the inequality on page 237 because two orders can always be combined.

### A warning about the graph

This is a model of the inequality. We have not claimed that a lattice realizes these prices. The point is that submultiplicativity alone does not make successive roots decrease. We need a different reason to expect a limit.

## Can the roots fall to zero?

For an integer lattice every tensor power has integer entries, so a nonzero array has length at least one. But a Euclidean lattice may have a very small unit of length. We need a bound that respects the scale.

Choose a lattice basis and its dual partners. Let D be the greatest length among those partners. An array X in the n-th power is an integer combination of the product basis on page 236.

![A dual product selects exactly one nonzero coefficient from a two-by-two integer coefficient table.](figures/read11.svg)

If X is nonzero, some coefficient is a nonzero integer. Pair X with the dual product Y for that slot. The absolute value of the pairing is at least one. By Cauchy-Schwarz,

> 1 ≤ |X · Y| ≤ ‖X‖ ‖Y‖ ≤ ‖X‖ D^n.

Taking the minimum and then the n-th root bounds every r(n) below by 1/D. Repeating one shortest arrow bounds it above by a(1).

> 0 < 1/D ≤ r(n) ≤ a(1).

## One grid, two estimates

The unit square grid has the ordinary perpendicular unit basis. Its dual partners are the same two arrows. Thus D = 1 and the bounds on page 240 agree. Every tensor power has minimum 1.

Now describe that same grid by the basis (1,0), (3,1). We met its partners on page 215. They are (1,-3) and (0,1).

![Two bases of the same square grid and the corresponding intervals for the length per copy.](figures/basis11.svg)

The longest partner has length √10. This time our argument only places the roots between 1/√10 and 1.

### What has changed?

Each new basis arrow is an integer combination of the old ones, and conversely. Expanding products in either direction proves that the sets of permitted arrays agree in every power. The true minima are identical.

The lower estimate came from one choice of measuring arrows. It can be weak and still do the job we need. One fixed positive lower bound keeps the roots away from zero, however many copies we take.

## Four blocks and a remainder

We can group 23 tensor factors just as in Volume I. Four blocks of five leave three factors to handle together.

![Twenty-three positions grouped into four blocks of five and a last group of three.](figures/repeat11.svg)

Choose a shortest five-slot array and use it four times. Then use a shortest three-slot array. The result gives

> a(23) ≤ a(5)^4 a(3).

Now let the order grow while the block size k stays fixed. Write n = qk + s with 0 ≤ s < k. There are only k possible remainders. Our general comparison is

> a(n) ≤ a(k)^q a(s).

### Why a short leftover matters

The final piece may be expensive compared with one full block. But as n grows we never need more than one final piece. To make that observation precise we will divide out the cost of k-slot blocks on the scale of a single slot.

## Fekete's lemma, in lengths

Fix k and write b = r(k). Since a(k) = b^k, the estimate on page 242 becomes

> a(n) ≤ b^n × a(s) / b^s.

Let C be the largest of the k ratios a(s) / b^s for 0 ≤ s < k. The empty piece gives 1, so C ≥ 1. Taking roots gives

> r(n) ≤ b C^(1/n).

The n-th root of a fixed C tends to 1. Indeed, for any positive h, the first two terms of (1 + h)^n already give 1 + nh. Eventually this exceeds C, trapping its n-th root between 1 and 1 + h.

### Now choose the block

Let R be the infimum of all the roots, their greatest lower bound. By page 240 it is positive. Give yourself any positive tolerance. Choose k so that b lies less than half that tolerance above R. Such a k exists by the meaning of infimum.

Keep this k fixed. Eventually b C^(1/n) lies less than the other half of the tolerance above b. Every sufficiently late root is therefore between R and R plus the full tolerance.

We have proved convergence. We never assumed that a best block exists.

## A permanent discount

For a lattice L write R(L) for the limiting length per copy just proved to exist. In the notation of this chapter,

> R(L) = limit of r(n) = infimum of r(n).

This number is positive. It has a useful test. A strict saving at even one finite stage forces R(L) below the one-copy minimum.

![One improved block pushes the infimum below the horizontal pure-product benchmark.](figures/ceiling11.svg)

Indeed, if a(k) < a(1)^k, then R(L) ≤ r(k) < a(1). Conversely, if R(L) < a(1), some finite root must lie below a(1). Otherwise a(1) itself would be a lower bound for the roots.

### The lattice we built

For the lattice of page 234 we have

> R(L) ≤ √1504 < √1505 ≤ a(1).

The table we exhibited only gives an upper bound. A better pair or a more efficient arrangement across many slots could lower the rate further.

The distinction is important. We have proved a lasting improvement without having to identify the ultimate optimum.

## A plane that never improves

Take the triangular lattice in the plane x + y + z = 0 generated by (1,-1,0) and (1,0,-1). Its minimum is √2. Both generators reach that length and no coordinate unit arrow lies in the plane.

The lattice has no need of a perpendicular basis for the following argument. Chapter 10 proved that if one factor has dimension two, the shortest nonzero length in a product is the product of the two minima.

### Keep one slot apart

Group the first n - 1 slots as one large lattice. Keep the last slot as the original plane. That last factor still has dimension two. Exchanging the two factors only transposes a table, which preserves length. Thus

> a(n) = a(n - 1) √2.

Starting at a(1) = √2, this gives a(n) = (√2)^n and R(L) = √2. The number of coordinates in the other factor can grow without affecting the argument.

This also explains the strength of the E-type property on page 225. It allows the other factor to be any lattice whatsoever, including an arbitrarily large tensor power. The same induction works for every lattice of E-type.

## Measuring the same rate in blocks

Package k slots into one new object. Call the resulting lattice M. What happens when we repeat M?

![Two rows of the same twelve slots. One row has four groups of three, the other three groups of four.](figures/regroup11.svg)

Taking n copies of M gives kn copies of L. Every basis address on one side can be read on the other by removing the divisions between groups. Entries keep their values. The two lattices agree up to the order of their coordinates.

The n-th root of the new minimum is therefore

> a(kn)^(1/n) = r(kn)^k.

The roots r(kn) form a subsequence of a convergent sequence, so they have the same limit R(L). Passing to the limit gives

> R(M) = R(L)^k.

For a finite number of copies we had an inequality. After passing to the rate, regrouping into equal blocks gives an exact power law. It says nothing yet about pairing two unrelated lattices.

## Three checks on the answer

A measurement earns its keep when we know exactly how it responds to a change. Here are three checks on R(L).

### Rotate the lattice

A rotation preserves all dot products. The dot product of two pure arrays is the product of the corresponding dot products in their slots. Expanding sums therefore shows that rotating every factor preserves every array length. The inverse rotation takes the new lattice back to the old one. Every minimum, and hence the rate, stays fixed.

### Change the unit

Multiply every arrow by a positive number t. An array on n slots acquires a factor t^n. Taking the n-th root brings that factor back to t. Thus R(tL) = t R(L).

### Compare two lattices

Take shortest arrays on n slots of L and n slots of M. Pair the first slot of one with the first slot of the other, and so on. This is a reordering of their product. It supplies one allowed array on n slots of L ⊗ M. Taking roots and limits gives

> R(L ⊗ M) ≤ R(L) R(M).

We know equality when M is another copy of L. The shortcut on page 234 compares finite minima. It does not settle equality for two different limiting rates.

## Repetition on paper

### 1    A tiny direct sum

Use the lattice generated by (2,0) and (0,3). Write down the eight nonzero slot weights of its third tensor power. Which weight occurs most often? Find the shortest length in every power.

### 2    A product in one corner

Let x = (1,-2) and y = (3,1). Write out the four-by-four table (x,0,0) ⊗ (0,0,y), where the two entries of each arrow replace its letter. Circle the occupied block and compute the length in two ways.

### 3    A small advantage repeated

Suppose the cheapest separate choice for two slots costs 10 and an allowed pair costs 9. Bound the ratio to the completely pure benchmark for 15 slots. How many complete pairs suffice to put the bound below one half?

### 4    Up after down

For the supplier on page 239 find the best cost for 11 slots. Show that the roots for even orders are constant and the roots for odd orders approach that same value from above. Why does the sequence of roots rise infinitely often?

## Testing a proposed rate

### 5    An inconvenient basis

For a positive integer m, show that (1,0) and (m,1) generate the ordinary square grid. Find the two dual partners and the lower bound on page 240. How small can this bound get while the true rate remains fixed?

### 6    Pay for the remainder

Suppose a(1) = 3 and a(2) = 7. Using only these data, bound a(9). Find the constant C in the proof on page 243 for k = 2. Check that the root estimate with this C agrees with your bound for nine slots.

### 7    No best block

Consider a sequence of prices f(n) = 2 × 3^n for positive n, with f(0) = 1. Check submultiplicativity. Find the limiting root. Does any positive block attain it? This exercise concerns a sequence of numbers. No lattice realization is assumed.

### 8    Matching units

Suppose all nonzero arrows in P have length at least 4 and all nonzero arrows in Q have length at least 9. An allowed nonzero table in P ⊗ Q has length 35. Scale the second grid so the two guarantees agree. Use the direct sum to exhibit a strict saving in a tensor square. What can you conclude about its rate?

## Worked solutions    /    1 through 4

### 1    A tiny direct sum

Ordering the addresses as on page 236 gives 8, 12, 12, 18, 12, 18, 18, 27. The weights 12 and 18 tie at three appearances each. Each basis table occupies its own slot. In n copies the smallest weight is 2^n, attained by choosing the first arrow every time. A nonzero integer combination has at least one occupied slot, so it cannot be shorter.

### 2    A product in one corner

The first two rows are (0,0,3,1) and (0,0,-6,-2). The last two rows vanish. The squared length is 9 + 1 + 36 + 4 = 50. The two factors have lengths √5 and √10. Their product is √50 as expected.

### 3    A small advantage repeated

Use seven pairs and one shortest single. The single cancels in the ratio, leaving at most (9/10)^7 = 0.4782969. Six pairs give 0.531441, so seven is the first count for which this particular guarantee suffices.

### 4    Up after down

Five pairs and one single cost 2 × 3^5 = 486. Every even root equals √3. An odd order n costs (√3)^n times 2/√3. That last factor exceeds 1, but its n-th root tends to 1. Every move from an even order to the next odd order produces a rise.

## Worked solutions    /    5 through 8

### 5    An inconvenient basis

Subtract m copies of the first arrow from the second to get (0,1). The partners are (1,-m) and (0,1), as the four dot products confirm. The lower bound 1/√(1 + m²) approaches zero. For each fixed basis it stays positive. The square grid still has rate 1.

### 6    Pay for the remainder

Four pairs and one single give a(9) ≤ 7^4 × 3 = 7203. For k = 2 we have b = √7. The remainder ratios are 1 and 3/√7. Taking the larger one for C gives r(9) ≤ √7 × C^(1/9). Raise this to the ninth power to recover 7^4 × 3.

### 7    No best block

For positive m and n the product f(m) f(n) is twice f(m + n). A zero argument gives equality. The n-th root is 3 times the n-th root of 2. It approaches 3 but exceeds 3 for every positive n.

### 8    Matching units

Multiply Q by 4/9. Its shortest length is now at least 4. In the direct sum every nonzero arrow has length at least 4. The mixed table scales to length 140/9, below 16. Place it in one corner of the tensor square. The rate is at most √(140/9), strictly less than the direct sum's one-copy minimum.

## A change of question

We have spent a chapter asking how short a nonzero array can be. That freedom to choose the array was crucial. The identity won on page 224 because any nonzero table was an acceptable answer.

Now fix the answer in advance. Imagine three lists of lamps, each labeled from 1 to 5. Light a triple precisely when all three labels agree. The resulting array has five ones among 125 entries. A shorter array that lights the wrong triples is useless.

What must a construction remember in order to reproduce this pattern? If we allow an error, does it matter whether we measure its Euclidean length or its divisibility by a power of two?

These were the two tests at the beginning of this volume. We can now ask how the tests behave when the pattern itself is repeated.

### Notes and sources    /    Classical

[19] Functional Analysis, Princeton University MAT520 lecture notes, Lemma 6.24. Compare the additive version of Fekete's lemma there with the direct proof for lengths on page 243. Taking logarithms turns our products into sums.

[3] OpenAI, Arithmetic tensor geometry, 11 December 2026 edition, introduction. The shared-index problem motivates the next question. This chapter proves statements about lattice minima. It does not derive the paper's lower bound for reproducing a prescribed tensor.
