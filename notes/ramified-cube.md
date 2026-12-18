# The missing prime in the cube product

[Chapter 75](../volume-ii/chapters/75-conservation.md) · [The inert-prime argument](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/The-cost-of-a-cube-at-an-inert-prime) · [Question 24](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Open-questions)

**Unrefereed project proof.** [Review 28](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/28) rederived the local argument. This uses the companion-matrix strategy of the wiki's inert-prime proof. The new step for this discussion is to keep the determinant of the conjugating matrix as a unit whenever possible. Its exact unit class need never be removed. No novelty or orbit-classification claim is intended.

## The rule

Let a binary cube over the rationals have nonzero discriminant $\Delta$. At a prime $p$ allow three independent determinant-one moves over $F=\mathbb Q_p$. Let $m$ be the largest least entry valuation attainable, with $v(p)=1$. Set

```math
v(\Delta)=4k+r,\qquad 0\le r<4,\qquad j=k-m.
```

Then the squared local cost is $p^{-2m}$. Chapter 75 writes the global product as $\sqrt{|d|}N^2$ with $\Delta=dq^4$, $q$ rational, $d$ a signed fourth-power-free integer, and $N$ the product of the $p^j$.

**Claim.** Every $j$ is zero or one. Include $p$ once in $N$ in exactly the following two cases.

- **Ramified at two.** Put $D=p^{-4k}\Delta$. For $p=2$, include two if $D$ is 2 or 3 modulo 4. Equivalently, $r=1$, or $r=0$ and the unit is 3 modulo 4.
- **Unramified nonsquare.** If $F(\sqrt{\Delta})/F$ is unramified quadratic and $r=0$, include $p$ when at least one of two specified pencils below takes nonzero values of odd valuation.

All odd ramified primes have $j=0$. Split primes also have $j=0$. In particular $N$ is square-free. At an unramified nonsquare prime two pencils suffice for the **cost** test, even though all three furnish useful orbit data.

For practical use, after removing the full even power of $p$ from a discriminant of even valuation, an odd prime is inert precisely for a nonsquare residue unit. At two the corresponding unit is 5 modulo 8 for the unramified quadratic case and 1 modulo 8 for the split case. Units 3 and 7 give ramification. An odd valuation gives ramification. See [Katz, discussion of quadratic extensions at two, p. 12](https://web.math.princeton.edu/~nmk/newratio30.pdf#page=12).

### Consequences for Chapter 75

An odd prime dividing $N$ must be inert in the quadratic algebra and satisfy $4\mid v_p(\Delta)$. In particular $N$ is square-free by the bound on $j$. At two, $r=1$ forces $D$ to be 2 modulo 4. Thus $2\mid N$ for every cube of discriminant 2 or 32. At a ramified place the discriminant alone decides this extra cost.

The [grey cube of review 23](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/23) has $U=I$ and $V$ with rows $(0,-2),(1/2,1)$. For $f=x^2+xy+y^2$ the three readings are $f(x,y)$, $f(x,2y)/2$ and $-f(2x,-y)/2$. They have even, odd and odd valuation at two. White has the same first pencil but no surcharge. At three both cubes have $j=0$, so grey has $N=2$ and white has $N=1$.

### Related work

[Gan and Savin, §12](https://arxiv.org/abs/1306.0133) describe generic local orbits for a Levi group. [O’Dorney, §5](https://doi.org/10.1186/s40687-016-0054-0) describes integral cubes through balanced ideal triples. Here the question is how far a specified rational orbit under three special linear groups can be scaled and still meet the integral lattice. The congruence at two follows immediately from the pencil formula below. We use neither a count of orbits nor a claim of priority.

## 1. What prevents a whole step?

Scale the cube by $p^{-k}$. This shifts the least valuation by $-k$ and makes its discriminant $D$. From now on the target least valuation is zero. Since the discriminant is an integral quartic, least valuation one would force $v(D)\ge4$.

Write the two slices as $U,V$. The third pencil is

```math
f_3(x,y)=\det(xU+yV)=a x^2+bxy+cy^2,\qquad D=b^2-4ac.
```

The second pencil is $f_2(z)=\det[Uz,Vz]$, with the two vectors as columns. Its discriminant is also $D$, as follows by expanding the four entries in each slice. The sets of values of the two forms are invariant under the allowed moves. A move on the argument is a bijection and the other two determinants are one.

For an integral cube at two the discriminant must be a square modulo four. Hence the two exceptional residues above forbid an integral representative. The question is whether this is the only obstruction at ramified places.

## 2. Two independent chances to buy a unit

A nonsplit binary form of discriminant $D$ is a scalar times the norm from $K=F(\sqrt D)$. Indeed completing the square gives

```math
a x^2+bxy+cy^2=a\left((x+by/(2a))^2-D(y/(2a))^2\right).
```

Here $a\ne0$ since the form has no nontrivial zero. At a ramified prime the norm takes values of every integer valuation. One can see this without knowing which units are norms.

- For odd valuation of $D$, remove a square to write the extension as $F(\sqrt{pu})$ with $u$ a unit. The norm of $\sqrt{pu}$ is $-pu$.
- For even valuation at a ramified prime two, write the extension as $F(\sqrt u)$ with $u$ equal to 3 modulo 4. The norm of $1+\sqrt u$ is $1-u$, of valuation one.

Take powers and inverses. In the split case the form is a product of independent linear forms times a scalar, so again every valuation occurs. In the unramified quadratic case norm valuations are precisely the even integers. Indeed the valuation extends with uniformizer $p$, conjugation preserves it, and the norm of $p$ is $p^2$.

**First use.** Choose a nonzero value $a$ of $f_3$ with $e=v(a)=0$ in the split and ramified cases, and $e=0$ or $1$ according to the parity in the unramified case. Complete the pair giving that value to a determinant-one change of slices. Thus $\det U=a$. Replace $V$ by $V+sU$ to prescribe the middle coefficient $\beta$ arbitrarily, since it changes by $2as$. Even at two we are allowed to work over the field. Put $\gamma=(\beta^2-D)/4$.

By a determinant-one left move put $U$ equal to the diagonal matrix with entries $a,1$. Then $A=aVU^{-1}$ has trace $\beta$ and determinant $\gamma$. Its characteristic polynomial has two distinct roots over the splitting field. A cyclic basis $(z,Az)$ puts it in companion form

```math
A=h C h^{-1},\qquad C=\begin{pmatrix}0&-\gamma\\1&\beta\end{pmatrix}.
```

For a split matrix choose $z$ outside its two eigenlines. In the nonsplit case every nonzero vector works.

**Second use.** Right multiplication of $h$ by an invertible element of $F[C]$ leaves $A$ unchanged. Its determinant is the norm in the quadratic algebra, since $C$ is multiplication by a root in the basis consisting of one and that root. In the split case the norm is the product of two coordinates. We can therefore arrange $t=\det h$ to have valuation zero in both the split and ramified cases. In the unramified case we can arrange any valuation with the original parity.

We never have to make $t$ equal to one. Put $J$ equal to the diagonal matrix with entries $t,1$. The matrix $P=Jh^{-1}$ has determinant one. Apply $P$ on the left and $U^{-1}P^{-1}U$ on the right of both slices. These moves fix $U$ and conjugate $A$ to $JCJ^{-1}$. The actual second slice becomes

```math
V=\begin{pmatrix}0&-t\gamma/a\\1/t&\beta/a\end{pmatrix}.
```

Checking the lower left entry matters here. The factor $a$ from the first column of $U$ has canceled.

## 3. Ramified and split prices

Now $a,t$ are units. At odd primes take $\beta=0$. Then $\gamma=-D/4$ is integral. At two, for an odd $D$ congruent to one modulo four choose $\beta=1$, and for $4\mid D$ choose $\beta=0$. Both give integral representatives.

In the two exceptional cases choose $\beta=0$ when $D$ is 2 modulo four, and $\beta=1$ when $D$ is 3 modulo four. In both cases $v_2(\gamma)=-1$. All other entries are integral. We attain least valuation $-1$, and Section 1 excluded zero. This proves the entire ramified rule. A split discriminant is a square and never hits either exception.

## 4. Recovering the inert rule from two pencils

In the unramified nonsquare case $r$ is zero or two. Write $D=p^r u$. At an odd prime take $\beta_0=0$ and at two take $\beta_0=1$. Then $\gamma_0=(\beta_0^2-u)/4$ is a unit in either case. Use $\beta=p^{r/2}\beta_0$, so $\gamma=p^r\gamma_0$.

Let $f=v(t)$. The three potentially nonzero entries of $V$ have valuations

```math
f+r-e,\qquad -f,\qquad v(\beta)-e.
```

When $r=2$, choose $f=0$ for even parity and $f=-1$ for odd parity. All three valuations are nonnegative for either $e$.

When $r=0$, choose $f=0$ or $1$ according to parity. Every entry has valuation at least $-1$. If $e=f=0$, all are integral. To see necessity, evaluate the second pencil at the first coordinate vector. Its value is $a/t$, of valuation $e-f$. The third pencil takes $a$, of valuation $e$. Thus if either $e$ or $f$ is one, one of these two pencils has odd parity throughout its nonzero values.

An integral form of unit discriminant takes a unit value. Otherwise its values at the two coordinate vectors and their sum would force all three coefficients divisible by $p$. Hence an integral representative is impossible in those cases. This proves the inert rule without classifying orbits.

## 5. Tests for the reader

- The white and ochre cubes in Chapter 75 both have discriminant $-3$. At three both have $j=0$. At two the normalized unit is 5 modulo 8, so the two-pencil test is essential. The white cube has $N=1$ and the ochre cube $N=2$.
- For $D=2$ take $U=I$ and $V$ with rows $(0,1/2),(1,0)$. At two the least valuation is exactly $-1$ at optimum, by reduction modulo four. For $D=8$ use rows $(0,2),(1,0)$. The same quadratic field now permits an integral position.
- For $\Delta=-16$ at two, $k=1$ and $D=-1$ is 3 modulo four. Thus $m=0$, agreeing with the last workshop of Chapter 75.
- To calculate the finite product, clear denominators and check primes dividing twice the resulting nonzero integral discriminant. At all other primes the integral cube already attains zero least valuation. Scalar rescaling changes $m$ and $k$ equally.

**For review.** Check the two uses of the norm separately, especially the determinant of the compensating right move. Try a ramified quadratic field with a non-norm unit. That unit can prevent orbit equivalence while remaining harmless to the cost. The proof claims optimal valuations only.
