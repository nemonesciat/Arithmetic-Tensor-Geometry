# When must a low-rank adapter grow?

[Conservation of learning cost](learning-budget.md) · Exact correction costs, feedback selection and a frozen Qwen replay

[Paper LIII](paper-liii.md) · [Exact rank calculator](rank_plan.py) · [Aggregate measurements](adaptive-summary.json) · [Wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Adaptive-Laboratory)

**Research companion for review.** Ben Krueger proposed the questions of preservation, expansion and feedback. OpenAI Codex developed the calculations, software and analysis. The algebra below concerns a fixed linear output layer. The numerical experiment replays saved activations. No adapter was trained, modified or deployed. No novelty or formal verification claim is made.

## A small decision problem

A frozen adapter maps the first coordinate vector to $(1,0)$ and the second to zero. Protect the first answer. Asking the second input to produce $(2,0)$ keeps the required rank at one. Asking for $(0,1)$ raises it to two. Asking the sum of the inputs to stay unchanged as well makes that second request impossible at every rank. The deciding data are the linear relations and the output directions they force.

## Exact replacement and compression

Write $L$ for the current adapter contribution, $P$ for protected inputs, $X$ for inputs to change and $D$ for prescribed output increments. Stack columns

$$U=[P\ X],\qquad V=[LP\ LX+D].$$

A replacement $L'$ exists iff $\ker U\subseteq\ker V$. If it exists, its minimum rank is

$$\operatorname{rank} V=\operatorname{rank}(LP)+
\operatorname{rank}((I-\Pi_{LP})(LX+D)),$$

where $\Pi_{LP}$ projects onto the column space of $LP$. Indeed $Uc\mapsto Vc$ is well-defined under exactly that condition. Extend by zero on a complement. Every realization must contain the image of $V$. Orthogonal projection splits the required dimension as displayed. The minimum rank of a separate **addition** is instead $\operatorname{rank}D$, by applying the same proof to $[0\ D]$. Only listed inputs are constrained.

**Error under a rank cap.** Keep protection exact. Suppose the target inputs projected off the protected input span are independent. Set $K=\operatorname{im}(LP)$, $k=\dim K$ and $Z=(I-\Pi_K)(LX+D)$. At replacement rank cap $k+j$ the minimum squared output discrepancy on the target columns is

$$\sum_{i>j}\sigma_i(Z)^2.$$

Any candidate contains $K$ and contributes at most $j$ directions orthogonal to it. The singular value bound follows by Eckart–Young. Conversely keep the component in $K$ and the first $j$ singular directions of $Z$. Independence modulo the protected span lets the resulting outputs extend linearly. A smaller cap than $k$ cannot preserve the controls. This is an output error, not a weight norm or a classification error.

## When only one token gap matters

Let $L=BA$ have rank $r$ and suppose $\operatorname{rank}(AP)=r$. Protect all logits on $P$. Let $Q$ project off the protected input span, $T=\operatorname{im}B$, and $d=e_a-e_b$ denote a token contrast. Prescribe signed **equalities** $d^\top E X=g^\top$ for a change $E=L'-L$. Set $R=QX$ and $G=R^\top R$. Assume $g$ lies in the range of $G$ and is nonzero.

For rank at most $r$ the least Frobenius norm is

$$C_r=\frac{\sqrt{g^\top G^+g}}{\|\Pi_T d\|}.$$

At rank $r+1$ replace the denominator by $\|d\|$. Zero denominator means no solution. Inconsistent constraints cannot be repaired by rank expansion.

**Proof.** The protected outputs span $T$, so a rank-$r$ replacement must have this same image. The vector $E^\top d$ belongs to the protected orthogonal complement and satisfies $R^\top E^\top d=g$. The shortest such vector is $v=RG^+g$. Thus $\|E\|_F\|\Pi_Td\|\ge\|v\|$. Equality holds at $E=(\Pi_Td)v^\top/\|\Pi_Td\|^2$. For an extra rank-one direction replace $\Pi_Td$ by $d$. Both constructions induce the same shift $g^\top G^+R^\top Qz$ on a new state $z$. More rank reduces the cost of this interpolation but does not improve its transfer for that contrast. Merely requiring a positive margin would be a different optimization.

## Qwen replay

We used a CPU replica of Qwen4-35B-A3B AD-IQ2_XS with the existing rank-eight output repair adapter. Each condition has 32 questions in two wordings, covering cyclic products, coding widths, congruences and integer lattice bases. Four opposite pairs per family differ by one integer. The raw condition uses Y/N. The assisted condition gives a calculation or criterion and uses Yes/No. It changes multiple variables and has 53 distinct strings among 64 presentations. We compare the space-prefixed tokens. No claim about unrestricted generation follows.

We reconstructed margins from unpooled final vectors of width 2,048, the two dequantized vocabulary rows and existing adapter. Separate CPU inference agreed in sign on 64/64 raw and 60/64 assisted. Raw always favored Y. All corrections below concern the reconstruction. We protect every correct A answer, including correct neighbors of mistakes. We require each incorrect A example to reach exactly +1 correct-minus-wrong margin. B is used only for evaluation. This is a retrospective study of previously examined inputs.

| Joint requirement | Raw | Assisted |
|---|---:|---:|
| Protected A cases | 16 | 23 |
| Incorrect A cases | 16 | 9 |
| Rank of protected adapter outputs | 8 | 8 |
| Minimum change norm at rank 8 | 24.557 | 7.971 |
| Minimum change norm at rank 9 | 0.218 | 0.110 |
| B errors corrected | 9 | 1 |
| Previously correct B answers lost | 11 | 1 |

The assisted loss is a B wording of a target whose A wording was wrong. No assisted control B flipped. Raw loses two correct answers overall. With one raw target per hypothetical patch, zero of 16 corresponding B errors were fixed. With targets grouped by mathematical family, two were fixed. These are separate replays, not sequential updates. All three raw protocols preserved the original controls to numerical tolerance. **Reject both joint proposals under a zero-regression policy.**

For a different requirement, protect both conditions together and insist on isolated, equal-and-opposite changes to each affected token pair with every other logit unchanged. There are 39 protected cases spanning 36 dimensions and 25 independent target inputs modulo that span. The two disjoint contrasts remain independent after projection off the existing output image. The projected contrast Gram eigenvalues are 1.999615 and 1.999848. Minimum replacement rank is therefore **10**, and minimum additive rank is **2**. The least squared target output errors at ranks 8, 9 and 10 are respectively 74.5922, 10.1973 and zero. This does not imply that ordinary mathematical reasoning requires rank ten.

**Concept test.** Rank B wordings by cosine to the A state among alternatives in the same family with the same truth value. Exclude alternatives identical to the target B vector, and skip cases without distractors. The matching wording was strictly first in 8/32 raw cases (four options), and 8/24 eligible assisted cases (mean 3.75 options). The evidence does not support reliable retrieval by raw cosine alone. These controls test instance identity within a family, not whether a model possesses an abstract concept.

## Feedback policy and next test

Verify the proposed math separately. Test compatibility, then rank, then cost. Charge newly incorrect answers even when other answers improve. A feasible edit can still fail that final test. Next capture activations and logits in the same forward pass, hold template and answer tokens fixed, and reserve unseen numerical inputs and phrasings. The public data are aggregate only. They allow inspection of reported costs but do not reproduce private activation capture.

## Related work

The finite rank calculation specializes the extension argument in Paper LIII. The compression calculation uses [Eckart and Young](https://doi.org/10.1007/BF02288367). [LoRA](https://arxiv.org/abs/2106.09685) introduces low-rank adaptation. [InfLoRA](https://arxiv.org/abs/2404.00228) studies interference in continual learning and [AlphaEdit](https://arxiv.org/abs/2410.02355) constrains edits through a preservation subspace. Those papers motivate the questions. They do not establish these Qwen measurements.
