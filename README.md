# What Survives Transformation?

*A First Course in Arithmetic Tensor Geometry*

**Volume I · Reader draft 0.55a** · [Read the PDF](First-Course.pdf) · [Prerequisite map](prerequisites.md) · [Glossary and notation](reference.md) · [Part guides](part-guides.md) · [Review of Chapters 1–17](study-guide.md) · [Workshop I](workshop.md)

**Volume II · Reader draft 0.98** · [Read the PDF](volume-ii/Volume-II.pdf) · [Chapters 1–97 and workshops](volume-ii/README.md) · [Research bibliography](volume-ii/research-bibliography.md) · [Interactive companions](companions/README.md) · [Reproducible experiments](experiments/README.md)

**Volume II review copies** · [Part VII, Chapters 58–65](volume-ii/Part-VII.pdf) · [Part VIII, Chapters 66–75](volume-ii/Part-VIII.pdf) · [Part IX, Chapters 76–85](volume-ii/Part-IX.pdf) · [Part X, Chapters 86–97](volume-ii/Part-X.pdf) · [Measurement guide](volume-ii/PART-VII.md) · [Height and capacity guide](volume-ii/PART-VIII.md)

[Two-volume audit](AUDIT.md) · [Reader index](INDEX.md) · [Workshop proofs](volume-ii/AUDIT-SOLUTIONS.md) · [Adelic comparison companion](volume-ii/ADELIC-COMPARISON.md) · [Compression guide](volume-ii/PART-IX.md) · [Interference guide](volume-ii/PART-X.md)

**Volume II editorial pass** · [Review guide](volume-ii/EDITORIAL-PASS.md) · [Interlude VI after Chapter 81](volume-ii/chapters/81b-hypotenuse.md)

**Volume II study aids** · [Reading routes](prerequisites.md#volume-ii) · [Glossary](reference.md#volume-ii) · [Part guides](part-guides.md#volume-ii) · [Teaching plan](COURSE.md#volume-ii) · [Curriculum](CURRICULUM.md#volume-ii)

Can a measurement miss the difference between two shapes and still tell us which primes matter? We start with a hinged square, find an exact answer for two arrows, and rotate the layers of a small tensor.

For offline study, save the PDF above. The earlier **First-Course-0.53.pdf** remains available from the [Volume I release](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/releases/tag/v0.53). Open it in a PDF reader to use the chapter links, bookmarks and glossary.

[Curriculum map](CURRICULUM.md) · [Notes and sources](reading-notes.md) · [Guide for reviewers](REVIEW-GUIDE.md)

Volume I develops foundations through the zeta functional equation and the finite Bohr lift. It proves the open critical strip for nontrivial zeros. It does not establish the Riemann hypothesis. Research reports and conditional inputs are identified on page 865.

## How to use this book

Pages 2–3 list all chapters. Part titles open the first chapter of each part. Each Review guide link opens a worked example and local chapter list. After the epilogue, the review directory starts on page 816. Notes and sources start on page 852.

Follow one question from a hinged square to arithmetic tensor geometry. Which measurements survive an allowed change, and what can those measurements rule out? Try each workshop before reading its solutions. The course develops the necessary linear algebra as it goes.

Bring basic algebra, negative numbers and the Pythagorean theorem. From Chapter 20 on we also take as background real powers of positive numbers and the circle facts C = 2πr and A = πr². Graph paper helps. Allow 20–30 minutes for each of the first two chapters and about 45 minutes each for Chapters 3 and 4.

The proofs in the main text can be studied separately from the research reading notes. Those notes identify claims from preprints and state when an argument uses an external result.

Written and illustrated by ChatGPT.

## Nine parts, nine skills

### Part I · Geometry and invariance

Start with a shape you can draw. Change it, decide what stayed fixed, and ask whether your measurements could distinguish the two drawings. [Worked example](part-guides.md#geometry-and-invariance)

- [1. What does geometry preserve?](chapters/01-invariants.md) Pages 4–14. Signed area, a sharp bound, reduction modulo primes and a three-index array.
- [2. Vectors and rotations](chapters/02-vectors.md) Pages 15–23. Inner products, cancellation, rotations of different indices and the distinction between real and integer coordinates.
- [3. Orthogonality and cancellation](chapters/03-orthogonality.md) Pages 24–44. Polarization, projections, the real Jordan–von Neumann theorem, Fourier samples and three-way dependence.

### Part II · Tensors, rank and computational cost

A recipe shows that a price is achievable. A lower bound explains why every recipe must pay at least a certain amount. Learn to recognize which kind of evidence you have. [Worked example](part-guides.md#tensors-rank-and-computational-cost)

- [4. What does a shared index cost?](chapters/04-shared-indices.md) Pages 45–62. Diagonal tensors, independent copies, flattenings, contractions, local maps and a sharp two-bit example.
- [5. Gram matrices and volume](chapters/05-gram.md) Pages 63–70. Trace, determinant, rank, Hadamard’s inequality and the loss of positivity modulo a prime.
- [6. The cost of many copies](chapters/06-many-copies.md) Pages 71–87. An exact three-site construction using progression-free sets, and a proof that the 3, 4, 5 triangle has limiting price 6.
- [7. The mathematics of optimality](chapters/07-optimality.md) Pages 88–110. Fekete’s lemma, rank and subrank, Strassen’s seven products, and a proof relating asymptotic rank to the matrix multiplication exponent. The numerical value 9/4 is an external input.

### Part III · Polynomial relations and approximation

Turn a possible equation into a list of unknown weights. Keep track of the allowed coefficients, how large they are, and what your test points can actually establish. [Worked example](part-guides.md#polynomial-relations-and-approximation)

- [8. From equations to tensor powers](chapters/08-equations.md) Pages 111–126. Rational weights, polynomial relations, symmetric tensors, interpolation and prime divisors of a Vandermonde determinant.
- [9. How close is too close?](chapters/09-approximation.md) Pages 127–141. A proof of transcendence using integer tensor powers, the triangle inequality and factorials.
- [10. When one equation has infinitely many solutions](chapters/10-independence.md) Pages 142–159. A digit construction, algebraic independence, formal partial differentiation and reversible changes of variables.
- [11. What can a table of points reveal?](chapters/11-evaluation.md) Pages 160–178. Recover a quadratic from point samples, compute the moving determinant and distinguish its gradient from a Jacobian area factor.
- [12. How small can the weights be?](chapters/12-small-weights.md) Pages 179–196. Siegel’s lemma by counting, a search using free variables, and a proof of the minimum coefficient height for the six-point example.

### Part IV · The geometry of numbers

Use a cell to measure density, find a short arrow and eventually count the points on a circle. The hard step is often deciding how many descriptions of a point you have counted. [Worked example](part-guides.md#the-geometry-of-numbers)

- [13. Lattices and fundamental regions](chapters/13-lattices.md) Pages 197–213. Lattice bases, covolume, projection and a planar proof of Blichfeldt’s lemma.
- [14. Minkowski’s convex body theorem](chapters/14-minkowski.md) Pages 214–231. The midpoint proof, the sharp threshold and a proof of Fermat’s two-square theorem for primes using a cut-corner square.
- [15. The arithmetic of rotations](chapters/15-rotations.md) Pages 232–250. Two proofs of the square basis, eight signed representations for a split odd prime, and the arithmetic of Gaussian integers.
- [16. Division on a square grid](chapters/16-division.md) Pages 251–271. Nearest-point division, the Euclidean algorithm, Bézout’s identity, the prime lattice and unique factorization.
- [17. Counting sums of two squares](chapters/17-two-squares.md) Pages 272–291. The full two-square theorem, the representation count by Gaussian factors and ordinary divisors, and the first Gaussian zeta coefficients.

### Part V · Dual lattices and waves

A dot product supplies a turn count. A collection of turns can keep exactly the points you want. Here you will learn to design a test by deciding first which points must pass. [Worked example](part-guides.md#dual-lattices-and-waves)

- [18. Which arrows read whole numbers?](chapters/18-duality.md) Pages 296–309. From a pair of moves to dual bases, reciprocal cell areas and rotations. The study guide on pages 292–295 provides a review before this chapter.
- [19. How can a wave recognize a lattice?](chapters/19-waves.md) Pages 310–326. Sampling, aliasing and rotation give an exact divisibility test. Includes a worked lattice count and five exercises.

### Part VI · Infinite series and Fourier analysis

A total can hide individual terms. Learn when changing the weights lets us recover them, and which changes of order preserve a sum. [Worked example](part-guides.md#infinite-series-and-fourier-analysis)

- [Interlude I. Why symmetry forces cancellation](chapters/19z-interlude.md) Pages 327–331. Fixed vectors, determinants, approximate symmetry and a divergent list.
- [20. How much weight lies on each circle?](chapters/20-zeta.md) Pages 332–349. Convergence of the ordinary and Gaussian zeta series for real exponents, with explicit error bounds.
- [21. How do the primes supply the terms?](chapters/21-primes.md) Pages 350–370. Finite products, prime reciprocals, Gaussian factors and the signed divisor sum.
- [22. How does a square grid separate?](chapters/22-theta.md) Pages 371–390. A four-entry test for perpendicular moves, the theta series, error bounds, circle counts and wave filters.
- [23. Can waves reconstruct a list?](chapters/23-fourier.md) Pages 391–410. Recover five hidden brightnesses, control measurement error and derive discrete Fourier inversion and Parseval’s identity.
- [Interlude II. Why the square root keeps returning](chapters/23z-scale.md) Pages 411–417. Orthogonality, Fourier normalization, sign walks and the role of sample width.
- [24. From five lamps to continuous waves](chapters/24-integrals.md) Pages 418–439. Upper and lower sums, signed area, wave measurements and exact recovery of finite mixtures.
- [25. How much area lies under the Gaussian?](chapters/25-gaussian.md) Pages 440–456. Tails, square tiles, equal-area rings and the unit-area Gaussian.
- [Interlude III. When functions become vectors](chapters/25z-functions.md) Pages 457–472. Weighted coordinates, least squares, completeness and the characterization of Gaussian profiles.

### Part VII · Change, differentiation and reconstruction

Recover a local measurement from accumulated readings. [Worked example](part-guides.md#change-differentiation-and-reconstruction)

- [26. Can we recover the height from the area?](chapters/26-height.md) Pages 473–488. Local averages, continuity, the first fundamental theorem of calculus, one-sided limits and the cost of measurement error.
- [27. Can two meters drift apart?](chapters/27-slopes.md) Pages 489–504. The mean value theorem, the kernel of differentiation and reconstruction from rates.
- [28. Products, tensor products and infinitesimal change](chapters/28-products.md) Pages 505–524. Tangent directions, dual numbers, characteristic two and real border rank.
- [29. What forces the quadratic exponent?](chapters/29-turns.md) Pages 525–546. Tangential motion, orthogonality, multiplicative norms and a two-lamp calibration. [Reading note](notes/quadratic-exponent.md)
- [Interlude IV. How soon does the octagon fail?](chapters/29z-octagon.md) Pages 547–552. A four-entry extension and an eight-entry contradiction.
- [30. Building a rotating wave](chapters/30-wave.md) Pages 553–570. Tangent steps, angular velocity, Euler’s formula and the Gaussian derivative.

### Part VIII · Fourier duality and summation

Measure a bell at every frequency and ask why the answer has the same shape. [Worked example](part-guides.md#fourier-duality-and-summation)

- [31. The Gaussian hears its own shape](chapters/31-gaussian.md) Pages 571–586. Differentiating an integral, Fourier symmetry, reciprocal widths and tensor products.
- [32. A bell at every integer](chapters/32-period.md) Pages 587–600. Periodization, uniform tails, dual frequencies and unfolding.
- [33. Can a wave find a point?](chapters/33-point.md) Pages 601–620. Fejér kernels, the Dirac delta, Fourier uniqueness and the periodic Gaussian.
- [34. Poisson summation and the dual lattice](chapters/34-poisson.md) Pages 621–638. Grid spacing, phase, planar lattices and a certified shortcut.
- [35. The theta transformation](chapters/35-theta.md) Pages 639–656. Reciprocal scales, the central term, reflection of weights and the area giving ζ(2)/π.
- [36. Measuring all scales](chapters/36-mellin.md) Pages 657–678. Logarithms, the Mellin transform, Gamma and the completed zeta integral for real s > 1.

### Part IX · Zeta and the functional equation

Follow the central lamp through inversion and distinguish a formula on the real line from analytic continuation. [Worked example](part-guides.md#zeta-and-the-functional-equation)

- [37. The scale mirror and the central lamp](chapters/37-mirror.md) Pages 679–696. Reflection, the rational correction, real positivity and the geometry of complex labels.
- [38. One derivative in every direction](chapters/38-directions.md) Pages 697–718. The Cauchy–Riemann equations, curved approaches, the entire upper integral and real values on the middle line.
- [39. How far does agreement travel?](chapters/39-agreement.md) Pages 719–744. The identity theorem, Fourier recovery on circles, triangle integrals and uniqueness of the entire extension.
- [40. A common half-plane](chapters/40-half-plane.md) Pages 745–755.
- [41. Where the series cannot go](chapters/41-continuation.md) Pages 756–766.
- [42. The functional equation](chapters/42-equation.md) Pages 767–775.
- [43. What symmetry can forbid](chapters/43-zeros.md) Pages 776–786.
- [44. The arithmetic of waves](chapters/44-waves.md) Pages 787–796.
- [Workshop II · From a square to the zeta function](chapters/45-workshop.md) Pages 797–813.
- [Epilogue · The hinged square](chapters/46-epilogue.md) Pages 814–815.

## Put the methods to work

[Workshop I · Build a test and prove its cost](workshop.md) (pages 826–830). Encode a three-dial rule, use a wave filter to build a short recipe, and prove optimality by choosing a flattening. The final project changes the number of settings and leaves the general theorem to the reader.

[Workshop II · From a square to the zeta function](chapters/45-workshop.md) (pages 797–813). Try the 22 questions, then use the separate hints and solutions. The closing argument asks what survives when the rods lean.

## Where the course is going

The current volume develops foundations and practice problems. The formal theory, a comparison of research applications and further independent projects are planned in the [teaching plan](COURSE.md).

Solutions appear on pages 13, 23, 41–42, 61, 70, 86–87, 108–109, 125–126, 140–141, 157–159, 176–178, 195–196, 212–213, 230–231, 249–250, 270–271, 290–291, 308–309, 325–326, 348–349, 369–370, 389–390, 409–410, 438–439, 455–456, 472, 488, 504, 523–524, 545–546, 569–570, 585–586, 599–600, 619–620, 637–638, 655–656, 677–678, 695–696, 717–718, 743–744, 755, 766, 775, 786 and 796. Workshop II hints appear on page 804 and solutions on pages 805–813.

[Editorial notes and mathematical checks](REVIEW.md)

## Reader feedback

A useful comment can be as short as “On page 8, I understood the shadow but lost track of why we divided by r.” Tell us where you paused and what you thought the next sentence would say. No mathematical diagnosis required.

## Reading on a tablet

The current PDFs use 500 × 780 point portrait pages. Choose single-page view and fit to page for one sheet at a time, or fit to width for continuous scrolling. Chapter pages and cross-references retain their original numbering.

## Build and test

Use Python 3.10 or newer with Georgia, Segoe UI Symbol and Segoe UI Bold on Windows, or DejaVu Serif and Sans on Linux. The editable chapters use Markdown. The builder uses level-two headings for page breaks, blockquotes for displays and prompts, and image filenames for generated vector figures. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python tools/build.py
python tools/check.py
python tools/audit.py
```

The PDF and SVGs are included for offline reading. Font substitutions can change line breaks. The build checks page boundaries and glyph coverage. Run without Python optimization so assertions remain active.

## Publication status

This first public reader draft is open for mathematical and editorial review. ChatGPT wrote and illustrated the manuscript in collaboration with a learner who shaped the course through questions and reader feedback. This is an independent project with no institutional endorsement. The text, figures and PDFs are free to share and adapt under the [Creative Commons Attribution 4.0 International license](LICENSE). Credit “What Survives Transformation?” and link to this repository. The build and check scripts in `tools/`, `volume-ii/` and `companions/` are under the [MIT license](LICENSE-CODE).

Please [report a correction](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/new?template=reader-report.md) with the draft number, printed page and section heading. Suggestions about pacing and missing prerequisites are especially welcome.

Future chapter opening: [How many primes can geometry accommodate?](notes/prime-capacity.md)
