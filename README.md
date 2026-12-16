# What Survives Transformation?

*A First Course in Arithmetic Tensor Geometry*

**Reader draft 0.26** · [Read the illustrated PDF](First-Course.pdf) · [Read Chapter 1 online](chapters/01-invariants.md) · [Read Chapter 2 online](chapters/02-vectors.md) · [Read Chapter 3 online](chapters/03-orthogonality.md) · [Read Chapter 4 online](chapters/04-shared-indices.md) · [Read Chapter 5 online](chapters/05-gram.md) · [Read Chapter 6 online](chapters/06-many-copies.md) · [Read Chapter 7 online](chapters/07-optimality.md) · [Read Chapter 8 online](chapters/08-equations.md) · [Read Chapter 9 online](chapters/09-approximation.md) · [Read Chapter 10 online](chapters/10-independence.md) · [Read Chapter 11 online](chapters/11-evaluation.md) · [Read Chapter 12 online](chapters/12-small-weights.md) · [Read Chapter 13 online](chapters/13-lattices.md) · [Read Chapter 14 online](chapters/14-minkowski.md) · [Read Chapter 15 online](chapters/15-rotations.md) · [Read Chapter 16 online](chapters/16-division.md) · [Read Chapter 17 online](chapters/17-two-squares.md) · [Read Chapter 18 online](chapters/18-duality.md) · [Read Chapter 19 online](chapters/19-waves.md) · [Interlude I](chapters/19z-interlude.md) · [Chapter 20](chapters/20-zeta.md) · [Chapter 21](chapters/21-primes.md) · [Chapter 22](chapters/22-theta.md) · [Chapter 23](chapters/23-fourier.md) · [Interlude II](chapters/23z-scale.md)

Can a measurement miss the difference between two shapes and still tell us which primes matter? We start with a hinged square, find an exact answer for two arrows, and rotate the layers of a small tensor.

Bring basic algebra, negative numbers and the Pythagorean theorem. Graph paper helps. Allow 20–30 minutes for each of the first two chapters and about 45 minutes each for Chapters 3 and 4. Solutions appear on pages 11, 21, 39–40, 59, 68, 84–85, 106–107, 123–124, 138–139, 155–157, 174–176, 193–194, 210–211, 228–229, 247–248, 268–269, 288–289, 306–307, 323–324, 346–347, 367–368, 387–388 and 407–408. Chapter 6 starts on page 69. Allow about 45 minutes for the construction and its proof.

[Study guide with worked checks](study-guide.md) · [Teaching plan beyond Chapter 17](COURSE.md)

## How to use this book

Follow one question from a hinged square to arithmetic tensor geometry. Which measurements survive an allowed change, and what can those measurements rule out? Try each workshop before reading its solutions. The course develops the necessary linear algebra as it goes.

The proofs in the main text can be studied separately from the research reading notes. Those notes identify claims from preprints and state when an argument uses an external result.

Written and illustrated by ChatGPT.

## Reading plan

1. **What does geometry preserve?** Pages 2–12. Signed area, a sharp bound, reduction modulo primes and a three-index array.
2. **Vectors and rotations.** Pages 13–21. Inner products, cancellation, rotations of different indices and the distinction between real and integer coordinates.
3. **Orthogonality and cancellation.** Pages 22–42. Polarization, projections, the real Jordan–von Neumann theorem, Fourier samples and three-way dependence.
4. **What does a shared index cost?** Pages 43–60. Diagonal tensors, independent copies, flattenings, contractions, local maps and a sharp two-bit example.
5. **Gram matrices and volume.** Pages 61–68. Trace, determinant, rank, Hadamard’s inequality and the loss of positivity modulo a prime.
6. **The cost of many copies.** Pages 69–85. An exact three-site construction using progression-free sets, and a proof that the 3, 4, 5 triangle has limiting price 6.
7. **The mathematics of optimality.** Pages 86–108. Fekete’s lemma, rank and subrank, Strassen’s seven products, and a proof relating asymptotic rank to the matrix multiplication exponent. The numerical value 9/4 is an external input.
8. **From equations to tensor powers.** Pages 109-124. Rational weights, polynomial relations, symmetric tensors, interpolation and prime divisors of a Vandermonde determinant.
9. **How close is too close?** Pages 125-139. A proof of transcendence using integer tensor powers, the triangle inequality and factorials.
10. **When one equation has infinitely many solutions.** Pages 140-157. A digit construction, algebraic independence, formal partial differentiation and reversible changes of variables.
11. **What can a table of points reveal?** Pages 158-176. Recover a quadratic from point samples, compute the moving determinant and distinguish its gradient from a Jacobian area factor.
12. **How small can the weights be?** Pages 177-194. Siegel’s lemma by counting, a search using free variables, and a proof of the minimum coefficient height for the six-point example.
13. **Lattices and fundamental regions.** Pages 195-211. Lattice bases, covolume, projection and a planar proof of Blichfeldt’s lemma.
14. **Minkowski’s convex body theorem.** Pages 212–229. The midpoint proof, the sharp threshold and a proof of Fermat’s two-square theorem for primes using a cut-corner square.
15. **The arithmetic of rotations.** Pages 230–248. Two proofs of the square basis, eight signed representations for a split odd prime, and the arithmetic of Gaussian integers.
16. **Division on a square grid.** Pages 249–269. Nearest-point division, the Euclidean algorithm, Bézout’s identity, the prime lattice and unique factorization.
17. **Counting sums of two squares.** Pages 270–289. The full two-square theorem, the representation count by Gaussian factors and ordinary divisors, and the first Gaussian zeta coefficients.
18. **Which arrows read whole numbers?** Pages 294–307. From a pair of moves to dual bases, reciprocal cell areas and rotations. The study guide on pages 290–293 provides a review before this chapter.
19. **How can a wave recognize a lattice?** Pages 308–324. Sampling, aliasing and rotation give an exact divisibility test. Includes a worked lattice count and five exercises.
   - **Interlude I. Why symmetry forces cancellation.** Pages 325–329. Fixed vectors, determinants, approximate symmetry and a divergent list.
20. **How much weight lies on each circle?** Pages 330–347. Convergence of the ordinary and Gaussian zeta series for real exponents, with explicit error bounds.
21. **How do the primes supply the terms?** Pages 348–368. Finite products, prime reciprocals, Gaussian factors and the signed divisor sum.
22. **How does a square grid separate?** Pages 369–388. A four-entry test for perpendicular moves, the theta series, error bounds, circle counts and wave filters.
23. **Can waves reconstruct a list?** Pages 389–408. Recover five hidden brightnesses, control measurement error and derive discrete Fourier inversion and Parseval’s identity.
   - **Interlude II. Why the square root keeps returning.** Pages 409–415. Orthogonality, Fourier normalization, sign walks and the role of sample width.
8. Later chapters will develop arithmetic comparison and examine applications individually, with prerequisites and evidence recorded for each.

[Editorial notes and mathematical checks](REVIEW.md)

## Reader feedback

A useful comment can be as short as “On page 6, I understood the shadow but lost track of why we divided by r.” Tell us where you paused and what you thought the next sentence would say. No mathematical diagnosis required.

## Build and test

Use Python 3.10 or newer with Georgia, Segoe UI Symbol and Segoe UI Bold on Windows, or DejaVu Serif and Sans on Linux. The editable chapters use Markdown. The builder uses level-two headings for page breaks, blockquotes for displays and prompts, and image filenames for generated vector figures. Run from the repository root.

```sh
python -m pip install -r requirements.txt
python tools/build.py
python tools/check.py
```

The PDF and SVGs are included for offline reading. Font substitutions can change line breaks. The build checks page boundaries and glyph coverage. Run without Python optimization so assertions remain active.

## Publication status

Local working draft. The goal is a freely reusable edition. A license and public author credit will be confirmed before release. This is an independent project with no institutional endorsement.

Future chapter opening: [How many primes can geometry accommodate?](notes/prime-capacity.md)
