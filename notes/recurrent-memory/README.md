# Stabilizers of successful computation

*Arithmetic Tensor Geometry · Experimental note.* Direction and curation by Ben Krueger. Mathematical development and experiments by OpenAI Codex.

[Wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Stabilizers-of-successful-computation) · [Adaptive Laboratory](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Adaptive-Laboratory)

[Follow-up experiment: token margins and the boundary of a trace fibre](margins.md)

## 1. What is preserved?

Consider a calculation whose answer consists of two numbers. For example, the instruction to add 129 and 4 and double the sum gives 133, 266. Compare that trace with 141, 282. The equation between the two reported values survived. The first operation failed. An observation that checks only the doubling identifies these two traces.

Fix the other parts of a decoding configuration, denoted by $c$, including the token history, remaining cache, grammar and deterministic tie rule. Let $V$ be the real coordinate space of the recurrent matrices. In an idealized total model let $F_c:V\to Y$ return the complete greedy trace. For the actual run we only claim observations at valid evaluated states. Write

$$
S_c(x)=\{v:F_c(x+v)=F_c(x)\},\qquad
H_c=\bigcap_{x\in V}S_c(x).
$$

**Proposition 1.** The translation stabilizer $H_c$ is a subgroup of $(V,+)$. The set $S_c(x)$ is a translate of one observation fibre. It need not be a subgroup. A coarser observation enlarges both sets, with equality allowed.

**Proof.** Zero is a period. If $u,v$ are periods, applying the two equalities at $x+u$ and $x$ gives $F_c(x+u+v)=F_c(x)$. Applying the equality for $u$ at $x-u$ gives the inverse. At a single point,

$$
S_c(x)=F_c^{-1}(F_c(x))-x.
$$

For $F(t)=\mathbf 1_{t\ge 0}$ at $x=1$, the set is $[-1,\infty)$. Two shifts of $-3/4$ each preserve the original value but their sum does not. Finally, equality of two traces implies equality after applying any map to the traces. This proves the inclusions. $\square$

The local sets satisfy a useful composition rule. If $u\in S_c(x)$, then $S_c(x+u)=S_c(x)-u$. Consequently a second translation must be tested at the new state. For a state-dependent second correction its displacement must also be recomputed there. In the language of [Volume II, Chapter 29](../../volume-ii/chapters/29-orbits.md), the translation action on functions has a genuine stabilizer. A decoded value at one state need not carry an induced action.

For a unique correct trace, a displacement of a successful state is safe precisely when it belongs to this local set. At an unsuccessful state, membership preserves the error. A repair must reach the fibre of the target trace. This distinction is essential when estimating a decision rule.

## 2. A criterion from greedy decoding

Suppose the original trace is $y_1,\ldots,y_T$. At step $j$ evaluate all candidate scores with the original prefix $y_{<j}$ supplied. Write $m_{j,b}(v)$ for the score of $y_j$ minus the score of a permitted competitor $b$ at initial state $x+v$.

**Proposition 2.** A displacement preserves the trace if and only if every such margin is nonnegative, with strict inequality where the tie rule favors the competitor. If these prefix-conditioned margins are affine on a convex region, the preserving set restricted to that region is convex.

**Proof.** At the first token these comparisons characterize the greedy choice. Once the first $j-1$ choices agree, the supplied prefix is the actual prefix and the comparisons characterize the next choice. Induction gives sufficiency. Agreement at every step gives necessity. Under the affine hypothesis the conditions are open or closed half-spaces, so intersection with the region preserves convexity. $\square$

In particular, if the margins are strictly positive at zero and their changes are bounded by $L_{j,b}\lVert v\rVert$ on a ball, every smaller radius than the least positive-ratio bound $m_{j,b}(0)/L_{j,b}$ suffices within that ball. Zero Lipschitz constants impose no restriction. We did not measure uniform bounds or assume affine margins for the model. On a line through zero, loss followed by recovery of the **same trace** rules out an interval of preservation containing both observed successes. A finite set of agreeing samples cannot certify the intervening continuum.

## 3. A fixed formulation

All sixty prompts had the same wording. Only the two positive integer operands changed.

> Add {a} and {b}. Then double the result. Give the intermediate result followed by the final result, separated by a comma without spaces.

The first operand was a distinct integer between 101 and 191. The second ranged from 3 through 8, with five instances of each in each half. These bounds keep the sum and its double at three digits. All unordered operand pairs were excluded from the preceding calibration and experimental panels. The first thirty examples were designated for estimation and the last thirty for evaluation. They share a formulation, not a common token history. The subscript $c$ therefore varies across examples.

The local model was a frozen Qwen4-35B-A3B IQ2_XS with its existing Repair-LoRA in the b13710 CPU runtime. No model parameters changed. Thinking was disabled. From a snapshot just before the last template token, each branch restored the recipient state, edited only the recurrent matrices, consumed that token and decoded greedily under a three-digit, comma, three-digit grammar. The grammar supplied no correct digit. Branch order was shuffled. Six unmodified replays checked deterministic restoration.

### The sampled direction

The state has 30 recurrent layers with 32 matrices of size 128 by 128 in each. Previous calibration used four other operand pairs, both operand orientations and both orders of addition and multiplication. For each of the resulting sixteen cases a symbolic assignment and a prose prompt gave a displacement, symbolic minus prose. Stack these displacements as the columns of $D$. Write $k$ for the mean displacement truncated separately to four singular terms per head.

Let $F$ sample matrix entries with row index 3 modulo 8 and column index 5 modulo 8, numbered from zero. Let $Z$ have as rows the sixteen original calibration features $Fx$ centered at their mean $\mu$. The earlier predictor used

$$
w(x)=\tfrac1{16}\mathbf1+
(ZZ^T+\lambda I)^{-1}Z(Fx-\mu),\qquad
\lambda=0.1\operatorname{tr}(ZZ^T)/16.
$$

The experiment follows the line $x+t d(x)$, where $d(x)=Dw(x)+k$. At unit scale this applies the predicted displacement followed by the fixed compact edit. The direction is frozen at the original state for all five samples. Doubling the scale does not iterate the state-dependent predictor. No paired symbolic test input enters the intervention.

### Prediction before decoding

The prespecified primary question concerns only originally correct traces. Does the original state rank the cases damaged at unit scale above the cases retained? On successful estimation cases we regress the binary damage indicator on the centered grid features with an intercept. The ridge penalty is one quarter of the mean diagonal of the centered sample Gram matrix. Held-out AUC is the proportion of damaged–retained pairs ordered correctly, with half credit for ties. A constant predictor has AUC one half when both classes occur. A single class makes this comparison undefined.

Secondary readouts use the sixteen weights or the sixty layerwise cosines and relative lengths of the displacement with respect to the original matrices. The latter features are standardized on the estimation subset. Carry in the units column and the second operand provide elementary comparisons. Conditional damage ranking is not a decision rule, since the original correctness label is unavailable at inference time.

A separate policy fits the same grid regression on **all** thirty estimation cases. At half and unit scale the target is 1 for a repair, −3 for spoiling a success and zero otherwise. The policy takes the larger estimated value when it exceeds 0.15, choosing the smaller scale on a tie. Otherwise it abstains. Neither outcomes nor generated tokens enter the policy at evaluation time.
## 4. The primary comparison

The template had 54 tokens in every case, including the final token. The six replays matched. Scale zero denotes the untouched state. Negative scale reverses the displacement. Each count requires both reported numbers.

| Scale or rule | Estimation correct / 30 | Evaluation correct / 30 | Evaluation repairs / 13 | Evaluation losses / 17 | Evaluation traces unchanged / 30 |
|---|---:|---:|---:|---:|---:|
| −0.5 | 1 | 3 | 0 | 14 | 10 |
| 0 | 12 | 17 | 0 | 0 | 30 |
| 0.5 | 24 | 22 | 5 | 0 | 21 |
| 1 | 24 | 27 | 10 | 0 | 17 |
| 2 | 0 | 0 | 0 | 17 | 0 |
| Learned rule | — | 23 | 6 | 0 | 20 |

All seventeen originally correct evaluation answers were actually edited by the learned rule. It chose half strength sixteen times and unit strength fourteen times across the thirty examples. All five failures rescued at half strength were also rescued at unit strength. A rule choosing perfectly among these two strengths and abstention after observing the answers could therefore do no better on this panel than applying the unit edit throughout.

There were no damaged unit-strength successes in either half. The damage regression on the twelve successful estimation cases has a constant zero target. All seventeen successful evaluation cases were retained, so the primary AUC is undefined. It cannot be reported as perfect prediction. The same distinction applies at double strength, where all originally successful cases were damaged.

This sharp change with scale is a measurement on one formulation. It does not give a guarantee even for other instances of that formulation. A preceding panel contained a failure of preservation at unit strength.

## 5. Intermediate strengths

After the first thirty examples showed no damage at unit strength and complete damage at double strength, we added a secondary comparison at 1.25, 1.50 and 1.75. This choice preceded inspection of the evaluation outcomes. The same sixty prefixes were regenerated and checked by hash. This is a repeated measurement of the same examples. The interpolation study is exploratory.

The secondary target on each originally correct case is the fraction of these three samples that spoiled the answer. The score is the mean of the three fitted damage scores. Among pairs of successful evaluation cases with unequal targets, concordance counts the fraction ordered correctly, with half credit for predicted ties. The pairs share cases and are not independent observations.




| Scale | Evaluation correct | Repaired / 13 | Spoiled / 17 | Unchanged / 30 |
|---|---:|---:|---:|---:|
| 1.25 | 21 | 6 | 2 | 15 |
| 1.50 | 14 | 3 | 6 | 12 |
| 1.75 | 2 | 1 | 16 | 2 |

**A return to the original trace.** In one estimation case the answer was correct at scales 0, 0.5 and 1, wrong at 1.25, correct at 1.5, then wrong at 1.75 and 2. Thus the sampled preserving scales are inconsistent with the intersection of a single real interval and the sample grid. This conclusion concerns the implemented computation, including rounding. It does not identify a source of nonlinearity or establish a topological statement about exact real-valued model dynamics. Two evaluation traces also returned after a change, both to an originally incorrect answer.

### Susceptibility across strengths

| Original information | Concordance on 84 comparable pairs |
|---|---:|
| Sampled state entries, designated secondary score | 56 / 84 |
| Sixteen calibration weights | 62 / 84 |
| Layerwise angles and relative lengths | 42 / 84 |
| Units carry | 47.0% |
| Second operand | 61.9% |

The two elementary comparisons count ties at half credit. In an exploratory restriction to the sixteen comparable pairs with equal second operand, the weight score ordered thirteen correctly. These comparisons involve only seventeen successful evaluation originals. They do not establish stable superiority of one feature representation.

A different question is whether the model can identify a dangerous edit **at a specified strength**. At 1.5 the state grid ordered 36 of 66 damaged–retained pairs correctly, the calibration weights 20 of 66. At 1.75 the grid ordered 14 of 16 correctly, all comparisons involving the same single retained success. This is insufficient evidence for a reliable individual safety test.

The strongest result is the difference between scales on one fixed formulation. The secondary measurements suggest that susceptibility averaged over strengths is partly visible in the original state. They also show that such a ranking need not select a better action. The next test should freeze a particular intermediate strength and assess its risk predictor on fresh examples with both outcomes represented. No tested rule supplies a safety certificate or has been deployed.

## 6. Evidence and checks

The propositions are elementary arguments under the stated hypotheses. The measurements come from one frozen model and a constructed arithmetic panel. They are neither a generalization guarantee nor a formal verification of model behavior.

[Empirical CSV](results.csv) · [Scale diagram](preservation.svg) · [Audit](audit.py) · [Estimator](estimator.py)

![Preservation by edit strength](preservation.svg)

1. Run `python audit.py` and `python plot.py` next to the empirical CSV with Python 3.10 or later. These scripts reproduce the reported counts, rankings and scale diagram using the standard library. The CSV stores outcome codes and scalar measurements. The raw model states, generated strings and runtime logs remain local.
2. C denotes a correct trace, E the original erroneous trace, and D a different erroneous trace. The columns back, native, half, unit, q5, q6, q7 and double correspond to scales −0.5, 0, 0.5, 1, 1.25, 1.5, 1.75 and 2. The diagram numbers cases from one and the CSV indexes them from zero. The choice column records the action of the frozen policy. Damage scores are given for the initially successful evaluation cases. The risk columns average predictions across the three intermediate strengths. A larger score predicts greater susceptibility.
3. [estimator.py](estimator.py) gives the NumPy regression and policy with a caller-supplied feature matrix and training labels. Running the estimator requires the original features or an independent replay. Recomputing aggregate outcomes from the CSV does not authenticate the underlying model execution.
4. For a separate synthetic illustration, copy [example.py](example.py), [audit.py](audit.py) and [plot.py](plot.py) into an empty directory. The example creates a synthetic CSV and refuses to overwrite the empirical one.
