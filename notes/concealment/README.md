# CXII · The cost of concealing a distinction

[Draft](paper-cxii.pdf) · [Source](paper-cxii.tex) · [Lean](../../lean/ATG/Concealment.lean) · [Recovery code](check.py) · [Volume III](../../volume-iii/Concealment.md)

For exact conjunction moments of a signed difference z, vanishing on proper subsets of D forces 2^|D| times the magnitude at D to be at most the absolute mass. Conditional on a degree-k reversible Boolean coordinate change, first detection order d can fall to ceil(d/k), attained by parity blocks. Rank one suffices for the signed example.

For nonnegative tables on n bits with at most s occupied masks, the adaptive prefix procedure meets the least possible peak order while using at most 1 + sum over 0 ≤ i < n of min(2^i,s) readings. The graph adversary applies even to unrestricted query order. At n=10 and s=4 this brackets the optimum between 24 and 36. The exact minimum and general weighted strategy remain open.

Run `python check.py` with Python 3.10+ and assertions enabled. The implementation uses exact fractions and enumerates candidate monomials locally. Counts exclude local computation. Checked 35,900 sparse tables, 28 small adversary panels on one query schedule each, and 45 parity recodings. The proof covers arbitrary deterministic schedules.

From lean run `lake env lean ATG/Concealment.lean`. Lean 4.24.0 checked ATG.Concealment.mass_bound directly by induction and simulation given a bounded linear expansion. Axioms reported for both are propext, Classical.choice and Quot.sound. Equality cases, polynomial expansion, adaptive bounds and graph arguments remain manuscript proofs. See page 4 for prior work and attribution. No priority claim.
