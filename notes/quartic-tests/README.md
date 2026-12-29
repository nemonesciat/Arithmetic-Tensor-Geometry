# Paper LXXXI · Conservation on a quartic form

[Review draft](paper-lxxxi.pdf) · [Typst](paper-lxxxi.typ) · [Lean](../../lean/ATG/QuarticTests.lean) · [Checks](check.py) · [Volume III](../../volume-iii/Quartic-tests.md) · [Paper LXXX](../thin-blockers/README.md)

Ben Krueger directed the question. OpenAI Codex developed the argument, implementation and text. This draft sits outside the indexed catalogue. Priority and independent review remain open.

## Statement and dependency ledger

Over ZF + DC consider the quartic of §2 on the real algebraic direct sum over Baire space. Allow arbitrary subsets of its real projective singular points. A test is a maximal set with positive pairwise mixed square coefficients. If every countable family of tests can be normalized separately on the allowed set, must a single assignment normalize all tests? For this form the universal implication is equivalent to AD. It also holds under AD on the intrinsic component class in §5. Section 6 refutes extension for unrestricted forms.

| Part | Evidence |
|---|---|
| §2 sharp cut estimate | Lean declarations `twoParts`, `side`, `residual` in ATG.QuarticTests. Orient the cut positive first. The last declaration uses an upper bound on oriented rows. |
| §2 singular lines | Derivative, finite support reduction and sharpness on paper. The residual estimate uses presentation coordinates. Only the recovered geometry is asserted invariant. |
| §§3–5 | Countable avoidance in both orientations and the component decomposition are written arguments. The earlier ATG.ThinBlockers module checks part of the equal-label argument. No end-to-end formal proof of AD or proof in an internal model of ZF. |
| §6 | `localPoint` and `noGlobal` check the point and total-minus-point equations given an omitted index or a positive atom. `splitObstruction` checks the last single-active-index inequality. The uncountable graph, singularity analysis and finite-subsum reduction are on paper. |
| §7 | Deterministic worst-case membership oracle. Written adversary arguments and exact small-instance minimax checks. No computational bound is asserted for general input representations. |

Run `lake build ATG` in the lean directory. ATG.lean prints dependencies for all six declarations (propext, Classical.choice, Quot.sound). Run `python check.py` here with Python 3.10+. The check enumerates every labelled sign graph on 2–5 points admitting recursive monochromatic cuts, then every assignment of masses in {1,2,3}. Across 534 graphs, 119,142 exact checks gave 24 equalities. The signed pentagon has a non-axis singular point. For 2×3, 3×2, 3×3, 4×2 promised arrays, exhaustive decision-tree costs are 3, 4, 6, 6.

The checks exercise finite consequences only. The paper's extension principle quantifies over all allowed sets, including those with no definable presentation.
