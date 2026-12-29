#set page(width:210mm,height:270mm,margin:(x:23mm,y:23mm),header:context [#set text(size:9pt,fill:rgb("#00675f"))
ARITHMETIC TENSOR GEOMETRY   /   LXXXIV #h(1fr) REVIEW DRAFT   ·   #counter(page).display()
#line(length:100%,stroke:.5pt+rgb("#00675f"))])
#set text(font:"Georgia",size:11.4pt,fill:rgb("#142d40"))
#set par(leading:.58em,spacing:.72em)
#show heading: set text(fill:rgb("#00675f"))
#show link: set text(fill:rgb("#00675f"))
#let note(x)=block(width:100%,fill:rgb("#e7f4f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:4pt,text(size:12pt,weight:"bold",fill:rgb("#00675f"),x))
= The price of preserving distinctions
#text(size:13pt)[Reversible row support for projective permutation modules]

#text(size:9.5pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · proofs, checks and text]

#note[*Abstract.* Two actions can have identical cycle data for every element, yet translating coordinates while respecting every action can require wide reads. We minimize the product of the maximum row supports of a linear intertwiner and its inverse. For points and hyperplanes this gives an exact coefficient-dependent distance. Over the projective plane of order three the product is 52 over the rationals and 117 after allowing only powers of three as denominators. Every residue field of that localization gives at most 81.]

#sub[1   Which measurements supply a ruler?]
Consider a static state $x in [0,1]$ with the same reading $x$ at each time. The metrics $d_a(x,y)=abs(x^a-y^a)$, $a>0$, give the same continuity and exact predictions. Identity evolution is isometric for each. Yet $d_2(0,x)/d_1(0,x)=x$ tends to zero. The metrics are abstractly isometric, but no uniform two-sided comparison works under the identification that preserves readings. Minimal continuous prediction alone leaves the scale open [1].

For a different experiment charge $c(n)$ for access to an alphabet of $n$ messages. Assume a finite nonnegative price, nonzero somewhere, nondecreasing in cardinality, with $c(m n)=c(m)+c(n)$. Then
$ c(n) = c(2) log_2 n. $
Indeed $2^j <= n^t < 2^(j+1)$ for $j=floor(t log_2 n)$. Apply monotonicity, divide by $t$, and let $t$ grow. This standard counting argument fixes the unit up to scale. We use natural logs.

Without cardinality order, any positive prime prices extend additively to products. Unit price per prime and price $log p$ both give discrete metrics on positive integers by summing absolute valuation differences with those weights. Their ratios on $(1,p)$ are unbounded in one direction. Composition alone does not distinguish them.
#pagebreak()
= Two operational metrics
#sub[2   Recover a residue]
A sender knows an integer $z$. A receiver knows $z mod m$ and wants $z mod n$. Fixing the first reading leaves precisely $n/gcd(m,n)$ possible second readings, by varying $z$ by multiples of $m$. Distinct outputs require distinct messages. Numbering the compatible outputs separately for each shared first reading attains the bound. Adding the reverse price gives
$ d(m,n)=log (op("lcm")(m,n)/gcd(m,n))
= sum_p abs(v_p(m)-v_p(n)) log p. $
This is the familiar lattice valuation distance. For a finite group and left cosets $g H,g K$, a fixed first coset meets $[H:H inter K]$ second cosets. The same argument gives the subgroup index metric [2]. With uniform $g$, each possible second answer has the same conditional probability, giving the corresponding entropy interpretation [3]. Prices here measure alphabet size before rounding to whole bits.

#sub[3   Translate a whole system of actions]
Fix a finite group $G$, nonempty finite $G$-sets $X,Y$, and a field $F$. A translation is an invertible linear map $T:F^X -> F^Y$ commuting with the actions, in the sense $T g_X=g_Y T$ for all $g$. Write $w(T)$ for the greatest number of nonzero entries in any row in the point bases. Set
$ P_F(X,Y)=min_T w(T) w(T^(-1)), quad D_F=log P_F, $
with missing minima infinite. This counts direct input coordinates per output in each direction. It ignores coefficient size, shared computations and auxiliary stages.

#note[*Proposition.* $D_F$ is an extended metric on isomorphism classes of finite nonempty $G$-sets.]
Composition reads a union of at most $w(S)$ rows each of width at most $w(T)$, so $w(S T)<=w(S)w(T)$. Apply this also in reverse. Inversion gives symmetry. Width one for an invertible matrix forces a permutation pattern, whose support is equivariant, giving a $G$-bijection. Conversely a bijection costs one in product units. Relabelling merely permutes rows and columns. The proof works over integral domains too.
#pagebreak()
= How symmetry forces wide reads
#sub[4   A bound from a single pair]
For transitive actions of equal size $n$, let $r$ be the smallest size of a diagonal orbit in $X times Y$ divided by $n$. Its projection to either factor has constant fiber size $r$ for a minimizing orbit. An equivariant matrix has constant entries on each orbit. Any nonzero such matrix therefore reads at least $r$ coordinates per row, in either direction. Thus $D_F >= 2 log r$.

If $X=G/H$ and $Y=G/K$, the stabilizer of $(H,g K)$ is $H inter g K g^(-1)$. Orbit counting gives
$ r=min_g [H:H inter g K g^(-1)]. $
Since the two subgroups have equal order, $2 log r$ is exactly the least subgroup index distance to a conjugate. Invertibility can make the actual cost strictly larger.

#sub[5   Points and hyperplanes]
Take $G=op("GL")_d(FF_q)$ for a prime power $q$ and $d>=3$. Use the points and hyperplanes of projective dimension $d-1$. Write $A$ for incidence with hyperplane rows and $B=J-A$ for nonincidence, with $J$ all ones. Extending an adapted basis shows that incidence and nonincidence are the only two pair orbits. Put
$ n=(q^d-1)/(q-1), quad k=(q^(d-1)-1)/(q-1), quad h=n-k=q^(d-1), $
$ lambda=(q^(d-2)-1)/(q-1), quad delta=k-lambda=q^(d-2), quad mu=h-delta. $
Counting lines in each hyperplane and each distinct intersection gives
$ A A^top = delta I + lambda J, quad B B^top=delta I+mu J, $
$ A B^top=B A^top=delta(J-I). $
Indeed two complements intersect in $n-2k+lambda=mu$ points. Here $r=k<h$. Over the rationals $A$ is invertible by positive definiteness. Hence the actions have equal traces on every power of each element. Counts of fixed points of powers recover cycle counts successively by divisibility. This classical projective example underlies arithmetic equivalence and transplantation [4–6].
#pagebreak()
= Exact reversible support
#sub[6   The coefficient field matters]
#note[*Theorem.* Test zero in the coefficient field $F$, and count supports as ordinary integers. If $delta=0$ then $P_F=infinity$. Otherwise take the smaller of the following available products.

#table(columns:(1fr,1fr,1fr),stroke:.4pt,
[Candidate],[Available when],[Product],
[$A$],[$k != 0$],[$k^2$ if $lambda=0$, else $n k$],
[$B$],[always],[$h^2$ if $mu=0$, else $n h$])]

*Proof.* Every translation and its inverse have the form
$ T=u A+v B, quad S=x A^top+y B^top. $
For $T S$ the diagonal entry is $k u x+h v y$ and each off-diagonal entry is $lambda u x+delta(u y+v x)+mu v y$. Subtraction gives
$ 1=delta(u-v)(x-y), $
proving the exclusion. Otherwise $h$ is nonzero since it is a power of $q$. For $A$, a zero row sum rules out invertibility. If $k$ is nonzero, $A A^top$ acts by $delta$ on the quotient by constants and by $k^2$ on constants. Both are units. This filtration argument also works when the characteristic divides $n$. Replace $k$ by $h$ for $B$.

An inverse of $A$ supported only on nonincidence would give zero diagonal. It is supported only on incidence exactly when $lambda=0$, by the Gram identity. In every other invertible case it has full rows. The same calculation for $B$ uses $mu$. Finally, if either map is supported on one orbit, inversion symmetry places the pair on our list up to rescaling and transposition. If both are dense they cost $n^2$, which cannot improve the list. This proves optimality.

*Consequences.* Over $QQ$ we obtain $n k$, strictly above $k^2$. Over $FF_3$ with $q=2,d=4$ we have $lambda=3$ and $k=7$, so the lower bound $49$ is attained. Over the reals, requiring an orthogonal translation gives exactly $n^2$. Neither pure support is orthogonal up to scale, and $(A A^top)^(-1/2) A$ is an orthogonal intertwiner by equivariance of the positive square root.
#pagebreak()
= What the primes can tell us
#sub[7   One translation for every operation]
Over $ZZ$ reduction at a prime dividing $q$ excludes any inverse. Over $R=ZZ[1/q]$, both $delta$ and $h$ are units. The determinant of $B B^top$ is $delta^(n-1) h^2$, a unit, so $B$ is invertible. But $k>1$ is coprime to $q$. A scalar multiple of $A$ over $R$ has nonunit row sum and cannot be invertible, by reduction at a prime dividing $k$. The characteristic-zero inverse support calculation now gives $P_R=n h$.

#note[*Order three plane.* Here $(n,k,h,lambda,delta,mu)=(13,4,9,1,3,6)$. The rational optimum is $52$. Over $FF_2$ the incidence candidate disappears and the complement becomes self-inverse up to transpose, giving $81$. All other residue fields of $R$ give $52$. The single translation over $R$ costs $117$.]

These are residue-field comparisons. Over the 2-adic integers the same nonunit row sum and characteristic-zero support argument already force $117$. A vanishing inverse entry after reduction can hide a nonzero even coefficient. This example gives no failure of a local principle using all integral completions.

In any common Galois realization with group $G$, Frobenius cycles give the residue degrees at unramified primes. The pairs $(X,X)$ and $(X,Y)$ have identical separate cycle observations, yet rational prices $1$ and $n k$. Each cyclic action admits a matching permutation. A single matching permutation for all elements would contradict $r>1$. The finite group family has unbounded separation. No general realization over $QQ$ is assumed. The degree-seven arithmetic case is classical [4].

#sub[8   What to record]
Paper LXI studied simultaneous observations and integral index. Here even a rational equivalence has an optimal coordinate cost. Keeping the pair orbits, their sizes and the intersection counts for composing their incidence matrices suffices for this calculation. Separate lists of cycles discard those alignments. The next test is to minimize reversible support with three or more pair orbits, where a sparse combination can improve on every single orbit.
#pagebreak()
= Sources and verification
#sub[9   Scope of the contribution]
The logarithmic price, subgroup metric, arithmetic equivalence and projective incidence construction have precedents. The proposed contribution for review is the exact optimization of forward and inverse maximum row supports together, including the coefficient cases and localization comparison. A targeted search does not establish priority. No conclusion about general circuit size, intrinsic physical distance or the cost of learning a translation follows.

#sub[Selected literature]
[1] #link("https://arxiv.org/abs/2612.32411")[Sharma and Bhardwaj, _Topology Is All You Need in Latent Spaces_], Theorem 3. Minimal predictive representations motivate the distinction between topology and a chosen scale.

[2] #link("https://arxiv.org/abs/math/0510290")[Baumgartner, Rémy and Willis, _Flat rank of automorphism groups of buildings_]. The index metric on compact open subgroups includes the finite case. See also M. M. Deza and E. Deza, _Encyclopedia of Distances_, on lattice valuation metrics.

[3] #link("https://www.mit.edu/~6.454/www_fall_2002/dslun/chan_yeung.pdf")[Chan and Yeung, _On a relation between information inequalities and group theory_]. Uniform coset random variables.

[4] #link("https://www.math.ru.nl/~bosma/pubs/ANTS2002.pdf")[Bosma and de Smit, _On arithmetically equivalent number fields of small degree_]. See the point and line example in degree seven.

[5] #link("https://arxiv.org/abs/2104.01956")[Sutherland, _Stronger arithmetic equivalence_]. Local and integral comparisons of permutation modules.

[6] #link("https://backoffice.biblio.ugent.be/download/1019951/1028959")[Giraud and Thas, _Hearing shapes of drums_]. Incidence matrices and transplantation.

#sub[Reproduction]
Run #raw("python check.py") beside this source. It constructs actual point and hyperplane rows and tests pairs of coefficient directions up to rescaling in 24 small cases. The final attention example is a separate illustration. The Lean module #raw("ATG.PreservationPrice") checks the support union bound, a product bound, the contrast identity, its inverse consequence and the dense-side lemma. Orbit counts, the field classification and arithmetic interpretation remain manuscript arguments.
