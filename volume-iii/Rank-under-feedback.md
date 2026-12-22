# Rank under feedback

[One symmetric tensor on every tree · Paper XLVIII](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XLVIII-One-symmetric-tensor-on-every-tree) · The number of disjoint paths determines the supremal rank exponent for trees when the fixed gate width can be chosen freely. At binary width over the two-element field, symmetry can force exponential loss.

**Project proposition with proof.** Fix the wiring, the independent inputs and the cost before asking for a universal exponent. Here one particular wiring gives a sharp answer over every field. This is a research exercise, with no priority claim or Lean certification.

## The protocol

Let $V=K^n$, $n\ge2$. Use one bilinear gate $F:V\times V\to V$ throughout. Feed it $m=2^h$ independent pairs, then merge adjacent outputs with the same gate until one remains. Group first inputs together, second inputs together and keep the root. On pure inputs,

$$
T_1=F,\qquad T_{2m}(x\otimes x',y\otimes y')=F(T_m(x,y),T_m(x',y')).
$$

Extend bilinearly. The three dimensions are $n^m,n^m,n$. We measure rank of this grouped map, allowing arbitrary linear readings of each input block. This excludes the cost of forming block coordinates from raw leaves. It also differs from counting the $2m-1$ gates in the tree.

## Two ranks are enough

Write $A_m,B_m$ for the first and second matrix flattening ranks. Put $\ell(q)=\log_n\max(1,q)$ to include extinction. For $C_m$ equal to either flattening rank, ordinary rank or asymptotic rank, the limit

$$
\gamma(F)=\lim_{h\to\infty}\frac{\ell(C_{2^h})}{2^h}
$$

exists, is independent of the choice, and lies in $[0,1]$. The maximum is **one per independent pair**, equivalently one half per leaf.

**Proof.** Merging is a linear restriction on the output of an independent square. Thus $A_{2m}\le A_m^2$ and similarly for $B_m$ and ordinary rank. The normalized flattening logs decrease weakly and are nonnegative. Matrix ranks multiply on independent powers. Expanding on a basis of the smaller input support and the root gives

$$
\max(A_m,B_m)\le \widetilde R(T_m)\le R(T_m)\le n\min(A_m,B_m).
$$

Indeed each pair of basis indices leaves one vector on the third leg. All four normalized logarithms differ by at most $1/m$. The upper bound on their common limit follows from $A_m\le n^m$. A single strict flattening loss at any depth certifies $\gamma<1$ by monotonicity. Conversely full first flattening rank at every depth forces equality.

## Same static orbit, opposite behavior

Take $F(x,y)=(\sum_i x_i y_i)e_1$. Since $F(e_1,e_1)=e_1$, the coefficient matrix at the root is the identity of size $n^m$. This gives $\gamma=1$. Keeping only the first $r$ summands gives $\log_n r$.

Swap coordinates one and two on the second input alone. Every independent power has unchanged rank. Both inputs of the first merge now lie in a line on which the new gate vanishes, so $\gamma=0$. To avoid extinction, append a separate scalar multiplication channel to both gates. Mixed channel products vanish. For $m\ge2$ the two first flattening ranks become $n^m+1$ and $1$, giving exponents $\log_{n+1}n$ and zero. Both trees survive forever.

A coordinated basis change $F'(x,y)=S F(S^{-1}x,S^{-1}y)$ cancels on every internal edge and preserves the exponent. The independent input swap need not cancel. Compare [Paper XI](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XI-One-tensor-orbit-three-arithmetic-spectra) and [Paper XII](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XII-Comparing-tensor-powers-under-embeddings-that-preserve-iteration).

## A prime can switch the answer

Fix a prime $p$ and use the integral gate $F(x,y)=(x^\top M y)e_1$ with

$$
M=\begin{pmatrix}p&1\\1&0\end{pmatrix}.
$$

The matrix has determinant $-1$. The root coefficient matrix is $p^{m-1}M^{\otimes m}$ since each internal merge contributes $p$. Over the rationals and in every other residue characteristic its rank is $2^m$. In characteristic $p$ the tree dies at the first merge. The input pairing stays nonsingular everywhere. Over the integers the minimum $p$-valuation of nonzero coefficients is exactly $m-1$ since the tensor power contains a unit entry. This separates rank over a field from divisibility before reduction.

## What the recent proof contributes

Apply [the sharp rectangular theorem](https://hexagonmath.org/pdf/2612.05793v1#page=4) to sides $m,m,1$. The altitude above the short base is $\sqrt{m^2-1/4}$. The circumdiameter formula gives

$$
\frac{\ell(\widetilde R(T_m))}{m}\le(1-1/(4m^2))^{-1/2}.
$$

The excess above one is $O(m^{-2})$ rather than the elementary expansion bound $1/m$. This bounds asymptotic rank of a fixed depth under further independent repetition. It gives no convergence rate to an individual gate's possibly smaller limit. At depth $m$, the observed flattenings can improve the bound again by replacing the sides with actual log ranks.

## Limits of the model

With a single reused seed $z\mapsto F(z,z)$, the $t$th iterate has homogeneous coordinate polynomials of degree $2^t$ or zero. At fixed $n$ there are at most $\binom{2^t+n-1}{n-1}$ monomials per coordinate. The log of this support bound divided by $2^t$ tends to zero. The coefficients can still carry substantial arithmetic information. A polynomial evaluated on a finite field may also lose distinctions visible in its formal coefficients.

**Next question.** Is there a depth depending only on $n$ that detects every failure of maximal growth over an infinite field? Over a fixed finite field a finite bound exists by finiteness of the gate set, without an effective estimate from this argument. A second question asks which finite-depth rectangular upper bounds are sharp under repeated use of one gate.

Related techniques include [Cohen, Sharir and Shashua on hierarchical tensor representations](https://arxiv.org/abs/1509.05009) and [Cui, Freedman, Sattath, Stong and Minton on network ranks and cuts](https://arxiv.org/abs/1508.04644). The repeated gate, fixed root and input grouping matter here. [Proof guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-sharp-universal-rank-exponent) · [Book insert](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/Rank-and-iteration.pdf)

[Run the exact matrix checks](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/experiments/rank_feedback.py) for input counts of 1, 2 and 4 pairs over the fields of 2, 3 and 5 elements.
