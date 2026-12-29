# C · Why an inexpensive reference can be costly

[Paper C](../notes/signed-load/paper-c.pdf) · [Checks and sources](../notes/signed-load/) · [Previous lesson](Arithmetic-width.md)

## Start with the cycle

Give a → b, b → c, c → a price two. Give all reverse comparisons price one. Read a price by subtracting the target row from the source row and taking the largest entry.

| Object | a → b | b → c | c → a | First repair | Second repair |
|---|---:|---:|---:|---:|---:|
| a | 2 | 1 | 0 | 1 | 1 |
| b | 0 | 2 | 1 | 1 | 1 |
| c | 1 | 0 | 2 | 1 | 1 |
| Reference | 1 | 1 | 1 | 0 | 2 |

Read only the first three positions. Adding the reference leaves every sum equal to three. Its inventory lacks both a zero and a two. One extra position restores the low end and another restores the high end. No translation to a wider alphabet avoids the two charges. The lowest active center forces a discrepancy at the bottom threshold, and the highest forces one at the top. Each expensive comparison needs its own position. Thus the minimum grows from three to five even though the number of expensive comparisons stays fixed.

## What to count

Group all comparisons witnessed by one position at price two. They form a rectangle from its highest labels to its lowest. For a level h count how often each label crosses that threshold. A new position of range one can repair only one threshold. With distinct active words the sum of the ranges of these counts over all thresholds is the exact completion price before padding. Repeated words require enough different ways of choosing the repairs. The binomial factors on page 2 express this last condition.

For equal sums, pool all thresholds before taking the range. A label used high many times and low just as often pays no net charge. The cycle separates these two rules.

## Why the cost can be linear

Take independent price-two arrows with probability p. A typical label is high once in its own row star and low about pn times in other stars. The labels have almost the same deficit. The reference has none. A system that has to equalize even just the sums must now repair a difference of order pn.

Could a different representation avoid this? Pages 4–5 show why mixing row and column stars incurs a cost. The submatrix missed by both sets of centers requires additional rectangles. For fixed 0 < p ≤ 2/7, the least length increases from about n to (1+p)n with high probability, even allowing a complete redesign. The bound 2/7 comes from the proof. No phase transition is asserted.

## Teaching sequence

Follow the chain and projective-plane examples with the cycle, then the random extension. The chain charges adjacent cuts. The plane restricts which comparisons can share a position. The random construction shows why the distribution of work between the two sides of a cover matters even when the ordinary cover number stays fixed. A common threshold calculation applies to all three. The exact worst possible coefficient at diameter two is an open question here.
