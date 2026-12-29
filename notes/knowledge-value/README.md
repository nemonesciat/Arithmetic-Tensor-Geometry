# LXXX-B · The value of pooling linear knowledge

[Review draft](paper-lxxx-b.pdf) · [Typst](paper-lxxx-b.typ) · [Volume III](../../volume-iii/Knowledge-value.md) · [Lean](../../lean/ATG/KnowledgeValue.lean) · [Finite checks](check.py)

LXXX is already assigned. This companion continues [LXXIX-B](../compatibility-holes/). Ben Krueger directed and curated the research. OpenAI Codex developed the arguments, proofs, code and text.

## Review targets

1. Exact cost of completing a noiseless notebook over Z/p^h is a weighted basis problem. The whole cost function recovers the nested spans of affordable reductions. It forgets menu redundancy and prices above the last effective threshold.
2. G sums these savings on hypothetical colon modules. It counts partial information strictly. Its calibration is a modeling choice. Two compatible notebooks can produce new directions after pooling but before taking layers.
3. The proposed contribution for review is Theorem 4. If S sums opposite price gaps, the minimum and maximum of G(sum) + G(intersection) − G(first) − G(second) are −hS and (h−1)S. The paper makes no priority claim. In particular no claim of a universal unit of knowledge follows.

## Reproduce

Run `python -I check.py` with Python 3.10+ and assertions enabled. Columns are prime, exponent, coordinate prices, submodule count, ordered pair count, minimum and maximum. The eight rows on page 8 count 56,560 priced cases, including repeated modules under different menus. This is finite regression evidence.

From `lean/` run `lake build ATG.KnowledgeValue`. The declarations `euler`, `band`, `endpoint`, `limits`, `pooling` and `extremes` in namespace `ATG.KnowledgeValue` check integer identities and inequalities. A Profile supplies one endpoint and a list of other bounded terms with the stated total. The two profiles in pooling are hypotheses. Constructing them from actual submodules, greedy optimality, extremizer construction and persistence are manuscript arguments. No proof of novelty or external review is implied.
