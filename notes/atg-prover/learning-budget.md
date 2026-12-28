# What is conserved when a linear readout learns?

[Paper LIII](paper-liii.md) · [Adaptive Laboratory](adaptive-laboratory.md) · [Exact calculator](learning_budget.py) · [Aggregate replay](conservation.json) · [Reserve audit](reserve.json) · [Compression](elastic.json)

**Research note for review.** Ben Krueger proposed the question. OpenAI Codex developed the analysis and performed the offline replay. The projection identity is established mathematics. The experiments are exploratory. No training, deployed changes or priority claim.

## One invariant, two orders

Protect the logit gap on $(1,0)$ and increase it by two on $(1,1)$. The gap is the difference between the scores of two tokens. Measure cost as the squared Frobenius norm of a change to the final matrix.

| Order | First charge | Second charge | Total |
|---|---:|---:|---:|
| Protect first | 0 | 2 | 2 |
| Correct first | 1 | 1 | 2 |

The two orders end at the same minimum. In the second order, the cheapest initial correction changes an old answer. Restoring it while keeping the new constraint costs one more unit. Each charge measures the increase in minimum squared norm when adding a constraint. A repeated compatible constraint is free. A contradiction is infeasible.

Run `python learning_budget.py` for these two examples, a future-query bound and a contradiction. Rows represent states. The integer gap array specifies changes relative to the frozen readout. A zero protects that token gap.

## Exact statement

Use a real finite-dimensional inner product space of edits. Each lesson imposes a linear equality $\langle E,a_i\rangle=b_i$. To preserve an old response, use zero right hand side. Let $E_j$ be the least-norm edit satisfying the first $j$ lessons, starting at zero. Let $u_j$ be $a_j$ projected off the span of earlier normals and let $r_j=b_j-\langle E_{j-1},a_j\rangle$.

For compatible lessons,

$$\|E_n\|^2=\sum_{j:u_j\ne0}\frac{r_j^2}{\|u_j\|^2}.$$

**Proof.** The least-norm solution lies in the span of the constraint normals, since removing an orthogonal component preserves all measurements. A new step must be orthogonal to the old normals. Its inner product with $u_j$ must equal $r_j$. The shortest step is $r_j u_j/\|u_j\|^2$ by Cauchy–Schwarz. It is perpendicular to the previous solution. Apply Pythagoras and sum. If $u_j=0$, compatibility requires $r_j=0$. The feasible intersection and its least-norm point are independent of order.

For a token contrast $d=e_a-e_b$ and a hidden state $h$, the normal is $dh^\top$. For a common contrast this contributes the factor $\|d\|^2=2$ in the denominator of the calculator. Protecting an entire old output vector amounts to one equality per coordinate. In the unrestricted minimum with changes parallel to one contrast, preserving the old gap already leaves that entire vector unchanged.

**Conservation with a budget.** Let $B$ be a fixed squared norm budget and $C_j=\|E_j\|^2$. The remaining squared budget is $B-C_j$. The substantive constraint is geometric. Every feasible edit is $E_j+Z$ with $Z$ perpendicular to all current normals. Thus a future measurement with normal $a$ has the exact attainable interval

$$\langle E_j,a\rangle \ \pm\ \sqrt{B-C_j}\,\|\Pi_\perp a\|,$$

when $B\ge C_j$. Equality comes from moving along the projected normal. A new constraint can simultaneously consume budget and reduce the projected length. For a current post-edit gap $s$, reaching a tie costs an additional $s^2/\|\Pi_\perp a\|^2$ when the denominator is positive. A nonzero gap with zero projected length cannot be reversed. The interval concerns possible edits, not statistical confidence.

**Limits.** Squared norms depend on the metric, scaling and representation. Rescaling all hidden vectors by a positive factor divides the required squared cost by its square. An arbitrary sequence of gradient steps need not be orthogonal. With nested closed convex constraints, projection gives only $\|E_j\|^2\ge\|E_{j-1}\|^2+\|E_j-E_{j-1}\|^2$. For example, requiring a scalar first to be at least one and then at least two gives $4>1+1$. A rank cap need not be convex. The identity is not a general conservation law for knowledge, training time or energy.

## Prior art

The key identity occurs in [Wenzel, Santin and Haasdonk, equation (7)](https://arxiv.org/pdf/2105.07411#page=7) for greedy kernel interpolation. Here the kernel is the inner product of measurement normals. [Scharnhorst, Maddalena, Jiang and Jones](https://arxiv.org/abs/2104.09582) study tight norm-bounded prediction intervals in reproducing kernel Hilbert spaces. [Farajtabar et al.](https://arxiv.org/abs/1910.07104) protect old behavior by projecting gradients. [Gupta, Sajnani and Anumanchipalli](https://arxiv.org/abs/2403.14236) study preservation and memorization in model editing. [Fang et al.](https://arxiv.org/abs/2410.02355) use a preservation null space. The present application combines finite accounting, rank constraints and a controlled replay of answer changes.

## Five checks on frozen Qwen measurements

The [earlier experiment](adaptive-laboratory.md) recorded 32 items with two wordings A and B per condition. Each of four arithmetic families contributed four opposite pairs. Only previously stored vectors and reconstructed margins were used. Raw Y/N always preferred Y. Assisted Yes/No also received a calculation or criterion. It contains 53 distinct strings among 64 presentations. Reconstruction agreed with separate CPU decisions in 64/64 and 60/64 cases respectively. Treat all costs and counterfactual decisions below as conditional on that reconstruction. There are no new independent data. The calculator and aggregate results are public. Private activation arrays are excluded.

### 1. Do mathematical distinctions point the same way?

For each opposite pair subtract the negative example's vector from the positive example's vector in each wording. Compare those two differences by cosine. The raw condition gave positive alignment for 9/16 pairs, mean 0.0034. Assisted gave 14/16, mean 0.1135. Mean cosines in the four assisted families were 0.110, 0.035, 0.051 and 0.258. The sign-swap fractions in the data enumerate all 65,536 independent sign choices. They are descriptive references because templates repeat and label orientation is supplied. The comparison does not isolate the effect of evidence, identify a universal concept direction or demonstrate blind classification.

### 2. Can the adapter compress?

Pool the 25 wrong A answers and 39 protected A controls from both conditions. The controls saturate the eight existing output directions. The following are two distinct objectives.

| Allowed output directions | Minimum norm for required gaps | Minimum squared error for isolated full vectors at that rank |
|---|---:|---:|
| Existing eight | 26.577 | 74.592 |
| Eight plus one fixed direction | 0.356 feasible | 10.197 |
| Eight plus both contrast directions | 0.251 | 0 |

The middle entries need not describe the same model. The gap bound used the projected difference of the two contrast directions. Their sum gave 0.360. Neither is asserted optimal among all one-dimensional extensions. The vector column minimizes over all extensions using the singular-value calculation in the companion. For the gap column let $u_i$ be states residualized against protected inputs and $v_i$ the contrasts projected onto the allowed output span. The Gram matrix of the normals has entries $\langle u_i,u_j\rangle\langle v_i,v_j\rangle$. For required changes $b$ the squared cost is $b^\top G^+b$ under compatibility. A separate singular-value evaluation reproduced the previous compression curve.

### 3. Does protecting a decision cost less than protecting its score?

Within each condition require every A error to reach a signed gap of exactly +1. The remaining controls must retain a stated fraction of their old positive gap. Solve the resulting minimum-norm problem in the residual space by nonnegative dual least squares. Verify feasibility and complementary slackness. The table uses norms, not squared norms.

| Old A requirement | Raw norm | Raw correct B /32 | Assisted norm | Assisted correct B /32 |
|---|---:|---:|---:|---:|
| None | 0.0529 | 17 | 0.0451 | 21 |
| At least 1% | 0.1086 | 18 | 0.0606 | 22 |
| At least 50% | 0.1603 | 16 | 0.0770 | 24 |
| At least 100% | 0.2180 | 14 | 0.1026 | 24 |
| Exact | 0.2180 | 14 | 0.1098 | 29 |

Every positive floor retained all correct A decisions. Without a floor, 16 raw and six assisted controls flipped. B started at 16 and 29 correct. Even an unchanged total can hide one gain and one loss. A smaller update did not consistently transfer better.

### 4. Which feedback should we request?

Four folds each hold out one B pair per family. All A constraints are known. For each fold query four distinct remaining B prompts, excluding exact duplicates of test prompts. Protect a correct queried gap or require +1 for an error. The B results are totals across four different hypothetical edits. Only the original A-only calculation uses zero queries.

| Policy | Raw correct B /32 | Assisted correct B /32 |
|---|---:|---:|
| Zero feedback | 14 | 29 |
| Largest predicted disturbance | 14 | 29 |
| Greedy largest independent residual | 15 | 29 |
| Uniform, mean over 100 seeds | 15.94 | 29.12 |
| Cheapest reachable tie, exploratory | 16 | 28 |

The final policy recomputes the tie cost after each answer. Uniform scores ranged from 13 to 21 raw and 27 to 30 assisted. No reliable advantage appeared. The inquiry budget is matched across the four active strategies. Their resulting norms and computational overhead differ. The held-out B wordings have corresponding A versions already in the constraints. This is transfer across wording, not unseen arithmetic.

### 5. Does the accounting close?

For each condition use the original order, reverse, protect-first, correct-first and 100 seeded permutations of the A equalities. The maximum absolute discrepancy between the sequential sum and simultaneous squared cost was below $5\times10^{-16}$. The largest individual charge ranged from 8.0% to 16.8% of total raw cost and 13.2% to 41.0% assisted.

| Squared cost | Raw | Assisted |
|---|---:|---:|
| Correct errors only | 0.002798 | 0.002031 |
| Also protect correct outputs | 0.047543 | 0.012066 |
| Increment divided by protected total | 94.1% | 83.2% |

These percentages are the extra cost of imposing protection after correction. If protected zero changes are introduced first they carry no immediate charge. They are not a unique attribution of cost to individual examples.

**Exploratory reserve audit.** We checked the tie formula by adding each of the 64 B constraints separately and resolving. Maximum discrepancy was below $2.2\times10^{-15}$. With extra squared budget equal to 0.1% of the A minimum, 20 raw predictions could not change sign, including ten wrong ones. In assisted, 26 could not change, including two wrong ones. Geometric stability does not certify truth.

Requiring all B signed margins to reach at least 0.01 while preserving the A solution's constraints costs an additional 0.008350 squared units raw and 0.001397 assisted. Adding the costs of satisfying each B inequality separately gives only 0.002828 and 0.001052. Interacting requests are not additive when priced independently. The sequential equality identity instead reprices each request in the remaining geometry.

## Next discriminating experiment

Keep answer tokens and template fixed, capture activations and logits in one forward pass, and test unseen inputs. Randomize whether evidence is supplied. Compare a feedback rule targeting predicted **net** retained decisions with random selection at equal query and norm budgets. Record regressions even when accuracy increases.
