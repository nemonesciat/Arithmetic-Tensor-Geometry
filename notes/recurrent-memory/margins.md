# Token margins and the boundary of a trace fibre

*Arithmetic Tensor Geometry · Experimental note.* Direction and curation by Ben Krueger. Mathematics, implementation and analysis by OpenAI Codex.

[Stabilizers of successful computation](README.md) · [Empirical margins](margins.csv) · [Score audit](audit_margins.py)

## 1. The geometry of a fixed trace

Fix the decoding configuration, including the history outside the recurrent matrices, and write $F(x)$ for the complete greedy output. The local set $S(x)$ consists of displacements that preserve $F(x)$. At a successful calculation with a unique target trace, leaving this set spoils the answer. At a failed calculation, a repair must leave it.

Let $y=F(x)$. Supply the reference prefix $y_{<j}$ when evaluating step $j$ at the displaced state $x+v$. Let $g_{jb}(v)$ be the score of $y_j$ less that of an allowed rival $b$. The smallest digit lead and the smallest trace lead are

$$
m_j(v)=\min_{b\ne y_j}g_{jb}(v),\qquad M(v)=\min_j m_j(v).
$$

A step with no alternative is omitted. The scores may be logits or log probabilities with the same normalization. A positive trace lead implies preservation, and a negative one implies departure. At zero, the tie rule matters. This follows by induction on the prefix, as in the [preceding note](README.md). Evaluating later margins on a freely diverging prefix would answer a different question.

**Boundary criterion.** For a finite set of continuous margins every boundary point of $S(x)$ has $M(v)=0$. Indeed the regions of strictly positive and strictly negative minimum are open and lie respectively inside and outside the fibre. The converse need not hold. A margin can touch zero without changing sign and the tie may preserve the trace.

If a unique pair attains zero at a boundary point, its margin is continuously differentiable nearby and its gradient there is nonzero, the boundary locally lies on the smooth hypersurface defined by that margin. All other constraints remain strict nearby, so this hypersurface is precisely the local boundary. Its normal is the gradient of the active margin. A simultaneous tie can leave several active constraints.

For affine margins $g_i(v)=a_i+\langle n_i,v\rangle$ with $a_i>0$, the supremal radius of an open Euclidean ball centered at zero contained in the fibre is

$$
r=\min_{n_i\ne 0}a_i/\lVert n_i\rVert.
$$

Cauchy–Schwarz gives containment at every smaller radius. A displacement just beyond the minimizing hyperplane along its negative normal proves the reverse inequality. Along a prescribed ray $v=t d$ the first limiting scale is instead the minimum of $a_i/(-\langle n_i,d\rangle)$ over decreasing margins. Empty minima are infinite. The smallest initial lead need not be the first to vanish.

## 2. Extrapolation and its limitations

For each prompt we freeze the previously defined correction direction $d(x)$ at the original state. Along this ray write $m_j(t)$ for the reference token's lead. With a probe at $h=1.25$ and target $T=1.50$, the forecast is

$$
\widehat m_j(T)=1.2m_j(h)-0.2m_j(0),\qquad
\widehat M=\min_j\widehat m_j(T).
$$

Predict departure if the forecast is nonpositive. The strongest competitor may change between the two measurements.

**Proposition.** When each rival-specific margin is affine along the ray, $m_j(T)\le\widehat m_j(T)$. Indeed the minimum of affine functions is concave. Apply concavity at $h=(1-h/T)0+(h/T)T$ and rearrange. Thus a strictly negative forecast witnesses a departure under this assumption. A positive forecast cannot certify preservation. For example the two affine leads 1 and $6.55-4.4t$ have minimum 1 at both 0 and 1.25, yet the second lead is negative at 1.50.

If instead every rival-specific margin has second derivative bounded in absolute value by $B$ on $[0,T]$, extrapolating each rival separately incurs absolute error at most $BT(T-h)/2$. For one margin subtract its secant and a multiple of $t(t-h)$ chosen to make the remainder vanish at $T$. Two applications of Rolle's theorem identify that multiple as half the second derivative at an intermediate point. Taking minima preserves a uniform error bound. At the present scales the allowance is $0.1875B$. A positive lower bound after this subtraction would be a sufficient condition. The empirical forecast extrapolates the minimum directly and has no measured uniform curvature bound. The experiment supplies neither that certificate nor a reconstruction of the full boundary.

## 3. Fixed-strength experiment

The previous experiment motivated the choice of 1.50. The forty-eight unordered operand pairs are disjoint from the preceding panels. Each smaller operand from 3 through 8 occurs eight times. The larger operand ranges from 101 to 191 without repetition within this panel. Only the operands change in the following sentence.

> Add {a} and {b}. Then double the result. Give the intermediate result followed by the final result, separated by a comma without spaces.

All runs used the same frozen Qwen4-35B-A3B IQ2_XS with Repair-LoRA on the b13710 CPU runtime, thinking disabled. The [earlier calibration](README.md) supplied the predicted displacement plus the rank-four translation. The probe and target independently restore the original state before the last template token. Each output has two three-digit fields. At leading positions zero is excluded. The comma is compulsory.

The original trace is decoded greedily. At the probe a grammar forces that exact trace while pre-sampling scores measure its lead over the best other admissible digit at each position. Thus a forced digit may have a negative lead. Scores for the target run are excluded from the forecast. The target is decoded independently with the original digit grammar. Predicting preservation therefore requires an original decode and a probe, though no known answer or successful counterpart.

The primary analysis is confined to originally correct traces. AUC counts how often a damaged case has a smaller forecast lead than a retained case, giving half credit for a tie. The comparisons use the original minimum alone and the probe minimum alone. The zero cutoff and scales were fixed before the panel. No regression was fitted. A second analysis includes erroneous originals and asks whether the output string changes at all.

## 4. Does a successful answer survive?

Eighteen of the forty-eight unedited traces were correct. At scale 1.50, nine of these survived and nine were spoiled. Nine of the thirty original failures were repaired. The total number correct was therefore unchanged even though the successful examples differed.

| Information used to rank departure | Originally correct, 81 pairs | All traces, 380 pairs |
|---|---:|---:|
| Minimum original lead | 58 / 81 | 262 / 380 |
| Minimum probe lead | 43 / 81 | 319 / 380 |
| Extrapolated lead | 46 / 81 | 321 / 380 |

The columns measure different events. Among originally correct traces, a change of string is a loss. Across the entire panel, a changed string may instead be a repair or a different error. The 81 comparisons involve only eighteen examples, each used repeatedly.

![Forecast lead and observed outcome on successful originals](leads.svg)

At the fixed zero cutoff the probe and the forecast made identical decisions on all forty-eight cases. The forecast detected three of nine losses, missed six, and raised two false alarms among nine retained successes. All three detected losses had the first differing digit at the forecast location. Five of the nine losses first diverged at the first digit of the doubled value, three at the last digit of the sum and one at the middle digit of the sum.

The median original minimum lead was 0.948 for retained traces and 0.327 for damaged traces, in natural log units. The original score ordered more pairs correctly than the extrapolation did. No threshold on that original score was selected from this panel. All original margins were positive by construction apart from possible ties, so a zero cutoff on them would predict universal preservation.

A policy that edited only when the forecast lead was positive would have edited fourteen cases, spoiled six successes and repaired no failures. All nine repairs were in the group predicted to change. Forecasting preservation and choosing useful repairs are distinct tasks.

### Measurement checks

The original and probe measurements use pre-sampling scores. At every scored position the recorded top 64 contained the reference digit and a strongest legal rival. Restriction to legal digits is performed after reading the scores. The comma carries no independent choice. Six repeated pairs with score collection switched off produced identical original and edited traces. The strongest rival changed between the original and probe states in 146 of the 288 digit comparisons. This count concerns the reference prefix and does not by itself explain forecast errors.
## 5. A second section through the boundary

After scoring the primary forecast, we replayed the eighteen originally correct traces. At each of five scales we forced the reference prefix and measured every legal rival. The original and probe minima agreed exactly with the primary measurements at every position. At 1.50 the first negative position agreed with the first actual change in the independent greedy run, including the nine cases with no change.

![Sampled sections through the trace fibre](sections.svg)

Among the nine successes retained at 1.50, cases 7, 8, 21 and 30 each had a negative minimum at an earlier positive scale. In case 21 the minimum was +2.527 at 1, −2.462 at 1.25, −1.073 at 1.375 and +0.280 at 1.50. Thus the sampled preserving strengths are inconsistent with a single interval along that ray. For case 4 the lead was +1.827 at 1.375 yet −2.656 at 1.50. These are finite observations in the implemented runtime. Connecting the dots cannot locate an exact continuous boundary.

**A quantitative obstruction to the affine model.** In case 21 the primary forecast was −3.056 but the observed endpoint lead was +0.280. Under the affine hypothesis the observed lead could not exceed the forecast. Switching rivals alone cannot explain this violation. In fact, choose a rival attaining the probe minimum. Its original lead is at least the original minimum, so its individual linear forecast is at most the envelope forecast. Its true endpoint lead is at least the endpoint minimum. Using the unrounded measurements, the discrepancy is therefore at least 3.335. Any twice differentiable rival-margin model interpolating those values exactly with a uniform absolute second derivative bound must have $B\ge 3.335/0.1875>17.78$ in these scale units. This is a necessary condition on a smooth interpolant. No differentiability of quantized decoding is presumed.

### Does tracking each rival suffice?

| Measurement or extrapolation | Correctly ordered / 81 | Detected losses / 9 | False alarms / 9 |
|---|---:|---:|---:|
| Original minimum at 0 | 58 | 0 | 0 |
| Per-position leads from 0 and 1.25 | 46 | 3 | 2 |
| Separate rivals from 0 and 1.25 | 49 | 3 | 2 |
| Minimum at 1.375 | 51 | 4 | 3 |
| Per-position leads from 1.25 and 1.375 | 52 | 6 | 3 |
| Separate rivals from 1.25 and 1.375 | 53 | 6 | 4 |

The shorter extrapolation detected more losses at the cost of more false alarms and an additional probe. The observations are exploratory, on the same eighteen traces. The best ranking here required only the unedited margins. None of the zero-cutoff forecasts certified safe intervention.

The practical distinction is between a test of **membership** and a **forecast**. Supplying the original prefix at the target state and checking every lead tests membership exactly in the absence of ties, at the cost of evaluating the target. Predicting it from cheaper observations remains unresolved. A useful next comparison would be a fixed original-margin threshold tested on independent successful traces, with a separate account of the repairs forgone by abstention.

## 6. Reproduction

- [margins.csv](margins.csv) records the 48 cases by zero-based ID. Columns u1 through u6 and v1 through v6 are the six reference leads at scales 0 and 1.25 in reading order, excluding the comma. The first changed digit is numbered 1 through 6, with 0 for no change. The switches column counts positions with a different closest rival at the probe.
- [slices.csv](slices.csv) records the exploratory replay. Columns m0 through m150 are the measured minimum leads. Wide and rival use 0 and 1.25. Near is the last probe at 1.375. Short and local use 1.25 and 1.375, extrapolating per position and per rival respectively. Target measurements are for scoring only.
- Run [audit_margins.py](audit_margins.py) and [audit_slices.py](audit_slices.py) with Python 3.10 or later next to the two CSVs. [leads.py](leads.py) and [sections.py](sections.py) draw the figures. The standard-library code reproduces rankings and decisions from recorded measurements. It does not reproduce the model run. The raw snapshots, model files and full score logs remain private.
