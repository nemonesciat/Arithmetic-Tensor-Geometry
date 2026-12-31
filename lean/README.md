# Lean proofs for Arithmetic Tensor Geometry

[CXI · Deletion order](ATG/DeletionOrder.lean) · [Formalization scope](../notes/deletion-order/README.md) · [Find a declaration](../AGENTS.md)

[CX · Spectral contact](ATG/SpectralContact.lean) · [Scope and checks](../notes/spectral-contact/README.md)

[Paper LX · Temporary defects and local transport on trees](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Temporary-defects-and-local-transport) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lx-barrier.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lx-barrier.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/LocalBarrier.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_barrier.py)

One-site repair exposes intermediate failed checks. Lean checks the submodular path argument, the edge-list specialization and the pivot count. The geometric realization and tradeoff remain manuscript results.

[Paper LIX · Local growth and the cost of late information](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Local-growth-and-late-information) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lix-local.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lix-local.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/LocalRevision.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_local.py)

Local growth can raise the cost of a wrong commitment even with repeated intervention. Lean checks the switching game given a price floor, an abstract path lemma, composition arithmetic and a disclosure recurrence. The general geometric argument remains a manuscript proof.

[Paper LVIII · The price of revising a protected class](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-price-of-revision) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lviii-revision.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lviii-revision.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/Revision.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_revision.py)

Homotopic transports can have different effects on explanations of a nonzero measurement. Lean checks offset, additivity, separation, minimax transfer, loss accounting and overhead lemmas. The geometric construction remains a manuscript argument.

[Paper LVII · Maintaining a lift when observations change](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Maintaining-knowledge) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvii-maintenance.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvii-maintenance.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/Maintenance.lean) · [Finite checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/check_maintenance.py)

A closed history can require more writes than locally optimal maintenance. Lean checks the reset estimate, binary slice identities and conditional advice reduction. The general cochain construction remains a manuscript argument.

[Who pays for a cheap answer?](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/instrument-cost.md) · [Agent card](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/observer-guide.md) · Follow-up to LVI. InstrumentCost checks three lemmas. The forest theorem is a manuscript result.

[Paper LVI · What does an observer pay to think?](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/When-thinking-costs) · [PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvi-thinking.pdf) · [TeX](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvi-thinking.tex) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ThinkingCost.lean)

The new draft charges for combining readings and branching. Lean checks the register certificate and task comparison in ATG.ThinkingCost. The cactus repair and arithmetic prices are manuscript results.

[ATG.InformationCohomology](ATG/InformationCohomology.lean) · [Paper LV](../notes/visibility/paper-lv-information.pdf). Run `lake build ATG.InformationCohomology`. The six-edge arithmetic and abstract fixed-list lemma are checked. Revision 2 checks Selector.trivial_period, Selector.three_level, Refinement.barrier, Refinement.branch_price and even_coordinate. The full classification, decision bounds and cellular arguments remain on paper.

[ATG.ObstructionCost](ATG/ObstructionCost.lean) · [Paper LIV](../notes/visibility/paper-liv-obstruction.pdf). Run `lake build ATG.ObstructionCost`. The transcript lemma, binary completion radius and minimax count game are checked. The passage to graphs, larger alphabets, randomized testers and strips remains on paper.

[ATG.Response](ATG/Response.lean) · Paper XLIX. Lean checks common shifts, modal sums under Parseval, two-mode and signed coefficient identities and one-sample uniqueness assuming transcendence. Series extraction, graph recovery, physical assumptions and the precision theorem remain manuscript arguments.

[ATG.Wiring](ATG/Wiring.lean) · Paper XLVIII. Lean checks the evaluation of a supplied routing plan and an exhaustive row dependence for symmetric binary gates. The reduction from graph cuts, rank bounds and limits are manuscript arguments. The extremal matrix rank 145 is checked separately in Python.

[ATG.Transport](ATG/Transport.lean) · Run `lake build ATG.Transport` for the port, parity, deletion and scale lemmas. The spectral calculation and prime minimization are on paper.

[ATG.Predictive](ATG/Predictive.lean) · Run `lake build ATG.Predictive` for response separation, translation collisions, a conditional hidden flip and the paired mask count. Group averaging, entropy and network experiments are outside these proofs.

[ATG.Exchange](ATG/Exchange.lean) · Run `lake build ATG.Exchange` for conditional cut counting, five-axis norm and margin checks, the rounding counterexample and digit lemmas. The general deadline criterion, density and boundary semantics in XXXVI are written proofs.

[ATG.MeshRadix](ATG/MeshRadix.lean) · Run `lake build ATG.MeshRadix` for the signed repair bound, cut counting from injective transcripts and three-coordinate dyadic divisibility. General routing and the dynamical frame criterion are written proofs.

[ATG.WireFrame](ATG/WireFrame.lean) · Paper XXXV revision 5. Run `lake build ATG.WireFrame`. The module checks the scaled eight-coordinate reflection, NAND, signed threshold stability and two conditional counting inequalities. The compiler, region bound and complexity classification remain written proofs.

[ATG.FrameBudget](ATG/FrameBudget.lean) · Paper XXXV revision 4. Run `lake build ATG.FrameBudget` to check exact program counting and seven integer transitions. The general geometry and covering estimates remain written proofs.

[ATG.RankOneOrder](ATG/RankOneOrder.lean) checks the prefix encoding, iterated readout, integer rounding threshold and abstract error injectivity of Paper XXXV revision 3. Run `lake build ATG.RankOneOrder`. The upper bounds and geometric classification are written proofs.

[ATG.Entire](ATG/Entire.lean) checks the guarded Boolean controller in Paper XXXV revision 2. Run `lake build ATG.Entire`. The transfer from arbitrary lattice states and the tape simulation remain written proofs.

[Paper XXXV](../notes/visibility/paper-xxxv-realizations.pdf) uses [ATG.RoundedDynamics](ATG/RoundedDynamics.lean) for the finite simulation and scalar threshold. Run `lake build ATG.RoundedDynamics` here.

Paper XXXIV uses [ATG.Orientation](ATG/Orientation.lean) for the exact reversal and [ATG.Residual](ATG/Residual.lean) for scalar mixing and induction. Run `lake build ATG.Orientation ATG.Residual` here. The matrix argument is in the [draft](../notes/visibility/paper-xxxiv-resolution.pdf).

[Schedule prediction](../experiments/03-optimization/prediction/) uses [ATG.Schedule](ATG/Schedule.lean) for scalar propagation and conditional ranking certificates. Run `lake build ATG.Schedule` here.

[Internal observation, XXVII–XXXII](../notes/visibility/observation-programme.md) lists the six modules by question. Run `lake build ATG.ConstructedArithmetic` here for XXXII. Its twelve theorems cover signed calculations, denominator factors, comparison, affine recovery and the parity identity. The field classification and probabilistic realization are written proofs.

[InternalCost](ATG/InternalCost.lean) checks seven results for XXVI, including sharp bounds on the successful tree recurrence and scalar probe identities. The reduction to the recurrence, quotient argument and query counts remain written proofs.

[Reconstruction](ATG/Reconstruction.lean) checks six lemmas for XXV including the full column projection criterion over finite fields and scalar residual elimination. The dimension counts and adaptive bound are written proofs.

[Consistency](ATG/Consistency.lean) proves seven steps for Paper XXIV draft 2, including transport, composition, scalar compatibility and quotient updates. Counting, error averaging and projective geometry remain written proofs.

[Diagram cost](ATG/DiagramCost.lean) checks conditional packing, correlation thresholds, iteration, the prime-clock lower bound and pentagon arithmetic for XXIII–XXIV. The full lattice and capacity arguments remain written proofs.

[Joint selection](ATG/JointSelection.lean) checks algebraic and boundary steps for XXIII draft 2, the strict cost gap, a variance recurrence, the sign calculation and transport of operations. The tensor-lattice interpretation and asymptotic argument remain written proofs.

[Local worlds](ATG/LocalWorlds.lean) checks the parity toggle, matched deterministic evolution, star idempotents, height and cut lemmas, and the rank bound conditional on the slice alternatives of XXIII. The isomorphisms and tensor lattice argument remain written proofs.

[Internal records](ATG/InternalRecord.lean) proves the circuit induction for all ring lengths at least two, exact decoder, memory-label and subset criteria, and algebraic identities for the weak response and Fisher loss in XXII draft 2.

[Transverse observation](ATG/Transverse.lean) checks internal iteration, the rational zero-divisor example, local identities, the fourth-power obstruction and order arithmetic for XXII. The global geometry and complexity reductions remain written proofs.

[Orbit geometry](ATG/OrbitGeometry.lean) verifies the exact two-wire regularity boundary, symmetry identity, forward agreement and elementary clock parity in XXI. The reduction and general rank formula are written proofs.

[Reversible gate](ATG/ReversibleGate.lean) proves the six-variable regularity lemma of XXI over every field with two nonzero, plus controlled swap and metric identities. The circuit reduction is a written proof.

[Accessible invariants](ATG/Accessible.lean) verifies ten supporting statements for XXI, covering shift invariance, factors, agreement propagation, gate algebra, sensor identities and translations. Complexity classifications remain written proofs.

[Rotation views](ATG/RotationViews.lean) checks the scalar Pythagorean split, diagonal recovery step, period implication, finite orthogonal sums, budget identity, period cost and supporting scalar inequalities in XX. The classification and approximation theorem remain on paper.

[Frame costs](ATG/FrameCost.lean) checks the adjugate bound, convergent pairing, balanced slack, cancellation, Jacobian and critical image algebra in XIX. General theorems remain on paper.

[Memory resources](ATG/MemoryResources.lean) checks two finite capacity bounds, estimates for the rational height barrier and a dyadic squaring identity in XVIII. Draft 2 adds the batch bound, determinant and shortest-vector estimates. The general theorems remain manuscript proofs.

[Emergence](ATG/Emergence.lean) checks word composition, subdivision, the square-root comparison, valuation separation and sign stability in XVII. Draft 2 adds finite prediction, precision, periodicity, regularity and height lemmas. General classifications and density bounds remain manuscript proofs.

[Arithmetic memory](ATG/Coupling.lean) checks integer telescoping, the obstruction at a fixed base point, the one-mark composition, period cancellation and the pair bound, two autonomous orbit formulas and phase separation for XVI. The general p-adic and Hausdorff-dimension proofs remain on paper.

[Memory and learning](ATG/MemoryLearning.lean) checks scalar graph transport estimates, the transverse error identity, readout and capacity bounds, a gap optimum and history identities in XIII–XV. The general sensitivity theorem is a written proof.

[Paper XIII](ATG/ChangingTensor.lean) checks the shared triangular update, affine recurrence, delayed first zero, scalar factor through the drop, normalization step and radial identity. Draft 2 adds phase transport, the norm, an eighth power and scalar identities for Paper XIV. The joint update of XIII and XIV adds local residue checks, scaling, two cone estimates, iteration of a bias inequality and critical gain arithmetic. The lattice, transcendence and solenoid theorems remain written proofs.

[Papers XI and XII](ATG/FeedbackSpectrum.lean) check tree transport, period transfer, the scalar cycle obstruction, three return intervals, the dyadic norm obstruction and cross-ratio identities. Draft 2 adds joint kernels, equivariant orbit labels, cyclic divisibility, the homogeneous half-degree obstruction, conditional height scaling and two changing-product identities. The complete comparison and distribution theorems remain written arguments.

[Paper XI](ATG/Feedback.lean) checks inverse output matrices, the pencil determinant, polynomial returns, difference identities, interval inequalities and selected precision costs from Paper X.

[Paper X](ATG/Instability.lean) checks the transfer identity through a tie, conditional nonvanishing, the stopped recurrence and a cap comparison. [OpenGrowth](ATG/OpenGrowth.lean) checks order separation, gap dynamics, growth estimates, quadratic factorization and branch identities. [Origins](ATG/Origins.lean) checks recoding, return polynomials, interval separation, the divisor identity and the six remaining candidates by kernel reduction. [OutputGrowth](ATG/OutputGrowth.lean) checks prefix splitting, the large-gap formula, ternary transitions, the intermediate count recurrence and valuation bounds. The full arithmetic classification remains a written proof.

## Generation, evolution and observation

[VisibilityProgramme](ATG/VisibilityProgramme.lean) checks ordered path composition and its converse, cyclic offsets, polynomial identities and the cap comparison. See [the experiment notes](../notes/visibility/) for written proof boundaries and TensorScript examples.

## Finite groups as tensors

For Papers VIII and IX, [Deletion](ATG/Deletion.lean) checks the six representative counts and orbit period residues, [Realization](ATG/Realization.lean) checks the two-step host identities and binary tag product, and [WordProfiles](ATG/WordProfiles.lean) proves the local evaluation and histogram transport lemmas. See [the manuscripts](../notes/group-tensors/) for the remaining written arguments.

[Projected](ATG/Projected.lean) verifies the retraction and sparse cyclic square, then transfers the projected dynamics to the ternary map at every depth over a commutative ring. The coefficient-limit argument is written on the wiki.

[GroupSurvey](ATG/GroupSurvey.lean) covers multiplicative maps on labels, left translation, power counts under direct products and the commutator test. The [research guide](../notes/group-tensors/) distinguishes these lemmas from the written asymptotic arguments.

## Singular learning, Paper VII

[Singular](ATG/Singular.lean) defines adaptive identification, proves the optimal cost of a leading comparison with any nonempty suffix experiment of known depth, and checks depths six and ten for the two example trees. The polynomial and fixed-query arguments remain outside Lean.


## Observation memory, Papers V and VI

[Learning](ATG/Learning.lean) checks path counts, digit lifting arithmetic and local congruences for Paper VI draft 3. See [scope](../notes/ternary-growth/memory-review.md).

[Adaptive](ATG/Adaptive.lean) checks the arithmetic of translate tests, quadratic root lifting, tangent directions and matching depth formulas for Paper VI draft 2.

[Memory](ATG/Memory.lean) checks normalized reconstruction, reference arithmetic, interpolation and lifting. [MemoryPapers](ATG/MemoryPapers.lean) proves one-sided bilinear proportionality at a unit pivot, a cap-three lift lemma, a finite separating table and conditional histogram arithmetic. Run `lake build ATG` here. [Review and computation details](../notes/ternary-growth/memory-review.md).

## Ternary quadratic iteration

The [three manuscripts](../notes/ternary-growth/README.md) refer to a shared build. For Paper II, [MovingPrice](ATG/MovingPrice.lean) checks the tail separation inequality and the repeated-value calculation. [SingularCubic](ATG/SingularCubic.lean) checks the coordinate-change and scalar identities. For Paper III, `five_boxes` verifies the sixteen exact arithmetic comparisons after the geometric reduction. These are partial formalizations. Paper I lists the formalized growth and independence results in Section 5.

Revision 7 adds `conic_seed`, `cycle_factor` and `two_cycles` in [SingularCubic](ATG/SingularCubic.lean) for the polynomial identities of Appendix S. [MovingPrice](ATG/MovingPrice.lean) checks the precision inequality, the rank count given the three flattening bounds, and a scalar layer inequality. The lattice computations, Fourier recovery and passage to limits remain outside those formal statements.

Revision 6 adds [MovingPrice](ATG/MovingPrice.lean) with the arithmetic degree cuts, the scalar comparison after setting x = exp(t/3), a padding inequality and the dimension descent argument given the stabilization hypothesis. [SingularCubic](ATG/SingularCubic.lean) also checks the determinant for line factors. The projected tensor lists, limiting envelopes, geometric interpretation and search are outside these Lean results.

Revision 5 adds [SingularCubic](ATG/SingularCubic.lean), proving the determinant factorization in the chosen singular chart. [SplitDynamics](ATG/SplitDynamics.lean) proves rationality for the conic recurrence under its stated minimum and transition hypotheses, the fibre escape alternative given valuation bounds and a rational projected limit, and the value 8/15 given the period and first block. The geometric reductions, analytic covering argument and modular calculation establishing that period are paper proofs.

[Paper](../notes/ternary-growth/ternary-growth.pdf) · [Formalization](ATG/TernaryGrowth.lean) · [Wiki proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Transcendental-coefficient-growth)

From this directory run `lake exe cache get` and `lake build ATG`. To check only the ternary work use `lake build ATG.TernaryOrbit ATG.TernaryMerge` for the second command.

Start with [prime_growth](ATG/TernaryOrbit.lean). For every prime and every natural parameter at least 30 it proves exact common divisibility at each iteration, convergence of the normalized exponent and transcendence of the limit. The proof uses [polynomial reduction and leading exponents](ATG/TernaryValuation.lean), the all-depth orbit argument and [Liouville approximations](ATG/TernaryGrowth.lean).

[no_relation](ATG/TernaryIndependence.lean) proves that every integer polynomial vanishing on a finite tuple is zero under explicit common denominator, approximation and single-coordinate change hypotheses. The [separation proof](ATG/TernarySeparation.lean) and [truncation proof](ATG/TernaryCut.lean) supply the inputs to [TernaryMerge](ATG/TernaryMerge.lean). Its theorem `algebraic_independence` proves algebraic independence over the rationals for any finite family of starts at least 30 with pairwise disjoint forward orbits. The theorem `meeting_values` proves an invertible rational affine relation for two starts whose orbits meet. Regularity, the several-prime construction and adjoining an exponential or logarithm are paper proofs.

### Critical geometry

The full build also checks [TernaryCritical](ATG/TernaryCritical.lean) and [SplitDynamics](ATG/SplitDynamics.lean). The first proves explicit derivative and determinant identities, the absence of nonzero singular triples in characteristic zero for the normalized family, and the quartic projection and invariant identities. The second proves periodic defects and rationality of a convergent normalized minimum **under the stated integer recurrence hypotheses**. Appendices D and E give the paper argument passing from split cubics without persistent cancellation to this recurrence. No theorem here excludes arbitrary split examples.

## Two diagonal matrices

[Research note and paper references](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/A-sharp-block-count-for-two-diagonal-matrices) · [Project wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki)

**Status on 18 December 2026.** The finite threshold model, quadratic obstruction and rate lower bound have unconditional proofs. The final limit theorem is conditional on two analytic estimates. The correspondence with arbitrary rectangular matrix maps over the local ring remains a separate formalization task.

## Reproduce the check

With [Elan](https://lean-lang.org/install/) available, run these commands from the repository root. The toolchain file selects Lean 4.24.0 and the Lake manifest pins mathlib and its dependencies.

~~~sh
cd lean
lake exe cache get Mathlib.Data.Real.Sqrt Mathlib.Tactic.Linarith Mathlib.Tactic.LinearCombination Mathlib.Tactic.Ring Mathlib.Tactic.FieldSimp Mathlib.Tactic.Positivity Mathlib.Analysis.SpecificLimits.Basic
lake build
lake env lean ATG.lean
~~~

The last command prints the axioms of selected theorems. Expect at most the standard Lean axioms `propext`, `Classical.choice` and `Quot.sound`. Explicit hypotheses appear in theorem types, not in that list. Inspect them with `#check ATG.saving_limit` or read [Limits.lean](ATG/Limits.lean).

For a quick check using only the Lean distribution, run `lean ATG/Counts.lean` and `lean ATG/Quadratic.lean` from this directory.

## Read the formal statements

In the threshold model, T is the exponent list [0, 1] and Q is [0, 2]. Each occurrence is a diagonal entry. Tensor multiplication adds exponents with multiplicity. A block carries m extra copies of T on **each** side of the comparison. The target and source have n principal factors.

| Module | What Lean checks |
| --- | --- |
| [Counts](ATG/Counts.lean) | `matching_iff` equates all cumulative inequalities with sorted coordinate matching. `finite_check` reduces them to occupied target exponents. `common_factor` applies to every extra exponent list. |
| [Certificates](ATG/Certificates.lean) | `cumulative_correct` proves the recursive count. `certificate` uses a finite upper check and a single lower witness to establish the exact minimum. |
| [Blocks](ATG/Blocks.lean) | `blocks_exact` proves existence and minimality. `blocks_antitone` proves monotonicity in m. |
| [Fifty](ATG/Fifty.lean) | Kernel-checked certificates at 50 repetitions and two growing-schedule examples. |
| [Quadratic](ATG/Quadratic.lean) | Integer descent from a solution of $a^2=2b^2$ with positive a to a smaller one. |
| [Price](ATG/Price.lean) | `price_gap`, `price_le`, `price_eq` establish the peak and its uniqueness. `fixed_obstruction` proves $H(1-\sqrt2)\ne0$ for every natural coefficient list with positive constant term. |
| [Limits](ATG/Limits.lean) | Convergence of the proposed coefficients, the two directions of the conditional squeeze and the exact saved fraction. |
| [Bias](ATG/Bias.lean) | The proposed coefficient strictly exceeds K for every fixed admissible polynomial. Tensor multiplication multiplies generating functions. `bias_power` computes the parity bias of repeated T. |
| [Bound](ATG/Bound.lean) | Every feasible threshold comparison respects the weighted price. `rate_bound` proves $R^n\le c_n$ for every n and m. `task_size` proves each list has length $2^n 2^m$. |
| [Tilt](ATG/Tilt.lean) | The geometric-noise identity, cancellation at an arbitrary positive dial, the peak quotient and its bound summed over any finite event. |
| [Window](ATG/Window.lean) | `lower_of_windows` reduces `LowerEstimate` to exhibiting finite windows whose target mass exceeds x times their source mass. `tally_target` and `tally_source` identify both cumulative counts with explicit sums of binomial coefficients. |

### Finite checks

| n | Original | One extra T | Growing schedule |
| ---: | ---: | ---: | ---: |
| 2 | 3 | 2 | — |
| 10 | 16 | 11 | 9 with m = 4 |
| 50 | 31,451 | 21,925 | 18,048 with m = 6 |

The counts use Lean's kernel reduction. The cost is a number of blocks. Each added T doubles each block, so the percentage saved cannot be read as a memory or time saving.

## Handoff for the analytic proof

Start with [Limits.lean](ATG/Limits.lean). Here $r=\sqrt2-1$, $R=(1+\sqrt2)/2$, $K=\sqrt{1+\sqrt2}$ and `normalized n m` is the least integer count divided by $R^n$.

1. **Prove `FixedEstimate`.** For every fixed b the normalized cost must converge to $K/(1-r^{b+1})$. The upper bound needs localization of the worst threshold and the binomial atom estimate near its moving mean. For the matching lower bound use the nearest threshold of the thinner parity. See §§3–4 of the note. The present algebraic identity `coefficient_power` does not prove convergence.
2. **Prove `LowerEstimate m` from sublinear growth.** This is an eventual lower bound for every real x below K. Apply §5 to the common central interval after normalizing both cumulative count laws. For m extras, the variance contribution is $m r/2$. This is where the assumption $m(n)/n\to0$ must enter. The Lean hypothesis `LowerEstimate` itself makes no assertion that sublinearity suffices.
3. With these lemmas, `optimal_iff` and `saving_limit` apply directly. Divergence of m is already an explicit argument. The two estimates are ordinary arguments to the theorems. There are no postulated analytic facts.
4. **Independent algebra task.** Connect `matching_iff` to the matrix equation in §1 for arbitrary rectangular maps over the localization of the integers at p. Sorted coordinate matching supplies the combinatorial part. Necessity still needs the generator-count argument modulo powers of p, and sufficiency needs the actual selection and scaling maps.

**Added 18 December.** [Window.lean](ATG/Window.lean) takes the first two steps. By `lower_of_windows` it now suffices to prove `WindowEstimate m` from sublinear growth of m. By `tally_target` and `tally_source` the masses in that statement are explicit binomial sums, so the remaining work is a statement about two binomial laws. Mathlib at this revision has no central limit or local limit theorem for binomials, so the window asymptotics must be built from Stirling's formula or from characteristic functions.

Start the next file with `import ATG.Window`. The finite identity and `event_bound` are ready to use. To prove `LowerEstimate`, it suffices to exhibit, for each x below K, finite windows whose target mass eventually exceeds x times their source mass. Establish the asymptotics of these two window sums before tackling localization. Keep the fixed-factor and moving-factor limits separate.
