# Four proof reviews

This is an internal review of four selected claims. Each revised paper contains a proof note. The finite checks and the Lean module test different parts of the argument. No complete formalization or independent specialist review is claimed.

[Lean source](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ReviewBounds.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/review_checks.py) · [Programme](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Volume-III-research-programme)

## VI · Adaptive dyadic probes · Draft 5

[Theorem 4](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/results/vi-theorem-4/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/papers/vi/paper.pdf)

Claude Opus identified the higher-cap fibre argument as a gap in the checks. The finite calculation at cap three does not establish it. At a fixed pivot, subtracting paired root rows leaves two binary equations on the marked columns. Any one zero pivot kills all three unknowns. The remaining six rows then determine the even samples. A vector killed modulo a power of two is even by this calculation. Divide by two and repeat. Only two high bits can remain free in the original samples.

* **Lean** checks `pivot_kernel`, `lift_kernel` and `fibre_bound` separately. The new finite test checks the rank of all six possible branch differences taken together for every pattern, pivot and local residue choice (6,912 cases). The written proof uses only two suitable differences.
* **Depth** follows from a weight of twice the surviving family size while two families are active, and once its size after committing to one. No legal adversary step loses more than half. Lean checks `budget` and `adaptive_lower` for this abstract trace. With two initial calls, the result is at least 8H − 7. The upper strategy reproduced worst transcripts of 9, 17, 25, 33 and 41 at caps two through six.
* **Remaining proof work** includes constructing the lifted evaluation matrix in Lean, proving invisibility of both high bits, deriving a trace from every correct adaptive tree, and formalizing the upper strategy.

[Issue 35](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/35) requests 6–8 concern this paper. Theorem 1 now requires every separating list to meet all 36 cells. Theorems 4 and 8 give the adaptive count and the fixed cap-four minimum of 108, ruling out 144. The explanation of the unique odd entry follows from cardinal evaluation modulo two. The remaining requests concern Paper V. This review leaves the joint issue open.

[Johnson and Patterson](https://math.colgate.edu/~integers/l21/l21.pdf) study divisibility and projective interpolation. [Nowak](https://arxiv.org/abs/0910.4397) studies identification by binary tests. The candidate contribution is the matching worst-case depth for these constrained, multi-valued valuation tests. A fixed-grid theorem or an unconstrained binary search bound alone would not imply it.

## XXIV · A maintained common label · Draft 3

[Theorem 2](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/results/xxiv-theorem-2/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/papers/xxiv/paper.pdf)

On a 3n-clock the coarse reader sees whether the phase is two. The fine reader confuses only states 2 and 5. The first positive return d of the phase-zero label divides n. A return after one block would propagate to the forbidden collision. The first two phases need disjoint lists of d labels each. Taking d to be the least prime factor attains the bound.

Lean checks `return_dvd` and `clock_bound` under the stated period, shift and separation hypotheses. The reader reduction and attaining code are written. The test enumerates stable partitions on the block index and verifies both constructed updates for n from 2 through 9. It does not enumerate every labeling of 27 states.

[Hartmanis](https://www.sciencedirect.com/science/article/pii/S0019995862901936) treats stable partitions for machine decomposition. [Ravi and Dey](https://arxiv.org/abs/1610.00867) treat common broadcast with side information. The precise comparison is a shared label that both receivers must update identically at every step. Check this formulation against earlier multi-output machine decompositions before asserting priority.

## XXXVI · One extra tick · Draft 3

[Theorem 5](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvi-5/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/manuscripts/xxxvi.pdf)

A fixed forward transcript determines the right side because the right side has fixed initial data. Feedback cannot disambiguate two histories on that side before another forward symbol arrives. Different preceding messages therefore have disjoint next-symbol sets. A smallest such set and its largest fibre give the recurrence.

Lean checks `small_row`, `large_fibre` and `six_ticks`. Five decimal symbols require at least ten possible final symbols in the one-extra-tick recurrence, but the channel has nine. The transcript reduction and physical routing on the path remain written. The independent digit search agrees in 1,800 cases. It does not test all feedback protocols.

[Chang, Draper and Sahai](https://arxiv.org/abs/cs/0610144) study delay and error in distributed streaming. The candidate result here requires zero error for all finite words, with separate sites and fixed deadlines. A matching worst-case streaming result could subsume it.

## XXXVII · Prediction and updating · Draft 2

[Theorem 4](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvii-4/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/manuscripts/xxxvii.pdf)

A uniform mask makes each transformed endpoint uniform. The endpoints need not be independent. A uniform group element distributes the best query over its orbit. Lean checks the second averaging step in `orbit_bias` given the reindexing map and local inequalities. Constructing the matching and proving the entropy bound remain written.

The independent one-bit test covers 256 labelled encoders and confirms the score drop from 18 to 12 correct answers out of 24 with exact updates under translations and cyclic shifts. The original experiment also ran across all 4,140 partitions. Removing cyclic shifts changes the optimum.

[Kannan, Mossel and Yaroslavtsev](https://arxiv.org/abs/1611.01879) consider linear sketches. The review target allows nonlinear records and measures the chance of updating the entire record incorrectly. The binary entropy step is standard. The candidate contribution is the orbit bias inequality under the stated uniform law.

## Reproduction and limits

Run `python notes/visibility/review_checks.py` from the repository root with assertions enabled. Run `lake build` from `lean` using its pinned toolchain. The new module is imported by the library. All four comparisons are targeted literature checks, not exhaustive searches. The next priority is connecting the algebraic lemmas in VI to the actual query tree.
