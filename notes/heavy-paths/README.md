# Heavy paths and pure strategies · Paper LXXIX

[Review draft](paper-lxxix.pdf) · [Typst](paper-lxxix.typ) · [Lean](../../lean/ATG/HeavyPaths.lean) · [Finite checks](check.py) · [Volume III note](../../volume-iii/Heavy-paths.md)

Companion outside the indexed collection. Ben Krueger proposed the question and directed the inquiry. OpenAI Codex developed the argument, experiment, Lean code and exposition. No priority or peer-review claim.

**Question.** If one randomized policy leaves a high-probability transcript against every opponent at every horizon, can one pure policy protect that much probability against all responses? Yes, in the alternating perfect-information model. If the protected mass exceeds worst loss, the policy wins. The strategic assumption on all universally measurable games already amounts to their determinacy. It cannot currently be offered as an independent explanation of AD.

## Evidence ledger

- Paper §§1–3 prove the exact concentration identity and loss criterion. Lean proves the finite-cutoff, persistence, monotonicity, stable-move, policy-extraction, finite duality and dichotomy statements for an abstract safety arena. Run `lake build ATG` in the lean directory. See the seven axiom reports in ATG.lean. Classical choice is used by Lean. The written least-move argument over natural histories does not require that choice operator.
- To instantiate the arena, record the whole history at the policy player's turn. Keep only own moves with child weight at least the chosen positive threshold. Each state transition appends that move and an arbitrary opposing reply. A missing move is already a threshold failure. If the opponent opens, apply the construction after each possible initial move. Those reductions and the probability and set-theoretic results are written proofs.
- Run `python check.py` for the 7,776 grid cases and 160 strict greedy losses. The root and four conditional distributions range independently over six binary splits. The two extrema are enumerated in opposite orders. No extrapolation to arbitrary games is needed for the written proof.
- §§4–7 distinguish a uniform total entropy budget from a rate constraint, universal measurability from a single prior and ordinary games from real Blackwell games. The Solovay countermodel and classical regularity results are cited external inputs.

**Next test.** Look for a condition on information alone that yields concentration without quantifying over a successful policy for each payoff. Any such proposal must fail in the relevant Solovay model or have a strictly narrower conclusion.
