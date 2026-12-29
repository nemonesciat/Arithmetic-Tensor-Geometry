#let ink=rgb("#122d3c")
#let teal=rgb("#00675f")
#let rust=rgb("#a24922")
#set page(width:210mm,height:248mm,margin:(x:22mm,y:19mm),header:context [#set text(size:9pt,fill:teal)
ARITHMETIC TENSOR GEOMETRY    /    LXXXVIII #h(1fr) REVIEW DRAFT    ·    #counter(page).display()
#line(length:100%,stroke:.55pt+teal)])
#set text(font:"Georgia",size:11.6pt,fill:ink)
#set par(leading:.59em,spacing:.76em)
#show heading: set text(fill:teal)
#show link: set text(fill:teal)
#let note(x)=block(width:100%,fill:rgb("#eaf3f1"),inset:10pt,radius:2pt,x)
#let sub(x)=block(above:10pt,below:5pt,text(size:12.6pt,weight:"bold",fill:teal,x))
#let end=box(text(fill:teal)[□])
#let tag(x)=text(fill:rust,weight:"bold",x)


= What can a compiler learn from relationships between operations?
#tag[Paper LXXXVIII   /   Discovering multilinear interactions]

Ben Krueger · Research question and direction \
OpenAI Codex · Mathematics, software, formalization and exposition

#sub[Abstract]
We give a compiler a vocabulary of ordered products and a criterion for a relationship. Changing the baseline of one input by a scalar identity should leave the relationship unchanged. We supply no examples labeled “commutator.” In the binary multilinear search space the condition fixes the relative sign. Iterating the resulting rule and multiplying independent outputs recovers bases of dimensions 1, 2, 9 and 44 in arities two through five. A dependence among ternary candidates gives the Jacobi identity.

#note[The matrix size needed to check the defining condition can differ from the size needed to see the result. In degree four a true interaction vanishes on every two-by-two input. In degree five exactly five independent errors survive every two-by-two deletion test. Five specified scalar readings on three-by-three matrices repair the latter test.]

We give a general argument at the first matrix identity degree and a paired finite-field experiment. The results connect familiar theory of polynomial identities with an observation problem. The algebraic objects are classical. The proposed contribution for review is the explicit testing and repair procedure, supported by executable witnesses and generated proofs. We do not claim priority for the underlying identities or dimension formulas.
#pagebreak()
= 1   Choosing what it means to interact
Consider operations on a vector space, represented by square matrices. We ask for a multilinear expression $F$ which ignores the scalar part of every input:
$ F(dots, X_i + t I, dots) = F(dots, X_i, dots). $
By multilinearity this is equivalent to vanishing when any input is replaced by the identity. We call that substitution deletion because it erases a letter in an ordered product.

#sub[Two inputs]
Search all expressions $a X Y + b Y X$. Deleting $X$ gives $(a+b)Y$, so $b=-a$. Normalizing the first coefficient to one yields
$ [X,Y]= X Y - Y X. $
The sign is forced by the supplied condition and the two-dimensional ansatz. A new operation is now available for subsequent searches. Its value tells whether the order of two actions matters. It can have negative entries even when the input matrices have none. Composition of nonnegative matrices alone cannot produce that behavior.

#sub[Three inputs]
The compiler applies the learned operation twice in every order. A dependence among coefficient rows is
$ [[A,B],C] - [[A,C],B] + [[B,C],A]=0. $
After antisymmetry this is Jacobi. Searching for linear dependence over a finite field only proposes an identity. The generator lifts the coefficients to signed integers, and Lean separately checks the expression over every associative unital ring.

#note[Two decisions belong to the experimenter. We chose the symmetry to demand and allowed subtraction through linear combinations. The system determined an expression and discovered relations among its iterates. It did not originate the symmetry requirement.]
#pagebreak()
= 2   Where nesting stops
Let $V_k$ have one basis word for each ordering of $k$ distinct labels. Coefficients in the experiment lie in the field of 101 elements. Let $D_i$ delete label $i$, and write $D$ for their joint map. The target space is $P_k=ker D$. Arithmetic elimination gives the following ranks.

#table(columns:5,align:(left,right,right,right,right),inset:5pt,
[Inputs],[Words],[Deletion rank],[Nested],[With products],
[2],[2],[1],[1],[1],
[3],[6],[4],[2],[2],
[4],[24],[15],[6],[9],
[5],[120],[76],[24],[44])
The compiler tries all left-nested orders, then products of two disjoint nested expressions of length at least two. It retains independent rows. At each displayed arity the resulting dimension plus the deletion rank equals the number of words. Every retained expression passes formal deletion. This proves completeness within the specified finite spaces by linear algebra.

#sub[An observable distinction]
The first added product at degree four is $[A,B][C,D]$. Let
$ L=mat(1,1;0,1), quad R=mat(1,0;1,1). $
Set $A=C=L$ and $B=D=R$. The bracket is diagonal with entries one and negative one. Its square is the identity and has trace two. Every nested bracket has trace zero, since the trace of $X Y$ equals the trace of $Y X$. Thus even a single scalar measurement witnesses a missing direction in the nested grammar.

The dimensions of the full spaces are derangement numbers. A direct count follows by imposing the deletions one at a time. On the kernel of the preceding deletions, deleting a fresh letter maps onto the corresponding smaller kernel. Prefixing the fresh letter is a section. Thus each imposed deletion subtracts the previous-stage dimension on one fewer letter. Starting from factorials yields inclusion–exclusion.
#pagebreak()
= 3   Can a correct expression be invisible?
Write $I_k(n)$ for multilinear expressions that vanish on all $n$ by $n$ matrices. In degree four the alternating polynomial
$ s_4 = sum_(sigma in S_4) "sign"(sigma) X_(sigma(1)) X_(sigma(2)) X_(sigma(3)) X_(sigma(4)) $
lies in $P_4$. For each order of the remaining letters, inserting a deleted letter in four possible positions gives alternating signs summing to zero. The Amitsur–Levitzki theorem says it also belongs to $I_4(2)$.

#sub[An exact finite check]
Over our field, enumerate all four-tuples of the four matrix units and read all four output entries. By multilinearity the resulting 1,024 rows span every possible evaluation test. Their rank is 23 in a 24-dimensional space. The program checks that the kernel is precisely the alternating line. This is a statement about all matrices of size two, including those absent from the benchmark.

#sub[One extra reading]
Let $E_(i j)$ be the matrix with a single one at row $i$, column $j$. Assign A, B, C and D in order to
$ E_(1 1), quad E_(1 2), quad E_(2 2), quad E_(2 3). $
Read the entry in row one, column three. Only the displayed order survives. Any premature advance strands a loop. Thus this reading returns the coefficient of ABCD and detects $s_4$ with value one.

#note[The dimension-two deletion test is complete in degree four. It examines products of length three, whose coefficients can be isolated by the first three units above. The dimension-two output test misses one direction. Checking the law and observing its value have different requirements.]

#pagebreak()
= 4   The next degree admits false positives
#sub[Proposition · The first missing tests]
Suppose $I_m(n)$ is the line generated by the alternating standard polynomial $s_m$, with $m$ even. Put $k=m+1$. Let $Q_k$ consist of expressions whose deletions vanish on all size-$n$ matrices. Then
$ Q_k / P_k tilde.eq K^k. $
Here the displayed relation denotes a vector-space isomorphism after ordering the labels. Exactly $k$ additional scalar linear deletion readings on size $m/2+1$ matrices suffice to enforce formal deletion on $Q_k$, and fewer cannot suffice.

*Proof.* Each deletion of $F in Q_k$ is a unique scalar $a_i$ times the alternating polynomial in the remaining variables, taken in label order. The map to the tuple of coefficients has kernel $P_k$. For each $i$ define
$ G_i = X_i s_m (X_1,dots,hat(X_i),dots,X_k), $
where the hat omits a label. Its own deletion gives the alternating generator. All other deletions are zero by cancellation of the even number of insertion signs. These lifts give the coordinate vectors, proving surjectivity. Subtracting $sum_i a_i G_i$ repairs all deletions.

For each slot, substitute the identity there. Supply the remaining labels in order with successive loops and forward steps, ending with a forward step. Read the first-to-last entry. Only the ordered word survives, returning $a_i$. On the span of the lifts, fewer than $k$ scalar linear measurements have a nonzero common kernel. Even adaptive exact tests fail along the all-zero transcript. #end

#note[For size two and degree five the formal target has dimension 44. The apparent target has dimension 49. The program independently checks ranks 71 and 76 before and after repair and verifies that the five readings on the five lifts give the identity matrix.]
#pagebreak()
= 5   How to choose a panel
A probe returns one scalar of an unknown expression. Allow either a deletion followed by an entry reading, or an unrestricted evaluation followed by an entry reading. Let $N=k!$, $r="rank"(D)$ and $h=N-r$. First use $r$ probes to test formal deletion. Then use $h$ more to identify an expression inside the surviving space.

#sub[Construction]
With $floor(k/2)+1$ available rows and columns, the alternating sequence of loops and forward steps isolates any prescribed order by assigning its labels to the sequence. For odd length the last step is a loop. Hence the possible deletion readings include every row of $D$ and unrestricted readings include every coordinate row. Keep an independent set of deletion rows, then extend by coordinate rows until the stacked matrix has full rank.

This panel uses the fewest scalar linear tests for exact identification of an arbitrary coefficient vector. In the first stage fewer than $r$ tests leave a kernel larger than $P_k$. In the second, fewer than $h$ cannot distinguish all survivors. These are rank bounds in the stated observation model.

#sub[What was priced]
The budgets are 15 plus 9 probes in degree four and 76 plus 44 in degree five. All methods receive the same two budgets per arity. We count readings, excluding offline design, matrix arithmetic and elimination. The designed panel uses the known symbolic basis and spends extra planning work. Smaller matrices are a deliberate change of instrument. No claim about time efficiency follows.

We compare the designed panel, shuffled path rows without replacement, random dense inputs, random matrix units, and dense inputs of size two. The first four use size three. Random tests cycle deletion labels, choose an output column and read the first row. The designed panel is deterministic. Its repeated rows in the ledger support pairing only.
#pagebreak()
= 6   Results and checks
Sixteen seed labels per condition. Each entry gives mean rank after deletion, mean combined rank, and the number of complete reconstructions. Rank is measured over the field of 101 elements.

#table(columns:4,align:(left,right,right,right),inset:4.5pt,
[Degree four],[First],[Combined],[Complete],
[Designed],[15],[24],[16/16],
[Shuffled],[13.94],[22.13],[1/16],
[Dense],[15],[24],[16/16],
[Random units],[1.06],[1.50],[0/16],
[Small dense],[14.88],[22.94],[0/16],
[Degree five],[First],[Combined],[Complete],
[Designed],[76],[120],[16/16],
[Shuffled],[72.88],[114.75],[0/16],
[Dense],[76],[120],[16/16],
[Random units],[3.88],[6.94],[0/16],
[Small dense],[71],[91],[0/16])

Random dense probes matched the designed panel throughout. A deterministic construction gives a certificate before observing the results. With a field of this size, random dense tests were a strong practical control. The observed combined rank 91 is a sample value. The proved degree-five deletion ceiling for size two is 71.

#sub[Evidence boundary]
The TypeScript host enumerates terms and computes finite-field ranks. TensorScript replays 56 integer examples. An independent Python audit expands the returned basis, checks deletions over the integers and recomputes ranks modulo 101. Generated Lean proofs establish all 56 individual vanishing statements and the three-term identity over arbitrary unital associative rings. The handwritten module covers binary uniqueness, joint unit shift, Jacobi and the abstract uniqueness of a repair coefficient under a section hypothesis. The experimental ranks, panel optimality and general lifting argument are outside the Lean verification.
#pagebreak()
= 7   Relationship to existing work
The HR program of Simon Colton, Alan Bundy and Toby Walsh already explored automatic concept formation and conjecture generation in pure mathematics. See #link("https://ijcai.org/proceedings/1999/112")[their 1999 paper]. This experiment specializes that ambition to a fixed multilinear grammar, with proof obligations attached to selected outputs.

Products of commutators are classical proper polynomials. Alexey Gordienko and Geoffrey Janssens study the passage between ordinary and proper identities and codimensions in #link("https://arxiv.org/abs/1307.0733")[their work on integer coefficients]. The counts in Section 2 are consistent with that theory. For a related occurrence of derangements in the signed complex of injective words, see #link("https://msp.org/pjm/2004/214-1/pjm-v214-n1-p07-s.pdf")[Phil Hanlon and Patricia Hersh]. Our deletion rows have unsigned entries. Multiplying a full word by its permutation sign converts deletion at a given position into the boundary convention up to a sign depending on the remaining label order and the omitted letter.

For the standard identity, minimal degree, uniqueness qualifications and path arguments see Vesselin Drensky’s #link("https://users.ime.usp.br/~fyyasumura/PISeminars/files/%5B2024-09-06%5D%20Vesselin%20Drensky%20-%20Slides.pdf")[survey of Amitsur–Levitzki]. Section 4 takes the one-dimensional identity space as an explicit hypothesis. The finite calculation establishes it directly for the field and size used here.

#sub[Open question]
For a restricted collection of allowed matrix inputs, which errors admit independent lifts, and what is the minimum cost of observing them if probe prices vary? The rank bound alone does not select a physically available panel.

#link("https://github.com/nemonesciat/TensorScript/tree/8b863d219c8d3e869484dbb7f269cc205e1d512c/tools/relations")[TensorScript laboratory] · #link("https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/notes/relation-discovery")[Ledgers, examples, Lean and source]
