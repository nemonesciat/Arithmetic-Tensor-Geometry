# Teaching plan for What Survives Transformation?

## What should a reader be able to do?

1. **Define the theory.** After the foundations, develop the particular objects, admissible operations and costs of arithmetic tensor geometry from the primary definitions. Check a complete small example against each hypothesis. Distinguish ordinary tensor rank, used in Workshop I, from the additional arithmetic measurements.
2. **Explain a connection.** Trace an explicit translation between fields. Identify the input, the quantity controlled, and the information lost. Parts I–VI supply practice with changes of representation.
3. **Assess a research argument.** For each selected problem, state its status with dated sources, isolate the new lemma, reconstruct the argument and distinguish reported claims from independently checked steps. Include a failed approach to show what the lemma contributes.
4. **Use the methods.** Give each part a worked problem. Follow with workshops that move from a full solution to variations and an independent project. Ask for an encoding, construction, lower bound, scope statement and one proposed extension.

The nine parts of Volume I are foundations. Workshop I is the first example of the practical strand. The full theory and research case studies still require dedicated chapters.

## What the next chapters can assume

| Pages | A skill to carry forward | A limit to remember |
| --- | --- | --- |
| 4–44 | Recover a real dot product from squared lengths and use it for projection. | A choice of coordinates can hide the shape of an inner product. |
| 45–70 | Read a linear measurement from a list of weights. Use a Gram determinant to obtain squared volume. | Cut ranks can miss an obstruction. A real positivity argument can fail modulo a prime. |
| 71–110 | Combine copies, distinguish the two conversion directions and justify a limiting rate. | A rate need not be achieved by one finite construction. The reported exponent on page 104 is optional. |
| 111–159 | Encode a polynomial by a dot product, clear denominators and compare bounds. | The examples depend on the chosen numbers. They give no general test for arbitrary constants. |
| 160–196 | Fix the inputs, solve for weights, then bound their size. | The choice of coefficient field matters. Repeated monomials can give spurious relations. |
| 197–231 | Use a fundamental cell to count remainders and produce a short vector. | A volume argument gives existence. It need not count all the points. |
| 232–271 | Recover integer addresses, use a quarter turn for multiplication by i and divide with remainder. | Division relied on a nearest-point estimate for this grid. |
| 272–291 | Count representations and ideals, then justify convergence at one exponent. | The four-to-one count uses the Gaussian units and the existence of a generator for each nonzero ideal. |

## Volume I teaching sequence

### 18 · Which arrows read whole numbers? (pages 296–309)

Begin with the slanted cell on page 198. A point (x,y) has address ((x+2y)/5,y). Read off the dual basis (1/5,2/5), (0,1). Use the proof on page 295 to show completeness. Derive the inverse transpose from B'D = I. Prove reciprocal covolumes and double duality for full-rank real lattices with the ordinary dot product. Rotate both grids together. Stretch one axis by three and see which dual coordinate shrinks. Finish with an exercise where dividing each basis vector by its squared length fails.

### 19 · How can a wave recognize a lattice? (pages 310–326)

Start with turns around a circle and real dot products. A wave returns to the same phase under every lattice translation precisely when its frequency lies in the dual lattice. Demonstrate cancellation first with four quarter turns, then with finite sums of roots of unity. Prove the finite residue filter. Revisit the divisibility test from page 197.

### Interlude I · Why symmetry forces cancellation (pages 327–331)

Compare rotation with reflection. Use the chord to quantify approximate invariance. Test the limits of the finite argument on an alternating series.

### 20 · How much weight lies on each circle? (pages 332–349)

Read off the first ten Gaussian counts. Recover the total on page 288 from circles and from ideal norms. Introduce a variable real exponent and prove convergence for s greater than one by square borders. Compare with the ordinary zeta series.

### 21 · How do the primes supply the terms? (pages 350–370)

Derive Euler products through finite prime sets. Bound the discarded tail and prove divergence of the prime reciprocals. Recover the Gaussian series from the signed divisor sum and justify the change of order by an explicit error bound.

### 22 · How does a square grid separate? (pages 371–390)

Weight each dot by q raised to its squared length for 0 < q < 1. First factor the sum on a finite square into two identical one-dimensional sums. Bound the tails. Regroup by circles and recover the representation counts. Keep the origin in the theta series and remove it explicitly when returning to zeta. Explain the factor of four again.

### 23 · Can waves reconstruct a list? (pages 391–410)

Use five unknown lamp brightnesses to motivate the finite Fourier transform. Recover one entry by averaging phases before introducing the full inversion formula. Distinguish a finite cyclic list from samples of a continuous function. Check the normalization by testing a constant list and a single lit lamp. Return to the three-position filter on page 390.

### Interlude II · Why the square root keeps returning (pages 411–417)

Distinguish cancellation of a sum in the plane from orthogonality of whole columns. Compare length normalization with an average over lamps. Derive the root mean square of the endpoints of all sign walks and distinguish it from any one walk. Use strip widths to introduce weighted sample sums.

### 24 · From five lamps to continuous waves (pages 418–439)

Begin with averages and areas for a straight line. Separate the sum of heights from the sum of heights times widths. Develop upper and lower bounds before passing from the finite Fourier table to continuous waves.

### 25 · How much area lies under the Gaussian? (pages 440–456)

Compare rectangles on the line with tiles on the square and rings on the disk. Derive the normalized area and distinguish it from the sum of the samples.

### Interlude III · When functions become vectors (pages 457–472)

Separate existence from necessity. Test a competing norm, prove a least-squares characterization, and recover the Gaussian from rotation and separation.

## Part VII · Change, differentiation and reconstruction

### 26 · Can we recover the height from the area? (pages 473–488)

Recover continuous heights from local averages. Distinguish jumps, point defects and finite precision. Use a changing rectangle to anticipate the product rule.

### 27 · Can two meters drift apart? (pages 489–504)

Prove the extreme and mean value theorems, identify the kernel and recover the missing constant. Contrast connected and disconnected tracks.

### 28 · Products, tensor products and infinitesimal change (pages 505–524)

Recover the product rule and the tangent space at a rank-one matrix. Separate the formal polynomial derivative from pointwise values in characteristic two. Prove exact rank three and real border rank two for a three-factor velocity.

### Reading note · Why two?

[Tensor composition and a pair of lamps](notes/quadratic-exponent.md) connects the classification of Aubrun and Nechita to page 459. Distinguish the published classification, its two-pass application, and the separate orthogonality result recorded by Chmieliński. The note makes no priority claim.

### 29 · What forces the quadratic exponent? (pages 525–546)

Distinguish ordinary perpendicularity from a calibration using only addition and subtraction. Cite the general classification, then derive its calibrated case by grouping repeated tensor entries. End with uniqueness for the quarter-turn equation.

### Interlude IV · How soon does the octagon fail? (pages 547–552)

Test products of pairs. Construct the four-entry norm and exhibit the obstruction at eight coordinates.

### 30 · Building a rotating wave (pages 553–570)

Construct the motion and compare tangent steps to exact turns. Link the exponential and rotation laws to the Gaussian. Justify the integration techniques before using them on the whole line.

## Part VIII · Fourier duality and summation

### 31 · The Gaussian hears its own shape (pages 571–586)

Control the tails by the area under the absolute slope. Use a uniform tangent estimate on the middle interval. Deduce the transform equation, solve it with the area normalization and check how scaling and products act.

### 32 · A bell at every integer (pages 587–600)

Fit the strips of translated bells together and justify the sum before recovering a periodic function from its coefficients.

### 33 · Can a wave find a point? (pages 601–620)

Average the finite wave sums. Build a nonnegative kernel of area one and show that its mass concentrates at zero. Use continuity to prove uniqueness before invoking a summation identity.

### 34 · Poisson summation on a grid (pages 621–638)

Evaluate the periodic Gaussian at zero. Change the grid spacing and track both the reciprocal spacing and the factor from the length of a cell.

### 35 · The theta transformation (pages 639–656)

Follow the width parameter through reciprocal scales and compute the contribution at the origin separately.

### 36 · Measuring all scales (pages 657–678)

Establish the weighted strip rule, the real Gamma integral and the Mellin transform of the positive theta tail where the integrals converge.

## Part IX · Zeta and the functional equation

### 37 · The scale mirror and the central lamp (pages 679–696)

Split at one, invert the lower scales and compute the correction before extending the domain. Separate a real-variable identity from complex continuation.

### 38 · One derivative in every direction (pages 697–718)

Use first-order geometry to derive the Cauchy–Riemann equations. Bound the complex exponential remainder to differentiate the upper integral. Deduce reflection and conjugation for the entire xi formula.

### 39 · How far does agreement travel? (pages 719–744)

Recover power series by circular Fourier readings. Use the triangle theorem to remove the extra derivative continuity assumption. Prove the identity theorem and distinguish uniqueness from stability.

- [40. A common half-plane](chapters/40-half-plane.md) Pages 745–755.
- [41. Where the series cannot go](chapters/41-continuation.md) Pages 756–766.
- [42. The functional equation](chapters/42-equation.md) Pages 767–775.
- [43. What symmetry can forbid](chapters/43-zeros.md) Pages 776–786.
- [44. The arithmetic of waves](chapters/44-waves.md) Pages 787–796.
- [Workshop II · From a square to the zeta function](chapters/45-workshop.md) Pages 797–813.
- [Epilogue · The hinged square](chapters/46-epilogue.md) Pages 814–815.

The closing investigation separates a product in a chosen basis from reciprocal symmetry of an area-one lattice. The epilogue returns to the opening measurement problem. The publication audit and a separate problem handbook remain future work.

## Volume II

For a full reading, follow the [ten parts](part-guides.md#volume-ii) and use the [curriculum](CURRICULUM.md#volume-ii) for assessment. For a shorter course choose one row below. Each column is a meeting. Assign the preparation in the [reading map](prerequisites.md#volume-ii) before the first meeting and the workshop of the last chapter afterwards.

| Course | First meeting | Second meeting | Third meeting |
| --- | --- | --- | --- |
| Grids and digits | 24–25, minors and steps | 26, lifting | 56–57, lost precision |
| Seven products | 27, correct one digit | 28–29, count equivalent recipes | 30, take a limit |
| Invariants, first sequence | 32–33, test balance | 34–35, choose a squeeze | 36–38, certify a lower bound |
| Invariants, continuation | 39–40, draw the nearest point | 41–42, construct the tests | 43–45, count copies and reduce |
| Planar measurement | 31, pages 645–654 | 46, price a sum | 47, split the error |
| Fast multiplication | 52–53, recover signed answers | 54, invert the transform | 55, compare two clocks |

### A closing experiment for the planar course

Put a shared binary label at the vertices of a right triangle with legs three and four. Predict its reading before turning the projection line. Compare six times the natural logarithm of two with six in binary units. Slide one vertex onto the opposite edge. Which price changes? Which cut ranks change if the three sites remain distinct?

Now keep the triangle fixed. Put the errors three and four at distinct addresses, then at one address with the same sign. Ask which term on page 978 changes. Require students to identify the theorem they borrowed and the calculation they supplied.

### Measurement and recovery

Use the [measurement guide](volume-ii/PART-VII.md) for Chapters 58–65. Continue with the [two seminar routes](volume-ii/PART-VIII.md) through entropy and local capacity. Ask students to compare the two relations of Chapter 66 before reading the final page of Chapter 75.

### The last two experiments

Give one group the two primitive relations of Chapter 66. Have them predict the shorter list after a hundred copies at a fixed error allowance. Require a definition of length before accepting either answer. Compare pp. 1447 and 1518. For the stronger version let a second group determine a reading order before the first group chooses the entries.

Return to the frame of Volume I. Keep the lamp at six out of sight. Ask for its possible positions after measuring the fourth mean. Then offer a reference lamp and ask what changed. Use pp. 1636–1639 for assessment. The [review guide](AUDIT.md) separates conclusions available in these volumes from questions carried into Volume III.
