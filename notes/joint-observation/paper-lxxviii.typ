#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXVIII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)

#let Join = math.op("⊕", limits: true)

= When two clocks agree
#text(size:12.5pt)[Turing degrees of synchronized observations of a quadratic lattice rule]
#v(2pt)
#text(size:9.6pt)[Ben Krueger · direction and curation #h(1fr) OpenAI Codex · construction, proofs and text]

#note[*Abstract.* We construct a fixed computable orbit whose individual binary sensors each exhibit every finite word. Two adjacent sensors together can have the halting degree. More generally one orbit realizes every finite monotone assignment of computably enumerable degrees with trivial singleton degrees, on suitable groups of sites. We characterize equality with the join of marginal degrees by an effective bound on joint waiting times. The construction uses a radius-one homogeneous quadratic update over the integers or any prime field. Affine updates over prime fields cannot realize the separation under the same finite-seed conventions.]

#sub[1   The missing datum is the starting time]
For a computable word $x$ on a finite alphabet write $F(x)$ for its finite contiguous factors. For two such words $x,y$, put $J=F(x times y)$, reading the pair at each tick. For a word $u$ let $H_x(u)$ be the set of positions at which $u$ begins. Then for equal lengths,
$ (u,v) in J quad <==> quad H_x(u) ∩ H_y(v) != ∅. $
The two marginal languages tell us only whether each set of positions is nonempty. The shared start is a new condition.

#align(center)[#block(width:100%,inset:10pt,fill:rgb("#f0f4f3"))[
#let row(name,bits)=grid(columns:(28mm,)+(1fr,)*12,gutter:1pt,[#text(size:9pt)[#name]],..bits.map(b=>block(fill:if b==1 {teal}else{white},width:100%,inset:2pt,align(center,text(size:9pt,fill:if b==1 {white}else{ink})[#b]))))
#row([Sensor A],(0,1,1,0,0,0,0,1,1,0,0,0))
#v(2pt)
#row([Sensor B],(0,0,0,0,1,1,0,1,1,0,0,0))
#v(4pt)
#text(size:9pt)[Each sees 0110 separately. Only the later pair of runs witnesses simultaneous 0110. The diagram illustrates the query, independent of the construction.]
]]

We distinguish the degree of a language from that of the recording itself. Each bit at each specified time is computable. Deciding whether a finite pattern ever occurs quantifies over unbounded time. Every such language is computably enumerable (c.e.). All degrees below refer to membership under Turing reducibility.

#pagebreak()
= A criterion for no extra degree
Let $M=F(x) ⊕ F(y)$ denote the tagged union. Either language is recoverable from the joint one by testing all finitely many possible lifts of a word. Thus $M <=_T J$. Write $p_x(L), p_y(L),p_J(L)$ for the numbers of distinct length-$L$ words. Define
$ D(L)=p_x(L)p_y(L)-p_J(L). $
This is the number of pairs that are separately possible but never start together. Let $b(L)$ be the least time by which every occurring joint word of length $L$ has begun at least once, with $b(0)=0$.

#note[*Theorem 1.* For computable recordings,
$ J ≡_T b ≡_T p_J ≡_T M ⊕ D. $
In particular $J ≡_T M$ exactly when an $M$-computable function bounds $b$ at every length. Functions are represented by their graphs.]

#sub[Proof]
A membership oracle counts words by checking the finite alphabet power. Given the count, enumerate sliding windows until exactly that many different words have appeared. The last first occurrence is $b(L)$. Any upper bound on that time suffices to decide membership by scanning. The oracle $J$ recovers the two marginals and hence $D$. Conversely $M$ and $D$ give $p_J$ by subtraction. These procedures terminate for each length. #end

The equality concerns computability of the deficit as a function. The size of a deficit by itself cannot establish a degree gap. For example $x=y$ with every binary word present gives a computable deficit $4^L-2^L$. The joined language consists precisely of pairs of identical words.

#sub[Consequences for verification]
When both marginal languages are decidable and $J$ is undecidable, no computable observation horizon suffices at all lengths. For each proposed computable bound there must be infinitely many violating lengths. Otherwise finitely many constants repair the bound. This does not imply eventual domination of every computable function. If a finite set of additional sensors is retained, the same arguments apply to the resulting tuple alphabet.

#pagebreak()
= What each group can discover
Index binary sensors by the nonnegative integers. For every finite set $T$ of at least two indices prescribe a c.e. set $A_T$, uniformly in $T$. Uniform means that one program enumerates the tagged pairs $(T,n)$ with $n in A_T$. For finite nonempty $S$, let $F_S$ be the joint language.

#note[*Theorem 2 · Realization.* One computable array of recordings has full binary singleton languages and
$ F_S ≡_T Join_(T ⊆ S, |T|>=2) A_T. $
The right side denotes a finite tagged union, empty for singletons. Both reductions are uniform in the finite sensor list. Section 5 implements this array by a local tensor.]

#sub[3   A catalogue of pulses]
Use a computable bijection between pairs $(T,n)$ and positive even widths $m$. For example enumerate supports by increasing binary mask, skipping masks with fewer than two bits, pair their zero-based ranks with $n$ by Cantor pairing, add one and double. At each event use one of two packets, dark at every other site.

+ *Solo.* Write any finite nonempty binary word on any single site.
+ *Pulse.* For any finite $U$ of size at least two, light exactly $U$ continuously for $m$ ticks. With $(T,n)$ decoded from $m$, admit this packet precisely when
  $ T ⊆ U quad ==> quad n in A_T. $

If a tag is missing from the support, admission is automatic. Otherwise wait for positive enumeration evidence. Dovetail all admissions, issuing every admitted packet infinitely often by repeating finite stage lists. Precede global event $j=0,1,...$ by at least $2^j$ dark ticks. Extra computable preparation time is allowed. The solo packets guarantee ongoing progress.

#sub[Reading a designated tag]
Let $v_T$ denote the indicator of $T$ on $S$, with $T ⊆ S$. The word $0 v_T^m 0$ occurs exactly when $n in A_T$. It cannot fit in a solo packet or span a quiet gap. The two dark endpoints force the exact pulse width. Even if more hidden sites were lit, the actual support contains $T$. Conversely the support $U=T$ suffices. This proves the lower reduction.

#pagebreak()
= Why no unintended information leaks
#sub[4   Upper reduction in Theorem 2]
For an input of length $L>=1$, first search the computable prefix through the end of the first $L$ events plus $L$ ticks. A window seeing light from two events has its first visible event $j$ with $2^(j+1)<L$. Thus this finite test catches every such window, even when intermediate events are invisible. This case includes mixtures of solo and pulse packets.

For all other possibilities the following tests are exact.

+ If the union of visible supports has size at most one, accept by solo universality.
+ Otherwise require a single constant nonzero block, of support $R$ and length $r$, with only darkness outside. If it touches a window boundary, accept. Arbitrarily long pulses on $R$ are available by choosing a tag containing a site outside $R$. Late repetitions have ample padding.
+ For an interior block reject odd $r$. Decode the even width as $(T,n)$. Accept if $T$ is not contained in $R$, or if $n in A_T$. Only in the latter test is an oracle needed, and then $T ⊆ R ⊆ S$.

Indeed an actual hidden support $U$ projects to $R=U ∩ S$. For the necessary condition when $T ⊆ R$, the support $U$ also contains $T$. For sufficiency choose $U=R$. The empty word is immediate. #end

#sub[Every pair degree in one orbit]
Assign $A_({2e,2e+1})=W_e$ for a standard enumeration of c.e. sets and set other tags empty. Then each designated adjacent pair has exactly the corresponding degree. Each marginal has exactly the same full language. Neither sensor is supplied with an oracle.

#sub[The same leading growth]
For fixed $S$ of size $d$, solo words contribute $d(2^L-1)+1$ distinct factors. Single pulses add at most $2^d L^2$ placements. Multi-event windows cross one of $O(log(L+1))$ early boundaries, contributing $O(L log(L+1))$. Thus $p_S(L)=d 2^L+O_S(L^2)$, independently of the assigned degrees. With natural logarithms all these languages have entropy $log 2$.


#pagebreak()
= From a schedule to a tensor
#sub[5   Implementation on the integer line]
A fixed single-tape machine on a work track enumerates the schedule from a marked origin. It counts out the quiet intervals and sets masks by finite sweeps. All registers of unbounded size are tape strings. A separate output track remains dark during preparation. Illegal neighborhoods may have arbitrary updates. We specify the legal run.

For a solo packet at logical address $i$, store its word on a stationary auxiliary track to the right of the destination, first symbol nearest. A moving reader on a separate track emits a train of bits.
#note[Implementation detail. Preload the rightward reader at the first symbol and stop it at an end marker. With $j$ starting at zero and $i$ now the physical destination, at virtual time $j$ copy symbol $j$ from position $i+j+1$ and send it left at speed one. It arrives at virtual time $2j+1$. Run two virtual steps per physical tick and sample the odd substep. Only the masked site displays arrivals.]
For a pulse, prepare a marked interval from 0 through at least $max U$, of size at least two. Two copies of the same finite firing-squad rule [4] start at the left endpoint exactly $m$ ticks apart. On an independent clock track a return trip to a reflector $m/2$ cells away supplies that delay. Each squad fires simultaneously throughout the interval after identical latency. At masked sites set the lamp on the first firing and clear it on the second. After completion the work head waits for all signals to clear and resets all auxiliary tracks before the next event.

#sub[Radius and degree]
To keep physical radius one in the solo variant, use the standard blocking of a radius-two rule into adjacent disjoint two-cell blocks. This gives two output ports per block. Alternatively use only even virtual addresses $2i$ for logical site $i$, scaling masks and intervals accordingly. Read the first port of every block. The resulting rule $f$ has radius one, a finite alphabet $Q$, a uniform blank exterior and a fixed readout.

#pagebreak()
= A sharp arithmetic boundary
Store overlapping pairs $y_i=(x_i,x_(i+1))$. The two neighbors of $y_i$ supply the four letters needed at the next step. Define on basis vectors
$ B(e_((a,b)),e_((c,d)))=e_((f(a,b,c),f(b,c,d))). $
Extend bilinearly. The update $y'_i=B(y_(i-1),y_(i+1))$ intertwines the original dynamics with the overlapping presentation. Read the first letter's lamp by a linear functional. Thus one order-three zero–one tensor suffices over the integers and modulo any prime. Its action on the entire line is homogeneous quadratic. The blank is a fixed basis symbol, so finite seed means a finite disturbance of a constant background.

#note[*Theorem 3.* For translation-invariant finite-radius polynomial updates on finite-dimensional cells over a prime field, with constant background outside a finite interval and fixed local readouts, degree two is minimal for undecidable synchronized factor membership. Radius one is minimal as well. Cell dimension is unrestricted.]

#sub[6   The affine obstruction]
Subtract the spatially uniform orbit, which is eventually periodic. The remaining vector evolves linearly by a Laurent matrix $P(z)$ over the field of $p$ elements. Shift the initial Laurent vector by $z^a$ and $P$ by $z^r$ to clear negative powers. The shifted space-time generating series is rational,
$ (I-t z^r P(z))^(-1) z^a X_0(z). $
A site $i$ at time $n$ appears at indices $(n,a+i+r n)$, choosing $a$ large enough for all requested sites.

For a scalar entry $N/Q$ with $Q(0,0)=1$, select exponents in a fixed residue pair modulo $p$ and divide the shifted exponents by $p$. This sends $N/Q$ to $Λ(N Q^(p-1))/Q$ by Frobenius, where $Λ$ performs that selection on polynomials. Numerator degrees in each variable stay bounded by the initial maximum for numerator and denominator. Only finitely many states arise. Reading base-$p$ digits from the least significant end computes coefficients. This is the automatic-column principle [5].

#pagebreak()
= The geometry of revealing groups
Affine index constraints use finite carries, as do $n ↦ n+j$ for fixed offsets. Automata can therefore test a proposed window by intersecting finitely many symbol tests, including the periodic background and finitely many neighbors. Allow high zero padding and project auxiliary digits. Finite automaton emptiness decides occurrence. Radius zero gives eventual periodicity directly. The preceding construction supplies the quadratic and radius-one upper bounds. #end

#sub[7   Prescribing all finite monotone profiles]
#note[*Corollary 4.* On a finite sensor set, the possible assignments of c.e. degrees to nonempty groups with full singleton languages are exactly the inclusion-monotone assignments with zero singleton degrees. One fixed quadratic system contains copies of every such finite profile.]

Necessity follows from finite projection. Given such an assignment choose one c.e. representative per nonsingleton group. Theorem 2 gives each group the join of its own representative and those of its subgroups, which has exactly its assigned degree. To realize all profiles at once, enumerate all finite lists of program indices of the appropriate lengths and allocate disjoint consecutive blocks to them. Assign empty sets to tags crossing blocks. No test for monotonicity is needed. Some blocks are pairs with the halting degree. This argument is existential in degree representatives.

#sub[A strengthening for a fixed number of sensors]
For $d>=2$ choose a single full-group tag family carrying a prescribed c.e. set. In the packet scheme allow arbitrary words on any proper subgroup, with the other coordinates dark. Use only full-support pulses of permitted even widths, reserving widths $4n+2$ for membership and all multiples of four for padding. Each proper subgroup now sees every possible word. For the full group, after the bounded prefix check, accept any word missing a coordinate throughout. Otherwise only a single full-support pulse can explain it. The same two reductions apply. For this finite variant use $d$ parallel bit tracks in the solo reader and $d$ readouts at one block. It need not use translated identical ports. Thus even all proper joint languages together may fail to predict the final degree.

#pagebreak()
= Context and open questions
#sub[8   What remains open]
Muchnik, Semenov and Ushakov [1, Theorems 22–24 in the linked manuscript] already separated the behavior of products from their lower-order projections in effective almost periodicity. Their result makes a broad claim of priority for hidden joint complexity untenable. Our full marginal languages impose a different condition. A binary word containing all words cannot be uniformly recurrent, since it has arbitrarily long runs of zeros. No assertion about decidability of its full monadic theory follows.

The earlier companion [6] arranged that correlations add no degree. Here the support permission rule places arbitrary c.e. information in the correlations. The candidate contribution is the simultaneous degree prescription with full singletons, the same leading growth and one translated sensor on a quadratic orbit. No priority claim is made. The affine obstruction draws on established automatic-sequence theory. The synchronization and universal enumeration are deliberate engineering.

*Limits.* A bounded finite-state array cycles. A finite-dimensional integral polynomial orbit observed exclusively modulo a fixed integer also cycles after reduction. Neither argument applies to our unbounded line. The minimum cell alphabet, a comparably rich example without an explicit enumerator and a finite-dimensional integral example with unrestricted exact observations remain outside this proof.

#sub[References and evidence]
#let cite(url,body)=block(above:4pt,below:4pt,text(size:10.1pt)[#link(url,body)])
#cite("https://mccme.ru/shen/muchnik-memorial/materials/publications/muchnik-semenov-ushakov.pdf")[1. A. Muchnik, A. Semenov and M. Ushakov, _Almost periodic sequences_, Theoretical Computer Science 304 (2003), 1–33. Linked manuscript §5.]
#cite("https://www.mathnet.ru/eng/rm9315")[2. A. Muchnik, Y. Pritykin and A. Semenov, _Sequences close to periodic_, §2.5, Theorems 2.5.4–6.]
#cite("https://arxiv.org/abs/0906.3228")[3. K. Sutner, _Computational Processes and Incompleteness_ (2009). The complete internal computation matters when all observers are considered.]
#cite("https://doi.org/10.1016/S0019-9958(66)90110-0")[4. A. Waksman, _An optimum solution to the firing squad synchronization problem_ (1966). Only equal latency for equal intervals is used.]
#cite("https://arxiv.org/abs/1209.6008")[5. E. Rowland and R. Yassawi, _A characterization of p-automatic sequences as columns of linear cellular automata_.]
#cite("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/observer-degrees")[6. ATG LXXVI-B, _One tensor, many degrees_, companion review draft.]

#text(size:9.5pt)[Lean verifies nine supporting statements, including the pair update for every time. The construction, degree reductions and affine obstruction are written proofs. See the accompanying verification notes for finite checks.]
