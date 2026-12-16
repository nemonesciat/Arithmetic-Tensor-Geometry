# How soon does the octagon fail?

## A finite challenge

The proof on page 541 allowed the number of tensor copies to grow without bound. Does an experimenter have to wait that long to catch the octagonal ruler on page 537?

Give the ruler a fair start. Divide every reading by its value at (1,0). This changes no gain ratio. It makes a single unit entry cost one, as the tensor rule requires.

![An octagon with its axial and diagonal vertices on the unit circle. The boundary segment in the first eighth of a turn is highlighted.](figures/octIV.svg)

Put c = √2 − 1. If the larger absolute entry is A and the smaller is B, the normalized reading is

> N(x) = A + cB.

Indeed the old reading was A + B + √2 A. Divide by 1 + √2 and use 1/(1 + √2) = c.

We shall test products of two-entry lists. At each stage we ask for a norm on the longer lists that respects permutations, zero padding and the required products. We do not prescribe its shape in advance.

## Two copies get a fair trial

Take four entries. Sort their magnitudes from largest to smallest, calling the answers p, q, r, s. Pay the following prices.

> N₄ = p + c(q + r) + c²s.

![The four prices in decreasing order are one, c, c and c squared. The middle two positions can be interchanged.](figures/pricesIV.svg)

Why is this a norm? Imagine trying every assignment of the four prices to the entries, always charging for absolute value. Each fixed assignment gives a weighted sum with strictly positive weights, hence a norm.

The largest bill pairs the largest price with the largest magnitude. Swapping two wrongly ordered prices gains the difference of the prices times the difference of the magnitudes. Continue until the prices are in order.

### Why taking the largest bill works

For each assignment, the bill for a sum is at most the two separate bills added together. Each separate bill is bounded by its own maximum. Thus even the largest bill for the sum obeys the triangle inequality. Scaling and positivity are immediate.

Padding a pair with two zeros recovers page 547. Padding with one zero also defines a consistent reading on triples.

## Why these four prices?

Take two pairs with sorted magnitudes A ≥ B and C ≥ D. Among their four products, AC is largest and BD is smallest. We need not decide whether AD or BC comes next. Both pay c.

> AC + c(AD + BC) + c²BD = (A + cB)(C + cD).

The four-entry ruler therefore works for every product of two pairs, even when the pairs differ.

![The products of the pairs two and one with three and two. The middle products pay the same price.](figures/pairsIV.svg)

### A pair that makes the next test easy

Choose a = (1,0), b = (1,1) and x = a + b = (2,1). The normalized octagon gives

> N(a) = 1,     N(b) = √2,     N(x) = 1 + √2.

Here the triangle inequality is an equality. Squaring the list by tensor multiplication gives (4,2,2,1). The four prices give 4 + 4c + c² = 3 + 2√2, exactly N(x)².

For three copies we will exploit the equality N(x) = N(a) + N(b). It leaves no room for even one saving in a certain eight-term recipe.

## The budget has no slack

Make three copies of x. Use the address order 000, 001, 010, 011, 100, 101, 110, 111. A zero selects the first entry. The resulting list is

> X = (8, 4, 4, 2, 4, 2, 2, 1).

Multiplication of readings would require N(X) = (1 + √2)³ = 7 + 5√2. Now expand each x as a + b. The eight terms can be priced separately. For example, abb means the tensor product of a, b and b in that order.

![Eight terms grouped by number of copies of b, with the total price of each group.](figures/budgetIV.svg)

Adding the eight separate prices gives precisely 7 + 5√2 again. The triangle inequality makes the sum of prices an upper bound. The tensor rule says the bound has to be attained.

### Where to look for a saving

Look at baa, aba and aab. Each contributes a one at address 000. Each also contributes one more unit in a different position. Separately they cost 3√2.

Can we build their sum for less? We may use any vectors whose prices follow from the rules, even if they did not appear in the expansion.

## The same eight entries for less

Read the first three rows by columns. Then read the last two rows the same way.

![Rows baa, aba and aab add to the same list as two units at address zero plus a row of four ones.](figures/savingIV.svg)

Both totals are (3,1,1,0,1,0,0,0). The row marked U costs 2 by scaling and padding. The row V contains four ones. Its price is also 2 because a permutation turns it into bba.

### One legal rearrangement is enough

Only the multiset of entries matters for this last step. We do not need V itself to be a product in the displayed order.

The new price is 4. The old one was 3√2. Squaring these positive numbers compares 16 with 18. We have saved a strictly positive amount.

Substitute U and V for those three terms in the full recipe. The triangle inequality now demands

> N(X) ≤ 1 + 4 + 6 + 2√2 = 11 + 2√2.

But the required reading 7 + 5√2 exceeds this by 3√2 − 4. No norm satisfying the promises can give both answers.

## Exactly what have we ruled out?

For the normalized octagon, three is the first failing number of two-entry factors. Page 549 constructs a norm that passes every two-factor test. Pages 550–551 rule out even one particular triple together with the products used to price its parts.

This is a statement about the number of binary factors. It does not claim that eight is the smallest dimension in every possible test of compatibility. Nor have we classified all rulers by checking three copies.

### Try the same trick on a circle

Use Euclidean length. The new price of the three selected terms is still 4 and the separate price is still 3√2. Why is there no contradiction?

The change is at the very first addition. The Euclidean length of (2,1) is √5, strictly below 1 + √2. The expanded budget has room to spare. In fact the required three-copy reading is 5√5, below the improved bound 11 + 2√2.

### What got cheaper?

We shortened an upper bound on a norm by regrouping summands. The rearranged row V need not be simple in the original tensor coordinates. A cheaper sum of norm bounds alone proves no reduction in tensor rank.

The finite calculation answers one question. The argument with arbitrarily many copies on page 541 answers a larger one. Now we return to the small steps at the end of page 546.
