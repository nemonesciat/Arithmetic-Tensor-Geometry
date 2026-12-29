# Paper LXXX · Thin blockers and determinacy

[Four-page draft](paper-lxxx.pdf) · [Source](paper-lxxx.typ) · [Lean](../../lean/ATG/ThinBlockers.lean) · [Volume III](../../volume-iii/Thin-blockers.md) · [Preceding paper](../heavy-paths/README.md)

This review draft sits outside the indexed series. Ben Krueger proposed the question and directed the investigation. OpenAI Codex developed the argument, code and exposition. No priority claim.

## What is proved

Over ZF + DC, colour a pair of Baire sequences red if its first difference is even, blue otherwise. A blocker meets every maximal red family. A blocker contains a maximal blue family iff it contains a blocker admitting lengths whose dyadic sum on each maximal red family is finite. The universal assertion that every blocker admits this thinning is equivalent to AD. No measurability hypothesis enters the proof. The signs depend on the prefix basis.

## Evidence

- Section 1 gives the tensor coordinates. Section 2 proves the equivalence of thin labelling and a countable blue cover. Section 3 extracts a witness by avoiding the cover one index at a time. Section 4 applies the classical strategy correspondence. Section 5 gives a padding obstruction. See section 6 for references.
- From the lean directory run `lake build ATG`. In `ATG.ThinBlockers`, `siblings` proves the first-split calculation. `cutoff` deduces a bound from the absence of an infinite same-label red sequence. `cover` produces cells indexed by a length and a finite word. The index countability and extension to maximal families are on paper. `priority` checks only the final branch implication assuming permanent exclusions and the bounded-stage conclusion. It does not construct the avoiding strategy. The middle two declarations use Classical.choice, propext and Quot.sound. This is no formal verification of ZF + DC.
- Run `python check.py` with Python 3.10 or later. It checks the two-colour alternatives on all 65,536 binary depth-four payoffs. A maximal family branches at the two levels of its colour and has exactly four leaves. There are 64 maximal red families, 8 maximal blue families and 22,687 blockers. This finite control cannot distinguish set-theoretic models.

The comparison with Blass and with Geschke–Goldstern–Kojman is essential. The question for review concerns the arbitrary-subset extraction and the load formulation, rather than the classical encoding of strategies.
