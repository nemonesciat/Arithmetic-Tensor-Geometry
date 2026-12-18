# Four returns to the workshops

[Two-volume audit](../AUDIT.md) · [Finite checks](audit_checks.py) · Supplement to reader draft 0.98

The four worked returns now appear in Chapters 27, 66, 75 and 77. These notes give their proofs in compact form. No priority claims are intended.

## 1. Which sign did the binary test forget?

[Chapter 27](chapters/27-recipe.md) leaves the rank of the signed Jacobian at three undecided by its parity argument. We can keep the chapter’s nine rounds. We must change the test we use at the end.

**Claim.** For this signed seven-product recipe the $64\times84$ coefficient Jacobian has rank 61 over every field. Over the integers all 61 nonzero Smith factors are one.

Keep the book's orders $a,b,c,d$ and $e,g,f,h$ and $P,R,Q,S$. Give the three lists of positions the respective weights

$$
u=(1,-1,1,-1),\qquad v=(1,1,-1,-1),\qquad w=(-1,1,-1,1).
$$

Weigh an address by multiplying its three weights. Modulo two this just counts the marks. Modulo three a mark can cancel a mark of the opposite weight.

**Three obstructions.** Pair each of the seven triples of linear forms with these three weight lists. Reading the signed formula in the order of [Chapter 17](chapters/17-seven.md) gives

| Product | Left | Right | Output |
| --- | ---: | ---: | ---: |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 0 |
| 3 | 1 | 0 | 0 |
| 4 | −1 | 0 | 0 |
| 5 | 0 | −1 | 0 |
| 6 | 0 | 0 | 1 |
| 7 | 0 | 0 | −1 |

Every first-order move changes just one factor. At least one unchanged factor still has pairing zero. Thus the signed test annihilates every derivative column over the integers. Two further tests read the inaccessible positions bfR and cgQ. The signed test has value one at aeR, so the three tests are independent over any field. This gives the ceiling 61.

**A matching minor.** The recipe coefficients are zero or signed units. Consequently a derivative column has exactly the same support over the integers as modulo two. Start with aeR. For every new address in the growth tables on pp. 550–552 take the indicated column, recording the address as a new row. Each such column has a signed unit at its new row and vanishes at all later rows. Omitting the home row leaves a triangular minor of order 61 with determinant $1$ or $-1$. This proves the lower bound, including the Smith assertion.

**A complete repair test.** Given a demand with zero at the two forbidden positions, solve backwards in the triangular minor. The only remaining discrepancy can be at home. If the signed weighted sum of the demand was zero, its home discrepancy vanishes too. All divisions used only signed units. This argument works even modulo a composite integer. Over the field of three elements each attainable demand has $3^{23}$ one-step solutions. This is a statement about the derivative at this recipe. Continuation of a chosen solution through every higher power is a different question.

## 2. Where can the fifth visitor sit through every turn?

[Chapter 66, investigation 8](chapters/66-fifth.md). The fifth visitor is fixed on the moving paper. Translate to the center and rescale so the original four corners are $(u,v)=(\pm1,\pm1)$. Translation preserves the span of $1,x,y,xy$. Write $x=cu-sv$ and $y=su+cv$ for $c=\cos\theta$, $s=\sin\theta$. Then

$$
xy=cs(u^2-v^2)+(c^2-s^2)uv.
$$

On the four corners the first term disappears. The linear columns are a rotation of the old linear columns. Since $1,u,v,uv$ are mutually orthogonal on the corners, rank drops from four to three precisely at $\theta=\pi/4$ modulo $\pi/2$. There the first three columns still have rank three and the last is zero on every corner. At the new seat its value is $\pm(u^2-v^2)/2$. Thus **every interior seat off both diagonals works through every turn**, and every seat on either diagonal fails at all the exceptional turns. This supplies a global reason for the two forbidden lines found at a single turn. It makes no claim about the best worst-case conditioning.

## 3. The invariant alone

[Chapter 75, problem 7](chapters/75-conservation.md). Let $T$ be a rational tensor. Use the product of special linear groups in the specified slots over each completion. Let $F$ be a homogeneous polynomial of positive degree $d$ with integer coefficients, invariant under those groups over every field in use. Assume $F(T)\ne0$ and $|F(X)|\le L\|X\|_2^d$ at the real place, $L>0$. Use unnormalized squared orbit infima, Euclidean at infinity and maximum-entry at finite places.

At infinity every orbit point has squared length at least $(|F(T)|/L)^{2/d}$. At a prime the ultrametric inequality and integral coefficients give $|F(X)|_p\le\|X\|_p^d$. Every point of that orbit therefore has squared norm at least $|F(T)|_p^{2/d}$. These bounds pass to infima without an attainment assumption. Outside finitely many primes, $T$ is integral and $F(T)$ a unit, so the identity move and lower bound agree at one. Multiply and cancel $F(T)$ by the product formula. The result is at least $L^{-2/d}$. A relative invariant needs its character to be trivial on the permitted moves. This elementary proof says nothing about the existence of the local functionals of Theorem A.1.

## 4. Which pile is heaviest after a gain change?

[Chapter 75, investigation 8](chapters/75-conservation.md) and [Chapter 77](chapters/77-crowd.md). If the gain multiplies a coordinate of the list by $g$, multiply its squared weight by $|g|^2$ and renormalize. If instead the list is the coefficients of a relation and the corresponding measured report is multiplied by a nonzero $g$, the coefficient needed to preserve that relation is divided by $g$. These experiments have opposite effects.

Delete letters of zero weight. For $n$ visits and positive shares $p_i$, the pile of counts $h$ has mass $n!\prod_i p_i^{h_i}/h_i!$. Moving one count from $i$ to $j\ne i$ changes it by the factor

$$
\frac{h_i p_j}{(h_j+1)p_i}.
$$

A pile is maximal exactly when all permissible moves have factor at most one. Necessity follows from the ratio. For sufficiency reach any target by transferring only from surplus positions to deficit positions relative to that target. Donor counts decrease and receiver counts increase. Each ratio along the route is at most its initial value. Multiplying proves the claim including ties. For equal weights this gives the familiar counts differing by at most one. A change in a single word *after* forming the product can break equality within its pile and is outside the letter-gain model.

Run **python audit_checks.py** from this directory for the signed minor certificate, the two exceptional rotations in scaled coordinates and small mode comparisons. The proofs supply the general steps.
