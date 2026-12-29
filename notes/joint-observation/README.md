# When two clocks agree · Paper LXXVIII

[Review draft](paper-lxxviii.pdf) · [Source](paper-lxxviii.typ) · [Lean](../../lean/ATG/JointObservation.lean) · [Finite checks](check.py) · [Teaching note](../../volume-iii/Synchronization.md)

This companion to [LXXVI-B](../observer-degrees/README.md) is a research draft outside the indexed collection. Ben Krueger proposed the question and directed the inquiry. OpenAI Codex developed the arguments, checks and exposition. No priority or peer-review claim.

## Proof ledger

| Claim | Evidence |
|---|---|
| Theorem 1, waiting horizon and missing-pair count | Manuscript. Lean `bounded` and `finiteBound` check the bounded-search implication and a finite simultaneous bound. The latter is propositional and does not implement a computable modulus. |
| Theorem 2, prescribed degrees | Manuscript. Lean `project`, `catalogue`, `marker`, `hidden` check the mask implications. The existential support in Lean is unrestricted. The converse witness is the visible support itself, finite in the application. Timing and scheduling remain written proofs. |
| Theorem 3, local quadratic boundary | Lean `intertwine`, `iterate`, `sensor` check the recoding of any radius-one rule through overlapping pairs at every time. The basis extension, automaton engineering, synchronization theorem and automatic-sequence argument are outside Lean. |
| Corollary 4, universal profiles and higher-order example | Manuscript consequences. The stronger proper-subgroup example uses finitely many output tracks. |

From the lean folder run `lake build ATG`. Lean 4.24.0 built the full project. The nine new declarations use at most propext and Quot.sound. The axiom audit is in ATG.lean.

Run `python check.py` with assertions enabled. Expected counts are 4,096 binary local windows, 10,912 projection identities and 448 finite projected factor sets. The finite test uses three sensors, three possible assigned widths, all eight admission patterns, seven nonempty views and lengths 1–8. Width eight is always available as padding. Gaps at least eight are truncated to eight. The local check exercises binary rule indexing, while Lean proves the recoding for arbitrary alphabets. No finite experiment establishes undecidability. No explicit universal transition table was generated.

## Nearest precedent

[Muchnik, Semenov and Ushakov, §5](https://mccme.ru/shen/muchnik-memorial/materials/publications/muchnik-semenov-ushakov.pdf) already separate effective almost periodicity of proper products from behavior of the full product. Our claim concerns exact Turing degrees of factor languages. [Rowland and Yassawi](https://arxiv.org/abs/1209.6008) supply the automatic-column context and [Waksman](https://doi.org/10.1016/S0019-9958(66)90110-0) supplies synchronization. The unresolved question is whether comparable profiles arise in a small rule chosen independently of the coding task.
