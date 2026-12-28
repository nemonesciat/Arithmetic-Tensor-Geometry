# Volume III research in book order

## How many checks may fail during a repair?

[Paper LX · Temporary defects and local transport on trees](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Temporary-defects-and-local-transport) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lx-barrier.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lx-barrier.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/LocalBarrier.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_barrier.py)

Show two nine-site drawings with four flipped vertices (Paper LX, page 2). A path needs one failed edge at the moving boundary. A star needs four at the center switch. Both require nine writes. Keep the distinction between total writes and simultaneous defects visible throughout.

1. Count the crossing edges of the flipped set. An order of the sites gives a prefix layout. The submodularity argument explains why backtracking cannot improve the peak. Connect this to Paper LIX by allowing the path to pause while the observer edits.
2. In the weighted quotient of Paper LIX, join classes at distance one. At defect budget b retain states with at most b failed checks. Connectivity answers feasibility, shortest paths count writes. For feasibility alone the nested partitions of valid endpoints suffice.
3. Compare maps of a tree with maps of a sphere over a tree. To broadcast a parity to all sites within radius R, every selected vertex must lie in every R-ball. Use the sphere pinch construction to realize every odd subset of that intersection. The minimal cell structure and slice locality are part of the statement.
4. Return to the nine-site examples. Radius two gives the star all 256 offsets and the path none. For fixed R ≥ 2, full realization on n-vertex trees requires optimal peak order n^(1/floor(R/2)). This concerns one spatially restricted map. Several rounds of nearest-neighbor computation remain a separate question.

The graph monotonicity result is classical. The proposed combination with geometric realization is under review. Lean checks the submodular path proof, cut specialization and counting step. The topological argument is a manuscript proof.

## When is it worth correcting an earlier decision?

[Paper LIX · Local growth and the cost of late information](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Local-growth-and-late-information) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lix-local.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lix-local.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/LocalRevision.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_local.py)

Start with two neighboring sites required to disagree. Grow the two arms one site at a time, then delete one arm. A learner knows which arm will survive only when both have length k. If the surviving arm is one, compare switching all 2k cells now with clearing N survivors later. Any intervening switch costs at least the cheaper of these. Ask what changes when growth is charged. The large ratio disappears while the additive gap remains.

1. **Current state.** Identical measurements can hide different orientations. With five writes left at k = 3 and N = 10, only one orientation can reach the target. Past decisions matter through the stored state.
2. **Composition.** Retain cochains modulo coboundaries with the minimum weight of each coset. The fibre over zero gives ordinary cohomology. On other fibres a linear block carries the measurement into the cohomology coordinate. Compare two paths with identical diagonal maps before introducing the section-independent difference. The block itself depends on the chosen sections.
3. **Learning.** Compare a constant unknown label with a stream allowing one positive. With a fee for early disclosure these have different prices despite identical worst-case mistake counts. History matters through the remaining possible continuations, even after the array resets.
4. **Limits.** Ordinary measurements alone need not distinguish all quotient states. Local transport is compatible with global edits in this construction. Requiring local, continuously valid edits would change the game.

Use pages 1–2 for the elementary argument, pages 3–5 for the cochain formulation and page 6 for learning. Seven Lean lemmas and finite checks support the review draft. The full geometric proof remains in the manuscript.

## What makes a belief hard to revise?

[Paper LVIII · The price of revising a protected class](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-price-of-revision) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lviii-revision.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lviii-revision.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/Revision.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_revision.py)

Start with two disagreeing bits. An instrument repeats one of them N times. A single bit of advance information lets the observer arrange that all copies are zero. If the choice is revealed only after copying, a deterministic observer can be forced to undo N writes.

1. **Protect and repair.** With the same permissions, the cost to introduce and undo a given silent class agrees. Distinguish it from the cheapest nonzero class, from a detected typo and from a physical energy barrier. Compare an intervention before copying with one after it.
2. **Change the complex.** Thicken the two bits into sphere slices and replace the interval between them by a circle of N slices. The two pullbacks agree on cohomology. On the fibre of explanations of a nonzero measurement, their difference is an offset. Use page 3 to explain where the offset comes from.
3. **Price the instrument.** Compare the maximum column weight with the price of writing the target. A shared installation fee is amortized. A per-run copying charge is paid repeatedly. Keep controller memory and physical time separate.
4. **Learn the map.** One mistake costs N extra cell writes. Compare a fixed unknown branch with an arbitrary new branch each round. The optimal realizable deterministic mistake count is classical. Ask whether delaying commitment or buying feedback is cheaper.

This is a review draft. The full construction remains a manuscript proof. Next study a local evolution with bounded copying and costly feedback. Does a large revision price survive when intervention is permitted after every small change?

## When the observations come back

[Paper LVII · Maintaining a lift when observations change](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Maintaining-knowledge) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvii-maintenance.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvii-maintenance.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/Maintenance.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_maintenance.py)

Open with a stored explanation of a changing signal. Two possible explanations agree on every measurement at the moment of choice. After the signal returns to its original value, must the explanation return to the same class? Compare the same stream under both contracts.

1. **Maintenance.** Display the ten cells in Paper LVII, page 3. Following the locally cheapest update costs ten writes. Closing a wrong initial choice costs eighteen. Identify the first step where the correct continuation becomes visible.
2. **Supporting geometry.** Use a sphere crossed with a subdivided circle. The abstract cohomology stays fixed while the smallest number of cells carrying a nonzero class grows. Show explicitly that changing the price per cell can change this conclusion.
3. **Higher cohomology.** A measurement is a coboundary in degree q+1. The difference of two lifts is a cocycle in degree q. Distinguish a class of accumulated changes from an obstruction to realizing any single measurement. The minimum correction follows by adding costs over possible classes, with a terminal sum constraint.
4. **Design.** Ask students to choose one forecast bit for three systems. Majority achieves 38 worst-case writes versus 46 for a bit dedicated to one system. The oracle sees the future. Its implementation and decoding cost remain outside this calculation.

Close with a change of model. On a genuinely changing complex we need maps relating the old and new state spaces and prices for moving between representations. The paper changes observations on a fixed complex. Its six checked Lean fragments do not yet certify the whole geometric argument.

[Who pays for a cheap answer?](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/instrument-cost.md) · [Agent card](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/observer-guide.md) · Follow-up to LVI. InstrumentCost checks three lemmas. The forest theorem is a manuscript result.

[Paper LVI · What does an observer pay to think?](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/When-thinking-costs) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvi-thinking.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvi-thinking.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ThinkingCost.lean)

The new draft charges for combining readings and branching. Lean checks the register certificate and task comparison in ATG.ThinkingCost. The cactus repair and arithmetic prices are manuscript results.

[Paper LV · Informational cohomology](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Informational-cohomology) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lv-information.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lv-information.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/InformationCohomology.lean)

**Volume III · Which question can we afford to leave unanswered?** Place this case immediately after Paper LIV. The earlier parallel paths admit an optimal fixed plan. On six edges, however, four readings tell us which fifth reading is needed for a bounded correction. Every fixed plan needs six. Let the reader choose the edge before revealing the first four bits, then compare with the adaptive table on page 4.

**The general construction.** Retain the cohomology group, the least cost of changing each class, the available actions and the subgroup still invisible after each set of purchased observations. A transcript leaves a coset. A single decision must work for that whole coset. Refining a coset and paying for a correction are different operations. Paper LV gives the minimax recursion and conditions for transferring a strategy between two representations.

**Change the meaning of success.** With subgroup tolerances, the path followed on zero already gives an optimal fixed list. Show this first for congruence modulo a prime power. Then contrast a one-edit tolerance, where adding two acceptable errors can leave the acceptable set. Both phenomena can occur over binary coefficients. The distinction belongs to the observation and repair problem.

**Revision 2 · Classification.** [Which tolerances reward adaptive observation?](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Which-tolerances-reward-adaptive-observation) Fix the corrections as well as the acceptable error set. A coset is safe when a single action works everywhere on it. Mark safe cosets with some unsafe translate, then mark any larger coset divisible into parallel marked cells. The entire group is marked exactly when some finite abelian presentation and priced homomorphic menu permits an adaptive gain. Auxiliary exact coordinates and tuple readings are allowed. For an installed menu use the original recursion instead.

**The address calculation.** Ten bits choose among 1,023 data positions, with address zero exempt. One can complement all data or do nothing. A fixed strategy needs 1,033 readings even if it can ask any linear bit question. An adaptive strategy needs eleven. Both action and tolerance sets are balls of a designed metric. This gives an unbounded ratio in the general model. It remains open here for ordinary graph support costs.

**The same space in two degrees.** On a wedge of real projective planes over the integers modulo four, the last cellular differential doubles each coordinate. Degree one consists of even cocycles and degree two records parity classes. The abstract groups are isomorphic. Bit homomorphisms extending to the whole cochain group miss every degree-one distinction but read every degree-two bit. Compare with the earlier relative degree shift. Ask which instruments the physical or arithmetic realization actually permits.

**Proof scope.** The new Lean lemmas cover the address translation obstruction, numerical length inequality, marking barrier, price inequality and even-coordinate fact. The classification, exact depth and topological reductions are manuscript arguments.

[Paper LIV · Reading and repairing an invisible obstruction](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Reading-and-repairing-obstructions) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-liv-obstruction.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-liv-obstruction.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ObstructionCost.lean)

**Volume III · From observation to intervention.** A local consistency test asks whether all the differences around a square sum to zero. A global reconstruction asks whether every difference comes from a single assignment of vertex values. On a network with holes, these questions can have different answers even when every square passes.

Start with eight parallel routes of three edges each. Read the binary edge differences. With 18 reads we can test whether the input is exact or requires at least three edits, under this promise. With two additive edits we need 21 reads to guarantee a remaining distance at most two on arbitrary input. An edit must be fixed before seeing the unread labels.

**Two changes to make on the board.** Subdivide each edge. This raises the cost of reading complete routes while leaving minimum edit distance unchanged. Then copy the whole network into three rows and join corresponding edges by squares. Among inputs satisfying the face checks, the repair distance triples. The queries needed to detect the correspondingly tripled distance threshold stay the same. These operations separate access to a class from the cost of changing it.

Use this after the discussion of compatible observations and before the feedback workshop. Relate the decision tree to Paper VI and the observation budget to Paper XX. The new quantity is the worst remaining distance after one action chosen for all possible completions. Ask next whether a shared edge can make adaptive repair strictly cheaper than any fixed set of observations.

**Evidence.** The binary count game and a transcript lemma are checked in Lean. The network reductions, general alphabet, randomized sampling and strip theorem are manuscript results. This is ordinary cellular cohomology. The synthetic arithmetic reading provided motivation. No priority claim is made.

[Paper LII and informational determinacy](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Informational-determinacy) · Compare a visible request with the same request after erasure. Which observations certify that a witness survives indefinitely?

[Synthetic arithmetic cohomology and strong BSD](../applied-atg/synthetic-arithmetic-cohomology.md) · External case study for Volume III. Which measurements recover rank, which recover ratios and which fix an absolute scale?

[Volume III reading map](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/research/volume-iii/) assigns all 51 drafts to parts of the working outline. The earlier tables below preserve the original reading choices.

## Thread across the three books

**Generation.** Give one wire two consumers. When can both requests use the same answer? Start with independent copies and the tree calculation in XLVIII.

**Evolution.** Let the sender retain a correction. Track the requested, delivered and discarded totals separately. LI makes this a concrete test of the arithmetic of memory in XVI–XVII.

**Observation.** Give the recipients different deadlines. L shows why the largest snapshot can understate the cost of the history. Return to the opening puzzle with two possible hidden histories that send the same messages.

**Writing order.** Keep the two-universe puzzle first. Introduce the four-message example before the experiments. Save the distinction between finite solvability and global choice for the last part. See [Memory and the price of feedback](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Memory-and-the-price-of-feedback).

## Earlier research by topic

[Paper XLIX · Hearing the wiring of a response tensor](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XLIX-Hearing-the-wiring-of-a-response-tensor) · Relative controls redistribute a fixed total response across modes. For a simple graph with calibrated integer half-gaps satisfying additive separation, spectral moments through order three recover the edge assignment at one exact temperature under the stated arithmetic hypotheses.

[One symmetric tensor on every tree · Paper XLVIII](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XLVIII-One-symmetric-tensor-on-every-tree) · The number of disjoint paths determines the supremal rank exponent for trees when the fixed gate width can be chosen freely. At binary width over the two-element field, symmetry can force exponential loss.

## Four results for review

[Adaptive divisibility tests](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/results/vi-theorem-4/) · [Maintaining a shared bit](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/results/xxiv-theorem-2/) · [One extra tick on a path](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvi-5/) · [Prediction and update errors](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvii-4/)

The earlier I–XLIII synthesis covers 304 entries, including lemmas and consequences. Selected checks by a contributing AI and partial Lean proofs are documented. Independent specialist review and priority checks remain open.

[Volume III research programme and review questions](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Volume-III-research-programme) · [Status by paper](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/research/)

[Research synthesis](research-synthesis.md) · [Earlier synthesis · 43 drafts and 304 entries](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/research/)

[XLIII · Calibrating edge precisions from alternate paths](paper-xliii-calibration.pdf) · [Convergence](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xliii-1/) · [Lean lemmas](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ObserverCalibration.lean)

The observer uses every alternate path to set future measurement precision. Relative precisions converge if a positive equilibrium exists on a two-vertex-connected graph. Reusing the readings can amplify errors. Next, charge for installing missing comparisons when only surviving links carry messages.

[XLII · Can persistence select a geometry?](paper-xlii-geometry.pdf) · [Internal readers](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xlii-5/) · [Claude’s subgroup argument and extensions](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xlii-6/) · [Collaborator assessment through XLI](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Third-party-assessment-21-December-2026)

[XLI · Radius optimization for cyclic phase codes under prescribed tension](paper-xli-scale.pdf) · [Optimal geometry](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xli-3/) · [Internal reader](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xli-4/)

[XL · Coding costs for oscillator registers with fixed or writable supports](paper-xl-support.pdf) · [Cost of protecting a record](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xl-7/) · [Research programme](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XL-The-inertia-of-information)

## Distinguishable positions and recoverable comparisons

Claude (Opus 5.6) supplied a finite uniform-move subgroup theorem, its Lean variant under a worst-state hypothesis and a companion argument restoring linear cost under flagged register loss. Paper XLII adds a spectral gap formulation, compact-group limitation and decoder bound. Having obtained positions, one still needs a rule for assigning distances. Relative record errors give one such rule. The cheapest geometry changes from a complete graph to a cycle at the smallest single-loss integer budget. One exact polynomial reader for every damage pattern can require exponential degree. Compare adaptive and approximate readers under a common charge for communication. The signed-loop wiki exercise tests a change of arithmetic on the same graph.

## Scale selection and internal observation

Paper XLI starts with ten occupation states that permit only nine distinguishable cyclic phase labels. A reader with the same state space can store ten answers directly. The large-library theorem balances installed modes and circulating excitations under known outages. The ratio selects a radius in supplied units. The next test is to derive the tension from a dynamical field, price the control operations and allow faults after preparation. Keep the conditional channel cap separate from any gravitational interpretation.

## Information and the carrier

A common translation misses an arbitrarily large library stored in relative motion. This failure motivates charging all occupied directions, then asking who maintains them. Paper XL gives matching bounds with priced protection when any register loss destroys the record. Test next whether the advantage of writable supports survives separate faults per occupied direction and partial recovery. Count the cost of the reader as well as the reference. Keep any energy conversion conditional on a specified physical mechanism.

## Transport as a test of all three books

[Readout for rigid profiles](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxviii-16/) · [Learning the metric and the law](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxix-9/)

[XXXIX · Traveling transitions and metric recovery in a nonlinear field model](paper-xxxix-inertia.pdf) · [Inertial measurements](../../experiments/07-inertia/) · [Research guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-geometry-of-persistence-and-the-cost-of-motion)

Review the width price, the recovery of hidden angular geometry and the finite-radius continuation past the unrestricted threshold. The massless model has a prescribed nonlinear scale. Next test simultaneous calibration and readout error.

[Paper XXXVIII](paper-xxxviii-transport.pdf) · [Build a hidden mode](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxviii-3/) · [Exact search](../../experiments/06-transport/)

Draft 3 adds a moving three-channel pulse. Momentum can reduce the winding reversal barrier to zero without changing the inertia of the pure branch. Review Theorem 13 against tri-core vortex and bright-soliton splitting literature. [Research guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Inertia-and-the-cost-of-preserving-a-record). Next impose a diameter or variance bound throughout the switch.

Draft 2 separates a geometrically hidden mode from an energetically stable pair. A driven bond can confine charge without a wall. Two passive readings can cancel the vibration they induce while consuming charge. The next test is persistent current under background transmission. The prime optimum remains a candidate for review, with a parity-only cycle as control.

Begin with the amplitude pattern (a, b, c, −b, −a−c) on five parallel paths of lengths 1 through 5 half waves. Both terminal residuals vanish. Ask what generates a gap, which perturbations destroy it and how many internal measurements recover the state. Compare XX, XXXVI and XXXVII. Rank counts constraints here, not throughput. The extra geometry is supplied. Test detuning and finite-time leakage before interpreting support as dynamical confinement.

## Where the three books meet

Use the three-bit world twice. In Generation, build all seven nonconstant parity signs from three independent signs. In Evolution, demand that a record update after an arbitrary mask and cyclic shift. In Observation, ask first for total parity and then for one random coordinate. A single bit answers the first perfectly. Under exact updates even two bits cannot beat chance on the second. This is a finite example of the distinction between describing and maintaining a law. Compare XXIV, XXVII and XXXVII.

**Review order.** Check the uniform-mask pairing and entropy hypotheses in XXXVII, the causal converse in XXXVI and the arithmetic independence argument in I. For the next pilot hold total bit count fixed as width varies. Reserve unseen interventions for evaluation. The linear antipodal holdout in XXXVII tests coordinate freedom only. The five questions and their proposed controls are in the synthesis.

## A record that must evolve

[XXXVII draft 1](paper-xxxvii-prediction.pdf) · [Code and data](../../experiments/05-prediction/) · [Explore the rotation experiment](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvii-4/)

Start with three bits. A majority snapshot answers random coordinate questions with 75% accuracy. A partially stored state that must evolve exactly under flips and cyclic shifts cannot exceed chance, yet one bit tracks total parity. Separate canonical response classes from the angles chosen by an encoder. Compare XXVII and XXXVI, then ask how rare interventions and repeated approximate updates affect the orbit bound.

## Distinctions with deadlines

[Try the five-tick exchange](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvi-5/) · [Exact tests](../../experiments/04-realizations/exchange.py) · [Selected Lean lemmas](../../lean/ATG/Exchange.lean)

Teach the half-grid cut first. Then put four decimal digits through nine labels in five ticks. A fifth digit defeats six ticks despite spare aggregate capacity. XXXVI, Theorems 3–7, separate travel distance, usable frame columns and causal decoding. Treat the boundary tensor as a record of behavior. Retain rounding sites and link counts when comparing implementations. Next test whether transverse pooling in higher dimensions changes the one-extra-tick criterion.

## Spatial dimension and arithmetic width

[XXXV revision 6](paper-xxxv-realizations.pdf) · [XXXVI draft 2](paper-xxxvi-radix.pdf) · [Mesh and radix checks](../../experiments/04-realizations/) · [Proof scope](../../lean/ATG/MeshRadix.lean)

A line can support universal computation under bounded local damage. On a d-dimensional mesh, prescribed permutations have worst-case latency of order N^(1/d) when an offline schedule is available. Requiring time O(N^α) therefore selects a least dimension of ceil(1/α) for 0 < α ≤ 1. This application of product routing and bisection arguments does not explain physical space.

The independent local minimum comes from the prime factors of the radix. A frame can change the periodic graph of some qualifying affine contraction exactly when it mixes axes. Binary requires four local coordinates, ternary three and decimal two. The frame denominator and block size can be exchanged. Charge the bias and gain next, then ask for the largest guaranteed margin at a common digit budget. The other open costs are distributing local switch schedules, minimizing redundancy and correcting entire-site faults.

## Revision 5 · Programming through orientation

[Paper XXXV](paper-xxxv-realizations.pdf) · [Worked wire](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Circuits-in-a-frame) · [Exact compiler](../../experiments/04-realizations/wire_frame.py) · [Lean](../../lean/ATG/WireFrame.lean)

Theorems 16–19 distinguish four resources. A NAND list compiles directly using logarithmic addresses and a constant coefficient alphabet. A first quantized response limits all later distinctions in a closed system. Fresh access permits a new response at each tick. A strict local margin protects the tape against continual small arithmetic errors. Equal-size frames can have PSPACE-complete and constant prediction under a shared binary clock.

The next test is spatial locality. Charge geometric wire distance, routing depth, precision and storage together. Can a nearest-neighbor compiler preserve the same matched budgets without long addresses? Distinguish threshold robustness from correction of actual stored-bit faults. Compare Valiant, Baier and coauthors, Goles and coauthors, Maass and Orponen, and Gács before making priority claims.

[Applied theorem supplement · XXXIII–XLIII](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/)

## Earlier baseline · The representation as a computational resource

[Paper XXXV, revision 4](paper-xxxv-realizations.pdf) · [Executable checks](../../experiments/04-realizations/frame_budget.py) · [Lean](../../lean/ATG/FrameBudget.lean)

Teach the distinction by holding a grid fixed and rotating only the read direction. The exact second iterate is constant. At a fixed nonzero bias one rational rank-one operator per size can nevertheless realize every labelled table. With zero bias and norm below one half all orientations collapse. Hold the clock, state code and decoder fixed so that information cannot silently move into those choices.

1. **Rank two.** Seven states in three coordinates are sharp. The product construction gives quadratic growth. Test the eleven-region case in dimension four next.
2. **Minimum rank.** For prescribed recurrent permutations and fixed dimension the bounded real problem reduces to finite polynomial feasibility. Rational witnesses need separate analysis.
3. **Origin and orientation.** Separate a fixed lattice origin from a fixed point at that origin. Determine the smallest bias or dimension supporting full programming with robust margins.
4. **Advice.** Exact programs cost the ceiling of n log₂ n bits in the worst case. With h allowed errors the bounds are within O(log n) bits given a free shared dictionary. Charge compilation, dictionary size, precision and runtime separately. Investigate succinct circuit descriptions without expanding the table.
5. **Uniformity.** Compare a finite recurrent graph, a family with frame advice, and a fixed tape rule. Ask which uniform local rules remain powerful at bounded precision. No complexity-class separation follows from table counting.

For review, compare analog advice, fading-memory approximation and classical covering counts in the bibliography of XXXV. The candidate advance concerns simultaneous geometric restrictions. Independent priority checks are still needed.

[Working outline](../../volume-iii/README.md) · [Original 32 drafts and sources](../ternary-growth/README.md#standalone-manuscripts-for-review) · [Theorem catalogue](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Theorem-catalogue) · [Lean proof index](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Lean-proof-index)

**What can a world discover about the rule that made it?** Follow one quantity through three experiments. First ask what the rule and its starting data supply. Then ask what survives iteration. Finally restrict what an observer can do and ask which distinctions remain accessible.

This is a proposed teaching order. Each draft has one primary home below. The final column gives a question for the reader. Some are exercises, others lead beyond the draft. Check the statement catalogue for hypotheses and proof status.

## Book One · Generation

| Part | Drafts | Experiment |
|---|---|---|
| 1 · The economy of transformation | [III](../ternary-growth/paper-iii-prices.pdf) | Change the price on one diagonal direction. Does the cheapest decomposition change before the exponential rate does? |
| 2 · Tensors as generative objects | [VIII](../group-tensors/paper-viii-projection.pdf) · [IX](../group-tensors/paper-ix-words.pdf) | Project a multiplication table, then erase the shared labels. Which operation can still be reconstructed? |
| 3 · Arithmetic emergence | [I](../ternary-growth/paper-i-growth.pdf) · [II](../ternary-growth/paper-ii-geometry.pdf) | Track the least coefficient valuation of a quadratic iterate. What does its critical curve let a finite calculation certify? |
| 4 · The origin of complexity | [X](../visibility/paper-x-instability.pdf) · [XVIII](../visibility/paper-xviii-resources.pdf) · [XIX](../visibility/paper-xix-frames.pdf) | Move a parameter from the rule into the starting lattice. Record what happens to coefficient size, preparation and precision. |

**Editorial test.** Before calling a number generated, inventory the constants in the tensor, seed and readout. Compare Paper I with the closing experiment below. In the latter, an irrational number is deliberately put into a matrix.

## Book Two · Evolution

| Part | Drafts | Experiment |
|---|---|---|
| 5 · Tensor dynamics | [XI](../visibility/paper-xi-feedback.pdf) · [XII](../visibility/paper-xii-embeddings.pdf) | Compare maps before and after feeding their outputs back. Does an embedding still simulate the next step? |
| 6 · Changing tensors and fractal memory | [XIII](../visibility/paper-xiii-changing.pdf) · [XIV](../visibility/paper-xiv-memory.pdf) · [XV](../visibility/paper-xv-behavior.pdf) | Let the state alter the next operation. Which old distinctions remain recoverable as nearby states separate? |
| 7 · The arithmetic of memory | [XVI](../visibility/paper-xvi-coupling.pdf) · [XVII](../visibility/paper-xvii-emergence.pdf) | Remove a coupling in each step separately. Can one change of coordinates remove it for every step? |
| 8 · Renormalization and changes of scale | [IV](../ternary-growth/paper-iv-spin.pdf) | Merge the answers of a spin experiment. Which one-bit questions preserve its divisibility rate? |

**Editorial test.** Distinguish the number of iterations, the length of the retained history and the observer's access to that history. In Part 8 a single bit can still require an elaborate measurement. Part 9 asks how much of that cost comes from geometry.

## Book Three · Observation

| Part | Drafts | Experiment |
|---|---|---|
| 9 · The geometry of measurement | [V](../ternary-growth/paper-v-memory.pdf) · [XX](../visibility/paper-xx-observation.pdf) | Compare nine and twelve views. Which directions disappear when the reference or the permitted rotations change? |
| 10 · The geometry of learning | [VI](../ternary-growth/paper-vi-probes.pdf) · [VII](../ternary-growth/paper-vii-singular.pdf) · [XXI](../visibility/paper-xxi-accessible.pdf) | Allow a second question to depend on the first answer. Count questions and the work to compute each answer separately. |
| 11 · The price of consistency | [XXIV](../visibility/paper-xxiv-commuting.pdf) · [XXV](../visibility/paper-xxv-reconstruction.pdf) | Give two observers a common record. Can both update it, and can its cost reveal the multiplication law? |
| 12a · Internal experiments | [XXII](../visibility/paper-xxii-beyond.pdf) · [XXIII](../visibility/paper-xxiii-local.pdf) · [XXVI](../visibility/paper-xxvi-internal-cost.pdf) | Return to the two universes. Which perturbations are available from within? What can a scalar reading certify? |
| 12b · Geometry and dimension | [XXVII](../visibility/paper-xxvii-observation.pdf) · [XXVIII](../visibility/paper-xxviii-geometry.pdf) · [XXIX](../visibility/paper-xxix-dimension.pdf) · [XXX](../visibility/paper-xxx-exchange.pdf) | Identify histories with the same futures. Which dimension survives a change of instrument? |
| 12c · Exchange and arithmetic | [XXXI](../visibility/paper-xxxi-reconstruction.pdf) · [XXXII](../visibility/paper-xxxii-arithmetic.pdf) | Replace tagged returns with word tests. Which numbers can the observer construct? |

The three rows for Part 12 are stages of one investigation. See the [six-paper reading path](observation-programme.md) for the precise changes to the observer and the associated Lean modules.

## A closing experiment that uses all three books

Use the two devices on pages 1 and 6 of [XXXII](../visibility/paper-xxxii-arithmetic.pdf). In both, a one has probability 1/2 and two consecutive ones have probability 17/64.

1. **Generation.** Place either zero or $\sqrt{2}/32$ in the last diagonal slot of the two-state construction. Identify exactly where the difference enters.
2. **Evolution.** Sum over an unread site. The resulting transition resets the hidden state, making the two surrounding blocks independent. Compare this with keeping three consecutive sites.
3. **Observation.** If $p$ is the probability of 111, the code $2048p-288$ represents zero or $\sqrt{2}$. A different question, whether the number of zeros is even, maximizes the probability gap. Ask why constructing a number and distinguishing devices lead to different tests.

The field claim uses independent restarts, Boolean branching and exact comparison. Ordinary samples cannot certify equality uniformly over unknown interior biases. Even exact comparisons do not generally decide whether an arbitrary new parameter enlarges the field in finitely many steps.

## Applied research across the three books

[Applied arithmetic tensor geometry](../applied-atg/) adds three external case studies and two reproducible laboratories. The [number theory notes](../applied-atg/number-theory.md) separate a classroom calculation from its role in a larger argument. The [wire experiment](../applied-atg/triangle.md) tests whether an asymptotic saving survives a finite budget. The [sensor experiment](../applied-atg/sensors.md) compares arithmetic precision with ordinary error. These notes introduce no additional numbered paper.

## Research to carry forward

| Track | Question to investigate | First check |
|---|---|---|
| Generation | Which costs survive moving information between a tensor and its seed? | Hold the allowed coordinate changes and preparation budget fixed before comparing examples. |
| Evolution | When does removing each coupling separately fail to remove memory over time? | Compare a single simultaneous coordinate change with a sequence that depends on the past. |
| Observation | What remains accessible at finite precision? | Vary the last diagonal in XXXII and compare the parity gap with the number of independent runs needed to detect it. |

**Writing handoff.** Begin with the two multiplication laws in the outline. Record the allowed inputs, reuse of intermediate products and cost of each multiplication. Keep the solution for Part 12. Use the printing devices as a second example where uninterrupted depth matters even with unlimited independent restarts.

**Review handoff.** For each result headed into the book, record the source statement, the assumptions readers must know, the strongest verified Lean declaration and the step still requiring a written argument. An executable example checks that example. The 32 manuscripts remain review drafts.

## Rank under feedback

[Workshop](../../volume-iii/Rank-under-feedback.md) · [Rank and iteration · four-page book insert](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/Rank-and-iteration.pdf)

Compare the four output laws in XI and the simulation rules in XII with a balanced tree. The log rank per independent input pair tends to the same limit as either input flattening. A prime can destroy the tree while preserving the input pairing. Test how late a first loss can occur. Treat tied seeds, independent blocks and arithmetic valuations as distinct experiments.
