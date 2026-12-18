# How long must we listen? The contribution of the opening chord

[Chapter 91](../volume-ii/chapters/91-divisors.md) · [Chapter 93](../volume-ii/chapters/93-clock.md) · [Open questions](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Open-questions)

**Unrefereed project argument.** [Review 27](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/27) rederived uniform sufficiency and the short-window obstruction. The reviewer followed the boundary argument without independently redoing every limit. This note concerns the unweighted shelf of all positive integers through $N$, with natural logarithms and angular frequency $\log n$. No priority claim is intended. The first estimate and the boundary calculation can be checked separately.

## The claim

Write

```math
D_N(t)=\sum_{n=1}^N n^{it},\qquad F_N(t)=|D_N(t)|^4,\qquad
E_N=\sum_{m=1}^{N^2} r_N(m)^2.
```

Here $r_N(m)$ counts ordered pairs of positive integers $a,b$ at most $N$ with $ab=m$. Thus $E_N$ counts ordered quadruples with $ab=cd$. Conjugating the whole sum leaves the experiment unchanged. The infinite time mean is $E_N$, and Chapter 91 gives

```math
E_N=\frac{12}{\pi^2}N^2\log N+O(N^2).
```

Put $L_N=N^2/\log N$. For $N\to\infty$ and $T=T_N\to\infty$ the following assertions hold.

1. **Uniform sufficiency.** If $T/L_N\to\infty$, the mean over every interval of length $T$ is $E_N(1+o(1))$, uniformly in the starting time.
2. **The opening chord.** If $T=O(L_N)$, then

```math
\int_0^T F_N(t)\,dt=T E_N+\left(\frac{\pi}{4}+o(1)\right)N^4.
```

Consequently for $T/L_N\to c$ with $0<c<\infty$,

```math
\frac{1}{T E_N}\int_0^T F_N(t)\,dt\longrightarrow 1+\frac{\pi^3}{48c}.
```

For $T/L_N\to0$ the ratio diverges. Thus $T/L_N\to\infty$ is necessary and sufficient both for the window starting at zero and for agreement uniformly over all starts. Necessity follows by passing to a subsequence with bounded $T/L_N$ if that ratio fails to tend to infinity. A particular displaced window can do better.

### Why suspect a term of size $N^4$?

For fixed $t$, the Riemann sum $N^{-1-it}D_N(t)$ tends to $\int_0^1 x^{it}\,dx=1/(1+it)$. To justify this cut off a short interval near zero first. The omitted terms have modulus at most one each. Thus the initial profile of $F_N/N^4$ tends to $(1+t^2)^{-2}$, whose integral on the positive half-line is $\pi/4$.

Even a fixed short interval gives a lower bound of order $N^4$ by bounded convergence. This already proves divergence for $T=o(L_N)$. The fixed-time limit alone cannot justify adding the opening chord to the long mean at the boundary. That addition is the point of Sections 3–5.

## 1. Give the equality a thickness

Put $h=ab-cd$. For $h\ne0$ let $R_N(h)$ count those quadruples. We have

```math
R_N(h)\le 4N^2\sum_{g\mid |h|,\, g\le N}\frac1g.
```

Indeed write $a=gu,c=gv$ with $u,v$ coprime. Then $g\mid h$ and $ub-vd=h/g$. If $m=\max(u,v)$, successive solutions in $(b,d)$ differ by $(v,u)$. There are at most $\lceil N/m\rceil$ solutions and at most $2m$ pairs at level $m$. Since $m\le N$, their product is at most $4N$. There are at most $N/g$ levels. This proves the bound. In particular, for $Y\ge1$,

```math
\sum_{0<|h|\le Y}R_N(h)\le 8\zeta(2)N^2Y.
```

For the part with $g>G$, replace $\zeta(2)$ by $\sum_{g>G}g^{-2}$. This uniform tail estimate will allow us to work one fixed gcd at a time.

## 2. A short proof of uniform sufficiency

For a smooth compactly supported weight $w$ write $\widehat w(\xi)=\int_{\mathbb R}w(s)e^{i\xi s}\,ds$. Let $H=N^2/T$. Expand the fourth power and integrate on the whole line. The equal products contribute $TE_N\int w$ to the integral against $w((t-A)/T)$. Each unequal pair contributes

```math
T e^{iA\log(ab/cd)}\widehat w\big(T\log(ab/cd)\big).
```

Since $|\log(ab/cd)|\ge |h|/N^2$, two integrations by parts bound the absolute sum of the unequal contributions by

```math
C_w T\sum_{h\ne0}R_N(h)(1+|h|/H)^{-2}\ll_w TN^2H=O_w(N^4).
```

Indeed take $|h|\le H$, then the shells $2^jH<|h|\le2^{j+1}H$ for $j\ge0$. A shell contributes at most a constant times $N^2H\,2^{-j}$ before multiplication by $T$. Shells below one are empty. The same proof bounds the tail $|h|>BH$ by $O_w(N^4/B)$ for $B\ge1$.

Sandwich the indicator of $[0,1]$ between nonnegative smooth compactly supported functions whose integrals differ by less than $\varepsilon$. For instance convolve slightly enlarged and shortened intervals with a smooth nonnegative kernel of integral one and still smaller support. Since $F_N\ge0$, the normalized error is at most

```math
\varepsilon+O_{\varepsilon}\left(\frac{N^4}{TE_N}\right).
```

Take $N$ to infinity first and then $\varepsilon$ to zero. The start $A$ never entered an absolute bound. This proves assertion 1 without the boundary lemma.

## 3. Where do the near coincidences lie?

**Averaged determinant lemma.** Suppose $H\to\infty$ and $H=o(N^2)$. For continuous $f$ on $[0,1]\times\mathbb R$ supported in $|y|\le B$,

```math
\frac1{N^2 H}\sum_{ab\ne cd} f\left(\frac{cd}{N^2},\frac{ab-cd}{H}\right)
\ \longrightarrow\
2\int_{[0,1]^3}\int_{\mathbb R} f(srz,y)\,dy\,ds\,dr\,dz.
```

The first coordinate on the right is a product of three independent uniform coordinates. This is a count averaged over growing gaps. It makes no assertion about equidistribution at a single fixed gap.

### A. Restrict the variables

By Section 1 it costs $O_f(1/G)$ after normalization to omit $g>G$. For fixed $g$, omit $m=\max(u,v)\le\delta N/g$. The bound $4N$ per level per nonzero gap divisible by $g$ shows a cost $O_f(\delta/g^2)$. The case $a=c$ has $u=v=1$ and is covered for large $N$.

Work first with $a>c$. Put

```math
s=gu/N,\quad r=v/u,\quad z=d/N,\quad k=h/g,\quad y=gk/H.
```

Thus $s\ge\delta$, $0<v<u$, $(u,v)=1$, and

```math
d\equiv-k\bar v\pmod u,\qquad
\frac bN=rz+\frac{yH}{sN^2},\qquad \frac{cd}{N^2}=srz,
```

where $\bar v$ is the inverse modulo $u$. Set $\theta=\{-k\bar v/u\}$ in $[0,1)$. The possible $d$ have $z=(s/g)(j+\theta)$ with integer $j\ge0$, retaining $0<z\le1$. Only $0\le j\le g/\delta$ need be tried.

### B. The averaging that removes the inverse

For fixed $g,\delta,B$, the discrete measures

```math
\frac1{N^2H}\sum_{\delta N/g\le u\le N/g}
\sum_{1\le v<u,\, (u,v)=1}
\sum_{0<|k|\le BH/g}
\delta_{(s,r,y,\theta)}
```

converge on the indicated box to the measure

```math
\frac{s}{g^3\zeta(2)}\,ds\,dr\,dy\,d\theta.
```

Here the subscripted delta denotes a unit point mass. To check this, restrict $s,r,y$ to arbitrary intervals and test the last variable by $e^{2\pi i l\theta}$.

For $l=0$ the count of reduced fractions $v/u$ in an interval $I$ is $|I|\varphi(u)+O(\tau(u))$ by inclusion and exclusion. Here $\tau$ counts divisors. The count of $k$ in a $y$ interval $J$ is $|J|H/g+O(1)$. Use

```math
\sum_{u\le X}\varphi(u)=\frac{X^2}{2\zeta(2)}+O(X\log(2X)),\qquad
\sum_{u\le X}\tau(u)=O(X\log(2X)).
```

The first estimate follows by counting coprime pairs in the square with $\sum_{d\le X}\mu(d)\lfloor X/d\rfloor^2$ and halving off the diagonal. The second counts products at most $X$. Substitution gives precisely the stated density.

For fixed $l\ne0$, let $K$ be the selected integers $k$. By Cauchy–Schwarz, enlarging the inverse residues to all residues **after squaring**, the absolute sum at each $u$ is bounded by

```math
\sqrt u\left(\sum_{q\bmod u}\left|\sum_{k\in K} e^{-2\pi i l kq/u}\right|^2\right)^{1/2}
=u\sqrt{P_u}.
```

Here $P_u$ counts ordered pairs $k,k'\in K$ satisfying $u\mid l(k-k')$. For each $k$, the eligible $k'$ are spaced by $u/\gcd(u,l)$. The count of pairs is $O_{B,g,l}(H+H^2/u)$. Summing over $u$ and dividing by $N^2H$ gives $O_{B,g,l}(H^{-1/2}+N^{-1/2})$. This tends to zero even when $H$ grows only logarithmically.

Trigonometric approximation in $\theta$ and interval approximation in the other variables give the asserted convergence. Equivalently first get convergence on boxes, approximating interval indicators on the circle from above and below. Bounded tests with discontinuities on sets of limiting measure zero are then permitted.

### C. Recover the missing coordinate

For each of the finitely many $j$, retain $0<z\le1$ and $0<b/N\le1$. The correction to $rz$ tends to zero uniformly on this truncated box. The boundary surfaces $z=0,1$ and $rz=0,1$ have measure zero, so the moving restriction can be replaced by its limit. This follows by covering these surfaces by arbitrarily thin fixed neighborhoods before taking the limit. Almost everywhere with $0<z<1$ the condition on $rz$ is automatic.

Summing over $j$ and integrating $\theta$ now gives

```math
\sum_{j\ge0}\int_0^1 \mathbf{1}_{0<z\le1} f(srz,y)\,d\theta
=\frac gs\int_0^1 f(srz,y)\,dz.
```

The density becomes $1/(g^2\zeta(2))$. For $a<c$ interchange $(a,b)$ with $(c,d)$. The gap changes sign and the first coordinate changes by at most $BH/N^2$, negligible by uniform continuity and Section 1. Integration in $y$ is symmetric. Let $\delta$ decrease to zero, then $G$ increase to infinity. The sum of the gcd weights is one. This proves the lemma.

## 4. Read the coefficient at the boundary

Assume $T\to\infty$ and $T=o(N^2)$, so that the lemma applies with $H=N^2/T$. Set $A=0$. Divide the unequal contribution in Section 2 by $N^4$. It becomes the normalized sum in the lemma with test

```math
\widehat w\left(T\log\left(1+\frac{y}{Tx}\right)\right),\qquad x=cd/N^2.
```

On $|y|\le B$, $x\ge\eta>0$, this converges uniformly to $\widehat w(y/x)$. The omitted region $x<\eta$ within this strip has vanishing limiting mass as $\eta\downarrow0$ by the lemma, since $srz=0$ has measure zero. The gap tail costs $O_w(1/B)$ by Section 2. The limiting integral also has integrable tails by rapid decay. Fourier inversion therefore gives

```math
2\int_{[0,1]^3}\int_{\mathbb R}\widehat w(y/(srz))\,dy\,ds\,dr\,dz
=2\cdot 2\pi w(0)\left(\int_0^1 s\,ds\right)^3
=\frac{\pi}{2}w(0).
```

In particular

```math
\frac1{N^4}\int_{\mathbb R} w(t/T) F_N(t)\,dt
=\frac{TE_N}{N^4}\int w+\frac{\pi}{2}w(0)+o_w(1).
```

## 5. Do not smooth across the wrong endpoint

For $T=O(L_N)$ the coefficient $TE_N/N^4$ stays bounded. Approximate the indicator of $[-1,1]$ from above and below by smooth compactly supported functions **both equal to one near zero**. Their integrals can approach two arbitrarily closely. Positivity squeezes the normalized integral to $2TE_N/N^4+\pi/2+o(1)$. Since $F_N$ is even, halve this expression. That proves assertion 2.

For a fixed scaled interval $[\alpha T,\beta T]$ with $0<\alpha<\beta$, both smooth approximations can vanish near zero. Its integral is $(\beta-\alpha)TE_N+o(N^4)$ in the same range. At the critical scale this gives relative agreement even though the window beginning at zero fails. When $T=o(L_N)$ this last error alone is too large to infer relative agreement.

## What the earlier fourth-moment estimate gives

[Dong, Wang, Zhang and Zhao, Theorem 1.4(iii), version 2](https://arxiv.org/html/2612.12677v2) identify the same scale and a two-sided constant. Their supremum is over bounded coefficients on a translated interval. Here is the exact overlap.

Suppose $T$ tends to infinity and $T=o(L_N)$. Set $U=2\max(T,N)$ and take the coefficients $a(n)=n^{-3iU/2}$. The interval $[U,2U]$ becomes $[-U/2,U/2]$. Evenness and positivity give

```math
2\int_0^T F_N(t)\,dt \le \int_{-U/2}^{U/2}F_N(t)\,dt
\le (\pi/2+o(1))N^4.
```

For each fixed $t$, the Riemann sum for $x^{it}$ gives $F_N(t)/N^4\to(1+t^2)^{-2}$. Integrate first over a fixed initial interval, using the bound one, then let its endpoint grow. The matching lower bound is $\pi/4$. Thus the short-window constant follows from their theorem.

The questions to compare separately are uniform asymptotic equivalence for all long windows and the additive contribution when $T/L_N$ tends to a finite positive constant. [Ganguly and Guria](https://arxiv.org/abs/2508.14793) study nonzero determinants with smooth weights. Section 3 needs the location of the product as well as the gap. A total count alone does not supply that joint distribution. Priority remains open.

## Points for independent review

- Check the normalization $s/g^3$ before integrating the inverse residue, and the factor $g/s$ after it.
- Try to break the averaging argument when $H$ grows as slowly as $\log N$. No individual incomplete inverse sum is assumed small.
- Check the two orders of truncation and the endpoint factor of two. The limiting mass at zero makes a direct discontinuous test there unsafe.
- Look for earlier results on this unweighted initial segment, including near determinants averaged over shifts. A proof here would not by itself establish novelty.

The geometric step is the old one from Chapter 91. Equal products put two lattice points on one ray. Unequal products enclose a parallelogram of integer area $|h|$. A finite clock hears some of those thin parallelograms too.
