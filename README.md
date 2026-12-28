# What Survives Transformation?

**Arithmetic Tensor Geometry** · [Books](#read-the-book) · [Master guide](compact/master/ATG-Master.pdf) · [Papers](RESEARCH.md) · [Library](#research-library) · [Review](#review-and-attribution) · [Wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki)

![Five fundamental parallelograms on the same square lattice. Each pair of generating vectors has determinant one.](.github/bases.svg)

*Five bases of the same lattice. The sides and angles change. Each parallelogram has area one.*

The three volumes study which properties of a mathematical object survive a change of coordinates, a restriction on the operations available, or a loss of information. The course begins with Euclidean geometry and leads through tensor rank and the arithmetic of lattices to shtukas and arithmetic cohomology.

## Read the book

| Volume | Editions | Contents |
| :--- | :--- | :--- |
| **I** · A First Course | [PDF](review/ATG-Volume-I-Math.pdf) · [Mobile](review/ATG-Volume-I-Mobile.pdf) | [44 chapters](#volume-i--nine-parts-nine-skills) |
| **II** · The Arithmetic of Tensors | [PDF](review/ATG-Volume-II-Math.pdf) · [Mobile](review/ATG-Volume-II-Mobile.pdf) | [97 chapters](volume-ii/README.md) |
| **III** · The Geometry of Mathematical Information | [PDF](review/ATG-Volume-III-Math.pdf) · [Mobile](review/ATG-Volume-III-Mobile.pdf) | [20 chapters](volume-iii/README.md) |
| **Master guide** · 56 pages | [PDF](compact/master/ATG-Master.pdf) · [Text](compact/master/ATG-Master.txt) | [Index and sources](compact/master/README.md) |

Volume I assumes elementary algebra and the Pythagorean theorem. The [reader index](INDEX.md) covers the first two volumes. Volume III has a [section map](volume-iii/Page-Map.csv) and a [guide to the related papers](notes/visibility/volume-iii-research.md). The master guide condenses the three volumes and Papers I–LXX.

<details>
<summary><strong>Study guides, teaching materials and earlier editions</strong></summary>

| Study aid | Volume I | Volume II |
| --- | --- | --- |
| Plan a route | [Prerequisites](prerequisites.md) | [Prerequisites](prerequisites.md#volume-ii) |
| Work through an example | [Part guides](part-guides.md) | [Part guides](part-guides.md#volume-ii) |
| Look up a symbol | [Notation](reference.md) | [Notation](reference.md#volume-ii) |
| Teach a course | [Teaching plan](COURSE.md) · [Curriculum](CURRICULUM.md) | [Teaching plan](COURSE.md#volume-ii) · [Curriculum](CURRICULUM.md#volume-ii) |

[Visual proofs](companions/visual-proofs/README.md) · [Interactive companions](companions/README.md) · [Rank and iteration](companions/Rank-and-iteration.pdf) · [Synthetic arithmetic cohomology](companions/synthetic-arithmetic-cohomology/Synthetic-arithmetic-cohomology.pdf) · [Short editions](compact/README.md)

- [Volume I · Reader draft 0.55a](First-Course.pdf)
- [Volume II · Reader draft 0.99](volume-ii/Volume-II.pdf)

[Mobile downloads · Volume I](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/raw/refs/heads/main/review/ATG-Volume-I-Mobile.pdf) · [Volume II](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/raw/refs/heads/main/review/ATG-Volume-II-Mobile.pdf) · [Volume III](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/raw/refs/heads/main/review/ATG-Volume-III-Mobile.pdf)

The [page map](review/Page-Map.csv) connects the original page numbers to sections in the current editions.

</details>

## Research library

**[Papers in numerical order](RESEARCH.md)** · [Mathematical questions](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/questions/) · [Open problems](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Open-questions)

The numbered catalogue includes recent manuscripts beyond the searchable collection. The papers are review drafts. Some [Lean proofs](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/lean/ATG) establish individual lemmas. The precise hypotheses and conclusions appear in the formal statements.

<!-- library -->
**[Search the indexed collection](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/library/)** · 52 papers · 344 results · 1,569 Lean declarations

[How to reuse a proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Reusing-the-library) · [Lean modules](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/library/lean/) · [Machine-readable catalogue](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/data/library.json)
<!-- /library -->

| Resource | Contents |
| :--- | :--- |
| [Lean sources](lean/README.md) | Formal statements, dependencies and build instructions |
| [Experiments](experiments/README.md) | Reproducible calculations and numerical examples |
| [Tensor Space](https://nemonesciat.github.io/Tensor-Space/explore/) · [TensorScript](https://nemonesciat.github.io/TensorScript/) | Optional visualizations and computational tools |
| [Applied ATG](notes/applied-atg/README.md) | Reading notes on arithmetic cohomology, zeta functions and Diophantine problems |

<a name="research-and-review"></a>

## Review and attribution

[Report a correction](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/new?template=reader-report.md) with the edition, printed page and section. For a research paper, include the paper number and the statement under review.

[Volume I review](REVIEW-GUIDE.md) · [Volume II review](volume-ii/EDITORIAL-PASS.md) · [Volume III review](volume-iii/Critical-reading.md) · [Master guide review](compact/master/README.md)

[Ben Krueger](https://orcid.org/0009-0006-4942-2716) directs and curates the project. OpenAI Codex developed the research arguments and exposition and formalized selected results. Claude contributed constructions and reviewed selected drafts. [Contributions by paper](RESEARCH-CREDITS.md) · [Citation](CITATION.cff)

[Text and figures · CC BY 4.0](LICENSE) · [Build and check scripts · MIT](LICENSE-CODE)

---

<a name="volume-i--nine-parts-nine-skills"></a>

## Chapter directories and production notes

<details>
<summary><strong>Volume I · Chapters, interludes and workshops</strong></summary>

Page numbers in this directory refer to reader draft 0.55a. Pages 2–3 list all chapters. Part titles open the first chapter of each part. Each Review guide link opens a worked example and local chapter list. After the epilogue, the review directory starts on page 816. Notes and sources start on page 852.

From Chapter 20 on we also take as background real powers of positive numbers and the circle facts C = 2πr and A = πr². Graph paper helps. Allow 20–30 minutes for each of the first two chapters and about 45 minutes each for Chapters 3 and 4.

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

### Put the methods to work

[Workshop I · Build a test and prove its cost](workshop.md) (pages 826–830). Encode a three-dial rule, use a wave filter to build a short recipe, and prove optimality by choosing a flattening. The final project changes the number of settings and leaves the general theorem to the reader.

[Workshop II · From a square to the zeta function](chapters/45-workshop.md) (pages 797–813). Try the 22 questions, then use the separate hints and solutions. The closing argument asks what survives when the rods lean.

Solutions appear on pages 13, 23, 41–42, 61, 70, 86–87, 108–109, 125–126, 140–141, 157–159, 176–178, 195–196, 212–213, 230–231, 249–250, 270–271, 290–291, 308–309, 325–326, 348–349, 369–370, 389–390, 409–410, 438–439, 455–456, 472, 488, 504, 523–524, 545–546, 569–570, 585–586, 599–600, 619–620, 637–638, 655–656, 677–678, 695–696, 717–718, 743–744, 755, 766, 775, 786 and 796. Workshop II hints appear on page 804 and solutions on pages 805–813.

[Review of Chapters 1–17](study-guide.md) · [Notes and sources](reading-notes.md) · [Earlier reader draft 0.53](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/releases/tag/v0.53)

</details>

<details>
<summary><strong>Volume II · Later workshops and editorial reviews</strong></summary>

## Volume II · The arithmetic of tensors

The [Volume II directory](volume-ii/README.md) lists all ten parts, with opening pages, workshops and solutions. The last four parts are also available as separate PDFs with the page numbers of reader draft 0.99.

| Part | Chapters | Study guide |
| --- | --- | --- |
| [VII · The geometry of measurement](volume-ii/Part-VII.pdf) | 58–65 | [Measurement](volume-ii/PART-VII.md) |
| [VIII · The height of what survives](volume-ii/Part-VIII.pdf) | 66–75 | [Height and capacity](volume-ii/PART-VIII.md) |
| [IX · The geometry of compression](volume-ii/Part-IX.pdf) | 76–85 | [Compression](volume-ii/PART-IX.md) |
| [X · The arithmetic of interference](volume-ii/Part-X.pdf) | 86–97 | [Interference](volume-ii/PART-X.md) |

[How large is a hypotenuse?](volume-ii/chapters/81b-hypotenuse.md) relates the length of a diagonal to the rank of a matrix.

### Editorial notes

The [open questions](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Open-questions) connect the chapters to ongoing investigations. The [research bibliography](volume-ii/research-bibliography.md) and [reproducible experiments](experiments/README.md) give starting points for checking the arguments.

- **Volume I** · [Editorial notes and mathematical checks](REVIEW.md) · [Guide for reviewers](REVIEW-GUIDE.md)
- **Volume II** · [Second editorial pass](volume-ii/EDITORIAL-PASS.md) · [Workshop proofs](volume-ii/AUDIT-SOLUTIONS.md) · [Adelic comparison](volume-ii/ADELIC-COMPARISON.md)
- **Across both volumes** · [First audit](AUDIT.md) · [How many primes can geometry accommodate?](notes/prime-capacity.md)

Volume I derives the functional equation and places the nontrivial zeros of the zeta function in the open critical strip. Page 865 of the reader draft distinguishes research reports from the results proved in the course.

</details>

<details>
<summary><strong>Earlier editions · Building the PDFs, acknowledgements and licensing</strong></summary>

## Reading on a tablet

The earlier Volume I reader draft uses 500 × 780 point portrait pages. Choose single-page view and fit to page for one sheet at a time, or fit to width for continuous scrolling. Chapter pages and cross-references retain their original numbering.

## Build and test

Use Python 3.10 or newer with Georgia, Segoe UI Symbol and Segoe UI Bold on Windows, or DejaVu Serif and Sans on Linux. The editable chapters use Markdown. The builder uses level-two headings for page breaks, blockquotes for displays and prompts, and image filenames for generated vector figures. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python tools/build.py
python tools/check.py
python tools/audit.py
```

The PDF and SVGs are included for offline reading. Font substitutions can change line breaks. The build checks page boundaries and glyph coverage. Run without Python optimization so assertions remain active.

For Volume II, follow the [build instructions](volume-ii/README.md) in its own directory.


## Publication status

The [current editions](review/README.md) use numbered sections and equations. The earlier reader editions include acknowledgements and rights on [Volume I, page 869](First-Course.pdf#page=869) and [Volume II, page 1683](volume-ii/Volume-II.pdf#page=1683). These pages give credits, suggested attribution and links for reporting corrections. Both reader drafts are dated 17 December 2026. The course grew from questions and editorial direction by nemonesciat. ChatGPT (Astra) wrote and illustrated the manuscript, Codex assisted with production and testing, and Claude contributed mathematical and editorial review. This is an independent project with no institutional endorsement. The text, figures and PDFs are free to share and adapt under the [Creative Commons Attribution 4.0 International license](LICENSE). Credit “What Survives Transformation?” and link to this repository. The build and check scripts in `tools/`, `volume-ii/` and `companions/` are under the [MIT license](LICENSE-CODE).

</details>
