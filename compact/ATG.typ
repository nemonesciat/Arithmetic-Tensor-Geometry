#let tensor = $⊗$
#show link: set text(fill:rgb("#00635c"))
#set document(title: "Arithmetic Tensor Geometry • From lengths to local–global proofs", author: ("Ben Krueger (curation)", "OpenAI Codex (text and diagrams)"))
#let teal=rgb("#00635c")
#let ink=rgb("#142f40")
#let rust=rgb("#ab4126")
#let muted=rgb("#415f6c")
#let pale=rgb("#e3f0eb")
#let sans="Segoe UI"
#set page(width: 612pt,height: 754pt,margin:(x:30pt,top:47pt,bottom:55pt),fill:rgb("#fffdf7"))
#set text(font:"Georgia",size:11.1pt,fill:ink,lang:"en")
#set par(leading:.60em,spacing:.68em,justify:false)
#show math.equation.where(block:true): set text(size:11.5pt,fill:teal)
#show heading.where(level:1): set text(font:"Georgia",size:22.5pt,weight:"regular",fill:ink)
#let sub(body)=block(above:10pt,below:6pt,text(fill:teal,size:11.8pt,weight:"bold",body))
#let note(body)=block(width:100%,inset:(left:11pt,y:3pt),stroke:(left:1.6pt+rust),text(size:10.4pt,fill:muted,body))
#let fig(file,h,cap)=block(width:100%,above:6pt,below:9pt)[
#align(center,image("art/"+file,width:100%,height:h,fit:"contain"))
#v(-3pt)
#set par(leading:.4em)
#align(center,text(font:sans,size:9.5pt,fill:muted,cap))]
#let tab(n,..args)=block(width:100%)[
#set text(font:sans,size:10pt)
#table(columns:(1fr,)*n,align:center+horizon,stroke:none,inset:4.6pt,fill:(x,y)=>if y==0 {teal} else if calc.odd(y) {pale} else {rgb("#f4f6ef")},..args.pos().enumerate().map(((i,v))=>if i < n {text(fill:white,weight:"bold",v)} else {v}))]

#let mast(pg,a,au,b,bu)={
 set text(font:sans,size:8.7pt,weight:"bold",fill:teal)
 place(top+left,dy:-27pt,block(width:100%)[ARITHMETIC TENSOR GEOMETRY #h(1fr) COMPACT EDITION   /   #pg #v(-4pt)#line(length:100%,stroke:.6pt+muted)])
 place(bottom+left,dy:30pt,block(width:100%)[#line(length:100%,stroke:.5pt+muted) #v(-4pt)#grid(columns:(1fr,1fr),gutter:24pt,link(au)[#a ↗],link(bu)[#b ↗])])
 place(top+left,dx:276pt,dy:38pt,line(end:(0pt,598pt),stroke:.45pt+rgb("#cdd9d3")))
}
#let topic(n,t,body)=block(width:100%,breakable:false)[
#text(font:sans,fill:rust,size:10pt,weight:"bold",n) #h(3pt)#text(size:14pt,fill:teal,weight:"bold",t)
#v(4pt)
#body]
#let hub=scale(x:66%,y:66%,reflow:true,box(width:393pt,height:117pt)[
#place(top+left,dx:72pt,dy:9pt,line(end:(-53pt,91pt),stroke:1pt+teal))
#place(top+left,dx:72pt,dy:9pt,line(end:(53pt,91pt),stroke:1pt+teal))
#place(top+left,dx:19pt,dy:100pt,line(length:106pt,stroke:1pt+teal))
#for (x,y) in ((0pt,-61pt),(-53pt,30pt),(53pt,30pt)){place(top+left,dx:72pt,dy:70pt,line(end:(x,y),stroke:1.4pt+rust))}
#place(top+left,dx:69pt,dy:67pt,circle(radius:3pt,fill:ink))
#place(top+left,dx:81pt,dy:52pt,text(size:10pt)[$120 degree$])
#place(top+left,dx:164pt,dy:11pt,block(width:212pt)[#set text(font:sans,size:11pt)
Three unit rays #h(1fr) $3$ \
#rect(width:202pt,height:8pt,fill:rust)
Half-perimeter #h(1fr) $3 sqrt(3)/2$ \
#rect(width:174.94pt,height:8pt,fill:teal)])
])
#let budget=align(center,block(width:250pt)[
#set text(font:sans,size:11pt)
Required gaps #h(1fr) Total 9 \
#grid(columns:(3fr,4fr,2fr),gutter:1pt,..(3,4,2).enumerate().map(((i,a))=>block(width:100%,inset:4pt,fill:(teal,ink,rust).at(i),align(center,text(white,str(a)))) ))
Available height #h(1fr) Allowance 8 \
#rect(width:88.89%,height:8pt,fill:muted)
])

#let bars=align(center,grid(columns:2,gutter:12pt,..(1,5).map(r=>block(width:125pt)[
#align(center,text(font:sans,size:10.5pt,weight:"bold",fill:teal,if r==1 {"One factor"} else {"Five factors"}))
#grid(columns:5,gutter:6pt,..range(5).map(j=>align(bottom+center,stack(dir:ttb,spacing:3pt,text(size:9pt,if j==3 {"1"} else if r==1 {"1/2"} else {"1/32"}),rect(width:17pt,height:46pt/(if j==3 {1} else {calc.pow(2,r)}),fill:if j==3 {rust} else {teal}),text(size:10pt,str(j))))))
#align(center,text(font:sans,size:10pt,if r==1 {"Rivals total 2"} else {"Rivals total 1/8"}))
])))
#mast("01","Volume I   /   1–5    Geometry and Gram matrices","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/05-gram.md","Volume I   /   4    Shared indices","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/04-shared-indices.md")
= Lengths and hidden coordinates
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("01","Gram matrices")[
A vector records a displacement. An inner product turns two displacements into a measurement. Its value on one vector twice is squared length. Those lengths already determine every angle, by polarization over the reals.

$ 2 chevron.l u,v chevron.r = norm(u+v)^2 - norm(u)^2 - norm(v)^2. $

#sub[Measuring a configuration]

Put the vectors in the columns of $X$. The *Gram matrix* $G=X^top X$ lists all pairwise inner products. Rotating or reflecting the configuration replaces $X$ by $Q X$ with $Q^top Q=I$. Every entry of $G$ survives.

#fig("firstgram.svg",96pt,[The columns share one coordinate. Their inner product is one.])

The example gives lengths $sqrt(2)$, angle $60 degree$ and squared area $det G=4-1=3$. Subtracting the projection of the second vector onto the first makes the two perpendicular. The base keeps length $sqrt(2)$ and the remaining height is $sqrt(3/2)$.

#sub[What the determinant measures]

For any list of real vectors, $a^top G a=norm(X a)^2$. Thus the Gram matrix has exactly the same kernel as $X$. Its determinant vanishes precisely when their spanned parallelepiped has zero volume. Otherwise the volume is $sqrt(det G)$.

#note[Two lists in the same ambient Euclidean space with identical Gram matrices differ by an orthogonal map. Matching linear combinations preserves lengths, so it defines an isometry of the spans. Extend orthonormal bases to finish.]

#text(font:sans,size:10pt,fill:muted)[Footers link to sources for the selected proof steps. Logs are natural unless marked.]

#text(font:sans,size:9.8pt,fill:muted)[Compact edition · Ben Krueger, curator · OpenAI Codex, exposition and calculations]

]],[#topic("02","Contraction")[
The tensor product $u tensor v$ stores every product $u_i v_j$. Taking all pairs of basis vectors gives a basis, so dimensions multiply. A *contraction* pairs one space with its dual. In coordinates, match their labels, multiply and sum.

$ C_(i k) = sum_j A_(i j) B_(j k), quad C = sum_j "column"_j (A) "row"_j (B). $

#fig("product-panel.pdf",172pt,[Tensor Space · Each lower panel pairs one column with its matching row.])

#sub[Cancellation happens after the wires meet]

The first output entry receives $1 dot 2$ through the first channel and $2 dot (-1)$ through the second. Neither contribution vanishes. Their sum does. The second output entry in that row is $1 dot 0+2 dot 1=2$.

#sub[Why the inner basis disappears]

An invertible change $S$ on the hidden wire replaces $A$ by $A S$ and $B$ by $S^(-1) B$. Associativity cancels the two changes. The individual panels can change while the composite stays fixed.

#note[In a tensor a vector pairs canonically with a covector. Pairing two vectors instead requires extra data, such as the inner product on page 1. The distinction matters as soon as coordinates change.]

]])

#pagebreak()
#mast("02","Volume I   /   4–6    Independent products","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/06-many-copies.md","Volume II   /   17    The multiplication tensor","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/17-seven.md")
= Rank and the cost of multiplication
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("03","A shared label")[
A simple tensor factors completely. Tensor rank $R(T)$ counts the fewest simple terms whose sum is $T$. A linear map on each leg sends every simple term to another simple term or zero. Such a *restriction* cannot increase rank.

#fig("rankone-panel.pdf",158pt,[Tensor Space · The surviving column times row gives a rank-one matrix.])

#sub[A shared index certifies its own price]

The diagonal $D_q=sum_(i=1)^q e_i tensor e_i tensor e_i$ allows only triples with a common label. Group the last two indices as a single column address. This *flattening* has $q$ independent rows. Each simple term has matrix rank at most one, so $R(D_q)=q$.

With $u=sum_i e_i$, the table $u tensor u tensor u$ permits every triple and costs just one term. Enforcing agreement is what costs rank.

#sub[Running the operation backwards]

The *subrank* is the largest $q$ for which $T$ restricts to $D_q$. Rank asks how large a diagonal suffices to make $T$. Indeed, sending the three copies of $e_i$ to the three factors of term $i$ produces a rank decomposition.

#note[These are opposite conversion problems. Every flattening rank lies between subrank and rank. Equality for matrices follows from elimination. Three or more legs leave room for a gap.]

]],[#topic("04","Strassen’s seven products")[
A bilinear algorithm first reads one linear form from each input, multiplies the two readings, then sends the product to some outputs with fixed coefficients. Each multiplication contributes a simple tensor. Its other two factors are the readings and its last factor is the output pattern.

$ mat(a,b;c,d) mat(e,f;g,h) = mat(P,Q;R,S). $

#fig("seven17.svg",140pt,[Strassen’s seven products. A destination can receive a negative contribution.])

#sub[Recover all four entries]

Number the products $m_1$ through $m_7$ in the displayed order. The recombination is

$ P=m_1+m_4-m_5+m_7, quad Q=m_3+m_5, $

$ R=m_2+m_4, quad S=m_1-m_2+m_3+m_6. $

For instance, in $P$ the terms $a h,d e,d h,b h$ cancel, leaving $a e+b g$. The identity uses no commutation of blocks. It therefore works recursively on square blocks as well as on individual numbers.

#sub[From a recipe to a rate]

After $k$ levels the side is $2^k$ and the number of leaf products is $7^k$. The recurrence $C(n)=7 C(n/2)+O(n^2)$ gives exponent $log_2 7 approx 2.807$. The recipe proves an upper bound. Optimality for a single two-by-two product requires a separate lower bound.

]])

#pagebreak()
#mast("03","Volume II   /   30    Orbit boundaries","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/30-boundary.md","Volume I   /   13–14    Lattices and Minkowski’s theorem","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/14-minkowski.md")
= Exact recovery from approximate data
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("05","Border rank")[
Over the reals let $a,b$ be the two basis vectors. Write $W$ for the sum of the three products with one $b$ and two $a$ factors. A difference quotient produces $W$ in the limit from two simple terms.

$ ((a+t b)^(tensor 3)-(a-t b)^(tensor 3))/(2t)=W+t^2 b^(tensor 3). $

#fig("fade30.svg",99pt,[The extra corner fades quadratically. The three other entries remain one.])

#sub[Border rank two, exact rank three]

The *border rank* counts the least rank sufficient for arbitrarily accurate approximations. A rank-two flattening excludes border rank one. To exclude exact rank two, inspect the plane of slices along the first leg.

$ mat(y,x;x,0) quad "has determinant" quad -x^2. $

Only the line $x=0$ has rank at most one. A two-term decomposition would span this plane with two independent rank-one slices. That is impossible.

#sub[Recover a coefficient exactly]

The $n$-fold grouped product of the right side is a polynomial of degree $n$ in $t^2$. Its constant term is the grouped power $W^(⊠ n)$. Interpolation from $n+1$ distinct positive values expresses that term as a linear combination of tensors of rank at most $2^n$.

$ 2^n <= R(W^(⊠ n)) <= (n+1) 2^n. $

#note[The lower bound uses the same flattening on each copy. Taking nth roots squeezes the asymptotic rank to two. Here a polynomial overhead turns a limiting identity into an exact bound.]

]],[#topic("06","Minkowski’s theorem")[
Choose an invertible real matrix $B$. Integer combinations of its columns form a lattice $L=B ZZ^d$. Translating the half-open cell $B[0,1)^d$ by these vectors tiles space exactly once. Its volume $V=abs(det B)$ is the covolume of $L$.

#sub[Turn excess volume into coincidence]

Reduce a measurable set of volume greater than $V$ into one cell by lattice translations. The integral of the number of arrivals is the original volume. Some address has two arrivals. Their difference is a nonzero lattice vector.

#fig("midpointtrick.svg",115pt,[The difference of two points of the half-body is a midpoint in the original body.])

#sub[Minkowski’s theorem]

Let $K$ be a convex body symmetric about zero. If its volume exceeds $2^d V$, the half-sized body has volume greater than $V$. Two points $u,v$ in it have a nonzero lattice difference. Since $2u$ and $-2v$ are in $K$, so is their midpoint $u-v$.

$ K=-K, quad "vol"(K)>2^d V quad ==> quad K ∩ L != {0}. $

Equivalently, scaling the lattice by a factor $s$ scales its volume by $s^d$. A cube of half-width just above $V^(1/d)$ always contains a nonzero lattice vector. This converts a determinant into a length bound.

In the unit square lattice a disk of radius $1.2$ has area $1.44 pi>4$. It must contain a nonzero lattice point.

#note[Strict inequality protects against open boundaries. The open square $(-1,1)^2$ has area exactly four and contains only the origin among integer points. The factor $2^d$ comes from halving every coordinate.]

]])

#pagebreak()
#mast("04","Volume I   /   15–17    Gaussian integers","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/16-division.md","Volume I   /   18–24    Fourier inversion","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/23-fourier.md")
= Arithmetic and waves on a grid
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("07","Gaussian integers")[
Multiplication by $a+b i$ acts on the plane by the matrix below. Its columns are perpendicular with equal length. Its determinant is the area of the transformed unit cell and the index of the corresponding integer sublattice.

$ M=mat(a,-b;b,a), quad M^top M=N(a+b i) I. $

$ N(a+b i)=det M=a^2+b^2. $

#fig("divisorgrid.svg",107pt,[The cell spanned by $3+2i$ and $-2+3i$ has area 13.])

#sub[Distance gives division]

To divide Gaussian integers $z$ by $w!=0$, round the two coordinates of $z/w$ to their nearest integers to obtain $q$. The squared rounding distance is at most $1/2$. The remainder $r=z-q w$ therefore satisfies $N(r)<=N(w)/2$. Repeated division terminates and yields a gcd. The Euclidean algorithm implies unique factorization up to units.

#sub[Geometry becomes a prime test]

An odd prime $p$ congruent to three modulo four stays prime in $ZZ[i]$. Otherwise a nontrivial factor would have norm $p$, impossible since squares modulo four are zero or one. For $p equiv 1 "mod" 4$ there is a square root of $-1$ modulo $p$. Factoring $x^2+1$ then forces $p$ to split in the Gaussian integers.

#note[For 13 the two conjugates $3 ± 2i$ multiply to 13. For 3 the prime stays intact. A positive integer is a sum of two squares exactly when every prime congruent to three modulo four occurs to even exponent. The prime 2 factors as $(1+i)(1-i)$.]

]],[#topic("08","Fourier inversion")[
A character converts addition into multiplication of unit complex numbers. On the cyclic group of size $N$ every character has the form $chi_k(j)=omega^(k j)$ with $omega=exp(2 pi i/N)$. A sum of nontrivial character values vanishes. Shifting the summation by one leaves it unchanged and multiplies it by $omega^k != 1$.

#fig("hands23.svg",126pt,[Five characters on five positions. The constant row adds. Each other row cancels.])

#sub[Recover one coordinate]

Multiply one wave by the conjugate of another. The frequencies subtract, so only equal frequencies survive summation. Normalizing by $sqrt(N)$ gives an orthonormal basis.

$ hat(f)(k)=1/sqrt(N) sum_(j=0)^(N-1) f(j) omega^(-j k), quad f(j)=1/sqrt(N) sum_k hat(f)(k) omega^(j k). $

Substitution gives the identity since the inner sum is $N$ at a match and zero elsewhere. Orthogonality also preserves squared length, $sum_j abs(f(j))^2=sum_k abs(hat(f)(k))^2$.

#sub[Why a tensor factors the work]

On a product of two cyclic groups the characters multiply. The full transform is the tensor product of the two transforms. One may transform rows and then columns. This uses the product structure of the group.

#note[A cyclic group of order four has an element of order four. A pair of binary labels has none. Both tables have four positions, but their allowable shifts and their characters differ.]

]])

#pagebreak()
#mast("05","Volume I   /   31–34    Periodization and duality","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/34-poisson.md","Volume I   /   31–35    The theta transformation","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/35-theta.md")
= How a lattice exchanges scales
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("09","Poisson summation")[
A wave $exp(2 pi i chevron.l xi,x chevron.r)$ survives translations by every point of $L$ precisely when $chevron.l xi,ell chevron.r$ is integral for every $ell in L$. Writing $L=B ZZ^d$ gives $B^top xi in ZZ^d$. Thus the allowed frequencies form the *dual lattice* $L^* = B^(-top) ZZ^d$.

#fig("grids34.svg",88pt,[Doubling the lattice spacing halves the frequency spacing.])

#sub[Turn one function into a periodic function]

A Schwartz function $f$ is smooth and decays, with every derivative, faster than every inverse power of distance. Sum its translates over $L$. The resulting periodic function has Fourier coefficients indexed by $L^*$. In the coefficient integral over a cell, translate each summand back. The phases agree across cell boundaries and the cells fill space. The coefficient at $xi$ is $hat(f)(xi)/V$, where

$ hat(f)(xi)=integral_(RR^d) f(x) exp(-2 pi i chevron.l x,xi chevron.r) dif x. $

Evaluating the Fourier series at zero gives Poisson summation.

$ sum_(ell in L) f(ell) = 1/V sum_(xi in L^*) hat(f)(xi). $

#sub[What the factor pays for]

The lattice with basis $(2,0),(0,3)$ has covolume six. Its reciprocal lattice has covolume $1/6$. The sixfold increase in the number of frequency samples per unit area accounts for the divisor six.

#note[Rapid decay of the function and its derivatives justifies the rearrangements. Applying the identity to a sharp boundary requires additional convergence arguments.]

]],[#topic("10","The theta identity")[
Take $g(x)=exp(-pi x^2)$. Squaring its integral and using polar coordinates gives $integral_RR g(x) dif x=1$. The differential equation $g'(x)=-2 pi x g(x)$ survives the Fourier transform convention on page 5. Integration by parts gives $hat(g)'(xi)=-2 pi xi hat(g)(xi)$. The initial value is one. Therefore $hat(g)=g$.

#fig("fixed31.svg",92pt,[The factor $pi$ makes the unit Gaussian its own Fourier transform.])

#sub[Scale before sampling]

For $t>0$, replace $x$ by $sqrt(t)x$. The Fourier transform of $exp(-pi t x^2)$ is $t^(-1/2) exp(-pi xi^2/t)$. Poisson summation on the integer lattice now gives

$ theta(t)=sum_(n in ZZ) e^(-pi n^2 t)=t^(-1/2) theta(1/t). $

#fig("paired35.svg",70pt,[At $t=4$ the origin dominates. At $t=1/4$ several neighboring samples contribute.])

The full sum at $1/4$ is exactly twice the sum at four. The narrow and broad pictures have the same information after rescaling. The origin contributes one to both lists, which will require a correction when we remove it.

#note[In $d$ dimensions the Gaussian splits by coordinates. The scale factor is $t^(-d/2)$ and the lattice is replaced by its dual. The exponent counts dimensions through a change of volume.]

]])

#pagebreak()
#mast("06","Volume I   /   20–21, 36–37    Measuring all scales","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/37-mirror.md","Volume I   /   38–43    Continuation and zeros","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/chapters/43-zeros.md")
= The symmetry of the zeta function
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("11","The Mellin transform")[
The same function admits a multiplicative description by primes and an analytic description by scales. Write $s=sigma+i t$. For $sigma>1$ absolute convergence permits expansion of the product into a sum.

$ zeta(s)=sum_(n>=1) n^(-s)=product_p (1-p^(-s))^(-1). $

Every geometric series chooses the exponent of one prime. Unique factorization assigns each integer exactly one term. In particular the convergent product is nonzero here.

#sub[Convert scaling into multiplication]

The Mellin transform integrates against $u^s dif u/u$. Replacing $u$ by $a u$ in the function multiplies the transform by $a^(-s)$ for $a>0$. This plays the role that a phase plays for Fourier translation.

$ Gamma(z)=integral_0^infinity e^(-u) u^z (dif u)/u, quad ℜ z>0. $

For $n>=1$ substitute $u=pi n^2 x$. The integral of $e^(-pi n^2 x) x^(s/2)$ against $dif x/x$ becomes $pi^(-s/2) Gamma(s/2)n^(-s)$. Summing the nonzero lattice terms gives

$ Lambda(s)=pi^(-s/2) Gamma(s/2) zeta(s)=integral_0^infinity (theta(x)-1)/2 x^(s/2) (dif x)/x. $

#fig("fold37.svg",74pt,[The substitution $x mapsto 1/x$ pairs the two halves of the scale axis.])

#note[The subtraction removes the origin. Division by two identifies the equal contributions of positive and negative integers. Both constants survive in the continuation formula.]

]],[#topic("12","Analytic continuation")[
Split the last integral at one. In the lower half invert the variable and use the theta transformation. Put $F(x)=(theta(x)-1)/2$. Then $F(1/x)=sqrt(x)F(x)+(sqrt(x)-1)/2$. Integrating the last two powers explicitly gives

$ Lambda(s) = 1/(s-1)-1/s + integral_1^infinity F(x)(x^(s/2)+x^((1-s)/2)) (dif x)/x. $

#sub[The domain expands]

On $x>=1$ the function $F$ decays exponentially. On every compact set of complex parameters this decay also dominates each derivative of the integrand in $s$. The integral is entire. The expression agrees with the earlier series in its half-plane and supplies its unique meromorphic continuation.

$ xi(s)=1/2 s(s-1)Lambda(s), quad xi(s)=xi(1-s). $

#fig("orbit43.svg",119pt,[Reflection and complex conjugation permit four zeros away from the middle line.])

#sub[An exact obstruction to a shortcut]

The polynomial $((s-1/2)^2-z^2)((s-1/2)^2-overline(z)^2)$ has both symmetries. Taking $z=1/4+i$ places its four zeros in the strip, away from the middle. Symmetry alone cannot establish the Riemann hypothesis.

#note[Page 13 returns to this gap. Its new input concerns the total multiplicity that selected primes can force while another part of a tensor remains detectable.]

]])

#pagebreak()
#mast("07","Volume II   /   86–97    Interference and moments","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/90-energy.md","Volume II   /   1–4    Prime-adic distance","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/01-ruler.md")
= Two ways to count a product
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("13","Frequency collisions")[
A finite Dirichlet sum $F(t)=sum_(n<=N) a_n e^(-i t log n)$ places each coefficient at frequency $log n$. Multiplication adds frequencies, and $log m+log n=log(m n)$. Distinct ordered pairs can therefore arrive at the same address.

#fig("shops90.svg",101pt,[Two multiplication tables on different input sets. Repeated products share an address.])

#sub[Average over time]

Write $M(f)$ for the limit of $1/T integral_0^T f(t) dif t$ as $T$ grows. A nonzero frequency $omega$ contributes an average of magnitude at most $2/(T abs(omega))$. For finite sums only exact coincidences survive in the limit.

$ M(abs(F)^2)=sum_n abs(a_n)^2, quad M(abs(F)^4)=sum_k abs(sum_(m n=k) a_m a_n)^2. $

The second formula applies the first to $F^2$. With all coefficients one on the set $1,2,4$, pair counts at the five products are $1,2,3,2,1$. The fourth moment is $19$. With the set $1,2,3$ the counts are $1,2,2,1,2,1$ and the moment is $15$.

#sub[Finite precision changes the distinction]

At time $T$, closely spaced frequencies may still interfere. The bound grows weak when $T abs(log(m/n))$ is small. Extending a calculation from a fixed polynomial to longer and longer sums requires control uniform in the length.

#note[Unique prime factorization separates individual integers. It also tells us exactly when different histories of multiplication become indistinguishable.]

]],[#topic("14","Prime-adic distance")[
For a prime $p$, write a nonzero rational as $x=p^k a/b$ with $a,b$ integers prime to $p$. The valuation $v_p(x)=k$ counts factors upstairs minus factors downstairs. Set $abs(x)_p=p^(-k)$ and $abs(0)_p=0$. Multiplication adds valuations.

#fig("valuation.svg",91pt,[The same rational can be large at one place and small at another. Here the prime is two.])

#sub[Agreement is a distance]

The lower power dividing two summands divides their sum. Consequently

$ abs(x+y)_p <= max(abs(x)_p,abs(y)_p). $

If the two sizes differ, equality holds. This strong triangle inequality makes balls nest whenever they intersect and have different radii. On integers, distance at most $p^(-k)$ means agreement modulo $p^k$.

#sub[Complete the rational line]

A Cauchy sequence eventually stabilizes to each requested precision. Completing the rationals gives $QQ_p$. Its closed unit ball $ZZ_p$ can be read as a compatible tower of residues. For instance the partial sums $1+2+4+...+2^(n-1)=2^n-1$ tend to $-1$ in $QQ_2$.

#sub[Across all places]

For a rational $x!=0$, include the usual absolute value at infinity. Each prime contributes oppositely to the ordinary size and its own local size.

$ abs(x)_infinity product_p abs(x)_p=1, quad 12/5 dot 1/4 dot 1/3 dot 5=1. $

#note[Taking logarithms turns this cancellation into a sum. It is the scalar model for the adelic inequality on page 12.]

]])

#pagebreak()
#mast("08","Volume II   /   5–8    The arithmetic of a plane","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/06-planes.md","Volume II   /   23–26    Smith normal form","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/25-smith.md")
= What survives a change of basis
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("15","Heights of planes")[
A rational direction has many coordinate lists. To measure the direction itself, take a nonzero representative $x$ and sum the logarithms of its local lengths. Use Euclidean length at infinity and the maximum coordinate size at a prime.

$ h([x])=sum_v log norm(x)_v. $

$ h([c x])-h([x])=sum_v log abs(c)_v=0. $

A primitive integer list has maximum local size one at every prime. Only the ordinary log length remains. Thus $[6:8]=[3:4]$ has height $log 5$ in this convention. The finite place two removes the redundant factor.

#sub[Encode a plane by its projected areas]

Use two independent rows as a basis of a rational plane. Their exterior product is the list of two-column determinants. Changing the row basis multiplies every minor by the same determinant. The resulting projective direction records the plane.

#fig("minors6.svg",97pt,[Three projections of one plane give the signed minors $1,3,-2$.])

The rows $(1,0,2)$ and $(0,1,3)$ have primitive minor list $(1,3,-2)$. Their spanned area is $sqrt(1+9+4)=sqrt(14)$ by Cauchy–Binet. The normal vector $(-2,-3,1)$ has the same length.

#sub[Recover the integer scale]

In general divide the minor list by its gcd. That gcd is the index of the chosen row lattice in the full integer lattice of the plane. Normalizing strips away a basis-dependent multiplicity.

#note[For an orthogonal complement the primitive minors agree up to signs and permutation. The two heights coincide even when the dimensions differ.]

]],[#topic("16","Smith factors")[
For an integer matrix $M$ of rank $r$, integer row and column changes with integer inverses give a diagonal with positive factors $d_1 mid d_2 mid dots mid d_r$, followed by zeros. The gcd of its $k$-rowed minors is $d_1 dots d_k$. Indeed the changes preserve the ideal of minors in both directions, and the diagonal makes that ideal explicit.

#sub[One bit of rank can hide many bits of loss]

For $M="diag"(1,12)$ the rank modulo two is one. The second channel reappears gradually. Multiplication by 12 modulo $2^k$ has $2^min(k,2)$ preimages of zero and image size $2^max(k-2,0)$.

#tab(4,[Modulus],[2],[4],[8],[Second image],[1],[1],[2],[Full image],[2],[4],[16],[Kernel size],[2],[4],[4])

#sub[A bound simultaneously at every prime]

Let $D=product_i d_i$. Charge the negative log of the mean local size of the nonzero factors. Arithmetic mean dominates geometric mean. Summing at the primes and using the product formula gives

$ sum_p log(r/(sum_i abs(d_i)_p)) <= (log D)/r. $

The gcd $D$ cannot exceed the square root of the sum of squares of the maximal minors. By Cauchy–Binet this is the product of the positive singular values. Their squared sum is the squared Frobenius length, so another mean inequality gives

$ (log D)/r <= log norm(M)_F - 1/2 log r. $

#sub[A fiber over a prime]

On $op("Spec") ZZ$, reduce the free module $ZZ^r$ at the point $(p)$ to get $FF_p^r$. A full-rank square map loses index $abs(det M)$. Its log is $sum_p v_p(det M) log p$. Each factor $p$ adds one layer of $p$ choices.

]])

#pagebreak()
#mast("09","Volume II   /   32–37    Tensor scaling","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/33-balance.md","Volume II   /   38–44    The origin and the weight hull","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/39-origin.md")
= When can a tensor disappear?
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("17","Tensor scaling")[
Slice a real tensor along a leg into vectors $u_i$. Their Gram matrix $G$ has trace $norm(T)^2$. A determinant-one change on that leg can shrink some slices by growing others. The *capacity* in this convention is the infimum of squared length under independent determinant-one changes on all legs.

#fig("grams33.svg",90pt,[Equal diagonal entries hide the difference between identical and orthogonal slices.])

#sub[Use an infinitesimal change]

Choose a symmetric matrix $A$ with trace zero. The path $exp(t A)$ has determinant one. Differentiating the squared length along that leg at zero gives

$ frac(d,d t) norm(exp(t A) T)^2 bar.v_(t=0)=2 "tr"(A G). $

This vanishes for every such $A$ precisely when $G$ is scalar. Otherwise the negative traceless part of $G$ gives a strict descent direction. Balance requires this test on every leg.

#sub[From a stationary point to a minimum]

In eigenbases for the symmetric generators, the squared norm along simultaneous paths is a sum of nonnegative multiples of exponentials of linear functions of $t$. It is convex. A stationary point minimizes it. Polar decomposition removes the orthogonal parts of the changes without altering length.

#note[For $M="diag"(2,1/2)$ the squared length is $17/4$. Left multiplication by $"diag"(1/2,2)$ restores the identity with squared length two. The determinant stays one, forcing the sum of squared singular values to be at least two. The minimum is exact.]

]],[#topic("18","Separating weights")[
Restrict the allowed changes to diagonal scalings. A coordinate indexed by $j$ acquires a factor $exp(chevron.l w_j,x chevron.r)$, where $w_j$ lists its weights. Keep only coordinates with nonzero coefficients $c_j$. Their squared norm becomes

$ F(x)=sum_j abs(c_j)^2 exp(2 chevron.l w_j,x chevron.r). $

#fig("nearest39.svg",108pt,[The nearest point of the weight hull supplies a separating direction.])

#sub[Outside the hull]

Let $p$ be the nearest point to zero of the convex hull of the weights. Moving from $p$ toward any $w_j$ cannot decrease squared distance at the start. Differentiating gives $chevron.l p,w_j chevron.r >= norm(p)^2$. If $p!=0$, choose $x=-t p$. Every term then decays at least as fast as $exp(-2t norm(p)^2)$.

#sub[Inside the hull]

If $sum_j q_j w_j=0$ for probabilities $q_j$, apply weighted arithmetic–geometric mean to the positive terms divided by their weights, omitting zero weights. All exponential factors cancel.

$ F(x)>= product_(j:q_j>0) (abs(c_j)^2/q_j)^(q_j)>0. $

Thus the same convex hull gives either a way to erase the tensor in the limit or a uniform obstruction. Taking logs of the lower bound reveals the entropy $-sum_j q_j log q_j$.

#note[The conclusion is exact for the specified diagonal action. Allowing arbitrary changes of basis can change the support itself.]

]])

#pagebreak()
#mast("10","Volume II   /   75–85    Compression and recovery","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/81-cut.md","Volume II   /   46    The price of a wire","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/46-travel.md")
= Compression and communication
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("19","Singular values")[
Flatten a tensor across a partition of its legs. A singular value decomposition gives orthogonal rank-one terms with coefficients $sigma_1>=sigma_2>=dots$. Keeping the first $k$ gives the best rank-at-most-$k$ approximation in squared Frobenius error.

$ min_(R(B)<=k) norm(M-B)_F^2 = sum_(j>k) sigma_j^2. $

#fig("svd81.svg",83pt,[Stretches three and one contribute nine and one units of squared length.])

#sub[Why the discarded tail is unavoidable]

Project onto the column space of a candidate $B$. Its orthogonal complement already incurs the entire error of the lost part of $M$. A $k$-dimensional projection captures at most the top $k$ eigenvalues of $M M^top$ in trace. Projecting onto the corresponding eigenvectors attains the bound.

#sub[Many copies concentrate]

Normalize squared singular values to probabilities $p_j$. In independent powers, these probabilities multiply. The law of large numbers applied to $-log p_j$ puts nearly all mass on words whose negative log probability per letter is close to

$ H(p)=-sum_(j:p_j>0) p_j log p_j. $

For any fixed retained fraction strictly between zero and one the minimum number of words has log size $n H(p)+o(n)$. Typical words give the upper bound. No smaller exponential family captures the required typical mass.

#note[With stretches three and one, exact rank grows as $2^n$ but the effective rate is about $0.469$ bits per copy. This is a one-cut result. Different cuts need not admit the same compression.]

]],[#topic("20","Planar wires")[
At planar sites process local legs jointly. A wire of size $q$ costs its length times $log_2 q$ bits. Across any cut the product of crossing sizes bounds flattening rank.

#sub[Three cuts can cooperate]

Place a shared bit at the vertices of a right triangle. Each cut isolating one vertex has rank two, so at least one bit crosses it. A single cut sees only one requirement. Weight the three cut inequalities by the numbers at their vertices.

#fig("triangle46.svg",112pt,[Vertex weights 1, 2 and 3 add along each edge to give lengths 3, 4 and 5.])

Each edge occurs at its two endpoints. The weighted left side is exactly total cost. The right side is $1+2+3=6$. Sending two copies outward along the short edges costs seven. The gap distinguishes the lower bound from a particular construction.

#sub[The geometric scale]

For sides $a,b,c$ opposite the three vertices, the first weight is $(b+c-a)/2$. Cycling gives the others. The triangle inequalities make them nonnegative and their sum is half the perimeter. For planar sites $S$ the corresponding shared-index scale is

$ W(S)=1/2 "perimeter"("conv" S), quad "price"=W(S) log_2 q. $

The general rule needs a separate proof.

#sub[Changing a shared bit · LX]

Flip nine equal bits one site at a time. Count disagreeing edges after each step. A path needs one at peak. A star needs four since the center flip exchanges $k$ defects for $8-k$. Flip four leaves first to attain four.

]])

#pagebreak()
#mast("11","Volume II   /   31, 46    Tensor measurements","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/volume-ii/chapters/31-measurements.md","Alman et al.   /   Universal rank exponent","https://hexagonmath.org/pdf/2612.05793v1")
= From spectral prices to a sharp exponent
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("21","The spectrum")[
An independent product groups corresponding legs. A direct sum puts tensors in disjoint blocks on every leg. A *spectral point* $f$ takes nonnegative values, respects restrictions, adds on direct sums, multiplies on independent products and assigns one to a unit term.

#sub[Take logs to expose the cost of alternatives]

For a positive value write $H=W log_2 f$ at fixed scale $W>0$. A product costs the sum. For a direct sum the cost is a smooth maximum.

$ H(A ⊕ B)=W log_2 (2^(H(A)/W)+2^(H(B)/W)). $

#tab(4,[Scale $W$],[Costs],[Joint cost],[Extra over 4],[1],[4 and 4],[5],[1],[2],[4 and 4],[6],[2],[1],[4 and 1],[4.170],[0.170])

For $m$ equal alternatives the surcharge is $W log_2 m$. It can dominate a small gain when the proof must preserve which alternative occurred. This is precisely the accounting problem on page 14.

#sub[Recover a rate from all measurements]

Write $R_n$ for the rank of the grouped $n$th power of a nonzero tensor. Multiplying decompositions gives $R_(n+m)<=R_n R_m$. Subadditivity gives a limit. Strassen’s asymptotic spectrum theorem, for the usual tensor restriction semiring, identifies it as

$ tilde(R)(T)=lim_(n->infinity) R_n^(1/n) = max_f f(T). $

For $n^2$ alternatives and $W=1$, the surcharge per copy is $2(log_2 n)/n$, which vanishes.

Each $f$ gives the easy lower bound by comparison with a diagonal. The converse, that there are enough measurements, is the duality theorem.

#note[One measurement can obstruct a conversion. An upper bound through this duality must control every spectral point. The geometry in the right column makes this possible.]

]],[#topic("22","The exponent 2/√3")[
For nonzero three-leg tensors of equal side $n>=2$ over any field $K$, the sharp universal exponent for grouped powers is

$ sup_(n,T) log_n tilde(R)_K(T)=2/sqrt(3) approx 1.1547. $

#sub[Why 120 degrees appear]

A hub pays the sum of its three distances in units of $log n$. At a smooth minimum the three unit directions sum to zero, giving pairwise inner products $-1/2$.

#hub

#sub[An elementary bound]

For two rays of lengths $x,y$ the tip distance satisfies $d^2=x^2+x y+y^2$. Completing a square gives

$ d^2-3/4 (x+y)^2=1/4 (x-y)^2 >= 0. $

Add the three resulting bounds on distances and halve. Writing $P$ for the perimeter gives

$ P/2 >= sqrt(3)/2 (x+y+z). $

#sub[From a spectral geometry to the plane]

A spectral geometry can be curved. The paper extends it to admit the hub, passes to tangent directions and bounds the comparison triangle’s half-perimeter by the normalized diagonal rate, one. A hub at a site requires a separate argument. Thus every spectral value has base-$n$ logarithm at most $2/sqrt(3)$.

For three unit rays the perimeter is $3 sqrt(3)$. Dividing the total ray length by the half-perimeter gives $3/(3 sqrt(3)/2)=2/sqrt(3)$.

#note[Equal rays saturate the plane inequality. A separate tensor construction gives the matching lower bound.]

]])

#pagebreak()
#mast("12","OpenAI   /   Two kinds of error","https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026","OpenAI   /   Adelic comparison","https://github.com/openai/math/tree/main/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026")
= Local errors and global bounds
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("23","Two kinds of error")[
The number $2^(-10)$ is tiny in ordinary length and large at two. The reciprocal reverses the readings. An approximation can split a discrepancy between both rulers. For example $0=3-4+1$ uses a multiple of four and an ordinary remainder of one.

#sub[Measure the split on a whole array]

Let $Y$ be a product of shared labels in standard bases at a finite set of at least two planar sites. Write $Y=Z+G+L$, where $2^b Z$ is integral, $G$ is entrywise divisible by $2^q$, $b>=0$ and $q>=1$ are integers. Use Frobenius length and binary logs.

#fig("lit47.svg",93pt,[One binary label shared by three sites. Only matching strings contribute to length.])

With $n$ copies a single unit error has relative length $2^(-n/2)$. All entries together determine the budget. Put

$ t=log_2 (1+3 norm(L)/norm(Y))+b/(b+q). $

#sub[The perturbation estimate]

Let $D$ count all entries of $Y$, $R$ be the site diameter and $W$ the hull half-perimeter. For the supremum $P$ of the paper’s admissible complex geometric measurements, when $t<1$,

$ (1-t)(P(Y)-P(Z)) <= t R log_2 D+W log_2 3. $

For a unit equilateral triangle, $P(Y)=3n/2$ and $log_2 D=3n$. If both contributions to $t$ vanish, the loss divided by $n$ tends to zero. A subexponential number of construction branches adds only a vanishing log allowance per copy.

#note[The conclusion bounds the most expensive branch required. It does not say every branch is expensive. The denominator charge belongs to the combined output $Z$.]

]],[#topic("24","Adelic comparison")[
Take a nonzero placed tensor over a totally imaginary number field $K$. At each place $v$ use the local degree divided by the global degree as weight $n_v$. Write $F_v$ for Euclidean coefficient length at infinity and maximum coefficient size at finite places. With natural logarithms the height is $h(T)=sum_v n_v log F_v(T)$.

#sub[Choose the readings together]

For fixed $lambda>0$, the comparison theorem supplies a geometric reading $H$ and a probability law on local readings $P_v$ at each place. All add under independent products. Scaling by $c!=0$ leaves $H$ fixed and shifts $P_v$ by $lambda log abs(c)_v$. The theorem combines two inequalities.

$ P_v(T)<= H(T)+lambda log F_v(T), $

$ sum_v n_v (bb(E) P_v(T)-H(T))>=0. $

The first holds on the support of each law. Define the gap by subtracting the local reading from its upper bound. It is always nonnegative. Summing yields

$ sum_v n_v bb(E) "gap"_v(T) <= lambda h(T). $

#budget

#sub[How an impossibility proof uses the budget]

Suppose a construction forces weighted expected gaps of at least 3, 4 and 2 at different places. A height allowance of eight is impossible. Other gaps cannot repair the excess. The proof must use compatible measurements for all three lower bounds.

For direct sums on the full set of sites the geometric scale is $W$. The local scale is $W$ at finite places and $W+lambda/2$ at infinity. This is where the Euclidean coefficient norm changes the price of alternatives.

#note[The local laws are part of the theorem. Optimizing each tensor independently need not yield a common law. Simultaneous adelic comparison coordinates choices across scales under its own hypotheses.]

]])

#pagebreak()
#mast("13","OpenAI   /   Multiple targets","https://github.com/openai/math/tree/main/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026","OpenAI   /   Riemann hypothesis","https://github.com/openai/math/tree/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026")
= Counting across primes
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("25","Multiple targets")[
Write a rational point as a primitive pair $[a:b]$. Here use the maximum norm even at infinity, so the logarithmic height is $log max(abs(a),abs(b))$. The height on page 8 differs from this by at most $log sqrt(2)$ for a pair.

#sub[Turn approach into divisibility]

For a distinct primitive target $[c:d]$ form the determinant $Delta=a d-b c$. At each prime, both primitive pairs have maximum norm one. Their projective distance in that normalization is $abs(Delta)_p$. A small distance is a large valuation.

#tab(4,[Point],[Target],[Prime],[Depth],[$[10:1]$],[$[0:1]$],[2],[1],[$[10:1]$],[$[1:1]$],[3],[2],[$[10:1]$],[$[0:1]$],[5],[1])

For zero the two local charges sum to $log 10$. For one the charge is $log 9$. Together they reach $log 90$. A single $log 10$ ceiling would be false. We switched determinants when we switched targets.

#sub[A common upper bound]

Multiplying all the determinants supplies a valid bound but spends height repeatedly. A sharper argument needs to see which targets are selected at which primes. The #link("https://github.com/openai/math/tree/main/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026")[simultaneous comparison theorem] supplies a geometric functional and compatible local laws across positive scales.

For primitive coordinates the determinant also respects rescaling locally. Replacing $(10,1)$ by $(20,2)$ doubles each determinant. Dividing by the new coordinate norm at two cancels the apparent extra depth.

The cited projective-line manuscript obtains a bound involving absolute heights and an explicit quadratic form under a balance hypothesis. Its error has no dependence on the degrees of the algebraic points. This uniformity matters when auxiliary points require larger and larger number fields.

#note[In the #link("https://github.com/openai/math/tree/main/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026")[Vojta application] the local linear combination can change with the prime. The common requirement is a comparison that remains valid after the local tests diverge.]

]],[#topic("26","Riemann hypothesis")[
For distinct integers $x_1,dots,x_n$ the Vandermonde determinant is $D=product_(i<j)(x_j-x_i)$. A difference divisible by $p^k$ and no higher power contributes one charge at each level from one through $k$. Thus

$ v_p(D)=sum_(a>=1) sum_(r " mod " p^a) binom(N_(a,r),2), $

where $N_(a,r)$ counts inputs in residue class $r$. Count the inputs $0,2,4,6$ at the prime two.

#tab(3,[Modulus],[Class sizes],[Pairs],[2],[4],[6],[4],[2, 2],[2],[8],[1, 1, 1, 1],[0])

The factor 3 from the difference 6 supplies the remaining prime. All six differences multiply to $768=2^8 dot 3$. In general the total over selected primes is at most $log abs(D)$ when each charge is weighted by $log p$.

#sub[Where the Riemann argument needs more]

The Riemann hypothesis asserts $ℜ s=1/2$ for every zero of $zeta(s)$ in $0<ℜ s<1$. The Dedekind statement treats zeta functions of all number fields. An off-line zero is compatible with the symmetries on page 6. In the cited sketch over the rationals it forces an excess in a sum over primes on selected intervals, with weight $(log p)/p$. The excess may shrink. Raising $D$ to a power merely scales the allowance and every charge together.

The proof uses planar placement to count a prime with high multiplicity while retaining an independent contribution in another digit. In the sketch, $A$ additional digits force a geometric gain at least $c_0 A$ per integer. The upper estimate from the prime excess makes that gain too small.

#note[The contradiction depends on the same normalization on both sides. A discarded term of order $A$ could erase the gain. Controlling its coefficient is part of the proof.]

]])

#pagebreak()
#mast("14","OpenAI   /   The abc inequality","https://github.com/openai/math/tree/main/preprints/The-abc-conjecture-December-11-2026","OpenAI   /   Periods","https://github.com/openai/math/tree/main/preprints/Monodromy-and-algebraic-relations-among-periods-December-11-2026")
= Labels and orders of vanishing
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("27","The abc inequality")[
For coprime positive integers $a+b=c$, the radical counts each prime divisor once. The classical assertion is that for every $epsilon>0$ a single constant $K_epsilon$ works for all triples.

$ c<= K_epsilon "rad"(a b c)^(1+epsilon). $

For $1+8=9$ the radical is six. More generally, large repeated prime powers can make the radical small compared with $c$. The issue is uniform control as the heights grow.

#sub[Create an index by marking one factor]

Take independent vectors $U,C$ and dual readings $u,c$ on their span. Form $X_k$ with $C$ in slot $k$ and $U$ elsewhere. Read slot $j$ with $c$ and every other slot with $u$. A single mismatched factor makes the product zero.

#tab(4,[Reading],[$C U U$],[$U C U$],[$U U C$],[$c u u$],[1],[0],[0],[$u c u$],[0],[1],[0],[$u u c$],[0],[0],[1])

Here juxtaposition means tensor product. At $m$ slots the table is the identity. Flatten $sum_k e_k tensor X_k$ between the label and all other factors. Its rank is exactly $m$, so its log rank is $log m$.

#sub[Control all marks together]

In the cited proof, hypothetical exceptional triples at widely separated heights permit a transport construction that keeps the extra cost bounded independently of $m$. A residue-field test turns the distinguished position into a shared index. After paying for detection and copying, the gain is still at least a positive multiple of $log m$ up to controlled losses.

#note[Bounding the branches separately risks the $log m$ surcharge on page 11. The elementary table proves detection. The simultaneous transport estimate is what makes the growing lower bound impossible.]

]],[#topic("28","Periods")[
A period pairs an integrand with a geometric path or cycle. Along $u(t)=exp(t z)$ from $1$ to $exp(z)$ the differential $dif u/u$ pulls back to $z dif t$. Its integral is $z$. Adding a positive circuit around zero adds $2 pi i$. A change after continuation around a loop is *monodromy*.

#sub[Turn vanishing depth into dimension]

Filter the span of $1,x,x^3,x^5$ by subspaces $F^j$ of polynomials vanishing to order at least $j$ at zero. Cap each order at three. A basis adapted to the nested spaces displays every level simultaneously.

#tab(3,[Level $j$],[Surviving orders],[$dim F^j$],[1],[1, 3, 5],[3],[2],[3, 5],[2],[3],[3, 5],[2])

The capped orders sum to $0+1+3+3=7$. Counting by levels gives $3+2+2=7$ again. Any independent family has at most $dim F^j$ members in $F^j$. Hence seven is the largest possible total over all bases.

#sub[From an elementary count to transcendence]

#link("https://github.com/openai/math/tree/main/preprints/Schanuels-conjecture-December-11-2026")[Schanuel’s assertion] says that for $n$ complex numbers independent over $QQ$, the field generated by them and their exponentials has transcendence degree at least $n$ over $QQ$. The logarithm integral puts both lists into a common period problem.

The cited work connects algebraic relations to bounds on truncated vanishing. Hodge filtrations encode successive subspaces. Adelic comparison supplies arithmetic control across embeddings. The count above explains how a bound on dimensions can constrain every possible basis.

In this filtration the maximal mean capped order is $7/4$. An arithmetic upper bound strictly below $7/4$ for the same normalized object would exclude the proposed configuration. Both the space and the cap must agree.

#note[The period machinery also enters work on #link("https://github.com/openai/math/tree/main/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026")[odd zeta values]. Comparing conjugate filtrations enters the $p$-adic Schanuel and Mumford–Tate arguments. Their actual filtrations require separate geometric input.]

]])

#pagebreak()
#mast("15","OpenAI   /   Beal’s conjecture","https://github.com/openai/math/tree/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026","OpenAI   /   Birch and Swinnerton-Dyer","https://github.com/openai/math/tree/main/preprints/On-the-Birch-and-Swinnerton-Dyer-Conjecture-for-elliptic-curves-over-Q-December-19-2026")
= Power equations and elliptic curves
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("29","Beal’s conjecture")[
Suppose positive integers satisfy $x^i+y^j=z^k$ with $i,j,k>=3$ and no common prime. A prime dividing any two bases divides the third, so the bases are pairwise coprime. Put $A=x^i$, $B=y^j$, $C=z^k$. The point $P=[A:C]$ must approach three different targets at different primes.

#tab(4,[If $p$ divides],[Target],[Determinant],[Depth],[$x$],[$[0:1]$],[$A$],[$i v_p(x)$],[$y$],[$[1:1]$],[$-B$],[$j v_p(y)$],[$z$],[$[1:0]$],[$-C$],[$k v_p(z)$])

#sub[The elementary bound and its limit]

Since $A,B<C$, the radical satisfies

$ "rad"(A B C) <= x y z < C^(1/i+1/j+1/k). $

If the reciprocal sum is strictly below one, the classical abc bound with sufficiently small $epsilon$ would imply an upper bound on $C$ for those fixed exponents. An upper bound alone leaves the small solutions unresolved. At $(3,3,3)$ the reciprocal sum is one and even that argument loses its exponent gap.

#sub[Where the stronger methods enter]

For instance, the signature $(3,4,5)$ gives $47/60$. With $epsilon=1/5$ the resulting exponent is $47/50$, leaving $C^(3/50)<=K_(1/5)$.

The Beal manuscript combines absolute spectral height estimates with a product formula for measurements on frequency intervals. The three-target calculation explains why a local bound with only one fixed determinant cannot suffice. The paper rules out the assumed primitive solution. Taking equal exponents gives Fermat’s conclusion after removing a common divisor.

#note[Proof provenance matters. The authors’ #link("https://github.com/openai/math/blob/main/lean/docs/385.md")[formalization guide] distinguishes the Lean proof of Beal’s assertion from the manuscript proof. A formal check of the endpoint does not certify every intermediate method.]

]],[#topic("30","Birch and Swinnerton-Dyer")[
For an elliptic curve $E$ over $QQ$ the algebraic rank counts independent rational points modulo torsion. Analytic rank is the order of vanishing of its $L$-function at one. The rank statement equates them. Producing enough independent points is one direction.

$ "rank" E(QQ) = "ord"_(s=1) L(E,s). $

#sub[A full-rank average can deceive]

Choose $v$ equally from $(1,1)$ and $(1,-1)$. Each outer product $v v^top$ has diagonal entries one and off-diagonal entries of equal sign within a sample. The off-diagonal entries cancel in the average.

#tab(3,[Observation],[Eigenvalues],[Rank],[First outer product],[2, 0],[1],[Second outer product],[2, 0],[1],[Mean matrix],[1, 1],[2])

#sub[Charge a missing direction]

For a random positive semidefinite matrix of rank at most $k$, list its first $k$ eigenvalues including zeros. For $a>0$ set $Z=sum_(i=1)^k (lambda_i-a)^2$. Any rank deficiency contributes at least $a^2$, so

$ Pr("rank"<k)<= bb(E) Z/a^2. $

In the sign example, $k=2$ and $a=1$ give $Z=2$ every time. The mean matrix hides the missing direction, whereas the squared error records it.

The normalized Gram argument in the cited sketch uses $k=4r$ for positive requested rank $r$, and $a=1/4$. A missing direction costs at least $1/16$. An expected squared error at most $C/n$ falls below that threshold for $n>16 C$, forcing a full-rank realization.

#note[The tensor input lies upstream in companion restriction families. Coupling variations supplies cross terms. Recovering rational points from real directions requires further geometry. Rank equality alone gives no leading coefficient formula.]

]])

#pagebreak()
#mast("16","OpenAI   /   The register test","https://github.com/openai/math/tree/main/preprints/The-Tate-conjecture-for-divisors-in-positive-characteristic-December-19-2026","Volume III   /   Frobenius and reconstruction","https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Frobenius-and-global-tensor-geometry")
= From tensor powers to prime fibers
#grid(columns:(1fr,1fr),gutter:24pt,[#topic("31","The register test")[
In the cited Tate argument a geometric obstruction would permit an exchange below a communication lower bound. Model the selector as follows. If $S_j$ adds $j$ modulo five, the desired shift $S_x$ equals $sum_j bold(1)_(j=x) S_j$.

#sub[Replace the indicator by a matrix test]

For a nonempty square matrix $A$ let $rho(A)$ be rank divided by dimension. Reduce each of two matrices by row and column operations to an identity block and zeros. Their tensor product retains the product of the two identity sizes. Dimensions likewise multiply.

$ rho(A tensor B)=rho(A) rho(B). $

#bars

#sub[Choose the number of copies]

Suppose the correct branch in each factor has fraction at least $1-eta$ and every rival has fraction at most $1-delta$. For $m$ candidates and $r$ factors, Bernoulli’s inequality and $1-delta<=e^(-delta)$ give

$ "retained" >= 1-r eta, quad "total rivals" <=(m-1)e^(-r delta). $

To suppress rivals below $epsilon$, take $r>log((m-1)/epsilon)/delta$. The same choice has to keep $r eta$ small. Ordinary repeated projection can stall because $P^2=P$. Tensoring on distinct factors creates the decay.

#sub[Feedback keeps the same wires]

#fig("iterate-panel.pdf",73pt,[Tensor Space · A shear sends $(0,1,0)$ to $(k,1,0)$ after $k$ steps. Rank and volume remain fixed.])

]],[#topic("32","Prime fibers and gluing")[
On a fiber of characteristic $p$, Frobenius acts on functions by $a arrow.r a^p$. The binomial cross terms vanish. On geometric root values it can permute solutions while the underlying prime stays fixed.

#sub[Follow a root of $x^2+1$]

#tab(3,[Prime],[Roots],[Action],[2],[1 (double)],[fixed],[3],[$i,-i$ in $FF_9$],[swap],[5],[2, 3],[fixed])

At three, $i^3=-i$. At five both roots already lie in the prime field. No one power map supplies Frobenius on $ZZ$.

#sub[When local data glue]

On a triangle graph prescribe binary edge differences $d_(i j)=x_i+x_j$. Every edge alone is possible. The sum around the loop must vanish, and then choosing $x_1$ determines the rest. The obstruction is the class of $d$ in $H^1$, edge labels modulo vertex differences.

#sub[What cycles forget · LXI]

On the seven points and seven lines of the Fano plane each linear symmetry gives matching cycle lists. Two shears with the same fixed axis and different centers jointly fix three points but just one line. Comparing them needs a shared labeling.

#tab(3,[Fixed],[One shear],[Both],[Points],[3],[3],[Lines],[3],[1])

#note[Cycle lists for all elements recover a rational permutation representation for a known finite group. The tensor $e_i e_j=delta_(i j)e_i$ also remembers which labels are individual atoms.]

]])
