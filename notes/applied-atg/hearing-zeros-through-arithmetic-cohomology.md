# Hearing zeros through arithmetic cohomology

[Synthetic arithmetic cohomology](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Synthetic-arithmetic-cohomology) · [Illustrated PDF](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/synthetic-arithmetic-cohomology/Synthetic-arithmetic-cohomology.pdf)

How can a single real number encode many frequencies? It takes a **family** of numbers, each obtained from a controlled change of the same test. This article expands page 4 of the guide.

## Where the measurement comes from

On a product of two curves of genus $g$, requiring a zero along the diagonal rather than along two separate fibers of the same bidegree changes the Euler characteristic by $-g$. [Part I](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L390-L518) replaces the diagonal by a smooth nonnegative compactly supported profile $p(t)$ of vanishing at $t_1-t_2=t$. Write $P(s)=\int_{\mathbb R}p(t)e^{st}\,dt$. In its zeta specialization the manuscript gives

$$
\chi=(a-P(0))(b-P(1))-\tfrac12\sum_\rho |P(\rho)|^2.
$$

Here $a,b$ are pole allowances at infinity. The two adjustments differ by the weight $e^t$ because the axes use different units of vanishing along a translate. The sum counts nontrivial zeros with multiplicity.

Choose $a=P(0)$. The product vanishes algebraically. A **separate result** forces the degrees zero and two to vanish, so $\ell H^1=-\chi$. Without that result we would only know an alternating sum.

## Why a translation reveals frequency

Take $p_u(t)=p(t)+e^{-u/2}p(t-u)$ and readjust $a$ for every $u$. Substitution gives $P_u(s)=P(s)(1+e^{u(s-1/2)})$. At $\rho=1/2+i\gamma$ the contribution of that zero becomes

$$
\tfrac12 |P_u(\rho)|^2=|P(\rho)|^2(1+\cos(u\gamma)).
$$

The source uses the Riemann hypothesis here. Without the critical-line input the shifted term also has amplitude $e^{u(\Re\rho-1/2)}$. The cosine calculation cannot establish its own premise.

## What a finite observer can miss

Consider the teaching signal $F(u)=4(1+\cos 2u)+9(1+\cos 5u)$. These frequencies are illustrative, not purported zeta ordinates. The mean on a full period is 13. Integrating $F(u)\cos(2u)$ from zero to $2\pi$ and dividing by $\pi$ gives 4 by orthogonality. The corresponding test at 5 gives 9.

Now observe only at $u=2\pi j/7$ with integer $j$. Since $5=7-2$, the cosines agree at every sample. The data are exactly those of one wave of weight 13 at frequency 2. Taking more samples on this same grid never separates them. One new sample at $u=\pi$ yields 8 for the original signal and 26 for the alternative.

This calculation shows a limitation of a fixed sampling scheme. The manuscript varies tests and translates. A zero invisible to one profile has $P(\rho)=0$. Conjugate ordinates share a cosine, and multiplicity recovery must account for both the known transform weights and this symmetry. At finite Galois level the [source adds group translations and character orthogonality](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L512-L539). [Positive interpolation](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/README.md) concerns matching Fourier data through the necessary derivative orders at Artin zeros.

**Open design question.** For a specified finite candidate spectrum, noise allowance and permitted profiles, which collection of readings gives a well-conditioned inverse? Even full column rank may leave almost indistinguishable outputs. The seven-point example demonstrates exact ambiguity only. It supplies no finite recovery theorem for an infinite spectrum.

[Next reading](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Cohomology-as-a-compatibility-test) · [Source inventory](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/lean/docs/387.md)
