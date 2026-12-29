# XCIV · What does it cost to undo a prime?

[Draft](paper-xciv.pdf) · [Source](paper-xciv.typ) · [Lean](../../lean/ATG/PrimeLoss.lean) · [Volume III](../../volume-iii/Prime-loss.md) · [Dataset](dataset/) · [Qwen context](dataset/context.md)

For compact connected abelian groups with finite-rank character group, coherent inverse requests cost the log of the fiber size at their LCM. For number rings on their additive tori, the full table of pairwise common-kernel sizes recovers prime supports, norms and principal valuation vectors. These are distinct experiments.

* Run `python -I counts.py` and compare stdout to counts.csv. The plus signs separate menu entries. Fourteen finite torus cases.
* Run `python -I pairs.py` for the Gaussian check added after drafting. Through norm 100 there are 79 probes modulo units, 33 pure probes and 25 prime classes. The detector sees the pair table alone. Independently enumerating divisors confirms all 1,975 valuation entries. Gaussian integers use exact small integer coordinates represented in complex arithmetic here. Do not extend the bound without checking numerical precision. With just 5 and 2+i both appear pure. Adding 2−i exposes the false positive.
* In a prepared lean directory run `lake env lean ATG/PrimeLoss.lean`. Five declarations verify abstract steps. No claim of formal verification for the whole paper. See pp. 9–10 for proof scope and precedent. Priority open.

Ben Krueger proposed the research direction. OpenAI Codex supplied the manuscript, proofs, formalization and code.
