# XCII · How many signs does a product forget?

[Review draft](paper-xcii.pdf) · [Source](paper-xcii.typ) · [Lean](../../lean/ATG/LocalShadows.lean) · [Teaching notes](../../volume-iii/Local-shadows.md)

For a chain of d+1 real n by n matrices with fixed labelled absolute minors per block, the largest possible number of product classes up to external row and column signs is 2^((n−1)d). Integral unimodular blocks attain it. One unsigned final column identifies the history in the construction. Exact readings can require growing precision.

Run `python -I check.py` with Python 3.10+ and assertions enabled. Compare stdout to [counts.csv](counts.csv). The mod columns count distinct absolute first columns after reduction. minDyadicBits is the least uniform exponent b giving separation modulo 2^b. Each row is a separate exhaustive test.

In a prepared lean checkout run `lake env lean ATG/LocalShadows.lean`. The recurrence, sign recovery from squares, scalar interference and message counting are formalized. The parameter n in reportBound counts **tail** coordinates. The support graph upper bound, matrix interpretation, height formulas and jet filtration argument are on paper. The discrete barMoment identity only reverses signed endpoint differences. No claim of priority or verification of external Langlands work.

Ben Krueger posed the research question. OpenAI Codex developed the proofs, draft, Lean module and experiments.
