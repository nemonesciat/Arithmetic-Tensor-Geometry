# The cost of a missing face · Paper LXXIX-B

[Eight-page review draft](paper-lxxix-b.pdf) · [Source](paper-lxxix-b.typ) · [Teaching example](../../volume-iii/Missing-faces.md) · [Lean](../../lean/ATG/CompatibilityHoles.lean) · [Reproduction](check.py)

This companion preserves LXXIX on heavy paths. Ben Krueger proposed the question and directed the inquiry. OpenAI Codex developed the construction, arguments, verification and exposition. Review draft outside the indexed library. Priority for the combination remains open.

## Scope of verification

* Lemma 1. Lean checks the parity invariant and elimination of every even support by ridge pairs (`flip`, `parity`, `generator`, `eliminate`). The identification with reduced simplicial cohomology is a written argument. This is the classical minimal-nonface case of Hochster's formula.
* Theorem 2. `stop` checks the finite cardinality inference for the simultaneous stopping rule. `persists` checks the permanent-hole equivalence after all facets have appeared.
* Theorem 3. `oneExtra` shows that a new minimal absence extending an old one adds precisely one label under the stated face hypotheses. `strictLoss` checks the budget per removed absence and `least` the recurrence lower bound. The charging assignment, the extremal relation and aggregation remain on paper.
* Corollary 4 and Theorem 5. Computability, zero entropy, arbitrary c.e. degree realization and the arithmetic examples are manuscript results. No complete Lean formalization is claimed.

From lean run `lake build ATG`. Lean 4.24.0 checked all nine declarations with at most propext, Classical.choice and Quot.sound. See ATG.lean for the axiom queries.

Run `python check.py` with assertions enabled. It computes reduced ranks by binary elimination separately from the minimal-absence test. Output columns are sensors, values per sensor, nonempty relations, induced ranks, single-row insertions, raw increases and weights.

    2 2 15 120 28 0 [2, 1]
    2 3 511 7665 2295 585 [3, 1]
    3 2 255 6630 1016 200 [5, 2, 1]
    4 2 65535 5242800 524272 111344 [16, 5, 2, 1]

These are finite relation tests. A time series has additional overlap constraints. The sharpness theorem ranges over unrestricted finite relations, and the terminal score is an oracle in the stopping argument. The sizes of the weights are unrelated to physical energy or a minimum bit count.
