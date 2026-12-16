# Revision history

See the [current review guide](REVIEW-GUIDE.md) for open questions. Page numbers in historical entries belong to those editions.

## Editorial and mathematical review · 0.1

## What our opening example establishes

For two real columns the identity on page 7 follows by expanding squares. The determinant bound holds for arbitrary real entries. The prime bound on page 8 needs integer entries and a nonzero determinant. A sign reversal alone does not explain a change of absolute area. Changing one entry can change both alignment and orientation.

Page 11 checks an orthogonal transformation along one index. The sum of squared entries is invariant. Its integrality is insufficient to guarantee that each individual entry is integral. The example makes no assertion about tensor rank, arithmetic tensor inequalities or zeta zeros.

## Review record

- The elementary derivations are included in the text. The numerical checks in tools/check.py are regression tests. They cannot establish a universal theorem.
- Exercise 2 asks about simultaneous divisibility. Its answer uses the fact that distinct primes are coprime. Exercise 3 deliberately drops nonvanishing.
- Page 6 assumes the standard perpendicular direction (−b, a). Consider a drawing of a quarter turn.
- The authoring model also performed this first review. Human feedback and independent mathematical review remain open.
- Check the PDF page references after changing headings. Compare the online figure descriptions with the drawings.

## Research reading list for later chapters

These are starting points for subsequent research. Chapter 1 does not depend on them.

- [Arithmetic tensor geometry, December 11 edition](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex). Start with the definitions of wires and shared indices and the hypotheses of the two-error bound.
- [Research release history](https://github.com/openai/math/blob/main/history.md). Check revisions and withdrawals before citing an application.

Before introducing a research claim, record the exact source revision, theorem number, assumptions, proof status, dependencies and what has been checked independently. Distinguish the authors’ claim, any formal statement and the interpretation offered to a learner. Keep heuristics separate from proofs. Recheck current sources at release.

## First reading

1. After page 3, can you reconstruct the two arrows from a matrix?
2. On page 7, can you explain the three colors in the chart without looking back?
3. At the end, what can change even when the total squared size stays fixed?

## Edition 0.2

The uniqueness proof for rotation-invariant norms is an elementary classical argument.

Page 12 counts distinct prime factors for a nonzero two-by-two integer determinant with the given size constraint. The bound counts each prime once. It gives no count over a prescribed interval.

Chapter 2 uses real coordinates, a fixed origin and Euclidean rotations. Normalized sum and difference have determinant −1. For the grid result only proper rotations are counted. Verify that readers distinguish those two conventions. The examples are self-contained.

For a separate future comparison, see [Alpöge’s announcement](https://alpo.ge/remark.pdf), page 4, items 8–10, on iterated lifts, multiplicity, norms and divisibility. Compare the [Waterloo reading guide](https://math.uwaterloo.ca/~mrubinst/openai_erh/openai-rh-guide.pdf), opening pages. Treat the similarity as a question about proof strategy. These documents are not the source of the rotation observation.

## Edition 0.3

Chapter 3 is an elementary exposition of the real polarization identity and the Jordan–von Neumann theorem. Pages 32–33 prove the converse by midpoint additivity and continuity. No completeness or finite-dimensional assumption enters the argument. The general triangle inequality for p-norms is stated without proof. The shape comparison uses filled norm balls in the vector plane. The separate convex hull on page 37 is built from a placement of tensor sites.

The lamp example is an illustration of higher-order dependence. It does not identify an informal term with a mathematical definition. The addition table works modulo every integer greater than one. The invertibility requirement in the next paragraph isolates the use of primality. The norm growth example illustrates a possible error when comparing estimates and makes no impossibility claim about number theory.

### Sources checked for this draft

- [Jordan and von Neumann, 1935](https://doi.org/10.2307/1968653). See also [Teschl, Mathematical Methods in Quantum Mechanics, theorem 0.19](https://www.mat.univie.ac.at/~gerald/ftp/book-schroe/schroe.pdf).
- [Waterloo reading guide](https://math.uwaterloo.ca/~mrubinst/openai_erh/openai-rh-guide.pdf), version 1.1, introductory discussion of the size of tensor entries and the product inequality. This is a secondary source.
- [The abc conjecture](https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/build/main.tex), introduction, paragraph on the auxiliary Euclidean plane and the geometric tensor functional. These links may change. Pin primary text revisions before public release.

The numerical suite checks sample identities and examples. Independent review remains open. Ask whether the midpoint diagram helps, and whether the transition from arrows to lamp readings feels motivated.

## Edition 0.4

Chapter 4 fixes three sites with real linear maps for the two-bit obstruction. A wire is a binary diagonal shared between two distinct sites. The model allows no extra sites, no sums of networks, and no error. The triangle contraction has two identical blocks in the stated label order. Its nonzero rank is even. The full flattening ranks force invertible local maps, which makes comparison with the rank-one target slice legitimate. The code tests finitely many weights over the rationals. The proof for arbitrary real weights is on pages 53–55.

[Arithmetic tensor geometry](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), introduction. Page 57 reports the asymptotic bound with the dyadic precision, subexponential term count and error assumptions. This draft does not independently verify the research proof or claim that the bound is attainable. The concrete matrix argument makes no use of the rotation hypothesis or of any RH or abc claim.

## Edition 0.5

Pages 49–51 distinguish binary switch settings, distinct reachable vectors and rank. An arbitrary column mix models a joint linear operation. Product maps at B and C form a subset of those operations. The rank upper bound applies to both. The full binary list preserves rank because it includes each input column.

Chapter 5 uses real matrices until the modular example. The calculation uses transpose, not conjugate transpose. The rank proof uses positivity. The Hadamard argument invokes determinant multilinearity and the standard volume formula by successive perpendicular heights. No research claim depends on these examples. Independent review remains open.

## Edition 0.6

The minimum C(n) refers to a single product of pairwise binary wires on exactly three fixed sites, one real local linear map per site and exact output. Feasibility follows by repetition. The minimum exists because wire lengths are positive integers. Pages 70–71 use the positive vertex weights (1,3,2), full cut ranks and repeated contraction blocks to prove C(n) > 6n. This strict inequality is specific to the stated triangle and model.

The upper bound on pages 72–81 adapts the tripartite arithmetic progression construction and Behrend sphere argument in [Zhao, sections 2.4–2.5](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf). The k-bit edge alphabet has unused strings. Each site kills all pairs outside the prescribed list. Mixed-radix carries are avoided using a single base 2m. The full-limit argument uses fixed blocks and a bounded remainder. [Kopparty, Moshkovitz and Zuiddam](https://doi.org/10.4230/LIPIcs.CCC.2020.35) provide context for subrank. No border or approximation result is required.

Checks enumerate small local maps on their relevant finite domains, including negative controls. They test the cost formulas for t from 3 through 64 without building enormous tensors. Finite checks do not replace the mathematical argument. Ask an independent reviewer to examine the passage from pair projections to exact tensor restriction and the bound for all block sizes.

## Edition 0.7

Pages 86–101 treat real tensors, exact local linear maps, and formal division-free binary arithmetic circuits. Fekete is proved for finite nonnegative costs. For subrank the local-dimension bound makes the complementary logarithmic cost nonnegative. The recursive block algorithm counts linear work. The converse keeps the bidegree (1,1) part of each gate. All products retain the order X before Y, including in the Y-only times X-only case where the scalar factors are reordered before block substitution.

Pages 102–103 take the reported value 9/4 as external. See [the introduction](https://github.com/openai/math/blob/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026/build/intro.tex) for attribution of the upper bound and the separate lower-bound claim. No assertion of finite attainment, independent validation of the exponent, or universal dependence on Fekete is intended.

Page 108 compares the particular identity-matrix normalization in the RH and abc manuscripts. It does not equate the functionals on general inputs. See the primary source links on that page. Source links to the main branch can change.

The finite checks evaluate the seven-product recipe on all input basis pairs and test coordinate regrouping. These validate examples, not the limiting theorem. Before release, independently review the fixed-block recursion and converse circuit model.

## Reader draft 0.8

Read Chapters 1–7 in sequence for prerequisites and transitions. The prime example now closes before the first workshop. Chapter 2 leads into the tests for an inner product. Pages 36–37 turn the lamp puzzle into a dot product before the three-index tables of Chapter 4. Pages 108–109 reuse that move to ask about powers of a number.

Chapter 8 distinguishes formal identities from vanishing at a particular input, and a fixed degree from all degrees. Pages 118–121 return to the prime test of Chapter 1 by varying the inputs to one polynomial. Exercises and solutions occupy pages 122–124.

Finite checks include both parity classes, the multiplicities in the tensor cube and all 165 triples in the interval from 0 to 10. This is an internal exposition review. It does not independently verify the research manuscripts or establish a common proof of their claims.

## Reader draft 0.9

The new cover incorporates the preface while preserving all chapter start pages. Chapter 9 gives an elementary Liouville construction, with the source linked on page 139. The argument works on the unit interval, handles rational coefficients by clearing denominators and explicitly excludes exceptional rational roots before using the integer lower bound. The proof is classical. Tensor powers provide a way to organize both estimates.

The finite tests cover truncated binary and decimal sums, integer readings and one-slot power estimates. The full infinite-tail argument and the order of quantifiers are explained on pages 132–135. Computational speculation is kept outside the course.

## Reader draft 0.10

Pages 140–152 prove algebraic independence for the pair obtained by alternating the factorial digits of L. The choice of a minimal total degree is over rational polynomials. Clearing denominators preserves it. Both coordinates use the same cut denominator. The tail bound forces exact vanishing at every sufficiently late cut. Only actual nonzero steps are divided out. The resulting polynomial in three inputs admits the same slot estimate at the limit. Characteristic zero ensures the formal partial derivative in an occurring variable survives. The argument extends to finitely many hands visited infinitely often.

Page 153 states the implication for π minus e conditionally and identifies the preprint claim separately. No proof of that hypothesis or claim of novelty for the construction is intended. Regression tests check finite examples and algebraic identities. The proof requires the infinite argument in the text.

## Reader draft 0.11

One quadratic evaluation problem links the kernel, degree cutoff, determinant, exceptional primes and infinitesimal behavior. Pages 167–171 distinguish a gradient of the evaluation determinant from the Jacobian of a map on the input plane. Page 172 separates matrix eigenvalues from the tensor spectrum preprint. Its reading note is not independent verification. Exact elimination tests check 143 last points plus the workshop, finite fields and tangent steps. Page 176 reconnects to Gram determinants.

## Reader draft 0.12

Chapter openings use the examples and results in the course. Page 172 now finds the least degree for the original six points and counts independent cubic relations. The earlier spectrum aside is omitted. The opening puzzle, chapter pagination and exercise numbering are unchanged.

## Reader draft 0.13

Chapter 12 fixes an integer coefficient list in the collected monomial basis and bounds its maximum absolute entry. The pigeonhole proof is an existence argument. The exact six-point minimum has a separate proof on pages 188–190. A complete height-one enumeration and rational elimination on the first six columns give independent computational checks. The count of 81 is the number of free assignments, not a timing or arithmetic operation count.

## Reader draft 0.14

Pages 195–211 use the integer kernel of x + 2y − 5z to illustrate bases and fundamental cells. The projection to the first two coordinates has covolume 5 in its plane. The original kernel lattice has covolume √30 in its induced Euclidean metric. Page 206 proves Blichfeldt’s lemma for bounded polygonal regions with strict area inequality. Page 207 obtains a nonzero difference, while page 208 distinguishes containment of a point. Exact checks use rational fractions including negative and boundary coordinates.

## Reader draft 0.15

Chapter 14 uses the planar Blichfeldt proof on page 206. The strict threshold applies without a closedness assumption. Page 218 adds equality for closed bounded regions. The argument for prime sums of two squares uses only polygons. The octagon has area 56 and squared radii bounded by 20. Scaling multiplies both by p/13. Wilson’s theorem supplies the required root of minus one without assuming a two-square representation. The exact checks include signed lattice witnesses in the scaled octagon for primes congruent to 1 modulo 4 through 1000. The argument for all primes is on pages 221–226.

## Reader draft 0.16

Pages 230–235 give a direct walk for 13, then two proofs for the congruence lattice. The area argument uses containment and the inverse of an integer determinant-one matrix. The address argument checks the two numerators separately. Pages 236–241 distinguish same-area lattices, normalized rotations and integer quarter turns. The count of eight applies to ordered, signed pairs for odd primes congruent to one modulo four. Pages 242–245 lead from matrix composition to the Gaussian norm. Regression checks test both roots, all eight shortest arrows, recovery of destinations and multiplication.

## Reader draft 0.17

Pages 249–254 distinguish exact quotient, nearest address and actual multiple. Ties preserve the strict norm decrease. Pages 255–261 derive the gcd and Bézout identity and identify the lattice of multiples with the congruence lattice. The proof on pages 262–265 uses no classification of Gaussian primes. Page 266 illustrates the difference between uniqueness of factors and uniqueness of a norm representation. Exact checks exercise nearest choices and gcds, including the prime 2. The proof of uniqueness is the argument in the text.

## Reader draft 0.18

Pages 270–276 give necessity and sufficiency for positive integers. Page 280 counts signed, ordered pairs, with four associates for each nonzero point. Zero is excluded. Pages 282–283 derive the divisor formula by finite expansion. Pages 284–286 count nonzero ideals in the Gaussian integers, justify the index by tiling and prove convergence for the example at s = 2. No analytic continuation or zero-location claims are used. Exact checks compare all three counts through 10,000, plus the worked factorizations, cell and exercises.

## Reader draft 0.19

Reviewed the order of topics and chapter transitions across Chapters 1–17. See COURSE.md for prerequisites and proposed next topics. Pages 8, 48 and 109 connect division, dependence and tensor powers with their uses. Pages 176 and 195 make the rationality and height assumptions explicit. Pages 203 and 235 explain area scaling and coordinate extraction. Pages 286 and 289 connect the Gaussian count with weights per point and integer readings. Pages 290–293 are a linked review and worked introduction to one dual lattice. Existing chapter pagination is unchanged.

This was an editorial and mathematical continuity review with selected derivations and finite regression checks. It does not independently certify the cited research manuscripts or every proof in the textbook.

## Reader draft 0.20

The study guide remains on pages 290–293. Chapter 18 (294–307) uses the ordinary real dot product with integer pairings. Its reciprocal covolume argument assumes full rank in the stated space. The dimension d extension uses standard determinant identities. Tests cover integer matrices with entries from −3 through 3 and nonzero determinant, exact fractional coordinates, changes of basis and the two transformations on page 304. The clock at the end motivates periodicity. No analytic results are assumed.

## Reader draft 0.21

Chapter 19 uses turns rather than radians. Phase equality refers to the full unit arrow. A single component can agree even when the arrows differ. The snapshot on page 311 illustrates spatial sampling only. Pages 315–319 distinguish a sum over a full cycle from agreement under translations. The filter on page 320 acts on integer points. Page 321 tests the boundary of that claim. The count on page 324 interchanges only finite sums. Checks compare exact residue multiplicities and numerical complex sums through modulus 64. These examples provide no conclusion about the location of zeta zeros.

## Reader draft 0.22

Interlude I (325–329) distinguishes finite rearrangements from convergence. The chord formula concerns rotations about the origin in the real plane. Chapter 20 (330–347) uses completeness of the real numbers and the usual real exponent laws. It proves the convergence boundary for real exponents for the ordinary and Gaussian series. Pages 342–343 use a lower bound for divergence and containment for equality of the two limits. The error estimate on page 344 assumes square truncation. Page 347 factors four terms and leaves the infinite product for Chapter 21. No continuation or claims about zeros enter the proofs. Exact finite checks supplement the arguments.

## Reader draft 0.23

Chapter 21 (348–368) uses real s greater than one except for the separate argument at one on pages 358–359. It first bounds exponent boxes for finitely many primes, then lets the prime cutoff grow. Page 359 uses finite losses to prove divergence of the sum of prime reciprocals. Pages 360–362 use the Gaussian counting rule from Chapter 17. Pages 363–365 justify the signed factorization by bounding the discarded strips with the ordinary zeta tail. Exact numerical checks include enumerating 256 coefficients by three methods and comparing signed square and hyperbolic cutoffs. No complex continuation is invoked.

## Reader draft 0.24

Chapter 22 (369–388) uses the real parameter 0 < q < 1. The rank-one test on pages 372–373 applies to the table of weights in a specified basis. Changes of basis can change the rank of that table while leaving the full sum unchanged. Pages 375–379 justify convergence and regrouping. The origin contributes once before the conversion to ideal counts on page 382. The identity for the even sublattice follows by sign cancellation with absolute convergence. The chapter does not assume Poisson summation or a modular transformation. Exact checks cover finite windows, integer moves, signed filters, the exercise bounds and the first 256 positive coefficients.

## Reader draft 0.25

Chapter 23 (389–408) uses positive turns in the forward discrete Fourier transform and a factor 1/N in the inverse. The five-lamp puzzle assumes integer brightnesses. Page 396 separates the rounding guarantee from the exact inversion argument on page 398. Conjugation acts on the first inner product argument. Pages 401–403 distinguish raw and normalized measurements. Page 405 limits reconstruction to the samples supplied. Tests compare rounded readings, the stated reconstruction and energy, coordinate basis inputs and complex lists for lengths 1 through 32, cyclic shifts and a two-by-three grid. The Bohr lift remains a later topic in COURSE.md.

## Reader draft 0.26

Interlude II (409–415) separates exact cancellation in the plane, orthogonal columns in a list space and the scale of an average. The normalization is unique among positive common divisors for length preservation. The sign-walk calculation uses all equally weighted lists and gives no deterministic bound on an individual arithmetic sum. The last example uses samples inside each piece, away from the midpoint where the setting changes. The finite checks enumerate all sign lists for one to ten steps.

## Reader draft 0.27

Pages 2–415 retain their chapter pagination. The cover, PDF outline, footers and source reading plan organize the material by six skills. Pages 416–421 provide part menus and worked checks. Workshop I on pages 422–426 distinguishes exact complex tensor rank from real rank, wire cost and asymptotic rates. Its examples and the twelve-setting extension are checked by enumeration. The general exercise is intentionally left to the reader. The formal theory and evaluation of research claims remain future work. The reference section starts on page 427 and links terms and notation to discussions. Page 441 maps starting points to review pages.

## 0.30 — From five lamps to continuous waves

Chapter 24 constructs the Riemann integral by common refinement and upper and lower sums. The mesh estimate justifies the limit for each fixed integer wave. The five-sample recovery theorem requires the stated frequency restriction. The mean-square argument applies to finite mixtures only. Checks cover unequal widths, the roof, cancellation, frequency signs and energy. The review at the transition to dual lattices now names Chapters 1–17 explicitly.

## 0.31 — Chapter navigation

Pages 2–3 list all 24 chapters. Checked chapter destinations, the guide link, shifted internal links and chapter text against 0.30. The artwork is unchanged.

## 0.32 — How much area lies under the Gaussian?

The argument assumes continuous real powers and ordinary disk area. It bounds each tail separately, squares the finite area by box sums, controls the grid error at circular boundaries and squeezes between two disks. The unit-area exponential gives a definition of e checked by compounding. A counterexample separates area from the sum of the samples. The Gaussian Fourier transform remains for later development.

## 0.34 — When functions become vectors

Subdivision permits many costs. The specified two-channel mixer selects the quadratic power within the stated family. Shared positive encoding then determines the width factor. Integral comparisons conjugate the first argument. The point spike and ramp sequence distinguish positive definiteness from completeness. The Gaussian argument assumes a positive continuous decaying profile normalized at zero and separates the choice of width from the choice of family.

## 0.35 — Can we recover the height from the area?

Part VII opens with the first fundamental theorem for a Riemann integrable profile continuous at the point of recovery. The endpoints use one-sided limits. A jump, an isolated defect and a varying sequence of spikes test three distinct issues. The rounding calculation optimizes the stated error bound. The converse recovery theorem and general product rule remain ahead.

## 0.38 — Can two meters drift apart?

The proof uses nested closed intervals and completeness to obtain extrema before Rolle’s theorem and the real mean value theorem. Equal slopes determine a graph up to a constant on an interval. Reconstruction by integration is proved for continuous derivatives. A disconnected track, an area measurement and a moving outer product test the scope of these conclusions.

## 0.39 — Products, tensor products and infinitesimal change

The real product rule is derived by controlling the mixed increment. The tangent calculation at a nonzero rank-one matrix checks necessity and constructs every allowable velocity. Formal differentiation over F₂ distinguishes polynomial formulas from their evaluation tables. The slice proof of rank three works in both fields. The approximation by two terms uses the real topology. The tests also exhaust the binary simple tensors and verify exact squared errors.

## 0.40 — What forces the quadratic exponent?

Sources [21] and [22] identify the finite-list formulation of Aubrun and Nechita, Theorem 1.1, and Chmieliński, Corollary 2.3. Pages 538–541 give a direct proof of the calibrated case using sign pairing, monotone counts of ones and polynomially many blocks. The general classification remains attributed to the published paper. The octagon tests the mixing hypothesis alone. No claim of historical priority, minimal axioms or a classification of network cost is made. The circle equation is proved unique for specified initial data when a solution exists. Construction is deferred.

## 0.41 · The octagon and the rotating wave

The four-coordinate construction checks all pairs of two-entry factors by sorting. The contradiction in eight coordinates uses permutation symmetry, zero padding, multiplicativity and the triangle inequality. Minimality here counts two-entry factors only. The comparison with Euclidean length separates a cheaper bound from a shorter rank decomposition.

Chapter 30 defines the unit turn geometrically. It estimates local error at an exact unit vector and propagates the error through a linear map. The chapter differentiates the Gaussian wave product on finite windows and leaves differentiation under an improper integral for later justification.

The regression checks sample 6,561 signed pairs of lists, verify the regrouping coordinate by coordinate, and compare real and imaginary compounding with their bounds. These checks supplement the proofs in the text.

## 0.42 · The Gaussian transform

The convention uses cycles per unit and a negative sign. Chapter 31 first establishes absolute convergence, then controls the difference quotients outside a fixed window by integrating the absolute slope. A separate bound on the middle justifies the derivative. The integrating factor avoids any assumption that the transform has no zeros. Uniqueness of the fixed width is restricted to the centered family of peak one.

Midpoint sums on finite intervals check the transform at four widths and six frequencies. Signed differences check the derivative estimate at three frequencies. The convergence proof in the text is independent of the numerical checks.

## 0.43 · A bell at every integer

Chapter 32 bounds both tails on the closed unit strip before taking limits. It derives periodicity by subtracting finite sums and unfolds only a finite number of pieces at a time. A second continuous profile has matching Fourier coefficients. Pointwise equality awaits the uniqueness argument.

Regression checks compare sampled averages with the predicted coefficients for four Gaussian parameters, three spacings and nine signed modes. They also check the uniform bound, the seam and a phase reversal.

## 0.45 · Can a wave find a point?

Chapter 33 counts the diagonals of the wave outer product and proves concentration by a chord bound outside a fixed arc. The integral limit is proved for continuous periodic functions. The single-point and jump examples distinguish this convergence from evaluation on discontinuous functions. Absolute convergence of the Gaussian expansion is established independently in Chapter 32.

Checks cover eight kernel orders, signed Fourier weights, the outside estimate, the half-height jump, the sufficient count for the narrowest illustrated fence and the three-wave error at 257 positions.

## 0.46 · Poisson summation and the dual lattice

The chapter proves the shifted Gaussian formula and a sufficient version on the line using summable strip maxima and absolutely summable Fourier samples. It derives the standard Gaussian identity for every full planar lattice by row summation, a phase shift and orthogonal invariance. A comparison of two cells with equal area distinguishes the determinant factor from the value of a sum.

The numerical checks compare independent truncations on 20 shifted lines and 16 planar grids, including changes of basis. The contents now divide after the review of Chapters 1–17.

## 0.47 · The theta transformation

Chapter 35 distinguishes the q-series from its positive scale parametrization. It derives the reciprocal square root from the cell length, treats the origin separately, and checks reflection of real weights without inferring any location of zeros. The ordinary area calculation at s = 2 uses independent bounds at zero, on a closed middle interval and at infinity.

The examples check reciprocal parameters, the correction term, paired weights, stated decimal precision and single-lamp areas. Part V and its interlude now appear on contents page 2. The review of Chapters 1–17 retains its original scope.

## 0.48 · Measuring all scales

The real Mellin transform is defined using relative width. The Gamma calculation first uses finite positive endpoints, then proves both endpoint bounds. The positive theta stack has a two-sided comparison at zero giving the exact real threshold s > 1. The interchange with the series uses a fixed compact interval between two small tails. No assertion of complex continuation is used.

Numerical checks use midpoint sums in the logarithmic coordinate for seven Gamma values and 28 individual lamp readings. For exponents 2, 3 and 4 the measured stack is compared with independent partial sums and integral-test bounds. These examples supplement the proofs.

## 0.49 · The scale mirror and the central lamp

Part IX opens with a split of the real integral for s > 1. The lower interval is inverted on finite windows before taking limits. The rational correction is evaluated only where both power integrals converge. The new symmetric formula is defined separately, and continuity is proved by a uniform tail estimate on each bounded label interval. The real lower bound concerns xi, not the uncompleted zeta function. The tent example keeps uniqueness of analytic continuation as a separate proof obligation.

Tests compare the reflected formula at three real labels with bounds from direct zeta sums, check finite cutoffs and real symmetry, and count partners under conjugation and the half turn.

## 0.50 · One derivative in every direction

The chapter separates agreement on two axes, agreement along every fixed line and a full disk limit. The Cauchy–Riemann criterion uses real differentiability or continuous partials at the point. The scale integral has a complex difference quotient error bounded by half the step length times A(Re s + 5), using absolute integrability of the shifted real weight.

Reflection and conjugation are proved for the constructed entire xi function. Identification with the original product for nonreal inputs, uniqueness and the connection between zeros of the factors remain separate tasks. Numerical checks compare 48 complex steps, curved approaches and the symmetries. The proofs do not rely on these samples.

## 0.51 · How far does agreement travel?

The first unequal coefficient proves local separation for power series. Connectedness extends agreement across a common domain. The accumulation point must lie inside that domain. The measurement example separates uniqueness from stability.

Circular Fourier coefficients first give the power series under a continuous derivative hypothesis. Triangle subdivision then gives a local primitive whose derivative is continuous, removing the extra hypothesis. The argument for ξ uses Chapter 38 and determines a unique entire extension. Isolation of zeros gives no restriction to a particular line. Comparison with the complex Dirichlet series and Gamma integral remains for the next chapter.

The numerical checks cover polynomial modes at four radii, a negative mode on a punctured disk, and oriented subdivision using a nonzero boundary integral.

## 0.52 · Volume I closing sequence

Chapters 40–44 identify the completed product, continue reciprocal Gamma by the recurrence, account for both poles of the completion, prove the zero-free boundary by the classical trigonometric argument and introduce the finite Bohr lift. The argument stops short of any assertion that all nontrivial zeros lie on the middle line. The infinite mean-square calculation is restricted to real part greater than one.

Workshop II contains 22 problems, hints and worked solutions. Its last comparison uses the planar reciprocal basis and radial invariance. The epilogue returns to the opening frame. The full bibliography, attribution review, independent proof review and publication pass are outstanding.

## 0.53 · Notes, sources and review preparation

Added nine reading notes and four source pages with an index after the prerequisite map. Preserved the chapter and workshop pagination. Corrected early references to completeness, the scope of the ellipse test, precision in the two-error preview and the interpretation of repeated powers in the boundary proof. Extended the PDF checks and added a curriculum map with one checkpoint per chapter. See REVIEW-GUIDE.md for limitations.
