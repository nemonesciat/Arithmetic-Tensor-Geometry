# XCVI · How many terms does a repair law need?

[Six-page draft](paper-xcvi.pdf) · [LaTeX](paper-xcvi.tex) · [Lean](../../lean/ATG/RepairWidth.lean) · [Volume III](../../volume-iii/Repair-width.md) · [XCV](../hall-repair/) · [LXXI](https://hexagonmath.org/pdf/2612.10966v1)

A law specifies labelled prime axes, separate optimal scale exponents and all answers to relaxation queries. Its width counts the fewest terms of a split frame realizing those observations. Changing to another presentation with the same answers preserves that minimum. Changing the observations can change it.

| Result | Location | Evidence |
| --- | --- | --- |
| Any of d individual prime steps suffices, zero fails | p. 2 | Exact width max(3, ceil(2√d) − 1). Lean checks the capacity bound, routing and labelled-cell response. Balancing, assigning the labels and calibrating the heights are manuscript steps. |
| Regular and sparse frontiers | p. 3 | Width Θ(√m) vs Θ(m) for m a square. Lean checks tight differences and four-cycle cancellation. The forest argument and examples are on paper. |
| Finite exponent normalization | p. 4 | Manuscript proof plus tests. Preserves the repair ratio, not necessarily the absolute benchmark. |
| Coverage cost violates submodularity | p. 5 | Four integer instances, ratios 2, 3, 2, 6. |
| Cube-free determinant budget is NP-complete | p. 5 | Reduction on paper, verification on all nonempty simple labelled graphs of sizes 2–5. Minimum width complexity is open here. |

## Replay

Run `python -I check.py` (standard library, Python 3.10+) and compare with [results.json](results.json). No training or model inference. Width tests use direct integer divisibility at zero and each singleton, which suffices by monotonicity. Staircase checks visit every point. The cover experiment tests all repair subsets, then every budget against independent brute-force vertex cover. The normalization test uses seed 96. Finite checks do not replace the proofs.

From lean/ run `lake build ATG.RepairWidth` using the repository pin. The checked declarations are in ATG.RepairWidth. See capacity, oneStep, rectangleTest, colored, tight, fourCycle and potentials. The last characterizes signed tables before clipping. The aggregate import and individual module were checked with Lean 4.24.0. The paper is partially formalized.

## Literature boundary

[Hall](https://doi.org/10.1112/jlms/s1-10.37.26) and [Boros, Elbassioni and Gurvich](https://doi.org/10.1002/jgt.20180) supply the classical background on obstructions and blockers. [Monnot](https://doi.org/10.1016/j.ipl.2005.06.009) treats labelled perfect matching. [Bernshteyn and Tait](https://arxiv.org/abs/1901.09411) study difference bases. [Jiang et al.](https://arxiv.org/abs/0811.1067) discuss gradients and cycles. [Laskov and Marinov](https://llaskov.github.io/Papers/LaskovMarinov_2023_POSBBAP.pdf) study biobjective bottleneck assignment. Distinguish representing a prescribed response with calibrated integral weights from finding a matching in a supplied graph. No priority claim. The vertex-cover encoding uses a guard prime per block and primes in a common short interval. It concerns the [P versus NP question](https://www.claymath.org/millennium/p-vs-np/) only through a restricted complete problem.

Review questions: Can sparse lower bounds be made sharp? Is there a smaller guard alphabet? Which repair costs satisfy an exchange axiom strong enough for submodularity?
