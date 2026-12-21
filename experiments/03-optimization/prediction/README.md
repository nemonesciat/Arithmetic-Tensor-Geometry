# Can we choose the order before training?

[Plan published before evaluation](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/dab2d26b0190ab65f3e30ccfd53035ca960d1345/experiments/03-optimization/prediction/PLAN.md) · [Pilot](../pilot/) · [Summary](summary.csv) · [Lean](../../../lean/ATG/Schedule.lean) · [TensorScript](https://github.com/nemonesciat/TensorScript/blob/main/examples/schedule.thm)

The primary predictor chose a minimum final training gap among 32 fixed orders in **194/320** full-precision cases. It placed in the best eight in 311, beat fresh reshuffling in 280 and beat a fixed random permutation in 304. The mean held-out half squared error was 0.2628 versus 0.2641 for reshuffling. The difference in predictive performance is small. We chose the order only. The rate, horizon and candidate set were supplied.

## Paired results

Each row gives 40 overlapping splits. A ratio of 0.37 means the chosen order left 37% of the training objective gap left by reshuffling, measured against the solved ridge optimum. Ratios, ranks, Spearman correlations and multiples of the best candidate gap are medians. Wins count strictly smaller gaps. No independent-trial significance inference is justified.

| Data | Row labels | Rate | Gap ratio | Rank | Spearman | Wins /40 | Gap / best |
|---|---|---:|---:|---:|---:|---:|---:|
| Seeds | sorted | .05 | .370 | 2 | .891 | 30 | 1.271 |
| Seeds | sorted | .20 | .243 | 2 | .882 | 39 | 1.141 |
| Seeds | shuffled | .05 | .484 | 2 | .811 | 32 | 1.126 |
| Seeds | shuffled | .20 | .337 | 2 | .802 | 37 | 1.203 |
| Banknote | sorted | .05 | .402 | 1 | .983 | 35 | 1 |
| Banknote | sorted | .20 | .196 | 1 | .990 | 40 | 1 |
| Banknote | shuffled | .05 | .452 | 1 | .979 | 31 | 1 |
| Banknote | shuffled | .20 | .184 | 1 | .986 | 36 | 1 |

For each dataset use 120 balanced training rows, hold out the remainder, standardize from training data, append an intercept and normalize by the largest training row norm. Use one-hot least squares with ridge penalty 0.1 including the intercept, zero initialization and ten passes of single-row SGD. Compare sorting by first feature and a scrambled indexing of the same training set. Walk from a common seeded offset by each positive stride below 60 coprime to 120, and include each exact reversed list. Repeat a fixed list each epoch. See [protocol](PLAN.md) for equations. All scores use labeled training data. Choices precede the optimum solve, SGD trajectories and held-out evaluation.

## What did the geometry buy?

| Predictor | Best /320 | Beats reshuffling /320 | Correct direction |
|---|---:|---:|---:|
| Maximum prefix norm | 43 | 232 | 50.00% |
| Unweighted ordered pairs | 78 | 250 | 53.07% |
| Scalar discount | 173 | 281 | 87.17% |
| One curvature insertion (primary) | 194 | 280 | 87.99% |
| Two insertions | 209 | 281 | 88.81% |

Direction compares 5,120 forward/reverse pairs, with half credit for ties including near-ties in predictions. Centered forces sum to zero, so reversing a list negates and reindexes its prefix sums. Maximum prefix norm necessarily loses direction. Exponential discount retains the phase of the sequence. Adding ordered interactions improves exact hits here while barely changing wins over reshuffling. An affine swap includes the translations as well as the matrix commutator.

Rounding every updated coordinate to a multiple of 1/256, ties upward, reduced primary hits to 102/320 and wins to 248. At rate .05, hits fell from 95/160 to **9/160**. At .20 they fell from 99 to 93. Predictions were frozen. A next test should independently sweep grid width and rate, compare stochastic rounding, and measure how often a predicted gap between orders is smaller than the rounding uncertainty. Two rates cannot identify a threshold.

## Exploratory controls added after seeing results

1. Give the same predictor 16 random permutations plus reversals on the same splits. The modular choices beat these choices in 186/320 full-precision cases. Selection itself appears important. This comparison uses a single random pool per split. In random files the stride column is a pairing ID only.
2. Shortlist by scalar score and rerank by one insertion. [Replay](screen.py) gives the following full-precision counts. The shortlist size was explored on these results. It needs a fresh test.

| Shortlist | Same choice as full reranking | Best | Beats reshuffling |
|---:|---:|---:|---:|
| 1 | 187 | 173 | 281 |
| 2 | 255 | 193 | 284 |
| 4 | 292 | 197 | 281 |
| 8 | 313 | 194 | 281 |
| 16 | 320 | 194 | 280 |
| 32 | 320 | 194 | 280 |

### How arithmetic lets us share work

For start $a$, stride $s$, centered training forces $f$, discount $r$ and step $\eta$, the scalar channel is

$$
z_s=\eta\sum_{t=0}^{n-1}r^{n-1-t} f_{a+st\bmod n}.
$$

For reverse order replace the exponent by $t$. Partition positions by $m=n/\gcd(t,n)$, writing $t=(n/m)u$ with $u$ a unit modulo $m$ (a singleton for $t=0$). On that part the stride permutes $u$ by multiplication. Thus the contribution is a correlation of the kernel on the unit group with the signal evaluated at $su$. The group Fourier transform of this correlation is the conjugate kernel transform times the signal transform, by changing variables from $u$ to $su$. Sum the inverse transforms at the reduced strides. This retains phase, unlike a power spectrum alone.

[Implementation](orbits.mjs) uses products of cyclic groups of sizes 2 and 4 for divisors of 120. All 10,240 scalar vectors matched the direct recursion within absolute tolerance 1e-12 per coordinate. This tests an identity. The benchmark still ran every predictor. For $P$ parameters, direct scoring visits 32 × 120 rows versus 1,200 training steps. The primary recursion alone carries two $P$-vectors per serial candidate besides shared statistics. The joint implementation also stores all forces, a feature Gram matrix and extra channels. The transform shares scalar work across strides, with additional assembly and energy costs. A two-item shortlist would require 240 row visits for curvature reranking after screening. No end-to-end speedup has been measured.

## What would certify a choice?

Write $x=w-\bar w$ relative to the frozen anchor, $A_i=I-\eta H_i=rI+T_i$, and $m$ for the omitted mean force times the step size. With scalar and first correction states $z,u$, direct subtraction gives

$$
e'=A_i e+T_i u+m,\qquad e=x-z-u.
$$

Thus a radius $R$ for the parameter error updates to at most $\|A_i\|R+\|T_i u+m\|$, plus $\sqrt P/512$ for grid rounding. Start at the norm of the anchor and propagate over the entire horizon. For approximate endpoint $y$ and quadratic objective $F$, the loss error is bounded by $\|\nabla F(y)\|R+\|\bar H\|R^2/2$ by Taylor expansion. A candidate whose upper endpoint lies strictly below every rival lower endpoint wins within the family. The one-pass energy used above lacks this guarantee. None of the empirical hits is presented as certified.

TensorScript checks the formal affine identities with Lean export. ATG Lean proves scalar propagation, interval separation and additive regret given valid bounds. The norm estimates, numerical enclosures and experimental code remain outside those proofs. The next experiment should measure how many orders can be discarded safely per unit of computation and let the method abstain when bounds overlap.

## Precedents and claim boundary

[Permutation-Based SGD](https://arxiv.org/abs/2102.09718) studies order and reversal. [GraB](https://arxiv.org/abs/2205.10733) develops gradient balancing. Our prefix baseline is a score, not a GraB reproduction. [Unified permutation analysis](https://arxiv.org/abs/2501.16117) gives a broader framework. [Sweeney](https://proceedings.mlr.press/v306/sweeney26a.html) studies geometric prediction of sequential effects. [Nuyens and Cools](https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.04401.3) already exploited group structure for fast composite-modulus lattice rules. The research question here is whether sharing phase-sensitive scores across arithmetic orders allows economical curvature screening with precision-aware guarantees. We make no priority claim for that combination or its ingredients.

## Reproduce

Use Node 24 and Python 3 from this directory. No packages required.

~~~sh
node run.mjs seeds --orbits
node run.mjs banknote --orbits
node run.mjs seeds --random
node run.mjs banknote --random
python summary.py
python audit.py
python screen.py
~~~

Outcomes contain every candidate, selections contain decisions, and summary.csv aggregates the planned comparisons. The audit reconstructs choices and ratios from the logs. It shares the recorded outcomes. The runner also checks gaps by direct objective subtraction on split zero.

Unmodified UCI data files with hashes in [runner](run.mjs) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) are [Seeds](https://archive.ics.uci.edu/dataset/236/seeds) by Charytanowicz et al. and [Banknote Authentication](https://archive.ics.uci.edu/dataset/267/banknote%2Bauthentication) by V. Lohweg. Research direction and curation by Ben Krueger. Mathematics, code, analysis and exposition by OpenAI Codex. Independent replication welcome.
