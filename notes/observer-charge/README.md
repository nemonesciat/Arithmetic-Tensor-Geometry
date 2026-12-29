# Paper LXXXIII · Separable observers and global loss

[Seven-page draft](paper-lxxxiii.pdf) · [Typst](paper-lxxxiii.typ) · [Lean](../../lean/ATG/ObserverCharge.lean) · [Finite controls](check.py) · [Volume III](../../volume-iii/Observer-charge.md) · [Previous paper](../cubic-detection/README.md)

Ben Krueger directed the inquiry. OpenAI Codex developed the arguments, exposition and code. Review draft outside the indexed series. Priority and external review are open.

## Findings

- In a coordinate Hilbert space with all diagonal filters and adjoint-closed bounded mixers, separable preparations always stay in separable sectors exactly when all components of the matrix-entry graph are countable. Countably many mixers suffice. Separability concerns reachable state vectors.
- For any nonempty binary row/test table the explicit first cohomology of marked panels with finite integral mass-zero coefficients on survivors is ℤ exactly when every countable panel has a survivor and the full table has none. Otherwise the group vanishes. The least supremum of edge ℓ¹ costs in class n is 2|n| in the nonzero case.
- Both countably mixed minimax values are preserved by countable elementary subtables. The group recomputed there is zero. The full alternating tables of LXXXII satisfy a stronger equivalence between nonzero group, unit gap and undetermined payoff. The countable subtable need not be a full alternating table.
- Existence of a finite cover for primitive recursive loss tables is Σ⁰₂-complete even for the nested stage-count family where each row has a computable witness.

## Proof ledger

Run `lake build ATG` in lean. In `ATG.ObserverCharge`, `atom` computes the augmentation of a singleton. `unique` and `glue` construct the finite patch assuming every row can be killed and countably many can be killed together, with agreement on killed coordinates. `exact_iff` characterizes an exact potential difference by zero mass of a supplied patch. `generator` checks all integer multiples of the marked cocycle under explicit hypotheses. `finite_cover` checks the finite list versus uniform bound step for stage counts. See the axiom reports in ATG.lean. The Lean proofs use classical foundations.

The passage from pointed panels to potentials, the full quotient calculation and norm, the operator and elementary-subtable results, the computability reduction and AD corollary are written mathematics. The paper computes an explicit cochain quotient over ZF + DC and does not require identifying it with an abstract derived functor.

Run `python check.py` in this directory. Two independent finite cover calculations agree on all 65,536 four-by-four tables. Counts by no cover and minimum cover size 1 through 4 are 14,911, 14,911, 32,738, 2,952 and 24. The disjoint-tail inequality holds in 489 small cases, with 169 equalities. Finite staircases illustrate how opposite limits can be suggested by different boundary choices. No finite experiment establishes nonzero cohomology.

## Questions for review

How does the charge change for other coefficient systems or bounded preparation costs? Which families beyond the full alternating example force countable mixtures to detect the obstruction? Compare the explicit system with the inverse-limit literature cited in §10 before assigning priority.
