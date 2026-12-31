# CX · What can a diagonal tell us about computation?

[Manuscript](../notes/spectral-contact/paper-cx.pdf) · [Evidence and source](../notes/spectral-contact/) · [Lean](../lean/ATG/SpectralContact.lean) · [Earlier cost comparison](Tensor-tariff.md)

## Open a rectangle

A matrix has a row and a column label. Copy each label to a second corner. Collapsing the height gives a rank test. Collapsing the width gives a test of the number of nonzero entries. Intermediate arrangements give prices of the four-legged tensor. Each wire with q labels costs its Euclidean length times log₂ q in this particular construction. The site positions vary. No smooth structure on the entire asymptotic spectrum is assumed.

Set the width to one and the height to t. The excess price of a Walsh table over a permutation is b(√(1+t²) − 1), where b is the number of binary address coordinates. With b = 8 the one-unit gap occurs at t = √17 / 8. With b = 32 it occurs at √65 / 32. Multiplying b by four roughly halves the height. The circuit conclusion also needs a theorem connecting cheap circuits to the price test.

## Why the square?

Stepping perpendicular to a unit vector changes its squared length from 1 to 1+t². There is no linear cross term. This works in every inner-product dimension that allows a transverse step. In the same drawing the taxicab norm gives a change of |t| and the fourth-power norm gives approximately t⁴/4. The chosen law of length matters. Preserving the sum of squared norms under the balanced sum-and-difference mixer gives the parallelogram identity and hence an inner product.

## Change what the observer can see

For eight independent batches of length four, the matrix is I₈ ⊗ H₄. The address has five bits but the excess has second derivative two. The three batch bits cancel against the reference price. With all five bits transformed the derivative becomes five. The known batch theorem makes this an actual cost comparison within the family.

Outside this family the entire curve can agree for two matrices with drastically different gate counts. Over the integers, add a multiple of 30 of one row to another. Every entry stays fixed modulo 2, 3 and 5. Unimodular operations preserve all Smith factors. Section 5 proves that some products of such operations also hide high gate cost from the rectangle test to arbitrary positive tolerance. The proof does not identify a particular hard product.

## A destination as a potential

If c(x,y) is the price of going from x to y, choose a destination z and compare the two remaining fares. Their difference cannot exceed c(x,y), and z = y gives equality. If only a selection of destinations can be tested, a nearby destination in round-trip cost bounds the missing amount. This supplies a criterion for judging a proposed family of probes.

**Question for the next chapter.** Could observations of intermediate factorizations distinguish two equally priced matrices? An end-to-end observation may discard precisely the organization that lets one program reuse work.

Sources include [Euclidean geometry in the asymptotic spectrum](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026), [the Fourier comparison](https://github.com/openai/math/tree/main/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026) and [Lawvere on generalized metrics](https://tac.mta.ca/tac/reprints/articles/1/tr1abs.html).
