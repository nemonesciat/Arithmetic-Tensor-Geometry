# Applied arithmetic tensor geometry

[Eight-page illustrated guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/synthetic-arithmetic-cohomology/Synthetic-arithmetic-cohomology.pdf) · [Text and source](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/synthetic-arithmetic-cohomology/README.md) · [Cohomology as a compatibility test](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Cohomology-as-a-compatibility-test) · [Hearing zeros through arithmetic cohomology](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Hearing-zeros-through-arithmetic-cohomology)

[Synthetic arithmetic cohomology and strong BSD](synthetic-arithmetic-cohomology.md) · External case study for Volume III. Which measurements recover rank, which recover ratios and which fix an absolute scale?

[Volume III research](../visibility/volume-iii-research.md) · [Book outline](../../volume-iii/README.md) · [Wiki guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Applied-arithmetic-tensor-geometry)

**When does translating a problem into tensors buy a theorem?** A useful translation turns a disputed possibility into a specific transformation, proves a bound respected by the allowed maps, and transfers the answer back with the error terms intact. A numerical encoding alone does none of these things.

These teaching notes accompany the three parts of the research programme. They are separate from the numbered review drafts.

## Six lessons

| Start with | Calculation to reproduce | What remains to prove or import |
|---|---|---|
| [RH](number-theory.md#1-riemann-hypothesis--how-often-can-a-prime-count) | Price the collisions of four integers at each prime. | A zero would give a prime excess. A geometric tensor estimate makes the excess incompatible with a second rank gain. |
| [abc](number-theory.md#2-the-abc-inequality--who-knows-which-position-changed) | Read one changed slot with a dual basis. | Build the arithmetic transports and keep the overhead bounded while the decoded gain grows. |
| [BSD](number-theory.md#3-birch-and-swinnerton-dyer--recovering-independent-directions) | Force full rank using a second moment. | Obtain the moment estimate and recover rational points. The full function-field formula is a separate result. |
| [Sharing a label](triangle.md) | Prove a finite obstruction, construct an asymptotic rate and run [the support test](triangle.py). | The cited ATG theorem protects the bound under simultaneous real and divisibility errors. |
| [Paying for cancellation](cancellation.md) | Prove matching inverse square-root bounds for two-term approximation of W. | Do joint approximations of many copies change the rate? |
| [Designing sensors](sensors.md) | Select integer readings and measure the cost of noise. Run [the checks](sensors.py). | Elementary linear algebra suffices here. A proposed constrained design problem tests when joint operations help. |

## A limit we can prove

**Proposition.** Even on real two-dimensional legs, all continuous real-valued functions monotone under arbitrary local linear maps, taken together, cannot decide exact restriction.

**Proof.** Let $G=e_0^{\otimes3}+e_1^{\otimes3}$. Let $W$ be the sum of the three simple tensors with exactly one $e_1$ and two $e_0$ factors. For every nonzero real $t$,

$$
W_t=\frac{(e_0+t e_1)^{\otimes3}-e_0^{\otimes3}}{t}
$$

is a local image of $G$. Map the two summands to the displayed products, putting each scalar on the first leg. Thus every such monotone satisfies $F(W_t)\le F(G)$, and continuity gives $F(W)\le F(G)$.

But $W$ is no exact image. Its first-leg slices span the matrices

$$
\begin{pmatrix}b&a\\a&0\end{pmatrix}.
$$

Only the line $a=0$ has rank at most one. A two-term decomposition with two independent slices would span the same plane with two independent rank-one matrices, which is impossible. Every image of $G$ has at most two terms. This proves the proposition.

This is the classical [rank and border rank example](../../chapters/28-products.md), also discussed in [the entanglement literature](https://arxiv.org/abs/1310.3244). The conclusion concerns the chosen family of tests. Tensor rank itself is discontinuous and separates this pair. Restricting the scalars or bounding local coefficients changes the problem. In particular the divergent coefficients in the displayed construction are exactly what an arithmetic budget might detect.

## Arithmetic homotopy workshop

[Arithmetic homotopy and the cost of a proof](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Arithmetic-homotopy-and-the-cost-of-a-proof) asks when equal tensor maps can be rewritten into one another without losing an observable distinction. Run [path_cost.py](path_cost.py) with Python 3.9 or later and assertions enabled. It enumerates schedules for 36 small cases and prints a shortest seven-swap witness at modulus five. The general proof and the proposed TensorScript interface are on the wiki.

## Programme on applicability and limits

| Investigation | Deliverable | What would count against the proposed method? |
|---|---|---|
| Transfer from number theory | For each imported proof, identify the arithmetic construction, tensor, allowed maps, upper estimate, lower estimate and return implication. | A missing implication or a loss as large as the claimed gain. |
| Exact versus approximate transformations | Extend the [two-term estimate](cancellation.md) to rational height bounds and joint copies. | A competing bounded-cost construction, or proof that the proposed price misses it. |
| Finite versus asymptotic sharing | At each block size record wire cost, number of retained entries, memory and time. Compare against the two-wire method. | A lower asymptotic price that never saves the resource the user actually pays for at feasible sizes. |
| Mixed arithmetic and noise | Search small sensor sets under dropout and bounded integer coefficients. Publish optimal decoders or lower bounds. | A simpler gcd or linear optimization argument that already attains every bound. Retain it as the baseline. |
| New domains | Start with one restricted model of distributed arrays or polynomial interpolation. Compare against the best direct argument before adding tensor machinery. | Two instances have the same proposed tensor data but different answers. Find the lost distinction. |

**Rule for new applications.** Write down the original question, a reversible implication or the exact direction needed, the operations being priced, the error model, and a rival method. Give a small positive instance and a failure case. Publish negative results with their hypotheses. An obstruction to one class of monotones does not prove that a whole subject is inaccessible to every future tensor method.

## Reproduce the finite examples

From this directory run `python triangle.py` and `python sensors.py` with Python 3.9 or later and assertions enabled. No third-party dependencies are needed. These checks concern the examples only. External statements and independent verification reports are linked in [the source register](number-theory.md#source-and-verification-register).
