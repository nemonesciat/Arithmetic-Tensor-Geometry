# One tensor, many degrees · LXXVI-B

[Review draft](paper-lxxvi-b.pdf) · [Typst](paper-lxxvi-b.typ) · [Teaching note](../../volume-iii/Observation-degrees.md) · [Lean](../../lean/ATG/ObserverDegrees.lean) · [Regression](check.py)

The label preserves LXXVI on joint conjugacy and the separate LXXVII draft. This companion is outside the indexed collection. The construction is deliberately programmed. No claim of priority or of independent refereeing is made.

## Evidence by claim

* Theorem 1 (pp. 1–4). The local rule, infinite schedule, two Turing reductions and counting estimate are written proofs. Lean checks code injectivity, parity decoding, uniqueness at a fixed start, the bound on the first visible event under a linear spacing hypothesis and recovery given pulse soundness and completeness. The exponential gap implies the linear hypothesis. The machine and that implication are not formalized.
* Corollary 2. The count oracle argument and entropy estimate are written proofs.
* Theorem 3 (pp. 5–6). Lean checks tail restriction, pointwise disappearance, retagging and extraction of a common core. The strictness lemma assumes transitivity, extraction, discarding and independence for an abstract relation on untagged tails. The priority construction, the tagged degree reductions and passage to the limit language are written proofs.

From the lean directory run `lake build ATG.ObserverDegrees`. The aggregate ATG.lean imports this module and requests axiom reports. Lean 4.24.0 checked all 11 declarations. The union of their reported dependencies is propext, Classical.choice and Quot.sound. No sorryAx.

Run `python check.py` with assertions enabled. The script compares predicted and observed factor sets for 16 pairs of finite columns, three sensor sets and lengths 1–12. It checks 200 reflected-signal durations and the marked even lengths. Quiet gaps are capped at 12 because no checked window spans a longer gap. These 576 comparisons check a finite pulse model. They cannot test undecidability and do not execute a universal machine.

## Follow-up

Can the same spectrum arise without an explicit enumeration routed to indexed sites? Which restrictions on the local map forbid it? In particular a bounded array over a finite alphabet always gives an eventually periodic orbit, so its fixed-sensor factor languages are decidable.
