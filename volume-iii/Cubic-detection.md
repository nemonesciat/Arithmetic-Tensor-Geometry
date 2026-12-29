# Volume III · Can every unavoidable loss be detected?

[Previous lesson](Quartic-tests.md) · [Paper LXXXII](../notes/cubic-detection/paper-lxxxii.pdf) · [Evidence](../notes/cubic-detection/README.md)

## A counting argument in a measurement space

Draw a table with one row for each complete prescription of the even digits of a sequence and a column for each prescription of the odd digits. Each prescription can depend on all earlier digits. A cell contains the unique sequence obtained by following both prescriptions.

Give the rows a total mass of one. In any column each row contributes its weight to exactly one outcome. The total stays one. This also works with squared amplitudes, since the measurement just groups orthogonal coordinates.

Colour a fixed collection of outcomes forbidden across the entire table. Compare two sentences.

1. Every row encounters a forbidden outcome somewhere.
2. We can select countably many columns which together encounter a forbidden outcome in every row.

The second implies the first. For this particular table, demanding the converse for every colouring is equivalent to AD over ZF + DC. The essential proof is that if no single column defeats all rows, a row can evade any countable list of columns. Paper §4 proves this by following a list of prescriptions and moving on whenever the other side violates the current one.

## How the cubic supplies the table

Take one variable per sequence and one per pair whose first disagreement is even. Add the products of the two endpoint variables and the corresponding edge variable. A contraction with an edge vector has finite rank. A nonzero vertex component gives arbitrarily large diagonal minors. Quotienting by the intrinsic finite-rank directions recovers the vertex space.

A null vector in this quotient is supported on mutually nonadjacent vertices. Its link consists of vectors that pair to zero with it under all edge forms. At maximal links the support is a singleton. The result supplies the original points as lines and the pair relations needed for the table. The order is lower than in LXXXI at the expense of edge variables and a quotient.

## One seed, two representations

After the even side opens with zero, let the odd side choose j. The next even digit should be uniform among 2ʲ possibilities, and all later even digits should be zero. A uniform real seed t in [0,1) supplies that digit by taking the integer part of 2ʲt. For any finite list use a grid fine enough for its largest j.

Any fixed countable mixture instead places almost all its weight on finitely many rows. With a sufficiently large j those rows occupy a tiny fraction of the available outputs. Thus the supremum total variation error is one. The continuous seed and the discrete row model agree on what every finite experiment can realize, yet differ on uniform approximation.

**Teaching caution.** Uniform real randomness is an idealization. Every individual request uses only finitely many binary digits, but there is no fixed upper bound. Commuting projections here have a classical realization. The result supplies no experimental reason to prefer a set-theoretic axiom.
