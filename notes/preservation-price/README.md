# Paper LXXXIV · The price of preserving distinctions

[Review draft](paper-lxxxiv.pdf) · [Typst](paper-lxxxiv.typ) · [Lean](../../lean/ATG/PreservationPrice.lean) · [Volume III](../../volume-iii/Preservation-price.md)

How many coordinates must a reversible translation read when it must commute with a whole group of operations? The cost is the product of the worst row widths of the forward and inverse maps in fixed permutation bases. Its log gives an extended metric on isomorphism classes. The proposed contribution for review is the exact field-dependent optimization for projective point and hyperplane actions. Priority remains open.

## Evidence ledger

- Sections 1–2 give background arguments about calibration and alphabet cost.
- Section 3 uses `width` after the matrix product support inclusion. Section 6 uses `contrast` and `obstruction`. When both overlap counts are nonzero, `dense_side` and `dense_bound` supply the algebraic and numerical parts of the lower bound. Run `lake build ATG` from `lean/` for the axiom reports.
- The orbit argument, the classification including existence, localization and Galois interpretation are manuscript proofs. No classification theorem is claimed in Lean.
- Run `python check.py` here with Python 3, assertions enabled. For each of four projective spaces and six prime fields it builds actual incidence rows and tests every pair of projective coefficient directions for a nonzero scalar product matrix. A projective direction represents all nonzero rescalings. Infinity means no inverse. These finite checks do not cover all prime powers.
- The last three lines test an independent frozen attention illustration with a deliberately supplied symmetry. No external model, training, or learned symmetry is involved.
