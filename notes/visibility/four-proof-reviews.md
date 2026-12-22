# Four proof reviews

This is an internal review of four selected claims. Each revised paper contains a proof note. The finite checks and the Lean module test different parts of the argument. The adaptive theorem is formalized over the integers. The clock optimum is formalized in its finite model. Independent specialist review remains pending.

[Lean source](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ReviewBounds.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/review_checks.py) · [Programme](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Volume-III-research-programme)

## VI · Adaptive dyadic probes · Draft 7

[Theorem 4](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/results/vi-theorem-4/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/papers/vi/paper.pdf)

Claude Opus identified the higher-cap fibre argument as a gap in the checks. The finite calculation at cap three does not establish it. At a fixed pivot, subtracting paired root rows leaves two binary equations on the marked columns. Any one zero pivot kills all three unknowns. The remaining six rows then determine the even samples. A vector killed modulo a power of two is even by this calculation. Divide by two and repeat. Only two high bits can remain free in the original samples.

* **Lean** checks `pivot_kernel`, `lift_kernel` and `fibre_bound` separately. The new finite test checks the rank of all six possible branch differences taken together for every pattern, pivot and local residue choice (6,912 cases). The written proof uses only two suitable differences.
* **Depth** follows from a weight of twice the surviving family size while two families are active, and once its size after committing to one. No legal adversary step loses more than half. Lean checks `budget` and `adaptive_lower` for this abstract trace. With two initial calls, the result is at least 8H − 7. The upper strategy reproduced worst transcripts of 9, 17, 25, 33 and 41 at caps two through six.
Lean proves Theorem 4 over integer coefficients and arbitrary integer inputs. The minimum worst-case depth is nine at cap one and 8H − 7 for H ≥ 2. At cap three, 17 calls suffice and 16 cannot suffice. This proof covers adaptive learning. The fixed-list optima and profile counts have separate evidence.

[Full adaptive proof in Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/980e42345cc9ce5a23782be7fe9ed80ced6092b1/lean/ATG/ProbeInteger.lean#L126) · [Theorem and reproduction](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/lean/ProbeInteger/) · [pdfLaTeX sources](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/papers/vi/source.zip)

**Why the upper bound works.** Fix one entry by odd rescaling. For H ≥ 2 multiply each surviving table by M = 2^(H−2) and count the distinct scaled tables, say B. Each answer profile occurs at least B times because replacing X by X + M(Y − X) preserves every answer when X and Y have the same nine initial readings. The scaled table and eight base-M digits recover the normalized table. Hence at most B times M⁸ candidates survive, and halving the population 8(H−2) times suffices. The proof includes a zero pivot.

[Decision trees](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ProbeGame.lean) · [Small caps](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ProbeGrid.lean) · [Upper bound and conditional optimum](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ProbeCover.lean)

**How the lower bound closes.** The first answer is fixed before the second question arrives. Two marked patterns survive both answers. Each family has eight free entries of prescribed parity, and distinct patterns have disjoint profiles. For two tables with one profile, their difference vanishes at every root of the first. Start with differences killed by four. A correction in a column with odd derivative gains a bit of precision. After the first correction all further changes are multiples of four, invisible to the difference. Moving the other input by two gives two equations on the doubled marked entries. The pivot forces both unknown doubles to zero. Induction on the order of the difference reduces the general case to this one. Only two top bits can vary, so a leaf holds at most four tables.

[Root lifting and fibres](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ProbeLift.lean) · [Adversary families](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ProbeFamilies.lean)

The last step transfers whole strategies in both directions. Every residue table comes from integer coefficients and every residue query has an integer lift. The result counts queries, with no bound on the computation between them.

[Issue 35](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/35) requests 6–8 concern this paper. Theorem 1 now requires every separating list to meet all 36 cells. Theorems 4 and 8 give the adaptive count and the fixed cap-four minimum of 108, ruling out 144. The explanation of the unique odd entry follows from cardinal evaluation modulo two. The remaining requests concern Paper V. This review leaves the joint issue open.

[Johnson and Patterson](https://math.colgate.edu/~integers/l21/l21.pdf) study divisibility and projective interpolation. [Nowak](https://arxiv.org/abs/0910.4397) studies identification by binary tests. The candidate contribution is the matching worst-case depth for these constrained, multi-valued valuation tests. A fixed-grid theorem or an unconstrained binary search bound alone would not imply it.

## XXIV · A maintained common label · Draft 4

[Theorem 2](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/results/xxiv-theorem-2/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/papers/xxiv/paper.pdf)

On a 3n-clock the coarse reader sees whether the phase is two. The fine reader confuses only states 2 and 5. The first positive return d of the phase-zero label divides n. A return after one block would propagate to the forbidden collision. The first two phases need disjoint lists of d labels each. Taking d to be the least prime factor attains the bound.

Lean checks `return_dvd` and `clock_bound` under the stated period, shift and separation hypotheses. Lean proves the minimum common clock alphabet is twice the least prime factor of n for every n ≥ 2, including the reduction from both readers and the attaining code. See [clock_exact and the two protocol bounds](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/Protocols.lean). The test enumerates stable partitions on the block index and verifies both constructed updates for n from 2 through 9. It does not enumerate every labeling of 27 states.

[Hartmanis](https://www.sciencedirect.com/science/article/pii/S0019995862901936) treats stable partitions for machine decomposition. [Ravi and Dey](https://arxiv.org/abs/1610.00867) treat common broadcast with side information. The precise comparison is a shared label that both receivers must update identically at every step. Check this formulation against earlier multi-output machine decompositions before asserting priority.

## XXXVI · One extra tick · Draft 4

[Theorem 5](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvi-5/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/manuscripts/xxxvi.pdf)

A fixed forward transcript determines the right side because the right side has fixed initial data. Feedback cannot disambiguate two histories on that side before another forward symbol arrives. Different preceding messages therefore have disjoint next-symbol sets. A smallest such set and its largest fibre give the recurrence.

Lean checks `small_row`, `large_fibre` and `six_ticks`. Five decimal symbols require at least ten possible final symbols in the one-extra-tick recurrence, but the channel has nine. Lean rules out every causal encoder for five decimal inputs with six base-nine ticks and a one-tick deadline. Reduction from the physical path and the general routing construction remain written. The independent digit search agrees in 1,800 cases. It does not test all feedback protocols.

[Chang, Draper and Sahai](https://arxiv.org/abs/cs/0610144) study delay and error in distributed streaming. The candidate result here requires zero error for all finite words, with separate sites and fixed deadlines. A matching worst-case streaming result could subsume it.

## XXXVII · Prediction and updating · Draft 3

[Theorem 4](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvii-4/) · [PDF](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/manuscripts/xxxvii.pdf)

A uniform mask makes each transformed endpoint uniform. The endpoints need not be independent. A uniform group element distributes the best query over its orbit. Lean checks the second averaging step in `orbit_bias` given the reindexing map and local inequalities. Lean sums the costs of disjoint matched pairs and bounds the orbit bias under explicit matching, score and reindexing hypotheses. Constructing the matching and deriving the entropy bound remain written.

The independent one-bit test covers 256 labelled encoders and confirms the score drop from 18 to 12 correct answers out of 24 with exact updates under translations and cyclic shifts. The original experiment also ran across all 4,140 partitions. Removing cyclic shifts changes the optimum.

[Kannan, Mossel and Yaroslavtsev](https://arxiv.org/abs/1611.01879) consider linear sketches. The review target allows nonlinear records and measures the chance of updating the entire record incorrectly. The binary entropy step is standard. The candidate contribution is the orbit bias inequality under the stated uniform law.

## Reproduction and limits

Run `python notes/visibility/review_checks.py` from the repository root with assertions enabled. Run `lake build` from `lean` using its pinned toolchain. The new module is imported by the library. All four comparisons are targeted literature checks, not exhaustive searches. The remaining VI formalization targets include the fixed-list lower bounds and exact counts.
