# XCVIII · How many rows does a distance table need?

[Paper](paper-xcviii.pdf) · [Source](paper-xcviii.tex) · [Lean](../../lean/ATG/SimultaneousWidth.lean) · [Volume III](../../volume-iii/Simultaneous-width.md) · [XCVII](../reorganization/) · [LXXI](https://hexagonmath.org/2612.10966v1)

## Exact computation

Use Python 3.10+ and the standard library. Run `python -I width.py` to reproduce [the census](results.json). Run `python -I width.py example.json` to find the minimum for [an ordered triple](example.json). The command returns the width, one list of exponents at 2 for each point, and the common column at 3. Pair entries at each position to obtain weights 2^u × 3^v. Use the common target multiplier 6^D to recover the tensor comparison.

Input is a square matrix of nonnegative integer base-two logarithms of normalized excess prices. At least two points, zero diagonal, positive off-diagonal entries and directed triangle inequalities are required. The search is exact and factorial. Use only small inputs. For a fast upper bound use `complete(d)` and pad a common zero if the answer has length two.

## Evidence map

| Statement | Scope |
|---|---|
| Theorem 1, normal form | Lean `fixedColumn` and `sorted` prove the column and block comparisons. `guard` verifies the two-prime minimum for supplied words attaining their directed maximum. Factorization, assembling blocks and invoking LXXI are on paper. |
| Theorem 2, shared completion | Manuscript proof and Python checks for all 586 labelled triples of diameters through 3. |
| Theorem 3, ordered triple | Lean `orderedTriple` proves the lower bound on words when D ≥ 2. The matching upper bound uses Theorem 2. |
| Proposition 4, equilateral | Lean `antichain` proves incomparability. Sperner and the middle-layer realization complete the manuscript proof. |
| Theorem 5, one hub | Lean `star` proves the lower bound on words, including intermediate levels via `ladder`. The upper construction is checked on 558 examples. |
| Section 7, general lower bound | Manuscript argument. |

The pinned Lean module imports ATG.Reorganization. Run `lake build ATG.SimultaneousWidth` in the Lean project. The six axiom reports contain no proof placeholders. This is partial formalization. The census works on the word normal form, so it does not independently test the equivalence with arbitrary prime sets.

## Priority audit

[Johnson and Kambites, Corollaries 5.5–5.6](https://arxiv.org/pdf/1203.2480#page=14) already give an isometry of an arbitrary finite semimetric into tropical space with residuation distance. The signed columns of the distance matrix witness it. The familiar profile proof in XCVII is an equivalent elementary construction up to convention. [Hirai and Koichi](https://arxiv.org/abs/1004.0415) give a different universal property for directed tight spans. [Petrov, Stolyarov and Zatitskiy](https://arxiv.org/abs/0903.4355) study how few unrestricted sup-norm coordinates suffice for finite symmetric metrics. None of these statements requires that all embedded points have one integer histogram.

[Chung, Claesson, Dukes and Graham](https://arxiv.org/abs/0908.2456) study maximum drop. For two ordinary permutation words with the same consecutive symbols, indexing by the first word reduces our directed comparison to this statistic. [Kløve et al.](https://arxiv.org/abs/0907.2682) use Chebyshev distance on permutations. [Huczynska and Mullen](https://arxiv.org/abs/math/0511173) impose equal symbol frequencies with Hamming distance. [Shieh and Tsai](https://arxiv.org/abs/1102.2799) use Chebyshev distance on frequency permutations. Taking the larger of our two directed prices gives that symmetric distance but discards the smaller price. Our histogram allows arbitrary multiplicities and gaps. Every ordered distance is prescribed.

The equilateral answer is a direct consequence of [Sperner's theorem](https://arxiv.org/abs/1404.5079). The two-point width in XCVII follows from elementary zero-sum accounting and a cycle of partial sums. We would emphasize the normal form, shared completion, ordered triple and hub results in review. Searches under directed metric embedding, tropical residuation, constant composition, permutation displacement, bounded drop and equilateral codes did not establish priority. A prior isometry theorem for the shortest common-multiset realization would directly affect this assessment.

**Follow-up.** [XCIX](../order-width/) proves the exact total-order width and a sharp dependence on the active exponent span. For n ≥ 3 and D ≥ 2 the remaining worst-case gap is at most n−3. The ordered triple of Theorem 3 is now a special case.
