# What a correspondence leaves unpriced

[Paper XCI](../notes/reciprocity-price/paper-xci.pdf) · [Lean](../lean/ATG/ReciprocityPrice.lean) · [Previous lesson](Discovery-geometry.md)

## Spread one — two descriptions of a prime

Draw a horizontal row for each good prime. On the left put the Frobenius polynomial of a Galois representation. On the right put the normalized Satake polynomial of a matched automorphic object. Join corresponding answers with a reversible change of labels. Place log N(v) once at the start of the row. This is the price of asking the question, not the complexity of calculating an answer.

Ask the reader to follow a decision tree across the diagram. Each query still sees the same partition of candidates. Branches, stopping times and path prices agree. More generally replace a single query by a decision tree. If every query can be simulated within a factor k, every task can be simulated within k. For the converse make the answer to one query the task itself.

## Spread two — cover the row for seven

Choose the three quadratic characters of discriminants 34501, 34961 and 12697. Each unknown object is a product of a subset. A negative sign is a bit. Up to price log 30 the useful rows are

| Prime | Answer |
|---|---|
| 2 | First inclusion bit |
| 3 | Second inclusion bit |
| 5 | Third inclusion bit |
| 7 | Parity of the three bits |

The other admitted primes below 30 return a constant. Each pair of objects has a cheaper distinguishing row than seven. Identifying all three bits costs log 30 either way. Asking only for parity costs log 7 when the row is visible and log 30 when hidden.

Vary the number of independent characters. Theorem 2 makes this ratio unbounded even with all later good primes admitted. The price difference comes from the missing row. The number-theoretic dictionary still holds at every shared place.

## Research boundary

Return to Papers LXIV–LXVI for prime prices, decision trees and construction costs. Track how large the discriminants must become to conceal every cheap substitute. In the proof archive distinguish a module import from a premise used in a checked proof term. A decision tree pricing theorem cannot by itself bound the cost of proving a correspondence.
