# How much cancellation buys one more digit?

[Applied ATG](README.md) · [The rank and border rank example in Volume I](../../chapters/28-products.md)

Put a one in the three positions 100, 010 and 001 of a real binary three-way array $W$ and zeros elsewhere. We measure the size of a **whole term** by the maximum absolute value of its entries. This makes the cost independent of how one rescales its three factors against each other.

Let $B(\varepsilon)$ be the infimum of the larger term size over decompositions $R=R_1+R_2$ into two real simple tensors with entrywise maximum error at most $\varepsilon$ from $W$.

## Proposition

For $0<\varepsilon\le 1/16$,

$$
\frac{1}{8\sqrt{\varepsilon}}\le B(\varepsilon)\le
\frac{1}{2\sqrt{\varepsilon}}.
$$

**Construction.** Put $t=\sqrt{\varepsilon}$. Then

$$
\frac{(e_0+t e_1)^{\otimes3}-(e_0-t e_1)^{\otimes3}}{2t}
=W+t^2 e_1^{\otimes3}.
$$

Even powers cancel. Each of the two signed terms has maximum entry $1/(2t)$.

**Lower bound.** Slice $R$ by its first coordinate. Call the slices $A,B$ in that order. They are entrywise within $\varepsilon$ of the exchange matrix and the first coordinate projector respectively,

$$
A_0=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
B_0=\begin{pmatrix}1&0\\0&0\end{pmatrix}.
$$

In particular $|\det A|\ge (1-\varepsilon)^2-\varepsilon^2=1-2\varepsilon$. Thus both terms must contribute nonzero rank-one matrices $A_1,A_2$ to $A$. For each term its second slice is a scalar multiple of its first. Write

$$
A=A_1+A_2,\qquad B=\lambda_1 A_1+\lambda_2 A_2.
$$

Both scalars solve $\det(B-\lambda A)=0$ because subtracting either multiple leaves at most one term. In this quadratic the constant term has magnitude at most $\varepsilon+2\varepsilon^2$. The linear coefficient has magnitude at most $3\varepsilon+4\varepsilon^2$, by expanding the four mixed products. The leading coefficient is $\det A$. Dividing by its magnitude gives

$$
|\lambda|^2\le 4\varepsilon|\lambda|+2\varepsilon.
$$

Hence $|\lambda|\le2\sqrt{\varepsilon}$, since the quadratic on the left after subtraction is nonnegative and increasing from that point onward. In the top left entry of $B-\lambda_2 A$ we now have

$$
4\sqrt{\varepsilon}\,\|A_1\|_{\max}
\ge |(B-\lambda_2 A)_{00}|
\ge 1-\varepsilon-2\varepsilon^{3/2} > 1/2.
$$

The size of the first whole term is at least that of its slice. This proves the claimed bound. Interchanging the terms gives the same conclusion for the other one.

## What the price detects

At error $2^{-20}$ every such representation needs a term of size at least 128. The centered construction uses 512. Both terms can dwarf the entries of their sum. Every two extra binary digits of demanded accuracy double the scale of the bounds. This concerns the dynamic range of the terms, not a hardware rounding theorem or a bound on every possible algorithm. A third term represents $W$ exactly with size one.

For dyadic $t=2^{-k}$, expanding the two terms uses magnitudes up to $2^{k-1}$ while some entries have denominator $2^{2k+1}$. An upper bound on magnitude alone does not bound the number of fractional bits.

**Reading status.** This is a self-contained exercise in the classical low-rank approximation problem. See [de Silva and Lim on ill-posed tensor approximation](https://arxiv.org/abs/math/0607647) and [the W and GHZ transformation problem](https://arxiv.org/abs/1310.3244). No priority or sharp constant claim is made. A further question is whether the same cost persists when copies are approximated jointly rather than separately.
