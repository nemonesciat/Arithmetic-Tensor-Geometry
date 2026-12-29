# LXXXVI · When should a compiler invent a name?

[Review draft](paper-lxxxvi.pdf) · [Source](paper-lxxxvi.typ) · [Pinned laboratory](https://github.com/nemonesciat/TensorScript/tree/1e1eda1c6048034d50de28038cd462b31d235279/tools/recursive) · [Lean](../../lean/ATG/RecursiveVocabulary.lean) · [Volume III](../../volume-iii/Recursive-vocabulary.md)

Ben Krueger proposed the question and directed the work. OpenAI Codex developed the proofs, software, experiments and exposition. No training or model inference.

## Reproduction

Use the linked TensorScript checkout and its Node 24 instructions to reproduce [the pilot](results.csv) and [the follow-up](fresh.csv). From this folder, use Python 3 to audit the records.

    python audit.py
    python audit.py --fresh

Each row of the summary gives mean query products, setup products, their sum, scoring entries, percentage using at most eight query products, and modeled dense scalar cost per request. The latter includes scoring at 15 scalar operations per eight entries. Host parsing and verification are separate. Decimal ties can round differently in print. Each cohort has 4,096 scored words per policy. Eight pilot and nine follow-up arms give 69,632 policy-word evaluations including the analytical Direct control. The follow-up changes both novelty and motif length, with Gate introduced after the pilot.

The driver shares computations across arms and charges counterfactual costs as if run separately. Each emitted replay program rebuilds its own names. The ledger assumes the compiler can retain four materialized products between requests. This distinction matters when extrapolating to real workloads. The Python audit checks the record grid, causal choices for lag and forecast, dictionary feasibility, setup and caps. Rerun the Node program for source replay.

## Verification

From lean run lake build ATG.RecursiveVocabulary. The formal statements cover expansion span, list capacity, a sharp example, ordered monoid replay and the lower certificate. The manuscript gives the remaining arguments. The host optimizer is tested and outside the formal proof. See [LXXXV](../evolving-vocabulary/) for the preceding finite transformation experiment.
