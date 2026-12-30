# CIV · What can a successful test tell us about a witness?

[Paper CIV](../notes/certificate-lift/paper-civ.pdf) · [Verification record](../notes/certificate-lift/README.md) · [Lean](../lean/ATG/CertificateLift.lean)

## A square with a missing explanation

Each edge reports whether its two vertex bits differ. Suppose the four reports, in cyclic order, are **1, 0, 1, 0**. Their sum is even. Start at vertex zero with bit 0 and propagate to obtain **0, 1, 1, 0**. Flipping all four vertex bits gives the other solution.

The parity detects the obstruction. A positive test leaves eight possible consistent edge patterns, each requiring a different vertex labeling up to global flip. How much of that work has the test already done?

| Reading menu | Cheapest decision | Extra after best cheapest decision | Joint optimum |
|---|---:|---:|---:|
| Four individual edges, or whole parity | 3 | 3 | 4 |
| Edges 1, 2, 4 and parity of 3 with 4, or whole parity | 3 | 1 | 4 |

Each ordinary reading costs one. Whole parity costs three in either menu. In the second row choose the three ordinary readings whose sum gives the test. The fourth edge then completes the witness. Even the tie between two equally priced decisions matters.

## How cohomology enters

Take cocycles V, coboundaries B and the class map π from V to V/B. For each integer threshold t let K(t) be what is invisible to all readings individually priced at most t. Each such space splits in dimension into two parts.

* dim π(K(t)) counts the independent obstruction directions still hidden.
* dim (K(t) ∩ B) counts the independent exact directions still hidden.

Summing the first gives the joint price minus the price of recovery with exactness promised in advance. Summing the second gives promised recovery itself. The proof uses a cheapest basis of linear observations. Knowing the abstract cohomology group alone loses the prices.

For the actual certificate S, intersect each K(t) with the kernel of the readings in S and sum dimensions. This gives the additional price after acceptance. Two menus can agree even on all the K(t) while differing in the available choices of S. On an n-cycle the total after insisting on a cheapest decision can be 2n−2 versus n.

## From the book to arithmetic

Place this after [CIII](Witness-cover.md). Draw two identical squares. On the first, put a single loop around all four edges. On the second, mark two single edges and bracket the opposite pair. Both panels certify even parity for the same price. Shade the one versus three independent readings remaining.

[Stoll's work on finite descent](https://arxiv.org/abs/math/0606465) gives arithmetic background. The [cubic manuscript, version 1](https://github.com/elliotglazer/astra-6-3-math/tree/cubic-surfaces-v1.0.0/cubic-surfaces) proposes deciding existence before enumerating points. The finite result here is independent of that manuscript. Its observers have a linear menu and free arithmetic. A rational-point algorithm has an explicit equation and must pay for arithmetic. No height bound transfers from the square.

For computational studies, record the decision work, intermediate data retained, additional work to construct an output, and a joint baseline. Compare methods on the same positive instances and report negative inputs separately. A first experiment could compare the two menus above with storage charged as well as readings.
