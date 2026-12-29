# Interaction tensors and cohomological lifting
### Arithmetic Tensor Geometry · Research note · 28 December 2026

Ben Krueger proposed the geometric interpretation and directed the investigation. OpenAI Codex developed the arguments and computations. Working draft for review. No claim of priority or formal verification.

A surface may be bent while the map represented by a diagram remains unchanged. To record a physical or algebraic variation one must specify a family of maps. Its parameters describe the possible motions. Its coefficients measure the effects of those motions. In a complex a third question arises. Which effects can be absorbed by changing a representative?

Here is the smallest example. Work over a nonzero commutative ring $R$ with identity and put $A=R[x,y]/(x^2,y^2)$. Take the two-term cochain complex in degrees 0 and 1
$$
 A^2 \xrightarrow{D} A^2,\qquad D=\begin{pmatrix}1&x\\y&0\end{pmatrix}.
$$
At the origin $e_2$ generates the kernel. Along the $x$ axis it lifts to $(-x,1)$, along the $y$ axis to $(0,1)$. For a simultaneous lift $(a,b)$ with $b(0)=1$, the first row forces $a=-xb$. The second then gives $-xyb=-xy\ne0$. Every entry of $D$ has degree at most one. The obstruction has degree two.

The coefficient arises on passage through the first coordinate, a summand which is contractible at the origin. This is the elementary case of the construction in §5. There an arbitrary multilinear form occurs as the first obstruction. Sections 6–7 determine exactly how many intermediate coordinates its ordered representation requires, over the integers and at each finite arithmetic precision.

## 1. What is varied

Let $V_1,\ldots,V_d,W$ be finite free $R$-modules. A polynomial law $F$ from $\bigoplus_i V_i$ to $W$ will be evaluated over commutative $R$-algebras. Ordinary coordinate polynomials with their specified coefficients suffice. This convention matters over a finite field, where equality on rational points need not imply equality on infinitesimal extensions.

For a base point $a$, a nonempty subset $S$ and one direction $v_i\in V_i$ in each selected block, set
$$
 I_S F(a)(v_i:i\in S)=
 [\epsilon_S]F\left(a+\sum_{i\in S}\epsilon_i v_i\right),
 \qquad
 \epsilon_S=\prod_{i\in S}\epsilon_i,\quad \epsilon_i^2=0 .
$$
Use commuting degree-zero variables throughout. Put $I_\varnothing F=F(a)$. Expanding monomials shows that each selected direction enters exactly once. Thus
$$
 I_S F(a)\in W\otimes_R\bigotimes_{i\in S} V_i^\vee.
$$
This is the sense in which an interaction is a tensor. For a linear change in the output and independent linear substitutions in the inputs, its transformation rule is postcomposition on $W$ and pullback in every selected slot. The proof is substitution in the displayed coefficient. The identification of slots is part of the data. A change mixing slots can create mixed terms, as $z^2$ becomes $u^2+2uv+v^2$ under $z=u+v$.

For a smooth real map in affine coordinates this coefficient is the mixed directional derivative. A curved manifold generally requires further choices to separate derivative orders. Even on a line, reparametrizing $z=t+t^2$ changes the quadratic coefficient of the identity. If the first nonzero homogeneous piece has degree $r$, substitution by a pointed map with linear part $L$ transforms that piece by $L$ alone, since any nonlinear substitution raises the degree. This explains the special role of the **first surviving interaction**.

**Repeated directions.** In characteristic two $F(z)=z^2$ has zero mixed derivative on two square-zero copies of the same line. Nevertheless $F(t)=t^2$ survives modulo $t^3$. For repeated variation keep $[t^j]F(a+tv)$, the Hasse coefficient. In general the diagonal of the $j$-fold mixed derivative is $j!$ times this coefficient. Thus the multilinear observations need not recover the full jet integrally. The mixed construction below uses distinct blocks.

**A geometric qualification.** The graph of a function, its embedded curvature and its derivatives are different data. The second fundamental form of an embedded surface requires a normal projection. The diagram alone supplies none of these choices. A useful sheet would carry a family, a base point, boundary modules and a rule for allowed changes of coordinates.

## 2. Bits, infinitesimals and contraction

For parameters $\lambda_i\in R$ consider the free module algebra
$$
 A_\lambda=R[u_1,\ldots,u_d]/(u_i^2-\lambda_i u_i).
$$
Successive division by monic polynomials gives the basis $u_S$. Its multiplication is
$$
 u_Pu_Q=\left(\prod_{i\in P\cap Q}\lambda_i\right)u_{P\cup Q}.
$$
For an $R$-bilinear contraction $B$, extend scalars to $A_\lambda$. If $F=\sum F_Pu_P$ and $G=\sum G_Qu_Q$, then
$$
 [u_S] B(F,G)=
 \sum_{P\cup Q=S}\left(\prod_{i\in P\cap Q}\lambda_i\right) B(F_P,G_Q). \tag{1}
$$
This follows term by term and applies to evaluation, matrix multiplication, multiplication in a graded algebra and contraction over several shared indices. If one works with graded slots, permutations carry the usual Koszul signs. Our parameters have degree zero.

* At $\lambda_i=0$ only disjoint splittings remain. This is the mixed Leibniz rule.
* At $\lambda_i=1$ every covering pair contributes. Evaluation at the corners identifies the algebra with functions on the bit cube. For $f$ on corners the coefficient is
$$
 f_S=\sum_{P\subseteq S}(-1)^{|S|-|P|}f(1_P).
$$
Indeed $f(1_Q)=\sum_{S\subseteq Q} f_S$, whose inversion gives the formula.
* Over $\mathbb Z$ with $\lambda_i=p$, each repeated parameter in a pair of factors contributes a factor $p$. For a product of several factors the weight is $p^{\sum |P_j|-|\cup P_j|}$. Thus modulo $p^a$ terms with at least $a$ repetitions vanish. Terms of smaller weight may cancel. The exact valuation cannot be inferred from the supports alone.

For example $B(F,G)=FG$, $F=G=u_1$ gives coefficient $1$ on bits, $0$ for infinitesimals and $p$ in the third case. This is the smallest counterexample to using ordinary disjoint Leibniz on shared bits. The family interpolates multiplication laws. The substitution taking the idempotent generator to a square-zero generator is generally not an algebra homomorphism.

For an arbitrary function on an abelian group, a mixed finite difference is a corner coefficient on the sampled cube. It need not be multilinear in its step lengths. For $f(z)=z^3$ at zero the second difference is $3hk(h+k)$. It becomes a tensor of coefficients once the direction labels are taken as basis elements of free modules. That construction remembers the chosen sampling convention.

**Changes of the corner used as origin.** Replacing a bit by $1-u_i$ is an invertible integral basis change on its two-dimensional local function space. Hence the full coefficient table and the corner table have the same cut Smith factors, since Möbius inversion itself is a product of unimodular two-by-two maps. Individual supports can change. For instance $uv$ becomes $v-uv$. The width results below concern the entire chosen tensor.

## 3. Intersections and summation

Let $X,Y,Z$ be finite. Take two relations with indicator matrices $A_{xy},B_{yz}$. The set of solutions with fixed exterior labels is the fibre of their relational fibre product over $(x,z)$. Its cardinality is $\sum_y A_{xy}B_{yz}$. An integral contraction preserves this count. Boolean composition retains its nonemptiness. Over $\mathbb F_p$ a nonempty fibre of cardinality $p$ gives zero. The ring and the retained boundary labels therefore belong in the specification of the observation.

A shared variable and a summed index have distinct roles. The first enforces a common value across occurrences. The second eliminates an intermediate label. Formula (1) permits a shared deformation of both factors while summing over their intermediate label. If the summing map is fixed and linear, coefficient extraction commutes with it. A varying summing map must enter as another factor.

The same issue occurs with derived intersections. For $P=R[t]$ two copies of $P/(t)$ have ordinary tensor product $R$. The free resolution $P\xrightarrow{t}P$ gives after tensoring $R\xrightarrow{0}R$, with an additional $\operatorname{Tor}_1^P(R,R)=R$. For $P/(t)$ and $P/(t-1)$ the induced arrow is multiplication by 1 and both groups vanish. This calculation illustrates extra intersection data. An ordinary tensor network has no automatic access to derived tensor products.

## 4. Obstruction classes and their indeterminacy

Write $A=A_0$ for the square-zero-direction algebra of §1 and $J=(u_1,\dots,u_d)$. Let $(C^\bullet,d_0)$ be a complex of finite free modules, with a deformed differential
$$
 D=d_0+\sum_{\varnothing\ne P}u_PD_P,\qquad D^2=0 .
$$
Each $D_P$ has degree one. Thus for each $S$ the sum of $D_P D_Q$ over ordered disjoint splittings of $S$ is zero, with $D_\varnothing=d_0$. For a prescribed partial lift $z=\sum_{|Q|<r}u_Qz_Q$ of degree $n$ assume $Dz=0\bmod J^r$. At order $r$ the obstruction is
$$
 o_S(z)=\left[\sum_{\varnothing\ne P\subseteq S}D_Pz_{S\setminus P}\right]\in H^{n+1}(C,d_0),\qquad |S|=r. \tag{2}
$$
It is closed because the degree-$r$ part of $D^2z$ is $d_0$ applied to the displayed representative. Adding $\sum_{|S|=r}u_Sz_S$ changes each representative by $d_0z_S$. Hence simultaneous extension of this partial lift through order $r$ is equivalent to vanishing of all the classes (2).

Equivalently these are the coordinates of the connecting map for
$$
 0\to C\otimes J^r/J^{r+1}\to C\otimes A/J^{r+1}
 \to C\otimes A/J^r\to0,
$$
with differential induced by $D$. This identifies the domain as cohomology of **partial lifts**. Let $\pi$ be restriction from this domain to $H^n(C,d_0)$ and $\delta$ the connecting map. For $\alpha\in\operatorname{im}\pi$ the obstruction independent of the partial lift is the coset
$$
 \delta(\tilde\alpha)\bmod\delta(\ker\pi).
$$
Indeed all choices differ by $\ker\pi$. Zero in this quotient means that some choice extends. The quotient must be taken jointly in all the coordinates. Separate choices for distinct $S$ may be incompatible.

**Why the quotient matters.** In degrees 0 and 1 take $D=(0,x)$ and the class $e_1$. Both $e_1$ and $e_1+ye_2$ are lifts through degree one. Their order-two outputs are $0$ and $xy$. The second output alone would wrongly reject the class. The example in the introduction has no such ambiguity in its surviving coordinate.

**Products.** Suppose the deformed complex is a differential graded algebra, the product is $A$-bilinear and $D$ is a graded derivation. If $z,w$ are closed modulo $J^r$, then
$$
 \delta(zw)=\delta(z)[w_0]+(-1)^{|z|}[z_0]\delta(w).
$$
This follows by reducing $D(zw)$ modulo $J^{r+1}$, since $J$ annihilates $J^r/J^{r+1}$. The formula is for chosen partial classes. A bare family of cup products on a fixed complex of cycles can instead be multiplied directly in cohomology by (1). Moving the differential introduces the lifting problem (2).

The two-term examples also occur in genuine unital graded-commutative algebras. Adjoin an external unit to the complex considered as a square-zero ideal, with differential zero on scalars. Its product rule is immediate. This realization makes no assertion about nontrivial products among the ideal classes, Massey products or a particular arithmetic cohomology theory.


## 5. Realizing an interaction by elimination

For a two-term complex write the differential in blocks
$$
 D=\begin{pmatrix}H&U\\ V&W\end{pmatrix}
 \colon E\oplus X\longrightarrow E\oplus Y .
$$
Assume $H$ invertible, with $U,V,W$ zero at the origin. Invertibility of $H(0)$ suffices over a nilpotent parameter ideal by the finite geometric series. The equation in the first row has the unique solution $a=-H^{-1}Ub$ for each exterior input $b$. Substitution leaves the effective differential
$$
 S=W-VH^{-1}U. \tag{3}
$$
Invertible block row and column operations split the complex as $H\oplus S$. The $H$ summand is contractible. If $S$ begins in degree $r$, its degree-$r$ term on $b_0$ is independent of every higher correction to $b$. It gives the first possible obstruction. Invertible exterior basis changes act on this leading term by their constant terms. In particular, no compatible exterior frame change can remove a nonzero first term.

For a square-zero-direction algebra and $H=1-N$ with $N$ linear in the parameters, the inverse is $\sum_{j=0}^d N^j$. Each term contracts a sequence of hidden indices. If $N=\sum u_iN_i$, the coefficient of a square-free monomial in the corresponding power sums **all orders** of its labels. An ordered train represents a restricted wiring in which only the prescribed order passes through the layers.

**Realization theorem.** Let $d\ge2$ and let $T$ be any scalar multilinear form on $V_1,\ldots,V_d$. Suppose
$$
 T(v_1,\ldots,v_d)=G_1(v_1)G_2(v_2)\cdots G_d(v_d)
$$
where $G_i$ is linear with matrix size $w_{i-1}\times w_i$, $w_0=w_d=1$. Every tensor admits such a train, for instance by indexing all possible prefixes. There is a two-term complex with an affine-linear differential, with $w_i$ contractible pairs at layer $i$ at the origin, whose effective differential is precisely $u_1\cdots u_d T$.

**Construction.** Set $X=Y=R$ and $E=\bigoplus_{i=1}^{d-1}R^{w_i}$, extending scalars to $A$. Let $H$ have identity diagonal, blocks $-u_{i+1}G_{i+1}$ at $(i,i+1)$ and zeros elsewhere. Put $V=(-u_1 G_1,0,\ldots)$, $U=(0,\ldots,u_dG_d)^{\mathsf t}$ in block-column notation and $W=0$. The only route through $H^{-1}$ from the last hidden block to the first takes every superdiagonal once. Equation (3) gives the stated sign and coefficient, also for $d=2$ where $H=1$. At the origin $H$ is the identity. Every proper subfamily obtained by setting a parameter to zero lifts the exterior generator. The full family lifts it exactly when the evaluated scalar is zero. This proves the theorem.

This is a construction for ordered block chains, with no direct exterior term and no skipped layers. In this class elimination conversely gives exactly a train. The statement does not minimize the size of arbitrary presentations under unrestricted changes of the hidden complex.

**A distinct arithmetic obstruction.** Replacing the unit pivot in the introduction by $p$ over $\mathbb Z$ already prevents the $x$-axis lift of the generator. Its coefficient equation is $pa_x=-1$. The obstruction is the residue of $1$ in $\mathbb Z/p$. A rational elimination would produce $-xy/p$ and conceal the failure at degree one. Accordingly (3) must be used over the stated base ring.

## 6. One integral presentation for every precision

Fix the slot order and bases. At cut $i$, let $M_i$ be the integer matrix with rows indexed by the first $i$ labels and columns by the remaining labels. Write its positive Smith factors as
$$
 s_{i,1}\mid s_{i,2}\mid\cdots\mid s_{i,r_i}.
$$
A channel is one free scalar coordinate in the intermediate module. Width zero is allowed for a zero tensor. The cost measures the number of coordinates, without charging for integer bit lengths or the arithmetic used to construct the cores.

**Simultaneous width theorem.** For an integral tensor of positive mode sizes there is a single integral ordered train with widths $r_i$ whose reductions modulo every $m\ge2$ have the following property. Keep the first
$$
 w_i(m)=\#\{j:m\nmid s_{i,j}\} \tag{4}
$$
channels at each internal cut, restricting the adjacent cores to these same indices. The resulting train represents $T\bmod m$ and is separately minimal at every cut among all ordered trains over $\mathbb Z/m$. The original train is separately minimal over $\mathbb Z$.

**Lower bounds.** Splitting a train at cut $i$ factors $M_i$ through its $w_i$ channels. Over $\mathbb Z$ extend to $\mathbb Q$ to obtain $w_i\ge r_i$. Over $B=\mathbb Z/p^a$, the image is a submodule of the image of the left factor. The latter is generated by $w_i$ elements. Every submodule of a $w_i$-generated $B$-module has at most $w_i$ generators. Indeed take its preimage under a surjection from $B^{w_i}$ and apply Smith reduction to generators of that preimage, or lift to a subgroup of $\mathbb Z^{w_i}$. The Smith image of $M_i$ is a direct sum of nonzero cyclic ideals $p^bB$ for $b=v_p(s_{i,j})<a$. Each contributes one dimension to the image modulo $p$ times **the image itself**. Thus its generator count is exactly $w_i(p^a)$. Reducing a factorization modulo each prime power dividing $m$ gives the maximum of these lower bounds. Since the surviving indices form initial segments, that maximum is (4).

**Construction.** Start with the tensor as one residual row. At each site reshape the current residual rows, exposing the next label as part of the row index. Call the resulting matrix $F_i$. Its integral row span equals that of $M_i$. This is immediate at the first site. At a later site the operation takes all coordinate slices of a generating family. Each original slice is an integral combination of the new slices, and conversely, proving the assertion by induction.

Take unimodular matrices $P,Q$ with $PF_iQ$ in Smith form. Keep the first $r_i$ rows of $PF_i$ as the new residual matrix $R_i$ and the first $r_i$ columns of $P^{-1}$ as the next core, reshaped by the incoming channel and the exposed label. Their product before reshaping is $F_i$. Equal row spans have the same nonzero Smith factors, since their determinantal ideals coincide by multilinearity in the rows. Row $j$ of $R_i$ is $s_{i,j}$ times a row of $Q^{-1}$. Finish with the remaining residual as the final core.

**Simultaneous deletion.** For each modulus, every discarded residual row vanishes modulo $m$. To see why all cuts can be shortened at once, begin at the right end. Once the shortened suffix computes the correct remaining rows, contracting it against the preceding core computes each retained preceding row correctly, because every omitted term had a zero suffix. Induction to the first core proves the claim. This argument is essential when several adjacent cuts shrink. The lower bounds complete the proof.

**Consequences.** These profiles are invariant under independent unimodular substitutions in the slots, which act on a cut by invertible Kronecker products. Width at precision $p^a$ counts valuations strictly less than $a$. Thus $w_i(p^{a+1})-w_i(p^a)$ counts those equal to $a$, with $w_i(1)=0$. All prime-power profiles together with integer rank recover every Smith factor by matching sorted valuations. This describes cut information only. It is no classification of tensors up to changes of bases.

The theorem and §5 give a precise cost interpretation. In that ordered realization the minimum number of contractible pairs at the origin is $\sum_{i=1}^{d-1}w_i$, using the coefficient ring in question. Both directions follow from the equivalence with train cores. Over the integers one presentation admits all the indicated reductions without recomputing a basis.

## 7. A worked arithmetic interaction

Consider
$$
 T(x,y,z)=2x_1y_1z_1+3x_2y_2z_2+12x_3y_3z_3 .
$$
Both cuts have Smith factors $(1,6,12)$. The gcd of entries is 1, of the nonzero second minors 6, and of the maximal minors 72. The effective differential of §5 realizes this as a third-order obstruction invisible on every proper coordinate subfamily of the three blocks.

| Coefficients | First width | Second width | Contractible pairs in the ordered realization |
|---|---:|---:|---:|
| $\mathbb Z$ | 3 | 3 | 6 |
| $\mathbb Z/2$ | 1 | 1 | 2 |
| $\mathbb Z/3$ | 1 | 1 | 2 |
| $\mathbb Z/4$ | 2 | 2 | 4 |
| $\mathbb Z/6$ | 1 | 1 | 2 |
| $\mathbb Z/8$ | 3 | 3 | 6 |
| $\mathbb Z/9$ | 3 | 3 | 6 |
| $\mathbb Z/12$ | 2 | 2 | 4 |

Modulo six the visible first two summands occupy one channel. In fact
$$
 T=(2x_1+3x_2)(4y_1+3y_2)(4z_1+3z_2)\pmod 6.
$$
Every crossed term contains a multiple of six. The remaining coefficients are $32\equiv2$ and $27\equiv3$. The coordinates reused by the two prime components are independent by the Chinese remainder theorem. In contrast, modulo four the nonzero coefficient 2 requires a channel of its own even though it disappears over the residue field. Ordinary field ranks would miss it.

A smaller example shows why it is important to say which interaction is being measured. A bit function with just the coefficient of $u_1u_2$ nonzero can have a nonzero second interaction and train width one. Conversely the additive function $u_1+u_2$ has no mixed term and its full coefficient matrix has determinant $-1$. Interaction order and cut width measure different properties.


## 8. The precision of an observation

Let $f=\sum c_Su_S$ in the algebra of §2 with every $\lambda_i=p$, a prime. Its integral corner values are $g(Q)=f(p1_Q)$. Evaluation is legitimate because both 0 and $p$ solve $u^2=pu$. Then
$$
 \sum_{Q\subseteq S}(-1)^{|S|-|Q|}g(Q)=p^{|S|}c_S. \tag{5}
$$
Indeed $g(Q)=\sum_{S\subseteq Q}p^{|S|}c_S$. Consequently observations modulo $p^a$ determine $c_S$ precisely modulo $p^{\max(0,a-|S|)}$. Sufficiency follows by division after inversion. For necessity change just that coefficient by $p^{\max(0,a-|S|)}$. No sampled corner changes modulo $p^a$. This is exact for arbitrary coefficients of the reduced multilinear representative. A general polynomial with repeated powers has already undergone reduction in $A_\lambda$.

The coefficients of the multilinear representative in §5 can also be sampled by substituting $0,p$ in its polynomial expression before reduction. This is a comparison of two observations of the same polynomial. Evaluating a square-zero generator directly at the integer $p$ would be invalid.

**Width comparison.** Form full binary tensors $C=(c_S)$ and $G=(g(Q))$ and use the same cut. Write $w_C(a),w_G(a)$ for widths modulo $p^a$, extended by zero for $a\le0$. Then
$$
 w_C(a-d)\ \le\ w_G(a)\ \le\ w_C(a). \tag{6}
$$
For the upper bound apply the local evaluation matrices $\left(\begin{smallmatrix}1&0\\1&p\end{smallmatrix}\right)$ to each site of a train. For the lower bound apply their integral adjugates to a train for $G$. This represents $p^d C$ modulo $p^a$ at the same widths. By (4), multiplying all entries by $p^d$ shifts all nonzero Smith valuations by $d$. For a coefficient tensor supported entirely in order $r$, inversion gives precisely $p^r C$, hence $w_G(a)=w_C(a-r)$. The loss $d$ is sharp for the single full monomial. If the support is a mixture of orders, equation (5) still holds entrywise but different entries of a minor may have different scaling. In fact for any fixed minor of the Möbius-inverted cut, every determinant term has the same scaling, namely the sum of the cardinalities of its selected row and column labels. Minimizing these shifted valuations among minors of each size gives the successive determinantal valuations.

**An arithmetic instance.** Use the three blocks in §7 and sample each of the nine individual scalar coordinates at $0,p$. The monomials are square-free of order three. Across cuts between whole blocks the coefficient matrices are zero-padded copies of the two original unfoldings. At $p=2$ the coefficient widths for precisions $a=1,2,3$ are $1,2,3$. The sampled widths are zero through precision three and then $1,2,3$ at precisions four through six. Thus an integral obstruction can survive in the complex while all sampled values vanish at the available precision.

![Elimination in the introductory complex and the precision of the cubic interaction](plate.png)

The crossing at left is not a junction. The two arrows carry distinct entries of the differential. At right the shift by three digits comes from sampling a homogeneous trilinear form, independently of how its network was constructed.

## 9. Scope and further questions

The block calculation proves a statement about *realizing* a prescribed obstruction by a differential. Recovering intrinsic widths of a given complex requires fixing a class of presentations. If an arbitrary higher-degree direct entry $W$ is allowed, one may simply write $W=T$ with no hidden coordinates. Even allowing affine-linear entries, sharing a hidden space between orders can introduce sums of paths. The ordered lower bound in §6 has no automatic force in that setting.

A small test case for further research is to minimize the hidden dimension for a cubic interaction under affine-linear presentations with constant pivot identity, no direct term and unrestricted paths. One must enforce the simultaneous cancellation of constant, linear and quadratic terms. The unrestricted presentation can realize a sum of differently ordered products. A single ordered cut can then be a poor lower bound. For example $\sum_{i=1}^n x_i z_i\, y$ has widths $(n,n)$ in the order $x,y,z$ but $(n,1)$ in the order $x,z,y$ over a field. An invariant independent of a privileged order must account for this.

For a specific arithmetic cohomology construction a further step is to exhibit a complex, a parameter algebra and a differential compatible with the allowed deformations and with base change. The classes in (2) are ordinary connecting classes. They do not establish a comparison with synthetic arithmetic cohomology. They also need not define a multilinear law in varying directions if partial lifts have been chosen pointwise without a polynomial rule. The explicit realization avoids that issue.

## 10. Sources and evidence

* [Simon Willerton, *A diagrammatic approach to Hopf monads*](https://arxiv.org/abs/0807.0658). The motivating surfaces encode categorical structure. Differential data are added here.
* [Bertram and Souvay, *A general construction of Weil functors*](https://arxiv.org/abs/1111.2463). Context for evaluating smooth families on infinitesimal algebras. Section 1 uses direct polynomial expansion.
* [Björklund, Husfeldt, Kaski and Koivisto, *Fourier meets Möbius*, §2.5, (15)](https://kam.mff.cuni.cz/~matousek/cla/bjorklund-al-subsetconvolution.pdf). The covering product and ordinary subset convolution give the two endpoint operations in (1).
* [Stacks Project, *Homological Algebra*](https://stacks.math.columbia.edu/download/homology.pdf), [Crainic, *On the perturbation lemma, and deformations*](https://arxiv.org/abs/math/0403266), [Budur and Wang, *Cohomology jump loci of differential graded Lie algebras*](https://arxiv.org/abs/1309.2264). Background on connecting maps, transfer and deformation problems. Lifting a selected class differs from bounding the dimension of a cohomology group.
* [Oseledets, *Tensor-Train Decomposition*, Theorem 2.1](https://doi.org/10.1137/090752286). Unfolding ranks and simultaneous tensor-train construction over a field are classical. Compare [*Determinants vs. Algebraic Branching Programs*](https://arxiv.org/abs/2308.04599) for related representations of polynomials. Section 6 gives an elementary integral construction including compatible deletion at all moduli. Priority for this precise formulation remains unsettled.
* Project sources include [ATG Paper XXII](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/127041b7ef9f317897c8e7673b46a6cc4b1c5a3a/notes/visibility/paper-xxii-beyond.tex) on first differences, [Paper L](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/127041b7ef9f317897c8e7673b46a6cc4b1c5a3a/notes/visibility/paper-l-paradox.tex) on wiring, and [the external reading guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/127041b7ef9f317897c8e7673b46a6cc4b1c5a3a/notes/applied-atg/synthetic-arithmetic-cohomology.md). The indexed [ATG.Port.contraction](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/bcdf244fd9c76c5308383248fcdf7a9ddd4898c4/lean/ATG/Contraction.lean#L16-L30) concerns a specific integer wire sum. Its recorded dependencies are wire and join. It does not certify the theorems here. No new Lean proof is claimed.

[Implementation](train.py) · [Reproduction script](verify.py) · [Recorded output](checks.txt). Run Python 3.10 or newer with SymPy 1.14.0 and execute `python verify.py` in this directory. The code builds dense integral trains, so it is intended for small exact examples. The comparison against full unfolding Smith forms uses the same mathematics library by another route. Entrywise evaluation and finite enumeration are separate checks. The proofs above supply the general arguments.
