# XCIII · Which exchanges recover the integer spectrum?

[Review draft](paper-xciii.pdf) · [Source](paper-xciii.typ) · [Lean](../../lean/ATG/ExchangeSpectrum.lean) · [Volume III](../../volume-iii/Exchange-spectrum.md)

A positive-dimensional compact connected abelian Lie group recovers the integer ring as its central continuous endomorphisms. The classical torus calculation gives the ambient arithmetic. We ask how much of the commutation test is needed and which finite restrictions create additional answers. The minimum sum of test image dimensions is n in dimension n ≥ 2. For normalized single-row probes the residual problem is a generalized graph spline with annihilator ideals.

In the prepared lean directory run `lake env lean ATG/ExchangeSpectrum.lean`. The module verifies the entrywise classification and cut equivalence over commutative rings. The Lie, scheme, rank and Smith arguments are manuscript proofs.

Run `python -I check.py` here with Python 3.10 or newer and assertions enabled. The first phase checks raw two-by-two matrix products for moduli 2 through 6. The second phase counts triangle assignments modulo constant shifts and checks Smith predictions. Compare stdout with [counts.csv](counts.csv). treeGCD is the gcd of products on spanning trees.

Ben Krueger posed the question and directed the research. OpenAI Codex supplied arguments, code, formalization and manuscript. Related work and priority limits appear on pages 8–9.
