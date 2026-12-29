# Arithmetic width of directed metrics

[10-page paper](paper-combined.pdf) · [pdfLaTeX](paper-combined.tex) · [Lean supplement](ArithmeticWidth.lean) · [Checks](verify.py) · [Output](results.json) · [Volume III](../../volume-iii/Arithmetic-width.md)

This working paper consolidates the width results of [XCVII](../reorganization/), [XCVIII](../simultaneous-width/) and [XCIX](../order-width/). Cite it once for the overlapping arguments. It builds on [LXXI](https://hexagonmath.org/2612.10966v1). Earlier drafts remain available for additional examples and provenance.

## What to review

1. Pages 2–3 and 10 translate determinant products into common multisets and characterize the complete feasible frontier of exponent span and number of terms. For any tight witness family, completion is an interval packing problem. Changing the span cannot help a fixed witness selection.
2. Page 4 gives an exact weighted cover formula for bounded posets. Pages 5–6 give both chain regimes, including the external staircase argument and a count of the supplies in the one-extra-level construction.
3. Pages 7–8 disprove chain extremality at unrestricted span. Two incidence blocks need q−1 more terms than a chain. Equal sums save exactly two terms over equal inventories. This separates the hypotheses in the lower bounds.

## What is established elsewhere?

[Johnson and Kambites](https://arxiv.org/abs/1203.2480) treat the tropical embedding, [Pinto](https://arxiv.org/abs/1307.6363) studies biclique load objectives, [Trotter](https://doi.org/10.1016/0012-365X(75)90031-X) treats embeddings in cubes, and [Felsner and Ueckerdt, Theorem 3](https://arxiv.org/pdf/1902.08223#page=3) give the staircase criterion. Weighted interval scheduling and the skew set-pair bound are standard. The common-inventory formulas and incidence separation are candidates for review. No exhaustive priority claim is intended.

## Reproduction

Run `python -I verify.py` with Python 3.10+ and assertions enabled. No external packages are needed. Compare the JSON with results.json. The four-point census sorts the first word, clips gaps to two, tests widths 3 through 6 and uses the proved seven-position upper bound for any remaining cases. The 4,236 checks count poset/cover/diameter combinations, not distinct posets. The incidence tests build both kinds of words and check every price. The 16 divisibility checks enumerate scales and permutations after the frame reduction.

From the repository's lean directory with Mathlib built, run `lake env lean ../notes/arithmetic-width/ArithmeticWidth.lean` (Lean and Mathlib 4.24.0). This is a single-file extract of Reorganization, SimultaneousWidth, OrderWidth and InventoryExchange with Mathlib imports. It duplicates those namespaces, so use either the file or the project modules.

| Claim | Machine-checked scope |
|---|---|
| Arithmetic reduction | Earlier sorting, fixed-column and valuation inequalities. Factorization and classification remain on paper. |
| Inventory frontier | Residual count arithmetic and clipWitness, including the common permutation condition. Scheduling and optimization remain on paper. |
| Bounded posets | crossing, comparable and posetCharge. The full cover equivalence remains on paper. |
| Chains | OrderWidth.ordered proves the word lower bound. Cover loads and construction are manuscript proofs with finite checks. |
| Planes | mixed checks center-count arithmetic. compensation, extra and twoBlocks check estimates under explicit hypotheses. Cancel the identical columns in the other block before applying the threshold estimate. Incidence and star arguments remain on paper. |

Research direction and curation by Ben Krueger. Proofs, writing, code and formalization by OpenAI Codex. See page 9 for precursor credits.
