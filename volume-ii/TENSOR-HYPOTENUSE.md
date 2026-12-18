# What would be the hypotenuse of a tensor?

[Interlude VI](chapters/81b-hypotenuse.md) develops this calculation on pages 1495–1502. The weighted mean and twice the variance below come from the same counting of layers as in Chapter 77.

A study note for [Chapter 24](chapters/24-areas.md), [Chapter 67](chapters/67-volume.md) and [Chapter 81](chapters/81-cut.md). The name in the question is descriptive. The constructions below use ordinary Euclidean lengths, the positive square root of a Gram matrix and the volume of a graph.

## Add a single perpendicular

Put the end of a ruler of length one at the tip of an arrow of length $x$. Turn the ruler until it stands at a right angle. If the horizontal tip moves at unit speed, how quickly does the diagonal grow?

$$
L(x)=\sqrt{1+x^2},\qquad L'(x)=\frac{x}{L(x)} .
$$

The speed is the horizontal component of the unit diagonal. A vertical diagonal has no reason to grow to first order when its foot first moves sideways.

Give a finite real tensor $T$ the sum-of-entry-products inner product. In the orthogonal direct sum with a new real line take the arrow $(1,T)$. Write $L(T)=\sqrt{1+\|T\|_F^2}$. Let a second tensor $U$ specify the velocity. Square the new length before differentiating.

$$
L(T+tU)^2=L(T)^2+2t\langle T,U\rangle_F+t^2\|U\|_F^2.
$$

Comparing the linear terms gives

$$
D L(T)[U]=\frac{\langle T,U\rangle_F}{L(T)},\qquad
\nabla L(T)=\frac{T}{L(T)} .
$$

The first answer is a number. The second has every index of the original tensor. Holding the direction fixed and varying the radius $r=\|T\|_F$ recovers $r/\sqrt{1+r^2}$. Changing the scale in $L(tT)$ instead gives $t\|T\|_F^2/L(tT)$.

There is even a return trip. Given $Y=\nabla L(T)$ we know $\|Y\|_F<1$ and

$$
T=\frac{Y}{\sqrt{1-\|Y\|_F^2}} .
$$

The unit ball can hold tensors of arbitrarily large length in these coordinates. Distinguishing large lengths near the boundary requires increasing precision. For complex entries use the real part of the Hermitian inner product in the directional derivative.

## Give every input direction its own perpendicular

Choose a cut through the slots. Write the tensor as a real $m$ by $n$ matrix $A$ across that cut. For every input $v$, put $v$ in one room and $Av$ in an orthogonal room. The combined arrow has length

$$
\|(v,Av)\|^2=\|v\|^2+\|Av\|^2
=\langle v,(I+A^{\mathsf T}A)v\rangle.
$$

One positive definite matrix measures all these hypotenuses at once,

$$
B=(I+A^{\mathsf T}A)^{1/2},\qquad \|Bv\|=\|(v,Av)\|.
$$

In the right singular directions its lengths are $\sqrt{1+\sigma_j^2}$, including a one for every null direction. For a change $E$, differentiating $B^2$ gives the equation for $X=DB(A)[E]$,

$$
BX+XB=A^{\mathsf T}E+E^{\mathsf T}A .
$$

In an orthonormal eigenbasis of $B$, divide entry $(i,j)$ of the right side by $b_i+b_j$. Each denominator is positive, so the linearization is invertible and the implicit function theorem gives this derivative. A scalar division rule would silently assume commutation.

## How large is the new parallelepiped?

Stand the columns of $A$ on top of an identity board. The columns of this taller board span the graph, with the order of the two rooms exchanged. Measure their volume $V(A)$. By the Gram determinant and Cauchy–Binet,

$$
V(A)^2=\det(I+A^{\mathsf T}A)
=1+\|A\|_F^2+\sum_{|I|=|J|=2}\det(A_{I,J})^2+\cdots .
$$

Choose $k$ rows from $A$ and the remaining $n-k$ rows from the identity. Expand along the identity rows. Exactly one signed $k$-rowed minor remains. Every minor occurs once and the empty minor is one. These are perpendicular coordinates of the exterior product. In particular $V(A)=L(A)$ precisely when the rank is at most one.

For integer $A$, the list of maximal minors of the taller board includes one. Its common divisor is therefore one. This is the primitive coordinate list of the graph plane. Its Euclidean projective height in the convention of Chapter 67 is exactly $V(A)$. At every finite prime the maximum absolute entry of that list is one. The added unit is doing an arithmetic job too.

### Try the three switches

Light just $000$ and $110$ with scores one. The single-arrow answer is $\sqrt3$ for every cut. Put the third slot alone. Only its zero row lights, so the graph volume is $\sqrt3$. Put the first slot alone. Its two rows are perpendicular unit arrows. A two-rowed minor has magnitude one and the volume is $\sqrt{1+2+1}=2$. The same array gives two answers because the question now specifies who controls which slots.

For a two by two board with entries $a,b,c,d$ the entire expansion is

$$
V(A)^2=1+a^2+b^2+c^2+d^2+(ad-bc)^2.
$$

The new contribution is the square of the old area. For the matrix $A$ with rows $(3,0)$ and $(0,4)$, the single diagonal is $\sqrt{26}$ and the graph volume is $\sqrt{170}$. The difference between their squares is $12^2$.

## Which order of minor is carrying the volume?

Let $c_k$ be the sum of squares of all order-$k$ minors, with $c_0=1$. Stretch the original board by $t>0$. Normalize the enlarged squares to shares

$$
p_k(t)=\frac{c_k t^{2k}}{V(tA)^2}.
$$

Differentiate the finite sum with respect to $\log t$, meaning apply $t\,d/dt$. The two from the square cancels when we take the logarithm of the length.

$$
\frac{d\log V(tA)}{d\log t}
=\sum_k k p_k(t)
=\sum_j\frac{t^2\sigma_j^2}{1+t^2\sigma_j^2}.
$$

The last equality follows by factoring the determinant in singular directions. Call the mean order $\mu=\sum_j j p_j$. Since $dp_k/d\log t=2(k-\mu)p_k$, a second differentiation gives twice the variance of the order,

$$
\frac{d^2\log V(tA)}{d(\log t)^2}=2\sum_k (k-\mu)^2 p_k(t).
$$

The slope rises from zero to the rank. At a finite scale it measures an average order of minor. For the board with diagonal 3 and 4 at scale one the three weights are $1,25,144$. The slope is $313/170$.

For a one-entry board this gives $x^2/(1+x^2)$ at scale one, the square of the derivative with which we began. The logarithmic derivative of graph volume has remembered the slope of the old diagonal.

**Scope.** The single-arrow calculation uses a chosen inner product. The graph construction uses a cut and metrics on its two sides. Orthogonal changes on the two sides preserve the lengths. Arbitrary invertible changes need not. The derivative of graph volume under scaling, the derivative of the matrix square root and the gradient of the single-arrow length answer different questions.
