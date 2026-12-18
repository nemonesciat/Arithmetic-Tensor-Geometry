# What survives transformation? · Two-volume review

Volume I 0.55a · Volume II 0.97b · First editorial pass

## Changes during review

The first complete review copy was 0.97a at b345bd5. The [six points in review 24](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/24) are addressed in 0.97b without moving chapter starts.

- On pp. 1169–1170, identify the measurement tensor and distinguish the prediction 82 from the value 32 obtained by erasing the third lamp. The actual report is 132.
- In Chapters 58–65, worked solution 4 now sits with problems 1–3 in the first set of solutions.
- On p. 1373, state the real reference values for the three formulas used here. The normalization is tied to a proved minimum in each format. No prescription for arbitrary formats follows merely from having a unit invariant.
- On pp. 1399–1400, distinguish equal local cost from orbit equivalence at three and tabulate the price conventions. The elementary residue test settles this example. The [later research note](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-cost-of-a-cube-at-an-inert-prime) discusses what reciprocity can constrain. A sign constraint on local classes alone would not give a parity rule for the number of cost changes.

## Reading copy for the complete Volume II review

[Read all 97 chapters](volume-ii/Volume-II.pdf) · [Source and workshop directory](volume-ii/README.md) · [Adelic comparison](volume-ii/ADELIC-COMPARISON.md) · [Compression](volume-ii/PART-IX.md) · [Interference](volume-ii/PART-X.md)

Read the whole volume for the mathematical dependencies between parts. For each objection give the printed page, the claim, a reproducible counterexample or missing implication where available, and the smallest repair that preserves the argument. Distinguish a mathematical error from an unstated hypothesis, a teaching difficulty or a proposed extension. Record whether the repair changes a later proof.

| Pages | Particular checks |
| --- | --- |
| 5–350 | Normalize absolute values and heights. Distinguish vanishing errors in powers from actual reversible moves. |
| 351–644 | Check field restrictions, lifting versus exact identities, approximation costs and the direction of each degeneration. |
| 645–943 | Separate the elementary single-minor proof from the reported existence theorem. Check the companion against Theorem A.1. Distinguish support, invariant and full-orbit arguments. |
| 944–1168 | Check all changes of field, reductions at bad primes, root multiplicities, CRT size bounds and the corrected sum of products in Chapter 54. |
| 1169–1411 | Check normalization of error, saturation, entropy units, the allowed local field and the distinction between orbit cost and a local functional. |
| 1412–1525 | Check fixed order versus choice of a prefix length. Verify the zero-letter case, exponent at equality and the restriction to powers of one list. |
| 1526–1640 | Recompute the six-lamp board, the two counts of energy, the order of both limits and the assumptions in the reflection experiment. |

### Checks worth repeating by hand

1. An integer matrix with rows (1,1) and (1,3) has Smith entries 1 and 2, while its singular values are 2 plus and minus √2. Interchanging these diagonals at infinity changes the answer.
2. The board from Volume I, Chapter 44 has squared length 8. The second tensor power has squared length 64. Filing by product gives 116, so the variance of the squared magnitude is 52.
3. The integer shelf through six has ordered multiplicative energy 86. The fourth mean proof first holds the shelf fixed. The opening chord in Chapter 93 prevents an unrestricted exchange of limits.
4. In Chapter 97 the four scores 1, 1, 1, q give second mean 4 and fourth mean 28 + 8 Re(q). A reference of i at six gives second mean 5 + 2 Im(q). Check that no claim to recover orientation appears before the reference.

These are review targets. Passing the finite computations cannot certify a general theorem or an external preprint.

## Where the questions went

[Topic index and every chapter](INDEX.md) · [Question inventory](notes/reader-questions.csv) · [Four workshop returns](volume-ii/AUDIT-SOLUTIONS.md) · [A tensor hypotenuse](volume-ii/TENSOR-HYPOTENUSE.md)

This is a first-pass audit of continuity, mathematical scope and reading order. The catalogue covers 46 numbered files in Volume I including its workshop and epilogue, 97 in Volume II, nine interludes and the four-page review after I.17. The inventory spans the teaching pages I.4–815 and II.5–1640. It records 1,006 and 1,633 candidate passages respectively. A question in a heading, an invitation to compute, a promise of a later proof and an unresolved problem are different things. The counts include all four. They are not counts of open problems.

**Reading the register.** “Answered” means the indicated argument is supplied within its hypotheses. “Scoped” identifies a boundary, “input” a result used from elsewhere, “supplement” an answer outside the printed draft, and “carry” a question for a future treatment. Chapter numbers below always include a volume. The working [wiki list](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Open-questions) records further research prompts. A question open in the exposition need not be open in the literature.

### Volume I read backward

| Starting point | Where the argument lands | Assessment |
| --- | --- | --- |
| I.45–46. Can one mirror survive the loss of separation? | I.45 problem 22 and II.97, pp. 1634–1635. The area-one dual is a quarter turn. | Answered. The mirror alone cannot identify the lattice. The [last two investigations](volume-ii/PART-X.md) separate the shortest shells. |
| I.44. Can a second mean distinguish product structure? | II.89, 92–93 and 97. The same board has second mean 8 and fourth mean 116. | Answered for finite arrays. All even moments can still miss reflection. |
| I.42–43. Does reflection put every nontrivial zero on the line? | I.43 excludes the boundaries. II.96 identifies a different half from squared summability. | Scoped. Neither symmetry nor the evaluation norm proves RH. The question in I.38 about existence of a zero on the line is also distinct from locating all zeros. |
| I.38–41. What lets equality travel? | I.39–42 use uniqueness of power series and agreement on a common domain. | Input. I.38 states the status of holomorphic versus analytic functions. Keep that dependency visible. |
| I.34–37. Can the two ends of an integral be exchanged? | I.35–42 and I.45 carry out Gaussian exchange, Mellin splitting and continuation. II.97 returns to the two-dimensional mirror. | Answered for the stated functions. Arbitrary kernels require their own estimates. |
| I.30–33. Can one recover a point from wave data? | Periodize the Gaussian, identify its coefficients and recover the function under the hypotheses of I.33–34. | Answered. The convergence argument is essential. |
| I.29 and its interlude. Is the square forced? | II.15 interlude, II.48–49 and the [graph note](volume-ii/TENSOR-HYPOTENUSE.md). Calibration, mixing and orthogonal projection impose different hypotheses. | Scoped. Two sufficient routes do not establish the weakest set of assumptions. |
| I.26–28. Can slopes, products and formal variation be trusted? | I.27–30, II.26–28 and II.34 interlude. A vanishing first-order discrepancy may need a separate lifting argument. | Answered in the worked cases. See the signed Jacobian below. |
| I.23–25 and the scale and functions interludes. What survives a limit of finite lists? | I.26 and I.31–34 supply the pointwise and integral hypotheses. II.93 and II.96 test uniformity again. | Answered with bounds. The moving spike and growing shelf are companion counterexamples. |
| I.20–22. Can every prime turn separately? | I.44, II.89 and II.94–96. Prime boxes exhaust fixed shelves. Geometric sums and a uniform tail bound justify different limits. | Answered with separate domains. The fourth mean of zeta itself is established here only for real part greater than one. |
| I.18–19 and symmetry interlude. Can a wave recognize an integer lattice? | I.23, I.34–35, I.45 and II.97. | Answered. Reciprocal pairing selects frequencies. Separation in chosen coordinates is stronger. |
| I.13–17. Where are the short arrows and why does rotation help? | I.14–17, the review on pp. 292–295 and II.6–9, 67, 69, 86. | Answered for the original lattice and two-square questions. A primitive basis and an arbitrary spanning list give different volumes. |
| I.8–12. What if someone else chooses the points? | The question closing I.10 is taken up immediately by I.11. I.12–14 control the cost of integer relations. II.58–66 add bad placements, noise and repeated reports. | Answered for bounded-degree detection. Constructed independence examples do not prove independence for arbitrary named constants. |
| I.7. Could six bilinear products suffice? | II.17 gives the lower bound over every field and the matching seven products. | Answered for exact two by two multiplication. The reported exponent in I.7 is an external input. A one-size lower bound cannot prove it. |
| I.4–6. Can joint play approach the triangle price? | I.6 proves limiting price six. II.30–31, 46–47 and 85 revisit conversion and error. | Answered in the model of I.6. The exact cheapest block at 480 bits is not established. |
| I.1–3. Can a measurement miss the difference between two shapes? | I.46 and II.86, 97. A fourth mean recovers a diagonal. A phase reference detects the orientation. | Answered for the hinged experiment. The single-arrow and graph readings in the new note separate length from higher minors. |

### Volume II read backward

| Starting point | Resolution or remaining obligation |
| --- | --- |
| II.97 | The two-mean consistency ellipse is proved on p. 1639. The rank-one/rank-two exchange is answered in the [guide](volume-ii/PART-X.md). Carry conversion rates beyond matrices into Volume III. |
| II.94–96 | The square-summable coefficient test, the divisor series and the mean of the continued function are three statements. The proof on p. 1623 uses uniform approximation for real part greater than one. No continuation of a time average is claimed. |
| II.89–93 | The count of ordered pairs of equal products is checked both by primitive directions and by integration. The growth order is established. The leading constant and the most economical listening window are left for further work. |
| II.86–88 | The product promise recovers a hidden difference up to sign. The sharp two-entry bounds fail as uniform lower bounds for long strips. The witness is the first difference of a long constant list. |
| II.83–85 | The fixed-order theorem on pp. 1516–1518 answers the earlier rate question for powers of a single list. The repeated identity separates whole-array moves from separate hands. The [wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Compression-and-integer-recovery) treats other families. Free supports at large conditioning and general slotwise rates remain separate questions. |
| II.76–82 | The typical-set converse fixes the exponential rate. Chapter 79 gives actual integer counts. Chapter 81 gives the best single-cut rank. A good choice for one cut need not optimize all cuts simultaneously. |
| II.73–75 | A discriminant alone cannot specify original-field cost. The local product formula keeps an arithmetic correction. See the [invariant floor](volume-ii/AUDIT-SOLUTIONS.md) and distinguish the wiki's later local calculations from the printed proof. |
| II.69–72 | A complement can expose a missing dimension. The examples show saturation order matters. There is no canonical integral core proved here. |
| II.66–68 and the printer interlude | The fifth-seat experiment leads to primitive height and an entropy gap. The [rotation proof and gain test](volume-ii/AUDIT-SOLUTIONS.md) complete two workshop prompts. Chapter 68 uses natural logs and Part IX uses bits. |
| II.58–65 and the places interlude | Separation, interpolation with derivatives and placement address different recovery problems. The fixed desk in II.65 is essential. The local orbit minimum in the interlude is distinct from the functional of II.31. |
| II.52–57 | The wheel calculation, reconstruction interval, cost model and colliding roots have separate hypotheses. Chapter 55 measures particular methods. Chapter 57 treats the stated odd-prime classification. No lower bound for every algorithm or exhaustive dyadic classification follows. |
| II.48–51 | The mixer and the foot give tests for a ruler. Equal length and determinant can still leave different integer orbits. The box census does not classify determinant-one orbits. |
| II.45–47 | A test may vanish on reduction. The planar input in II.46 and the two-error result in II.47 do not supply the adelic existence argument. The exact price of U and the gap between the two error bounds remain open in the text. |
| II.39–44 | A diagonal direction in fixed axes is distinguished from a change of frame. II.41 invokes orbit closure and averaging inputs. II.42 supplies the relevant wire test. II.43–44 distinguish a first nonzero term from a surviving reading and finiteness of a common zero test from generation of the invariant ring. |
| II.32–38 and the motion interlude | Balance, convergence of a chosen adjustment and exact capacity are separate issues. II.35–36 solve selected small formats. II.37's missing converse is addressed in II.41. No general convergence proof for every schedule follows. |
| II.30–31 | D and W separate a limit from a reversible move. The [adelic companion](volume-ii/ADELIC-COMPARISON.md) gives the rectangular calculation and bounds the placed W. It does not prove uniqueness of H. |
| II.24–29 and the geometry interlude | Smith factors explain digit constraints. The [signed minor certificate](volume-ii/AUDIT-SOLUTIONS.md) resolves the rank at three. The count of one-step corrections does not generalize the continuation theorem to unrelated recipes. |
| II.17–23 | The exact seven-product question is closed. Reduction, cancellation costs and changes of scale lead to exterior minors. Particular designs need not jointly optimize every height objective. |
| II.11–16 and the square-root interlude | Repetition can improve an upper bound. II.13's 80-term construction does not establish optimality. A fixed error allowance, a vanishing allowance and exact recovery have to be priced separately. |
| II.1–10 | The uniqueness question at the end of II.2 leads to existence in II.3. The determinant product formula leads to heights and the complementary plane. The dimension restrictions in the short-vector and cancellation arguments remain in force. |

### Disposition

Keep the short calculations in the [workshop supplement](volume-ii/AUDIT-SOLUTIONS.md) while the printed pages are under review. The signed Jacobian belongs after the last solution of II.27. The fifth-seat criterion belongs after the initial experiment of II.66. The invariant floor belongs with II.75. The count-transfer test belongs with II.77. These are insertions at existing questions. None requires a new part.

For the opening of Volume III, start from the exchange in II.97 and the paired example in II.30. Specify the field, allowed maps, error convention and copy rate before comparing two general tensors. Leave the analytic continuation questions on their own track. An additional theorem about zeros cannot be supplied by a symmetry experiment.

### Reproducing the audit

Run **python tools/audit_reader.py** to rebuild the index and inventory. The script checks page ranges, candidate text against line numbers and local paths. It identifies candidate passages by punctuation and editorial phrases, so a passage may contain several questions and an implicit promise may have no marker. The tables above give the editorial judgments at the level of mathematical threads. They are not individual proof certificates for the 2,639 rows.

Run **python tools/check.py** and **python tools/audit.py** from the repository root. In the volume-ii directory run **python check.py** and **python audit_checks.py**. The numerical checks exercise examples. They do not replace an independent proof review. The externally reported results in I.7, I.10, II.31 and II.46–47 should retain their attribution and scope.
