# Volume III · What survives a change of basis?

[Thin blockers](Thin-blockers.md) · [Paper LXXXI](../notes/quartic-tests/paper-lxxxi.pdf) · [Proof ledger](../notes/quartic-tests/README.md)

## Let the form supply the points

Draw a square with two rows. Colour pairs within each row blue and pairs across rows red. Each test chooses one point from each row. If every test must weigh one, holding one choice fixed while varying the other forces the two points in each row to have equal weights. If any point is forbidden, its whole row must have weight zero.

Now erase the drawing. Give the reader a homogeneous polynomial of degree four, even after an unknown invertible linear substitution. For this example it is presented originally as

$$Q(a,b,c,d)=(a^2+b^2)(c^2+d^2)-a^2b^2-c^2d^2.$$

1. Find all nonzero vectors where every directional derivative vanishes. Group them by line. Exactly four lines survive.
2. Pick representatives u and v. Read the sign of the coefficient of s²t² in Q(su+tv). Rescaling either vector multiplies that coefficient by a positive square. The sign recovers the colour.
3. Form tests and repeat the conservation calculation without referring to the original axes.

Paper LXXXI proves the recovery for any finite support with a constant-sign cut. Its quantitative bound is sharp and coordinate-dependent. Singularity and the signs are invariant.

## Ask for one accounting across all observations

In the infinite alternating example, every countable list of tests can be satisfied if each meets the allowed set. The solution may change with the list. Asking for a single supported state is equivalent, when required for every allowed set, to determinacy over ZF + DC. It is enough to ask that every test have strictly positive finite load. An existence assertion about the supporting geometry is doing mathematical work here.

The component criterion in §5 recovers the hierarchy directly from the two colour graphs. Each infinite chain of successively smaller blocks must pick out exactly one outcome. No marked tree is required.

## Two controls

- Outside this class, replace any one of uncountably many allowed points by a forbidden one in separate tests. Every countable collection leaves a point alone. A global solution would assign zero to every point while the whole set has mass one. This uses sums of point weights, not a nonatomic measure.
- With n finite rows and m points per row and the promise of a complete allowed row, finding a state costs exactly (n−1)m deterministic membership queries in the worst case. Certifying existence and constructing the witness are distinct tasks.

**Next question.** Can the component intersection assumption be weakened while preserving the zero-or-one error gap? Track normalization, positive finite load and attainable infima separately.
