# XCIX · The arithmetic cost of a total order

[Six-page draft](paper-xcix.pdf) · [LaTeX](paper-xcix.tex) · [Lean](../../lean/ATG/OrderWidth.lean) · [Volume III](../../volume-iii/Order-width.md) · [XCVIII](../simultaneous-width/) · [XCVII](../reorganization/)

## What is exact?

n ≥ 3 points cost 1 in increasing order and D ≥ 2 in decreasing order. These are integer logarithms of normalized determinant ratios. Keep one multiset of exponents at each prime. Count positions in the reduced words, equivalently terms in a split integral frame. The least active exponent span is D. Write s(n) for the least s whose middle binomial coefficient reaches n.

| Allowed span at 2 | Minimum width |
|---|---|
| Below D | Impossible |
| D | (n−1)(D−1) + s(n) |
| D+1 or larger | (n−1)(D−1) + 3 |

Span measures the difference between largest and smallest active exponent. The alignment prime and total storage remain separate costs. The exact worst width over all directed tables lies between (n−1)(D−1)+3 and (n−1)D+1. The interval has length n−3. Orders need not be uniquely worst. The [consolidated paper](../arithmetic-width/) disproves general chain extremality with two incidence blocks. The sharp worst case remains open here.

## Replay

Run `python -I check.py` with Python 3.10+ and compare output with [results.json](results.json). No third-party dependencies. The program checks 592 constructions (two regimes, 3–39 points, diameters 2–9), independently completes their selected columns by a prefix recurrence, and enumerates all 4,096 labelled four-point tables with off-diagonal prices 1 and 2. The all-ones table is included.

- `ordered(n,D)` returns the optimum with free span. `bounded(n,D)` returns a minimum-span optimum and s(n).
- `complete(core,dist,B)` accepts equal-length integer lists on 0 through B and a matrix of positive off-diagonal integer upper bounds. It returns the shortest common inventory completion and its histogram for these fixed columns. Exact prices require tight witnesses, or a separate argument that the missing equalities follow. The three-position frame floor is applied separately.
- `census(10)` covers free span because first-word gaps above 2 can be clipped to 2 and enumerated lengths are at most six. Seven positions always suffice here by XCVIII. `rigidity()` counts width-six, span-three realizations of the specified four-point order up to simultaneous permutations and translation. The only missing gap pattern of size 3 within span 3 would use just 0 and 3, which cannot witness 2.

## Evidence map

| Manuscript | Checked in ATG.OrderWidth | Remaining manuscript argument |
|---|---|---|
| Theorem 1 | `ordered` proves the full lower bound for words assuming equal endpoint sums. `short` and `exactJump` verify the two cut rules. | Histogram counts, sorted completion and rigidity at equality. |
| Theorem 2 | `level` bounds a level multiplicity by the number of distinct simultaneous crossings from below to above, allowing equality at the level. | Applying this at all levels, the Young diagram theorem and the bounded construction. |
| Proposition 3 | `residual` verifies the natural subtraction equivalence. | Order statistics, interval recurrence and minimizing over witness sets. |

Use `lake build ATG.OrderWidth` in the pinned Lean project. Five printed axiom reports are free of proof placeholders. The transfer to determinant products uses earlier manuscript results. The computational census is a separate finite check.

## One presentation for review

1. State the arithmetic experiment and normalization from [LXXI](https://hexagonmath.org/2612.10966v1) and XCVII. Keep the two-object formula as a calibration. The order theorem here assumes n ≥ 3.
2. Prove the width-preserving reduction of XCVIII. State [Johnson and Kambites, Corollaries 5.5–5.6](https://arxiv.org/pdf/1203.2480#page=14) as the unrestricted background. Use XCVIII's shared completion in place of the longer XCVII construction.
3. Present XCIX Proposition 3 as the optimization problem. Choosing tight coordinates is separate from paying for a common histogram. The recurrence itself is [weighted interval scheduling](https://www.cs.princeton.edu/~wayne/kleinberg-tardos/pdf/06DynamicProgrammingI.pdf).
4. Lead with the sharp span tradeoff. Credit [Felsner and Ueckerdt, Theorem 3](https://arxiv.org/pdf/1902.08223#page=3) and the [expanded article](https://arxiv.org/abs/2001.06367) for the staircase threshold. The triple is now a corollary. The hub and equilateral results distinguish other geometries and can be short applications.

The exact order price, including the one-level change, is the main candidate for review. Neither the general metric embedding nor the local rectangle threshold is a priority claim. The literature search does not certify novelty.
