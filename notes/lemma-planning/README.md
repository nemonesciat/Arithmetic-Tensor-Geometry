# LXXXIX · When does a lemma pay for itself?

[Review draft](paper-lxxxix.pdf) · [Source](paper-lxxxix.typ) · [Tested TensorScript revision](https://github.com/nemonesciat/TensorScript/tree/d841341e803613e847b6eae967389465f63c233b/tools/lemmas) · [Volume III](../../volume-iii/Lemma-planning.md)

Ben Krueger supplied the question and direction. OpenAI Codex developed the proofs, software, experiments and manuscript. Qwen supplied frozen state embeddings only.

## Reproduce

Follow the linked TensorScript commands to regenerate the CSV files and Generated.lean into a scratch directory. Copy audit.py there and run `python audit.py` with Python 3. The printed columns are

* [paired.csv](paired.csv) — stream, policy, completions, percentage, edges per query, edges including archive search, race and observed transitions per query, tokens per success, proofs using a shortcut, reference tokens, net tokens saved, percent saved. Each row in the CSV aggregates 64 held-out queries. Cells, setup and hint calls have separate limits. The reference search is for scoring only.
* [online.csv](online.csv) — stream, policy, completions, seed wins and losses against plain, mean priced units per query. Eight initial queries are scored and supply the only archive. Search attempts, count cells and setup share one allowance.
* [dynamics.csv](dynamics.csv) — control or estimator, horizon, exact hits and mean target rank. Each CSV row covers 96 starts in one direction. Forward and reverse are pooled in the printed summary.

The audit summarizes and checks ledger bounds. Reproduction of the measurements requires the generators. The cached Gram matrix permits deterministic replay without model access. Original extraction used llama.cpp b13710, pooling none, final prompt token, Qwen4-35B-A3B-Uncensored-AD-IQ2_XS with Uncensored-Repair-LoRA already attached. No training.

## Verification

From the [Lean project](../../lean/) with its pinned toolchain and dependencies run

```sh
lake build ATG.LemmaPlanning
lake env lean ../notes/lemma-planning/Generated.lean
```

[Generic proofs](../../lean/ATG/LemmaPlanning.lean) cover certificate expansion, joining walks, reversing steps, word composition and amortization. [Generated proofs](Generated.lean) cover 23 primary candidate laws and two specializations. Online-only proposals undergo TensorScript checks and direct replay. The paper's interval and complementarity arguments are informal. A timeout establishes no impossibility.
