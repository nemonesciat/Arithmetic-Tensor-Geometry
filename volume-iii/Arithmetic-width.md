# Arithmetic freedom and geometric cost

[Consolidated paper](../notes/arithmetic-width/paper-combined.pdf) · [Supplement and proof scope](../notes/arithmetic-width/) · [Earlier chain lesson](Order-width.md)

## Start with eight objects

Charge one in increasing order and two backwards. A column assigns a level to each object. Read the largest source level minus target level across the columns. Each object must use exactly the same multiset of levels, possibly in a different order.

How many columns do we need? With levels 0, 1, 2 we need twelve. Letting the objects also use 3 reduces the answer to ten. No individual column can span more than two levels. The gain comes from placing **different columns at different heights**. This is a useful first picture of arithmetic freedom.

## The exchange rule

Select a tight column for each price. Call their collective span b. For each row subtract these entries from a proposed common inventory. Sort each leftover list in increasing order and align the lists. At each target threshold k, the residual source count through k+d must cover the residual target count through k. This asks for a specified number of inventory entries in the interval from k+1 to k+d. Include single-level demands for the entries already used.

The largest combined demand on disjoint intervals is the exact inventory size needed for these witnesses, subject to the three-term floor. A prefix maximum constructs the supply. Record the pair (span, length) and discard pairs dominated in both resources. This frontier gives either minimum given a budget for the other. It can be expensive to find.

Why can we use the witnesses' own span? Clip every row to the same interval containing all the chosen witnesses. Equal multiplicities survive, positive differences shrink or stay fixed, and the witnesses still attain every price. A strict saving therefore requires every witness selection of the improved table to reach beyond the old collective span.

## Three different mechanisms

* For a poset with bottom and top, charge 1 for strict ascent and D ≥ 2 for failure of ≤. Cover the failed comparisons by rectangles. At span D each rectangle costs D−1 interior positions. Add the largest row load and largest column load. Minimize the **sum** over covers. As D grows the leading coefficient is the minimum Boolean embedding dimension.
* For a chain, staircase covering determines the load cost at span D. At D+1 the endpoint sum argument is already sharp. The saving is the inverse middle binomial coefficient minus three.
* For two copies of the Fano plane and a reference label, the diameter is two. Equal sums need 16 columns, equal inventories need 18, and a 15-point chain needs 17 at free span. At the highest reference threshold an extra high entry must be balanced by a fall. This uses a position and erases a unit of progress, explaining the extra two. The incidence example works for every finite plane of order q and exceeds the free chain by q−1.

## Return to arithmetic

The columns become terms of a split integral frame. The active entries are valuations at 2. Distinct powers of 3 force alignment and can have large spread. This measures one specified type of arithmetic freedom. Equal sums, equal inventories, entropy, bit length and total height should be kept distinct. The incidence counterexample settles the earlier extremality question negatively. The worst possible free width is still unknown here.

For class, use the staircase on page 5, the inventory counts on page 6, and the threshold comparison on page 8. End with the budget frontier on page 10. The standalone Lean file checks selected steps. The general theorems still require reading the manuscript.
