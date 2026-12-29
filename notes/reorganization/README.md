# XCVII · The price of rearranging fixed marginals

[Six-page draft](paper-xcvii.pdf) · [Source](paper-xcvii.tex) · [Lean](../../lean/ATG/Reorganization.lean) · [Volume III](../../volume-iii/Reorganization.md) · [XCVI](../repair-width/) · [LXXI](https://hexagonmath.org/2612.10966v1)

A source row may exceed its assigned target by a shared allowance at each prime. Price the allowances by the logarithm of their prime product. Keep each column multiset fixed and insist on one common assignment. Direction matters.

| Claim | Evidence |
|---|---|
| Reverse log cost ≤ (r−1) times forward | Theorem 1. Lean `reverseBound` proves the column estimate, `compose` composes witnesses for two columns. |
| Exact two-price width for positive integer log costs | Theorem 2. Matching lower bound and explicit partial sums on paper. |
| Every finite directed integer metric positive off diagonal occurs with two primes | Theorem 3. Lean `marginal` checks the permutation. `optimal` checks the attaining witness and minimum product given an injective row numbering, a positive bound D and the distance axioms. |
| Absolute determinant optimum | Proposition 4 uses the frame theorem of LXXI on paper. |
| Computational interpretation | Section 5, classical path accounting. Lean `potential` checks tightness of a distance profile. |

Run `python -I check.py` with Python 3.10+ and compare standard output with [results.json](results.json). The test uses no libraries beyond Python's standard library. It enumerates every directed distance table on three labelled points with off-diagonal entries 1 through 4, constructs integer weights and checks divisibility by augmenting paths for each possible scale. It does not enumerate general tensor maps.

From the pinned Lean project use `lake build ATG.Reorganization`. The module imports ATG.HallRepair. The five axiom reports have no proof placeholders. This is partial formalization.

The bibliography and scope of the novelty claim are on page 6. Priority remains open. A useful challenge for reviewers is to improve the simultaneous width bound for three or more points.

**Priority update.** [Johnson and Kambites, Corollaries 5.5–5.6](https://arxiv.org/pdf/1203.2480#page=14) already establish the unrestricted directed embedding. The additional constraints here are one common histogram and simultaneous arithmetic implementation. [XCVIII](../simultaneous-width/) proves a width-preserving reduction in both directions, improves the upper bound and compares the claims with permutation codes.
