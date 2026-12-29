#let ink=rgb("#142f40")
#let sea=rgb("#006965")
#let rust=rgb("#a54020")
#set page(width: 179mm,height: 248mm, margin:(x:17mm,top:19mm,bottom:19mm),header:context [
#set text(font:"Arial",size:8pt,fill:sea)
ARITHMETIC TENSOR GEOMETRY #h(1fr) INTERACTION TENSORS    /    II
#v(-4pt)
#line(length:100%,stroke:0.5pt+sea)
],footer:context [
#set text(font:"Arial",size:8pt,fill:ink)
Research draft    ·    28 December 2026 #h(1fr) Adjacency and locality     /     #counter(page).display()
])
#set text(font:"Libertinus Serif",size:11pt,fill:ink,lang:"en")
#set par(justify:true,leading:0.56em,spacing:0.76em)
#set heading(numbering:"1.")
#show heading.where(level:1):set text(size:16pt,fill:sea)
#show heading.where(level:2):set text(size:12pt,fill:ink)
#show link:set text(fill:sea)
#let tag(s)=text(fill:sea,weight:"bold",s)
#let shade(body)=block(width:100%,inset:9pt,fill:rgb("#edf4f1"),body)
#text(size:23pt,weight:"bold")[Adjacency, interaction and locality]
#v(3pt)
#text(size:13pt,fill:sea)[Cohomological obstruction and arithmetic visibility in Bell experiments]
#v(4pt)
#text(size:9pt)[Ben Krueger proposed the questions and directed the investigation. OpenAI Codex developed the arguments, exposition and computations. Draft for mathematical review.]

Four parties each choose one of two measurements and record a bit. For each of the sixteen settings the probabilities of the sixteen joint outcomes are either $1/32$ or $3/32$. Every proper subset of parties sees independent fair bits. Consider two such experiments. Divide the parties into any two groups. In each division, suitable relabelling within the groups makes the two probability tables identical.

In one experiment a shared classical random variable suffices for the four separated parties. In the other, the value of a Bell functional is twice its classical bound. Both experiments admit quantum realizations.

#image("plate.svg",width:100%)
#text(size:9.4pt)[*Figure 1.* Edges specify quadratic terms in the dependence of outcome parity on the settings. They are not signalling channels. The vertical line marks the common visibility. The two graphs have the same binary crossing rank at every proper cut.]

The distinction concerns the order of two operations. One may first put several parties together and then ask for a factorization. Alternatively one may require a single factorization by the original parties and afterwards assemble its factors into groups. The latter requirement imposes compatibility between the descriptions at different cuts.

The aim is to relate three quantities. A cohomology class records those interactions which local changes of outcome labels cannot remove. A norm of its sign function measures the cost of a signed contraction. Integer coefficients determine when the interaction can first be detected at finite precision. The relevant notions of visibility will be distinguished throughout.

= The experiment and its allowed contractions

Let $n>=2$ and $X=bb(F)_2^n$. Write $x_i$ for the setting at site $i$ and $a_i$ for its outcome. All arithmetic in exponents of $(-1)$ is binary. Let $f:X -> bb(F)_2$, $g(x)=(-1)^(f(x))$, and $0<=t<=1$. The family of interest is
$ P_(f,t) (a|x)=2^(-n) (1+t g(x)(-1)^(sum_i a_i)). quad quad (1) $
Summing over any one outcome cancels the second term. This proves normalization, uniformity of each proper marginal and no-signalling, the independence of a group's marginal from settings outside the group. The expectation of the product of the outcome signs is $E(x)=t g(x)$. The parameter $t$ is the experimental visibility. At $t=0$ the choice of $f$ is unobservable.

Bell locality means the existence of a probability distribution $mu$, independent of the settings, with
$ P(a|x)=sum_lambda mu(lambda) product_(i=1)^n P_i (a_i|x_i,lambda). $
All variables are finite here. Sampling in advance the response at each possible local setting absorbs private randomness into the shared variable. Each deterministic site then carries two bits $b_i,s_i$ and returns $b_i+s_i x_i$. Its product of signs is $(-1)^b chi_s (x)$, where $b=sum_i b_i$ and $chi_s (x)=(-1)^(s dot x)$.

Conversely, given a deterministic product of this form, choose the vector of offsets uniformly subject to the prescribed parity $b$. For each setting this makes the output uniform on the required parity fibre. Thus a convex decomposition of $E$ into signed characters realizes the entire table in (1). For arbitrary distributions a test of the highest correlator alone need not decide locality. The uniform lower marginals are essential here.

#tag[Contraction.] The hidden variable is copied into each factor, then summed. Allowing negative weights, allowing settings to influence the weight, or allowing a response to depend on another party's setting changes the problem. A graph of shared indices alone specifies none of these restrictions. In particular no-signalling, Bell locality, and locality after grouping have different quantifiers.

= The parity obstruction

At $t=1$ the support of each setting is an affine parity equation. A global choice of outcomes for the $2n$ measurements amounts to solving
$ (D b)(x)=sum_i b_(i,x_i)=f(x). $
Here $b_(i,j)$ denotes an outcome assigned to the measurement $(i,j)$, independently of the context in which it is used. The image of $D$ is exactly the space of affine Boolean functions. Indeed $b_(i,x_i)=b_(i,0)+(b_(i,1)+b_(i,0))x_i$, and all affine functions arise in this way.

== An incidence graph with coefficients

There is a geometric realization of the cokernel. Form a bipartite graph with measurement vertices $(i,j)$, context vertices $x$, and edges from $(i,x_i)$ to $x$. A measurement vertex carries one bit. A context vertex carries a vector in $K=ker(sum\:bb(F)_2^n -> bb(F)_2)$. Each edge carries one bit. Restrict from a measurement by the identity and from a context by its corresponding coordinate. For this cellular sheaf the degree-zero coboundary is
$ (partial (b,k))_(x,i)=b_(i,x_i)-k_(x,i). $
There are no two-cells. Quotienting edge cochains by all the $k_x$ first leaves their sums at each context. The remaining quotient is therefore
$ H^1 = "coker" partial  ≅ bb(F)_2^X / "im" D. $
For each context choose an outcome vector of parity $f(x)$. Its edge entries define a class independent of these choices, since any change has even parity. The class vanishes exactly when a global assignment exists. This coefficient system encodes parity constraints. It is different from ordinary constant coefficients on the graph and from the general Čech obstruction of Abramsky, Mansfield and Barbosa [3].

== Interaction coordinates

The unique multilinear Boolean polynomial of $f$ has coefficients
$ c_S=sum_(U subset.eq S) f(1_U) quad ("in " bb(F)_2), quad f(x)=sum_S c_S product_(i in S)x_i. $
Here $1_U$ is the corner supported on $U$. Subset inversion proves the identities. Consequently the $2^n-n-1$ coefficients of orders two and higher are coordinates of the cohomology class. Equivalently these are anchored iterated differences in distinct slots. Changing a local outcome by any function of its own setting adds an affine function, leaving precisely these coordinates unchanged.

For two parties the single coordinate is $f(00)+f(01)+f(10)+f(11)$. Each individual assignment occurs twice in this sum, so a value of one forbids a global solution. For $f=x_1 x_2 x_3$, all anchored coefficients of order two vanish, while the third difference is one. Restricting the third setting to one exposes a pair interaction. Anchored incidence and possible influence after conditioning are different observations.

#shade[*Support and probability.* At $0<t<1$ every outcome has positive probability at every setting. The support then admits every global assignment. The parity class calculated above belongs to the sign of the correlator, or to the associated noiseless support. It cannot be inferred as an obstruction to sections of the noisy support. The following norm supplies the missing probability information for (1).]

= A metric on interaction classes

Use normalized Walsh coefficients and their absolute sum
$ hat(g)(s)=2^(-n) sum_x g(x) chi_s (x), quad L(f)=sum_s abs(hat(g)(s)). $
Adding an affine function to $f$ translates the Walsh spectrum and possibly reverses every sign. Thus $L$ descends to the parity quotient.

#tag[Proposition 1 · Bell threshold.] The table (1) is Bell-local precisely when $t L(f)<=1$. Among all normalized signed decompositions into deterministic strategies the minimum sum of absolute weights is $max(1,t L(f))$.

*Proof.* Group the strategies by slope $s$ and product sign. The difference of the two aggregate weights is necessarily $t hat(g)(s)$ by Fourier inversion. The triangle inequality gives the second lower bound and total mass one gives the first. Put mass $t abs(hat(g)(s))$ at the required sign for each slope. If the sum is below one, add equal positive weights at opposite signs of a single slope. If the sum is above one, reduce the total by the excess. This can be done at fixed differences. For a positive difference $u$ choose weights $(u-v,-v)$ with $0<=v<=u$, and reverse the two entries for a negative difference. Each pair still costs $u$ in absolute mass and its sum is $u-2v$. Choose the $v$'s with sum equal to half the excess. Uniform offsets of fixed parity give (1) in either case. $square$

The threshold is the Werner–Wolf full-correlation criterion [1] in the present coordinates. The signed construction specifies the normalization cost. It also shows why finding a signed lift does not settle the positive problem.

#tag[Corollary.] On the parity quotient,
$ d([f],[h])=log_2 L(f+h) $
is a translation-invariant metric. Indeed Parseval gives $L>=1$, with equality exactly for a single signed character. Pointwise multiplication of signs gives convolution of their spectra. The triangle inequality follows from submultiplicativity of the absolute sum. Symmetry follows from characteristic two. For disjoint sets of variables, spectra are tensor products, so distances from zero add under independent parity composition.

In particular the maximum local visibility equals $2^(-d([f],0))$. This is a metric on sign classes for the specified experiment, not a distance in physical space or a general measure of contextuality.



= Arithmetic of shared settings

The interaction tensor in a Boolean model multiplies by covering products. For $x_S=product_(i in S)x_i$ one has $x_P x_Q=x_(P union Q)$. If two response families have coefficients $A_P,B_Q$ and $B$ is any fixed bilinear contraction, the coefficient of $x_S$ in their contraction is $sum_(P union Q=S) B(A_P,B_Q)$. Finite summation over a hidden variable commutes with coefficient extraction. Replacing bits by first-order commuting infinitesimals would remove every term with overlapping supports. It would change the experiment.

Write $cal(E)$ for the nonempty monomials of $f$, discard the constant by a global sign convention, and work over the integers with idempotent coordinates. Then
$ g=product_(e in cal(E)) (1-2x_e), quad [x_S]g=sum_(F subset.eq cal(E),⋃ F=S) (-2)^(abs(F)). $
Here $⋃ F$ means the union of the selected edges. A sign change of the constant multiplies the entire expression by $-1$. If $rho(S)$ is the smallest size of a cover with union exactly $S$, this coefficient is divisible by $2^(rho(S))$. Equality of valuations holds precisely for an odd number of minimum covers. With no cover the coefficient is zero. In particular, for degree $r>0$, it vanishes modulo $2^a$ whenever $ceil(abs(S)/r)>=a$. Two disjoint quadratic edges, for example, give a fourth-order integer coefficient of four even though the phase has degree two. For a four-cycle the two minimum covers cancel at that precision.

There is an exact recovery statement. For nonempty $S$, $[x_S]g$ modulo four equals $2 c_S$ modulo four. All signs agree modulo two. Thus two binary digits of the *labelled sign table* recover the parity class, whereas one never suffices in general. At $t=1/2$ scale the probabilities by $2^(n+1)$. At outcome zero the resulting counts are $2+g(x)$, with the same nonconstant coefficients. This observation concerns exact counts in a known normalization. It places no bound on the number of experimental trials needed to estimate a probability.

== A sharp bound from interaction order

#tag[Proposition 2.] If the Boolean degree is $r>=2$, then
$ L(f)>=3-2^(2-r). $
Equality is attained by a single monomial of degree $r$. In $r$ variables the extremizers of full degree are exactly the functions differing from an affine function at one setting.

*Proof.* Restrict all variables outside a highest monomial to zero. Walsh coefficients of the restriction are sums over the forgotten frequencies, so their absolute sum cannot increase. On the remaining $r$ variables put $N=2^r$ and $delta=2/N$. Full degree means an odd number of negative signs. Multiplication by a character preserves oddness because each nonconstant character has $N/2$ negative entries. Each spectral magnitude $z$ is therefore between $delta$ and $1-delta$. Expanding $(z-delta)(z-1+delta)<=0$ gives $z>=z^2+delta(1-delta)$. Summing over all frequencies and using Parseval gives the bound. For equality each magnitude is an endpoint. For $r>2$ at least one must be the upper endpoint by Parseval, and for $r=2$ the endpoints coincide. Correlation $1-2/N$ in absolute value with a character means exactly one discrepancy after choosing its sign. Conversely a single discrepancy gives these magnitudes. $square$

Thus interaction order constrains the Bell threshold but leaves considerable freedom. A single very high-order monomial has local threshold approaching one third. A quadratic phase can have a threshold tending exponentially to zero.

= Quadratic interaction and adjacency

Let $G$ be a simple graph, $A$ its zero-diagonal adjacency matrix over $bb(F)_2$, and $q(x)=sum_(i<j) A_(i j)x_i x_j$. Its mixed binary derivative in directions $u,v$ is $u^⊤ A v$. This follows by expanding $q(x+u+v)+q(x+u)+q(x+v)+q(x)$. Thus the adjacency matrix is the interaction form, independent of the base point. It describes dependence of parity on settings. It need not describe permitted communication or spatial proximity.

#tag[Proposition 3.] If $"rank"_2 A=2h$, the distance of $[q]$ from zero is $h$ and the Bell-local visibility interval is $[0,2^(-h)]$.

*Proof.* Write $g=(-1)^q$. Squaring a Walsh coefficient and substituting the difference $u$ between the two settings gives
$ hat(g)(s)^2 = 2^(-n) sum_(u in ker A) (-1)^(q(u)+s dot u). $
The sum over the first setting vanishes unless $A u=0$. On the kernel $q$ is linear, so the remaining sum is zero or the size of the kernel. The nonzero magnitudes are $2^(-h)$ and Parseval gives $2^(2h)$ of them. Alternating forms have even rank, as one sees by splitting off pairs that evaluate to one. Proposition 1 now applies. $square$

== What a single cut retains

Write a setting as $(u,v)$ across a bipartition $I|J$. Its quadratic phase splits as
$ q_I (u) + q_J (v) + u^⊤ C v, quad C=A_(I,J). $
The internal phases give independent row and column signs. In the probability table these signs can be absorbed by flipping one outcome bit in each group as a function of that group's settings. Invertible binary linear substitutions on the two groups reduce $C$ to an identity block of size $k="rank"_2 C$ with zeros elsewhere. These are relabellings of grouped settings. Such substitutions may combine several separated parties' settings. They are not in general allowed single-party operations.

The remaining sign matrix consists of repeated rows and columns of the Walsh matrix $H_2^(⊗ k)$, where $H_2=mat(1,1;1,-1)$. Subtracting duplicates leaves only zero rows or columns in the redundant positions. The two-by-two matrix has Smith factors $1,2$. Taking Kronecker products of its unimodular reductions gives factors $2^j$ with multiplicities $binom(k,j)$ for $0<=j<=k$. Thus its minimum inner width modulo $2^a$ is
$ sum_(0<=j< a, j<=k) binom(k,j). $
Indeed Smith form provides the factorization with this many free channels. For the converse the image is a sum of that many nonzero cyclic ideals modulo $2^a$, requiring that many generators by quotienting the image by twice itself. A factorization through $w$ coordinates cannot exceed $w$ generators, since the preimage of the relevant submodule lifts to a subgroup of $bb(Z)^w$. Over odd prime powers all $2^k$ directions remain. These are widths of the sign matrix. Probabilities include an additional constant term.

= A separation at every cut

Take the star with centre 1 and the complete graph on the same $n>=4$ sites. Their phases are
$ q_S=x_1 sum_(j>1)x_j, quad q_K=sum_(i<j)x_i x_j. $
The star has binary rank two. For the clique $A x=x+(sum_i x_i) bold(1)$, so its rank is $2 floor(n/2)$. Every nontrivial crossing matrix has rank one in either graph. In the star only the edges incident to the centre cross, and in the clique the crossing matrix is all ones.

#tag[Theorem 4 · Grouped observations.] At each proper bipartition and every common visibility the two probability tables agree after independent relabellings on the two sides. The relabellings can be chosen as linear permutations of the settings followed by setting-dependent flips of one outcome per side. Nevertheless the two full Bell thresholds are $1/2$ and $2^(-floor(n/2))$ respectively.

*Proof.* The cut reduction just proved gives the relabellings. More explicitly, on the side containing the centre, replace its setting by the sum of the settings on that side. This invertible operation makes the sum of the new settings equal to the old central setting. The two cross terms now agree. Absorb the internal phases as above. The thresholds follow from Proposition 3. $square$

The ratio of thresholds is $2^(floor(n/2)-1)$, the largest possible between two nonzero quadratic classes on $n$ sites by the minimum and maximum ranks of alternating matrices. At visibility one half the clique is local across every fixed bipartition with cooperation allowed inside each block. Full locality still fails. This statement uses grouped parties and does not assert genuine multipartite nonlocality in stronger senses [6].

For the scaled counts at one half, every cut reduces by repetitions and permutations to
$ mat(3,3,1,1;3,1,1,3;1,1,3,3;1,3,3,1). $
Its determinantal divisors in positive rank are $1,2,16$, so the nonzero Smith factors are $1,2,8$. Even the entire cut table up to the indicated relabellings loses the distinction. If the original single-site labels are kept, a single flattening already specifies the full probability tensor.

== Four parties and a quantum realization

At $n=4$ take the functional $sum_x (-1)^(q_K (x)) E(x)$. Every deterministic strategy gives $± 4$ by the Walsh calculation. At $t=1/2$ the clique gives eight. The star has four Walsh components of magnitude one half at unit visibility. At one half use the four signed characters with equal probability, choosing uniformly among eight offsets of the required parity. These 32 equally likely assignments give exactly its integer counts.

For the clique let the state be $(|0 dots 0 ⟩ + |1 dots 1 ⟩)/sqrt(2)$ and use equatorial qubit observables $cos(theta) X + sin(theta) Y$ with Pauli matrices $X,Y$. Set the angles to $pi x_i/2$, subtracting $pi/4$ at the first party. Each observable interchanges the two basis vectors with conjugate phases. Hence all proper nonempty products have zero expectation and the full product has expectation $cos(pi abs(x)/2-pi/4)$, where $abs(x)$ is Hamming weight. Its signs repeat $+,+,-,-$, giving $(-1)^(q_K (x))/sqrt(2)$. Independent fair output noise mixed in the appropriate proportion reaches one half. The star already has a classical realization. No quantum realization is assumed for arbitrary unit-visibility phases.



== The effect of merging observers

#tag[Corollary 4.1.] Partition the sites of the clique into $k$ nonempty groups. Within a group allow all its settings to be known before producing its output vector. Between groups impose ordinary Bell locality. The exact threshold is $2^(-floor(k/2))$, independently of the sizes of the groups.

*Proof.* For a block $B$ put $z_B=sum_(i in B)x_i$. The phase splits as
$ q_K (x)= sum_B q_(K_B) (x_B) + sum_(B<C) z_B z_C , $
where the first sum counts pairs within each block and the second counts crossing pairs. Each block absorbs its internal term by flipping one output bit. Given a local realization of the $k$-party clique, use the input $z_B$ and distribute the returned parity uniformly over all bit strings in the block with that parity. The independent uniform refinements multiply the probabilities by $2^(k-n)$, exactly as required in (1). Conversely choose a single varying input in each block, fix its other inputs to zero and retain just its output parity. A grouped local model then gives a local $k$-party clique. Apply Proposition 3, with the one-block case immediate. $square$

In cohomological terms, the grouped coboundary allows a sum of arbitrary functions on individual blocks. Every within-block monomial is absorbed. In the clique the surviving phase descends to one parity bit per block. This descent is specific to its crossing terms.

#align(center)[#table(columns:5,align:center,stroke:none,inset:(x:9pt,y:4pt),fill:(x,y)=>if y==0 {rgb("#e6f0ed")},
[Groups], [1], [2 or 3], [4 or 5], [6 or 7],
[Local threshold], [1], [$1/2$], [$1/4$], [$1/8$],
[At $t=1/4$], [local], [local], [local], [nonlocal])]
For even $n=2h>=4$, take $t=2^(1-h)$. At full separation the normalized Bell value $t L$ is two. After *any* merger it is at most one. For six parties this is the transition between the last two columns above. Every proper grouping has a classical account, with no assertion that these accounts agree on the original individual responses. The quantum construction just given covers all these visibilities.


= An interaction involving all parties

The cut separation persists when every site occurs in a single highest-order interaction. Let $e_0 (x)=product_i (1+x_i)$ over $bb(F)_2$, the indicator of the all-zero setting. Add $e_0$ to both phases. The full monomial has coefficient one in each new phase, so both have degree $n$. Every binary linear substitution used in Theorem 4 fixes zero. The extra term therefore agrees on both sides of each comparison, and the same permutations work.

#tag[Theorem 5 · Full degree.] For every $n>=5$ the modified pair at visibility $1/4$ is quantum realizable, has identical grouped observations in the sense of Theorem 4, and separates full Bell locality. This time both phase classes have a nonzero interaction involving every party.

*Proof.* Put $N=2^n$, $L=2^h$ for the original quadratic. Reversing the sign at zero subtracts $2/N$ from every normalized Walsh coefficient. There were $L^2$ nonzero entries, each of magnitude $1/L$. The number of positive entries minus the number of negative ones was $L$, because their sum was $g(0)=1$. The shift cannot reverse a nonzero entry for these dimensions. The new absolute sum is
$ L'=L+2-2(L^2+L)/N. $
For the star it is $4-12/N<4$. For the clique at five sites it is $19/4$. For $n>=6$ we have $L>=8$, $L^2<=N$ and $L'>= L-2/L>4$. Proposition 1 gives the separation.

For the modified clique use the unmodified quantum correlator $g/sqrt(2)$ with weight $sqrt(2)/4$ and the correlator $-e_0$ with weight $1/2$, padding by fair noise. The latter is classical since its Walsh absolute sum is one, with the signs here interpreted as real correlator values. The mixture gives $(g-2e_0)/4$ with uniform proper marginals. The modified star is local. $square$

For instance, at five sites the two signed norms before multiplication by the visibility are $29/8$ and $19/4$. The minimum absolute masses of normalized signed models at the stated visibility are one and $19/16$. The excess in the second model requires total negative mass $3/32$. The high-order term is shared, while the full class determines the cost.

= Arithmetic lifting and positivity

The preceding separation compared cut descriptions. A distinct loss occurs when a global marginal problem is tested over rings. Suppose an integer table of counts is compatible on all shared marginals and has common total $M$. Label the $2n$ measurements by a set $V$. For every subset $S$ lying in a context let $m_S$ count the event that all its specified outcomes are one. This is independent of the containing context. Set $m_emptyset=M$. Complete the unspecified $m_S$ by arbitrary integers. For each full assignment with ones exactly at $T$ put
$ w_T=sum_(S supset.eq T)(-1)^(abs(S)-abs(T)) m_S. $
Inversion yields $sum_(T supset.eq S) w_T=m_S$. The moments within each context determine its counts by the same inversion. This constructs an integral signed extension of mass $M$, with no denominator loss. The argument is valid over any commutative ring. It specializes the signed-extension principle of [2] to these binary coordinates.

In particular the four-party clique counts have an integral solution, hence a compatible solution modulo every integer. A nonnegative solution is impossible even if arbitrary nonnegative real weights are admitted. If $M$ is even, reducing these counts is quite different from reducing normalized probabilities at the prime two. The latter would require dividing by a nonunit.

#shade[*Three tests.* The support obstruction concerns a single deterministic assignment. The additive marginal equations ask for a signed combination of assignments. Bell locality requires a normalized nonnegative combination. The first test loses all power on full support and the second always succeeds here. The third detects the clique at one half.]

There is an exact way to restore the probability constraint at finite precision. For an integer count table of total $M>0$, allow a replication factor $r>=1$ and nonnegative integer weights with total $r M$. Impose the marginal equations for the replicated table modulo any $m>r M$. Each side is between zero and $r M$, hence congruence implies equality. Conversely a rational local table has a rational convex decomposition, since its bounded feasibility polytope has rational coefficients and a rational vertex. Clearing denominators yields such an $r$. Therefore existence for some replication with this bound is equivalent to Bell locality. The bound on total mass carries information that bare congruences discard. No efficient bound on the least replication is asserted.

= Consequences for Arithmetic Tensor Geometry

The interaction class is an invariant of the permitted local outcome changes. Its metric evaluates the cost of a signed hidden-variable contraction in the particular family (1). The cut Smith factors answer a different question about the free coordinates needed after grouping. Overlap in the supported monomials controls how far the sample must be resolved arithmetically. These statements depend on keeping the operation, the coefficient domain and the retained labels explicit.

A next question concerns the least size of a *positive* realization subject to one common choice of local factors. For the star at one half, 32 equally likely deterministic atoms are necessary as well as sufficient because a visible cell has probability $1/32$ at four sites. This argument does not bound the number of atoms with arbitrary real weights or stochastic responses in the same way. More generally, the signed norm determines feasibility here but does not specify the smallest positive factorization. A theory of width retaining all the original boundary maps would have to account for that distinction.

A second question concerns biased lower marginals. The parity projection need no longer determine the table. The elementary obstruction above must then be supplemented by simultaneous constraints on lower correlators. Neither the incidence calculation nor the sign metric establishes a comparison with synthetic arithmetic cohomology. The cohomology used here is explicitly the degree-one cohomology of a finite coefficient system.

= Sources and verification

#let ref(n,url,title,body) = block(breakable:false,[
#text(size:10pt)[#strong(n) #link(url,title) #body]
])
#ref("[1]","https://arxiv.org/abs/quant-ph/0102024",[R. F. Werner and M. M. Wolf, _All multipartite Bell correlation inequalities for two dichotomic observables per site_ (2001).],[Full-correlation polytope and Fourier criterion, especially pp. 3–4. Proposition 1 uses this classical criterion and gives the explicit signed construction.])
#ref("[2]","https://arxiv.org/abs/1102.0264",[S. Abramsky and A. Brandenburger, _The Sheaf-Theoretic Structure of Non-Locality and Contextuality_ (2011).],[Global distributions, compatible marginals and negative probabilities.])
#ref("[3]","https://arxiv.org/abs/1111.3620",[S. Abramsky, S. Mansfield and R. S. Barbosa, _The Cohomology of Non-Locality and Contextuality_ (2011).],[General cohomological obstruction. The parity cokernel in this note is a specialized exact linear test.])
#ref("[4]","https://arxiv.org/abs/1701.01888",[C. Okay, S. Roberts, S. D. Bartlett and R. Raussendorf, _Topological proofs of contextuality in quantum mechanics_ (2017).],[Related cohomological treatment of parity constraints. The complexes and coefficient data should be distinguished.])
#ref("[5]","https://arxiv.org/abs/quant-ph/0307130",[M. Hein, J. Eisert and H. J. Briegel, _Multi-party entanglement in graph states_ (2004).],[Graph cut rank and Schmidt structure. Here the graph indexes a setting-dependent sign. The quantum realization used in §6 is a separate construction.])
#ref("[6]","https://arxiv.org/abs/1112.2626",[J.-D. Bancal, J. Barrett, N. Gisin and S. Pironio, _The definition of multipartite nonlocality_ (2011).],[Distinctions among multipartite locality models.])
#ref("[7]","https://arxiv.org/abs/1304.0371",[A. Shpilka, A. Tal and B. Lee Volk, _On the Structure of Boolean Functions with Small Spectral Norm_ (2013).],[Background on the Boolean spectral norm.])
#ref("[8]","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/bcdf244fd9c76c5308383248fcdf7a9ddd4898c4/lean/ATG/Contraction.lean#L16-L30",[ATG.Port.contraction, indexed project declaration.],[The recorded result concerns an integer wire contraction. It does not verify the Bell results. The related study _Interaction tensors and cohomological lifting_, §§2 and 6, develops the covering product and arithmetic widths.])

#text(size:10pt)[*Scope of the literature check.* The components include established Fourier, graph and sheaf methods. The explicit comparisons in Theorems 4 and 5 and the arithmetic calculations are presented with proofs for review. No priority claim is made. In particular agreement after separate permutations at each cut is weaker than agreement under a single family of partywise permutations.]

#text(size:10pt)[*Reproduction.* Run #raw("python verify.py") with Python 3.10 or newer, without optimization. No external packages are required for the checks. Exhaustion covers the 65,808 phases and 33,866 labelled graphs in the ranges specified in the log. The program also checks 996 explicit relabellings, 5,294 set partitions, the four-party classical bound, the star model and a signed integral extension for the clique. Numerical enumeration does not certify the general proofs. No Lean formalization is claimed.]
