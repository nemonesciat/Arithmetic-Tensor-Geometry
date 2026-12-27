# ATG-Prover · proposed matched-budget study

**Design only. No runs or trained model.** [Theory draft 3](paper-liii.md) · [Project wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/ATG-Prover)

## Question

Given a fixed archive of checked proofs, does selecting examples by their position in a dependency graph teach a small premise ranker to recover citations in other mathematical families more efficiently than uniform sampling? This first study measures retrieval. A later prover study must separately measure kernel-accepted complete proofs.

## Corpus and evidence

Use the [pinned library](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/40b2bd93e11c766cff826ec2e499a0a4fff36353/docs/data/library.json) with Lean sources at bcdf244fd9c76c5308383248fcdf7a9ddd4898c4. The archive contains definitions as well as theorems. Keep only theorems. Within each module order declarations by source line. Keep earlier same-module theorems as candidates. A positive is a candidate in the exported proof-term dependencies. All other candidates are unlabeled alternatives. Require at least one of each. An initial catalogue inventory found 253 eligible queries before duplicate controls. Exclude declarations with unresolved provenance, placeholders or unstable addresses.

Each eventual record should give immutable source URL and hash, module, family, Lean toolchain, target type, context boundary, available candidate types, hidden references, proof body, axiom report, replay status and license. Separate public prompts from answer keys. A passing module build and a successful replay of an isolated prompt are distinct checks. A per-example replay must reconstruct the preceding environment without importing the answer. Preserve source attribution. Do not infer natural-language proof quality from a checked term.

## Proposed split and controls

- Group whole modules. Union modules linked to the same paper or containing identical normalized target types. Normalize whitespace and local binder names, preserving constants. Also group the Probe series and Ternary series by prefix. Audit cross-group near duplicates and record exclusions before fitting. If grouping collapses the corpus, report it and redesign before examining scores.
- Assign groups in decreasing query count to the least populated of five folds, tie-breaking lexicographically then by fold number. Publish assignments before training. Use each fold once for evaluation. No features, centralities or normalization statistics may use hidden test proof edges. Restrict any training graph to training declarations. Earlier local statements in an evaluation module are available at prediction time.
- For every query, select one used and one alternative premise by the smallest SHA-256 of seed, target and candidate names within each pool. Fix the pairs across treatments. Pair construction uses historical labels. This is archive compression with a teacher that already possesses the proofs, not blind active acquisition.
- Compare uniform sampling without replacement, round-robin module coverage, decreasing training-graph reuse count of the target as a premise, and greedy growth of log determinant of I plus the sum of selected feature-difference outer products. Break ties by seeded hash. Keep centrality and geometric diversity as separate treatments.

## Training and scoring

Use a pairwise linear logistic ranker from zero. Eight candidate features are reciprocal source-order distance in the candidate list, token Jaccard, adjacent token-pair Jaccard, shared operator fraction, normalized type-length similarity, common identifier fraction, conclusion-token Jaccard and equal outer conclusion operator. Define tokenization, empty-set conventions and normalization in the frozen implementation before running. Omit declaration names, proof bodies and source IDs from lexical features. Score each candidate by the dot product. Optimize the mean logistic loss on positive-minus-alternative rows with L2 penalty 0.01 times squared norm.

At budgets of 8, 16, 32 and 64 distinct training queries per fold use one pair each, 100 full-batch gradient updates with learning rate 0.1, seeds 0 through 19. Drop an infeasible budget for every treatment. The matched quantities within each budget are training pairs, feature dimension, optimizer steps and row evaluations. Report selection cost and wall time separately. No claim of equal language-model tokens or equal total compute. Include nearest prior theorem and lexical similarity as untrained reference rules.

Primary endpoint is the paired difference in family-macro top-one citation hit rate between graph reuse and uniform sampling at budget 32. Score the full eligible candidate list, not the sampled pair. Also report reciprocal rank of the first used premise, denominators, per-family changes, dispersion over seeds, and group-resampled uncertainty with seeds averaged within family. Treat secondary comparisons as exploratory. Report null and negative outcomes. No repeated seeds count as new theorem families. If there are too few independent families report descriptive results only.

**Failure criterion.** If the graph arm fails to improve over uniform sampling, retain that outcome. A transfer gain would justify a separate proof-generation trial with equal supervised tokens, decoding budgets and Lean checks. It would not establish a minimum curriculum. An exact minimum requires an explicit learner, objective, admissible lessons and a matching lower bound.

## Related work

- L. Wei et al., [Riemann-8K](https://arxiv.org/abs/2612.32252). Verified proof demonstrations, including continuations and bridge tasks.
- K. Yang et al., [LeanDojo](https://arxiv.org/abs/2306.15626). Premise accessibility, retrieval and evaluation on novel premises.
- X. Zhu et al., [Enhancing Neural Theorem Proving via High-Quality Data Selection and Verifier Feedback](https://proceedings.mlr.press/v306/zhu26u.html). Data selection in an Isabelle setting.
- M. Dereziński, M. K. Warmuth and D. Hsu, [Leveraged volume sampling for linear regression](https://arxiv.org/abs/1802.06749). Related geometric sampling, with assumptions different from greedy selection for logistic ranking.

## Separate follow-up question from draft 2

The ranker study above is not a test of minimum LoRA rank. Distinguish three predictions before any future runs.

1. **Identification.** Count sufficient comparisons for a specified class of consistent premise preferences. Historical citations can violate the class assumptions.
2. **Interpolation.** For an untied frozen-feature output head, specify base and positive target probabilities on the same vocabulary. Record protected contexts. The Section 8 projection separates an irreducible error floor from the squared singular-value tail at each rank. This is an in-sample optimum in centered log space. Do not count it as a held-out prediction.
3. **Transfer.** A future study could compare teaching count, hidden dimension and residual spectrum as predictors of the smallest successful adapter on disjoint proof families. Compute predictors only on the permitted training partition. Fix layers, precision, total adapter parameters, decoding budget, acceptance threshold and allowed regression on older tasks before evaluation. Include a no-edit baseline. Report a failed rank search as unresolved. A successful adapter witnesses sufficiency only.

No model access, training or measurements are part of this draft revision.

## Proposed multilayer control from Section 9

For a future study, distinguish an exact constructed control from a model prediction. In the control keep the same batch, output changes, depth and entry limits while varying the partition of the hidden coordinates. Theorem 8 supplies both an error floor and a constructive edit at every rank budget. Optimization failures above that floor are not capacity lower bounds.

For a real language model, predeclare a mathematical capability, decoding budget, retained skills, editable matrices and rank allocations. Report the cost of any pretraining measurements separately from the fine-tuning budget. Use only training-side features to forecast the smallest sufficient cap. Compare residual singular values, activation dimension and a routing-sensitive predictor. Record whether the claimed routing structure is guaranteed under every permitted edit or is merely a heuristic. Do not substitute a mask rank for block sizes or infer the batch's answer from the evaluation split. Hold out whole theory families. No model measurements or runs have been made.
