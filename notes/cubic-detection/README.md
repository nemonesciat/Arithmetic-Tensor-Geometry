# Paper LXXXII · Countable detection on a cubic form

[Review draft](paper-lxxxii.pdf) · [Typst](paper-lxxxii.typ) · [Lean](../../lean/ATG/CubicDetection.lean) · [Checks](check.py) · [Volume III](../../volume-iii/Cubic-detection.md) · [Previous paper](../quartic-tests/README.md)

Ben Krueger directed the inquiry. OpenAI Codex developed the argument, code and exposition. Review draft outside the indexed series. No priority claim.

Over ZF + DC the commuting projection system of §§1–4 conserves probability. A further property equivalent to AD says that whenever the loss projections for a common allowed set have zero joint kernel, some countable subfamily already has zero joint kernel. Section 6 gives a minimax characterization. Section 8 shows directly why conservation alone is insufficient.

## Evidence ledger

| Statement | Scope |
|---|---|
| §2 cubic | The polynomial has finite graph precedents. Identifying the edge space by contraction rank and passing to the quotient are written arguments. Lean `edgeZero` checks the polar coefficient. `recover` proves the maximal-link criterion assuming irreflexivity and separation of neighbourhoods. |
| §3 lower bound | Written proof for one homogeneous form and an independent infinite family of lines in an invariant linear subquotient. Auxiliary variables are allowed. |
| §§4–6 | The two countable avoidance lemmas are written proofs. `detect_iff` assumes the test-panel lemma. `commute` checks pointwise masks. `eliminate` uses the row-panel hypothesis and supplied support enumeration. Hilbert-space identities and the reduction to AD are on paper. |
| §§7–8 | `variation` is the final scalar inequality. The probability construction, continuous realization, separability and full-choice arguments are written proofs. |

Run `lake build ATG` under lean. The six declarations are in ATG.CubicDetection, with axiom reports in ATG.lean. This is conditional formal verification in Lean's foundation, not an internal model of set theory.

Run `python check.py` with Python 3.10+. On the supplied vertex quotient the independent support counts at depths 3, 4 and 5 are 16, 96 and 576. Maximal-link counts are 8, 24 and 32. The depth-four negative control has indistinguishable siblings because the last split is blue. At that depth 22,687 of the 65,536 allowed sets have a surviving row and 42,849 have a defeating test. All 511 uniform subset comparisons and 45 finite grid marginals pass. These checks do not test infinite rank or decide AD.

For review, compare the finite cubic in Lim (3.2), Blass’s clique encoding and the countable projection argument in Jenčová–Petz with the quotient reconstruction and support-specific detection condition here. Full references are on page 6.
