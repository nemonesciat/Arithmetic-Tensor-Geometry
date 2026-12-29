# ATG proof completions · pilot 1

For immediate use in Atomic Chat, attach [context.md](context.md) in a new Qwen chat. It includes answers and should remain outside closed-book evaluation. It is short mathematical reference material, without a claim of measured improvement.

| File family | Source | Role | Examples |
|---|---|---|---:|
| train | XCII LocalShadows | candidate examples or supervised completions | 4 |
| dev | XCIII ExchangeSpectrum | choose settings | 2 |
| test | XCIV PrimeLoss | reserved evaluation | 5 |

Each JSONL row is a Lean completion. Send only the prefix from the corresponding -prompts file, requesting raw text after the final "by", with a leading newline and Lean indentation. For supervised use concatenate prefix and completion, masking prefix tokens. Preserve whitespace. Use only train.jsonl to fit parameters. No model was trained or evaluated here.

The full files contain reference answers. The replay unit is prefix + completion + suffix. The statement field is a display excerpt. The prefix includes imports, variables, local definitions and relevant previous lemmas. The namespace and any omit directives matter. The scripts retain source path, line, LF-normalized module hash, toolchain and identifier. The split is by paper and module. Evaluation prefixes omit other held-out completions. Some training examples use earlier theorems in the same module. The material is public and may overlap pretraining. No independence or contamination guarantee is possible.

From a prepared lean/ checkout with the pinned toolchain use **lake env python -I ../notes/prime-loss/build.py --check --replay**. It verifies the saved exports and replays trusted reference proofs individually. See [replay.txt](replay.txt). The extractor targets exactly these modules and is not a general Lean parser. It does not execute model output.

For evaluation, freeze each supplied statement, restrict completions to a single proof, run candidate checking in an isolated environment and reject new axioms, placeholders, changes to the goal or dependencies on the original target. Compare equal token and attempt budgets per problem. Report individual outcomes and regressions. Proof acceptance does not validate the informal interpretation. Before expanding, require a mathematical reviewer to check hypotheses and correspondence. Maintain separate IDs for prose-only arguments and machine-checked lemmas. Do not promote this tiny pilot to a benchmark of general ability.

The Lean exports and code follow [LICENSE-CODE](../../../LICENSE-CODE) (MIT, copyright 2026 nemonesciat and contributors). Keep the license notice with redistributed software. The explanatory card follows [LICENSE](../../../LICENSE) (CC BY 4.0).
