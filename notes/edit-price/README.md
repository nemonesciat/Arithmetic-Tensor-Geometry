# CVI · The price of changing a product

[Review draft](paper-cvi.pdf) · [Source](paper-cvi.tex) · [Lean](../../lean/ATG/EditPrice.lean) · [Volume III](../../volume-iii/Edit-price.md)

The input is a sum of products represented by an arbitrary tensor over a commutative ring. A record accompanies the full original evaluation and must answer any one selected child swap or tree rotation, with the scalar coordinate of the edited result omitted. Section 2 proves independence using the unit. Section 3 gives a counterexample to carrying the price over to pure inputs.

## Reproduction

* Run `python check.py` with Python 3.10 or later and assertions enabled. Expected output is `77 tree/dimension pairs, 899316 basis inputs`. Dimensions 2, 4, 8 run through five leaves, 16 through four, 32 through three. The program checks all planar shapes at each size and ranks the halved defect columns over F₂ grouped by output index. This is a regression test, insufficient to prove the integral result.
* From lean run `lake env lean ATG/EditPrice.lean` with Lean 4.24.0 and the pinned mathlib. Verified with the toolchain directly against the local package oleans. The axiom audit gives propext, Classical.choice and Quot.sound for realize and price, only propext for triangular and no axioms for attain. No placeholders. These are abstract components. The tree and algebra lemmas remain on paper.
* Run pdfLaTeX twice on paper-cvi.tex. The PDF is a review draft. Priority is open.

The question grew from Walter Henrique Alves da Silva’s [A Geometrical Theory of Communication](https://github.com/faltz009/geometrical-theory-of-communication). See §4 for attribution and comparison with prior work.
