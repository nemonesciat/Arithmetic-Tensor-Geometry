# LXXXI-B · Forecasting discoveries from partial observations

[Eight-page review draft](paper-lxxxi-b.pdf) · [Source](paper-lxxxi-b.typ) · [Volume III](../../volume-iii/Discovery-forecast.md) · [Lean](../../lean/ATG/DiscoveryForecast.lean)

Ben Krueger proposed the research question and directed the investigation. OpenAI Codex developed the mathematics, proofs, software and exposition. LXXXI is already assigned to the quartic form. This companion continues LXXX-B.

## Predictive scope

Given the first a digits of a linear measurement matrix over Z/p^h and the nested spans of affordable observations, predict the extra priced directions appearing beyond the last visible layer. The upper envelope assumes all lifts are admissible. The mean assumes independent uniform missing coefficient digits. Neither requires scalar answers. The bonus, total evidence and remaining cost of exact recovery have different objectives. Distinct instruments with identical prefixes may differ at higher precision. Truly duplicated probes have tied coefficients and require a different prior.

## Reproduction and proof ledger

Run with Python 3.10+ and assertions enabled from this directory.

- `python -I check.py` checks 10,769 lifts across eleven designs and a three-way example. Columns give modulus, visible digits, coefficient rows, count, minimum, mean and maximum. Enumeration of spans and a separate Gaussian-binomial forecast agree exactly.
- `python -I weights.py` checks the generalized criterion across 25,766 insertions and 72 isolated patterns, including unequal alphabets. Columns give alphabet sizes, patterns, insertions and distinct weights.
- From lean run `lake build ATG.DiscoveryForecast`. In ATG.DiscoveryForecast, envelope and saturates take threshold bounds or equalities as inputs. indistinguishable proves the abstract obstruction to factoring through a summary. charge and witness check scalar implications for the review note. No Lean proof of the module classification, probability law, or complete pattern reduction is claimed.

## Referee packet

[Sharp weights and pooling, four pages](sharp-weights-review.pdf) · [Source](sharp-weights-review.typ)

The priority search used maximal uncovered patterns, minimal forbidden tuples, incremental transversals, strict weighting under insertions, torsion codes, filtered modular lattices, and defects of subspace intersection. The packet separates established objects and updates from the candidate sharp statements. Search coverage is selective. Repository records are evidence of the local sequence of drafts only.

- [LXXIX-B weighting argument](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/66006aade789578b4aafd417e6be2b8b070be53c/notes/compatibility-holes/paper-lxxix-b.typ) (Theorem 3). Git blob c2df4118724ff6a96d49f19f917c46a32d10d579. The new note permits individual pattern weights and unequal alphabets.
- [LXXX-B Theorem 4](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/60b1302e021fb4ba327ec75960f2480c662c5fbf/notes/knowledge-value/paper-lxxx-b.typ). Git blob 3e6fb77485d5f518cd6bdc5a56ad9c3f30238942. Review both endpoints, signed cancellation across layers and the admissible price flags.

Suggested review question — Can either exact optimum be derived immediately from a published theorem? Please identify the hypotheses, the translation of variables and any step still needed. No external submission or peer review is implied.
