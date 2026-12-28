# Chapters Ten and Sixteen · Editorial reading

These notes concern the [previous 191-page edition](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/90a80424a37717d895c8ae00ed8606989a0430fc/review/ATG-Volume-III-Math.pdf). The [203-page revision](../review/ATG-Volume-III-Math.pdf) incorporates the proposed changes. Page references below retain their original meaning.

## Chapter Ten · Shtukas over the integers

### §10.16, p. 95 · What specialization determines

The sentence beginning “The multiplier $a_s$ alone” needs a distinction between a coefficient in a chosen frame and its class under changes of frame. The odd coefficient at two proves an obstruction to making the comparison constant. It does not exhibit two inequivalent first-order systems with identical specialization. In fact the rank-one hypotheses of §10.12 imply the following stronger conclusion.

**Claim.** For an effective line system over $\mathbb Z[[h]]$, the full specialization determines the simultaneous first-order comparisons up to a single integral change of frame equal to one at the section.

**Calculation.** Write $C_s=a_s+b_sh\bmod h^2$. All $a_s$ are nonzero by the prime determinant condition and multiplicativity. Put $d_s=b_s/a_s$ in $\mathbb Q$. As $\psi_s(h)=sh\bmod h^2$, the cocycle and the equality $st=ts$ give

$$
d_{st}=d_s+s d_t=d_t+t d_s,\qquad d_s=(s-1)d_2.
$$

The last equality uses $t=2$. Now $C_2=(2+h)^{k_2}U(h)$ with $U(0)=\pm1$, since the ideals agree. Hence

$$
|a_2|=2^{k_2},\qquad d_2=\frac{k_2}{2}+\frac{U'(0)}{U(0)}.
$$

The second summand is integral. A change of frame $1+uh$ adds $(s-1)u$ to $d_s$. One choice of $u$ therefore gives $d_s=(s-1)k_2/2$ for every $s$. In particular two systems with identical specialization have equivalent first jets. Even the vanishing of the obstruction to making every first jet constant is decided by the parity of $k_2$. This calculation makes no claim about higher orders, higher rank or the classification of full systems.

**Suggested replacement.** “The number $b_s$ depends on the frame. The residue of $b_s$ modulo $(s-1)a_s$ survives a framed change. For a line system the cocycle relates these residues at different integers. It suffices to examine the comparison at two.” Follow this with the calculation above, then the existing logarithm example. The constant family $C_s=s$ would fail the integral prime ideal condition. Indeed evaluation at $h=-2$ in $\mathbb Z_2$ kills $2+h$ and preserves $2$.

### §§10.4–10.11, pp. 88–92 · The missing passage to the leg

Keep the explicit lifting and cancellation in §§10.7–10.8. The argument uses completeness for powers of $p$, regularity of $\varpi$ in the tilt and the valuation theorem. It does not assume a coefficient field inside the first thickening. The next transition is too abrupt. A reader can reproduce the calculation in the completed ring and still have no account of its relation to the analytic divisor.

Insert the following comparison immediately before Definition 10.1, with a reference to the analytic construction.

| Ring | Operation | Quotient by the leg equation |
|---|---|---|
| $A=W(\mathcal O_{C^\flat})$ | Witt lift, complete for $p$ | $\mathcal O_C$ |
| $A[1/p]$ | Invert the integer $p$ | $C$ |
| $B_{\rm dR}^+$ | Complete the preceding ring for $\xi$ | $C$ |
| $B_{\rm dR}$ | Invert $\xi$ | Zero |

The map $A\to B_{\rm dR}^+$ carries $p^n$ to units, so this sequence does not tend to zero in the $\xi$-adic topology. The example explains why the two completions cannot be interchanged in the argument. State where the identification of the characteristic-zero completed leg with the period ring enters as an analytic input. The dot product space, the bundle and the comparison away from the leg still have to be supplied. See [Scholze and Weinstein, Berkeley Lectures, Lectures 10–11](https://people.mpim-bonn.mpg.de/scholze/Berkeley.pdf#page=106) and [Le Blanc, Definition 2.2](https://hexagonmath.org/pdf/2612.03516v2).

For Figures A19–A20 a pair of quotient maps would be more instructive than another shift matrix. The split polynomial example has coordinates which the arithmetic quotient has yet to acquire. Ask the reader to compute the change of the second coefficient under a different lift before showing the split model.

## Chapter Sixteen · Synthetic arithmetic cohomology

### §§16.1, 16.11 and 16.16–16.18, pp. 146, 151 and 154–155 · The main missing argument

The strongest calculation is §16.17. In the common enlargement, the minimum law identifies each required intersection. Additivity and faithfulness then identify the sum with the intermediate object. Surjectivity on cokernels follows, and equal lengths finish the proof. This is a proof of stability, with its hypotheses visible.

The chapter still omits the map from those stable finite models to the chart calculation. Immediately after §16.17 write $K_T=[U_T\oplus V_T\to W_T]$ using the chapter's right-minus-left convention. Increasing $T$ gives actual chain maps. On the overlap a pair of allowances $(a,b)$ is dominated by $(T,T)$ for $T\ge\max(a,b)$. The diagonal family is therefore cofinal. In the filtered enlargement the termwise colimit is

$$
\varinjlim_T K_T =
[\,Y_L(B)\oplus Y_R(B)\longrightarrow Y_{LR}(B)\,].
$$

Exactness of filtered colimits identifies its cohomology with the colimit of the cohomology groups. The kernel maps are the identity on $S_B$ under the diagonal identification, and §16.17 proves the eventual cokernel maps invertible. This establishes the one-axis passage to the localized section diagram. Identification with the arithmetic complex uses the source's chart representation under the Chinese remainder rule and degree-zero concentration on wide twists. The comparison is a natural zigzag of quasi-isomorphisms. No subtraction of infinite lengths is involved. See [manuscript I, chart representation and exactness](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L5996-L6035).

### §16.18, p. 155 · One allowance and two enlargements

Replace “the two disjoint allowances” by “the two disjoint effective seams defining an allowance”. One switch pair gives one ordered pair of endpoint masses. Each member of the switch pair is null. The constituent chosen from each member cancels the original packet. The members provide disjoint null majorants for the two chosen constituents. This distinction determines which masses enter the width test. See [the definition of allowances](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L5653-L5670) and [the section map](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L7742-L7768).

The order of exposition also needs care. The finite intersection describes the result on a wide twist. In the source the bar construction precedes the proof that this intersection represents those sections. Mark the intersection as a preview and return to it after §16.20.

### §§16.19–16.20, pp. 155–156 · Why the lower diagram differs

The example $0\leftarrow k\to0$ computes a genuine negative group, but both arrows erase the entire source. Its distance from the arithmetic diagram makes the intended point hard to see. Begin instead with the source's own obstruction. If $D$ has nonzero packet $\alpha$ and $P,Q$ are disjoint effective seams of packet $\alpha$, then $D-P,D-Q$ are null and their pointwise maximum is $D$. A common upper bound below $D$ would be $D$ itself, which is not null. The filtered-colimit proof above is unavailable. See [manuscript I, extension from below](https://github.com/openai/math/blob/0364b3e06d1c3b91010358658966a9ae79491f15/preprints/Synthetic-arithmetic-cohomology-I-Construction-and-Riemann-Roch-December-25-2026/build/main.tex#L7401-L7420).

For a separate elementary exercise take two lower indices $a,b$ and two incomparable upper indices $c,d$, with all four lower-to-upper arrows and no others except identities. Put $k$ everywhere and identity maps on every arrow. In the normalized bar complex the boundary sends $ij$ to $j-i$. The cycle $ac-ad-bc+bd$ is nonzero and there are no strict two-step chains. Thus negative cohomology can occur with injective maps throughout. This example explains why the arithmetic vanishing needs proof. It predicts no negative arithmetic group.

**Editorial priority.** Correct §10.16 and the allowance wording first. Then supply the one-axis passage to charts. The most useful new figure would place the directed family of upper bounds alongside the two lower null twists with their missing common upper bound. The reader would see exactly where the argument changes.
