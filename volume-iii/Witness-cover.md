# CIII · Why two one-bit tests can have different prices

[Three-page working paper](../notes/witness-cover/paper-ciii.pdf) · [Lean proof](../lean/ATG/WitnessCover.lean) · [Exhaustive check](../notes/witness-cover/check.py)

Eight objects sit in a cabinet. A label fits four objects. Learning that a fixed label fits eliminates half the possibilities, exactly one bit under the uniform distribution. We need any fitting label.

| Catalogue | Sets of objects carrying each label | Minimum labels to cover all | Worst case single-label questions |
|---|---|---:|---:|
| Halves | 1234, 5678 | 2 | 1 |
| Shared core | 1234, 1235, 1236, 1237, 1238 | 5 | 4 |

In the second row every negative answer can eliminate just one of the five private objects. A positive answer ends the search. After four failures the last label is certain. For a diagram, stack the columns of each incidence matrix and shade rows 1–3 across the second matrix. The five remaining rows form the identity matrix.

## What is being priced?

* **Description** means an informed hint of d bits about this particular object. A fixed text describing the cabinet is shared background. It could be arbitrarily verbose without helping locate the object.
* **Restriction information** is the logarithm of the ratio of initial to surviving states for a fixed test outcome. Along a feasible path these ratios telescope. A short statement can impose a very selective restriction.
* **Witness cost** here buys a final w-bit index from an informed sender among at most 2^w labels on a public menu. Without the sender the observer has a list. Set w = 0 to guarantee one answer independently.
* **Discovery** costs q binary observations. Each can ask whether at least one of up to b specified labels fits. Forming a pool is free in this model.

Write τ for the fewest labels covering the cabinet. Start C at 2^w and repeat C ← C + min(b,C) for q rounds. Success is possible **exactly when τ ≤ 2^d C**. A yes branch has both the tested labels and its remaining observation budget to bound its cover. A no branch has only the latter. Conversely a cover can be divided into groups that fit these two bounds. Overlap causes no difficulty because one valid label suffices.

For the shared core with b = 1 and w = 0, one initial bit reduces four questions to two. It tells the observer which of two groups of sizes three and two contains a fitting label. The cost of producing the hint remains outside the model.

## Why tensor products matter

For repeated objects, validity in every coordinate is the tensor power of the incidence matrix. The asymptotic cover rate is the log of the fractional cover number by [Scheinerman and Ullman, §1.6](https://www.ams.jhu.edu/ers/wp-content/uploads/2015/12/fgt.pdf). With one required output, polynomial pool widths and linearly many questions add only sublinear bits of capacity. Exponential widths change the rate. The draft gives the formula and its proof.

[Katona's bounded tests, summarized in Theorem 16](https://real.mtak.hu/70991/1/d_separable_final_v5_u.pdf) handle unique labels. [Dagan et al.](https://arxiv.org/abs/1611.01655) study restricted questions under average cost. Priority for the combined formulation remains open. Lean verifies the finite equivalence. The tensor limit is a manuscript argument. The independent check covers 109 families of distinct nonempty columns on three states and 10,464 budget cases.

Read alongside [CII](Tensor-tariff.md). Changing available questions changes the price even when the underlying objects stay fixed. This observation counts queries given a catalogue and protocol. It gives no general computational running-time bound.
