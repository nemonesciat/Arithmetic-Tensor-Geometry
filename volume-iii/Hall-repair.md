# XCV · How much does one missing assignment cost?

[Draft and code](../notes/hall-repair/) · [Lean](../lean/ATG/HallRepair.lean) · [Preceding lesson](Prime-loss.md)

**Start with three positions.** Give the reader 2, 3, 1 on the left and 6, 6, 36 on the right. Scale every left entry by six. Draw an edge only when the scaled entry divides the right entry. The first two positions share one neighbor. Lowering the scale to three opens both small destinations for the first row. Lowering it to two instead frees the second. The first option doubles the product index, the second triples it. [LXXI](https://hexagonmath.org/pdf/2612.10966v1) explains why even a general matrix triple must respect this assignment.

**What to draw next.** Put extra powers of two along the horizontal axis and extra powers of three vertically. Each edge appears at the lower corner of a rectangle extending up and right. A matching appears at the coordinatewise maximum of its edge corners. Take the union over matchings, keeping only the minimal corners. A line of constant log cost has slope −log 2 / log 3. Slide it outward until it first meets a feasible lattice point.

**A shared expense.** On the grid 0 through 3, one block needs x ≥ 3 or y ≥ 2. A second needs x ≥ 1 or y ≥ 3. Paying for three horizontal steps repairs both. The three minimal costs are 8, 18 and 27. Multiplying separate best costs gives 16 and charges twice for the first step. Use the figure on page 3 of XCV.

**What is information here?** A full-rank map on an integer lattice has finitely many residue classes modulo its image. A product index D counts joint classes for the three maps. Under uniform sampling their entropy is log₂ D. The gap log₂(D/L) compares index sizes with a local benchmark. It need not count transmitted bits, model parameters, or a search procedure. Indeed the three-term family can have an arbitrarily large gap while naming a permutation takes at most three binary digits. That statement assumes the weights and conventions are already shared.

**Research boundary.** Proposition 1 translates standard Hall theory. Theorem 2 constructs any nonempty upward-closed set on at least two prime axes with the prescribed heights. Theorem 3 separates testing a proposed repair from optimizing one. How many terms are necessary to realize a given boundary? A matching contributes only one corner, so a boundary with M minimal points requires r! ≥ M. The construction uses the maximal excluded points instead. Closing this gap is open here.
