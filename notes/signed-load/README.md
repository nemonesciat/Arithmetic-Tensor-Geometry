# C · The cost of adding one reference point

[Paper](paper-c.pdf) · [Source](paper-c.tex) · [Lean](../../lean/ATG/SignedLoad.lean) · [Reproduction](check.py) · [Results](results.json) · [Volume III](../../volume-iii/Signed-load.md) · [Predecessor](../arithmetic-width/)

For n labels, independently give each distinct ordered pair price two with fixed probability p in (0, 2/7] and price one otherwise. Add a new label at price one in both directions from every old label. With high probability the minimum common-inventory length changes from n + o(n) to (1+p)n + o(n). This compares separately optimized tables and allows the old representation to change completely. The same leading terms hold for equal sums alone and when restricting the common inventory to levels 0, 1, 2.

## Why count signed loads?

The minimum number of rectangles covering the price-two entries is unchanged. Each rectangle uses a high set and a low set. The physical label set indexes **both** axes. Count high occurrences minus low occurrences per label. With equal sums the range of this vector bounds the extra positions required. With common histograms one pays separately at each threshold. For identical active signatures, the number of distinct possible completions matters as well.

The paper gives a general completion criterion on page 2, an example on page 3, a deterministic certificate and stability argument on pages 4–5, and the probabilistic proof on page 6. It improves the known lower bound within this project for worst diameter-two width from a square-root excess over n along a subsequence to linear excess for every sufficiently large n. The extremal constant and the behavior above 2/7 remain unresolved here.

## Verification

Run `python -I check.py` with Python 3.10+ and assertions enabled. Compare with results.json. For each span 2 and 3, direct enumeration and the independent threshold calculation agree on all 64 three-label tables. The direct enumeration fixes the first row in sorted order by permuting coordinates. Both searches stop at five since every table is attained by then. The larger seeded tests check all comparisons of explicit constructions. They do not measure optimal width or verify the asymptotic theorem.

From the pinned lean project run `lake build ATG.SignedLoad`. The declarations in ATG.SignedLoad check the single-threshold interval criterion (level), aggregation (collapse), the one-sided reference deficit (reference), and the scaled algebraic inequalities (slack, density). The premises of density already include the missing-center and signed-count inequalities. The rectangle estimates, concentration, repeated-signature counting and full theorems remain manuscript proofs.

## Prior work and credit

[Pourmoradnasseri and Theis](https://doi.org/10.37236/5576) analyze rectangle counts in random Boolean matrices. [Pinto](https://arxiv.org/abs/1307.6363) considers global and local biclique costs. [Johnson and Kambites](https://arxiv.org/abs/1203.2480) treat the tropical embedding without a common inventory. [Shieh and Tsai](https://arxiv.org/abs/1102.2799) study frequency permutations with symmetric Chebyshev distance. The proposed contribution is the one-point extension theorem and stability under the conserved-word constraint, together with the completion criterion. Priority requires independent review.

Ben Krueger directed and curated the inquiry. OpenAI Codex developed the arguments, wrote the draft and produced the checks.
