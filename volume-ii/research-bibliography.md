# Volume II · Annotated research bibliography

*What Survives Transformation?* · Updated 17 December 2026

These notes connect the chapters to the manuscripts. Each entry identifies the calculation a reader can reproduce, the sources that document its history, and any claims still awaiting review. The chapter references in the PDF remain the starting point for the course.

## Where the book uses the theorems

- **Adelic comparison.** Volume II, pages 657–660, reports Theorem A.1 of *Adelic comparison for tensors and Hodge filtrations* (reference 38 on page 665). The scalar and Smith matrix tests illustrate the statement. The elementary loss estimate on page 656 has its own proof.
- **Planar prices and two errors.** Pages 964–966 invoke the planar measurements of *Arithmetic tensor geometry* (reference 3 on page 973) and derive the allowance for a sum. Page 978 states the two-error bound. Read pages 975–976 first for the split and its precision. The existence and comparison proofs remain in the manuscripts.

For a common example, compare the triangle on page 651 with page 964. Page 973 explains which rules the two accounts share.

## 1. Ten points and a moving lattice

**Start in [Chapter 7](chapters/07-short-arrows.md), “Where the constant is attained.”** Mark ten points anywhere on a sheet of paper. Can we cover every mark with open disks of radius one, keeping the disks disjoint? Several marks may share a disk. Imagine sliding a transparent sheet of disks over the paper without turning it.

### A calculation from the chapter

The two arrows $(1,-1,0)$ and $(1,0,-1)$ in the plane $x+y+z=0$ have length $\sqrt2$ and meet at $60^\circ$. Enlarge the lattice by $\sqrt2$. The shortest distance between centers becomes $2$, just enough for disjoint open unit disks. The area of a fundamental parallelogram doubles from $\sqrt3$ to $2\sqrt3$.

Choose a translation uniformly in that parallelogram. A fixed mark sees every position in a repeating cell equally often. Pieces of a disk crossing a cell edge reappear on the opposite edge, so the covered fraction is

$$
p=\frac{\pi}{2\sqrt3}\approx0.90690.
$$

Let $M$ count the missed marks. Each mark contributes either zero or one. Averaging those contributions separately works even when two marks always move into the gaps together.

| Marks | Average number missed | What the average forces |
| --- | ---: | --- |
| 10 | $10(1-p)\approx0.9310$ | Some shift misses none. |
| 11 | $11(1-p)\approx1.0241$ | Some shift misses at most one. |

Every unsuccessful shift misses at least one mark. Thus the fraction of unsuccessful shifts is at most the average number missed. For ten marks, **at least 6.89% of shifts succeed**, whatever the configuration. For eleven, the estimate leaves open whether any shift succeeds.

**Why changing the lattice alone cannot rescue this estimate.** For any planar lattice packing of open unit disks, both successive minima are at least $2$. Chapter 7 gives $4\leq\lambda_1\lambda_2\leq 2E/\sqrt3$, where $E$ is the cell area. Hence $E\geq2\sqrt3$. The chapter's example already maximizes the covered fraction among lattice packings. A proof for eleven needs more information than this uniform average supplies.

### Sources and attribution

1. **Naoki Inaba (2008).** Yosuke Okayama, Masashi Kiyomi and Ryuhei Uehara credit Inaba with the puzzle and probabilistic solution in [*On covering of any point configuration by disjoint unit disks*](https://cccg.ca/proceedings/2011/papers/paper5.pdf), CCCG 2011, introduction, references 3–4 and Appendix A. The appendix bounds the chance of missing at least one point. The calculation above counts misses to obtain the same bound. The historical attribution comes through this paper. The original Japanese pages remain unchecked.

2. **Greg Aloupis, Robert A. Hearn, Hirokazu Iwasawa and Ryuhei Uehara (2012).** [*Covering Points with Disjoint Unit Disks*](https://mathtube.org/sites/default/files/lecture-notes/e-proceedings.pdf#page=41), CCCG 2012, pp. 41–46. The authors count the smallest possible failing configuration. Their proposed lower bound of 13 in that convention means a guarantee for 12. See the numerical caveat in the next entry before citing this proof.

3. **Shuya Bundo and Takuto Nakai (8 December 2026).** [*Improved Bounds for Two Unit Disk Covering Problems*](https://arxiv.org/abs/2612.13642), arXiv:2612.13642, preprint. For pairwise disjoint open disks, the authors report that every twelve-point set can be covered and that some 43-point set cannot. They flag an incorrect numerical estimate in the earlier twelve-point argument. Their approach uses the positions of a closest pair, nonnegative weights found by linear programming, and integer verification. **Review status** — abstract checked. The numerical objection, proof and computational certificates still need independent review. The paper also studies a separate problem allowing disks to overlap while covering each mark exactly once.

4. **3Blue1Brown, [video exposition](https://www.youtube.com/watch?v=j2OwxOGwadU).** Around 3:45 the translation is specified, around 11:40 the marks become zero-or-one scores, and around 14:10 a small increase in spacing handles closed disks. The presentation counts covered marks. Counting misses makes the threshold of one easier to see.

### Question for further reading

The uniform average gives the same answer for ten marks in a tiny cluster as for ten marks scattered across a continent. Where does the closest pair first enter the weighted proof, and what information does it recover? Trace one case and verify its inequalities before adapting the proof for a workshop.

The 2026 abstract explicitly credits Inaba's argument. The sources reviewed here establish no influence of the preprint on the video or of arithmetic tensor geometry on either work.

## 2. A tensor that every cut misreads

**Start in [Chapter 1](chapters/01-ruler.md), “Two inspectors at the same table,” and in Volume I, pages 59–60.** Three sites sit at the corners of a triangle with unit sides. Each holds a dial with $d$ settings. We compare two tables with three indices.

The first table $Y$ has a 1 exactly when all three dials agree. This is one label shared by three sites. The second table $U$ singles out the first setting. It has a 1 when one dial shows the first setting and the other two agree on any of the remaining $d-1$ settings.

$$
U=\sum_{j=2}^{d}\bigl(e_1\otimes e_j\otimes e_j+e_j\otimes e_1\otimes e_j+e_j\otimes e_j\otimes e_1\bigr).
$$

For $d=2$, exchange the names of the two settings at every site. This gives the three-term table of Volume I, Chapter 28, with rank three and real border rank two.

### A calculation you can reproduce

**Every cut gives the same rank.** Group two sites together and flatten each table into a matrix with $d$ rows. For $Y$ row $j$ has a single 1, in column $(j,j)$. For $U$ the first row has its ones in the columns $(j,j)$ with $j\geq2$, and row $j\geq2$ has ones in columns $(1,j)$ and $(j,1)$. In both tables the rows are nonzero and no two share a column. Both matrices have rank $d$, whichever site stands alone.

**One table needs a shared label. The other needs only wires.** Each of the three sums in $U$ is a wire with $d-1$ settings between two sites, with a fixed vector $e_1$ at the third. So $U$ is a sum of three wire products, each of weighted length $\log_2(d-1)$. In the theory a label shared by all three corners costs half the perimeter per bit, so

$$
w(Y)=\tfrac32\log_2 d .
$$

A sum of $m$ terms on the triangle can cost at most the dearest term plus $\tfrac32\log_2 m$. With $m=3$ the paper obtains

$$
\mathcal P(U)\leq\log_2(d-1)+\tfrac32\log_2 3 .
$$

**When do the two prices separate?** The bound for $U$ falls below the price of $Y$ exactly when $d^3>27(d-1)^2$.

| $d$ | $d^3$ | $27(d-1)^2$ | $\tfrac32\log_2 d$ | Bound for $U$ |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 27 | 108 | 2.377 | 3.377 |
| 24 | 13,824 | 14,283 | 6.877 | 6.901 |
| 25 | 15,625 | 15,552 | 6.966 | 6.962 |
| 100 | 1,000,000 | 264,627 | 9.966 | 9.007 |
| 1000 | $10^9$ | 26,946,027 | 14.949 | 12.342 |

From $d=25$ onward the bound certifies that $U$ is cheaper than $Y$. The gap grows like $\tfrac12\log_2 d$. No amount of local work at the three corners can turn copies of $U$ into as many copies of $Y$, although the matrix ranks across every cut agree. Even a simple count can distinguish the tables. For $d=25$ the two tables have 72 and 25 nonzero entries respectively.

For small $d$ the table settles nothing. The estimate for the sum has spent $\tfrac32\log_2 3\approx2.377$ bits on the choice among three terms. This is a limit of the estimate. It makes no claim that $U$ costs more than $Y$ there.

### What is proved where

- The cut ranks and the three-wire description are elementary. Check them by hand for $d=3$, where $U$ has six nonzero entries.
- The existence of a cost that cannot increase under local maps, adds over independent labels and charges half the perimeter for a three-way label is the theorem of [Euclidean geometry in the asymptotic spectrum of tensors](https://github.com/openai/math/tree/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026) (24 November 2026). Volume I, page 59 proves the half-perimeter bound for one exact network by cut tests. The general statement is quoted.
- The comparison of $U$ with $Y$ is in the introduction to [Arithmetic tensor geometry](https://github.com/openai/math/tree/main/preprints/Arithmetic-tensor-geometry-December-11-2026) (11 December 2026). The paper identifies $U$ for $d\geq3$ with the little Coppersmith–Winograd tensor.

### Questions for a workshop

1. Write out both flattenings for $d=3$ and circle the columns each row uses.
2. On a triangle with sides 3, 4 and 5 a shared label costs 6 per bit. Place the three wires of $U$ on the sides and redo the comparison. Which side should carry the most settings if the three wires may have different sizes?
3. The estimate for a sum charges $\Delta(S)\log_2 m$ for $m$ terms. Why must some charge of this kind appear? Think of $Y$ itself as a sum of $d$ tables with a single 1.

## 3. Why a triangle gives two and a tripod gives nine fourths

**Start in Volume I, Chapter 7, “Where nine fourths enters,” page 105.** The matrix multiplication table for side $n$ has three indices $i,j,k$. Each is shared by exactly two of the three sites. A recipe with $r$ products rebuilds the same table from a single label with $r$ values seen by all three sites.

### A calculation you can reproduce

Give every pair of sites a wire price per bit, and call it their distance. Let $D$ be the price per bit of a label shared by all three. Local maps cannot raise a price, so

$$
(\text{sum of the three distances})\,\log_2 n\leq D\,\log_2 r .
$$

The number of products is therefore at least $n$ raised to the perimeter divided by $D$.

| Geometry | Distances | Perimeter | Three-way price $D$ | Exponent bound |
| --- | --- | ---: | ---: | ---: |
| Euclidean triangle | any | $P$ | $P/2$ | 2 |
| Tripod with unit arms | 2, 2, 2 | 6 | 8/3 | 9/4 |

In a Euclidean plane the three-way price is half the perimeter, whatever the triangle. The ratio is always 2. This is the bound obtained by counting the entries of the answer. Euclidean prices alone cannot see past it.

The second row places the three sites at the tips of a tripod, three unit arms meeting at a point. Every pair of tips is 2 apart along the arms. With a three-way price of $8/3$ the ratio is $6\div\tfrac83=\tfrac94$.

### What is proved where

- The inequality and the two rows of arithmetic are the opening of section 1.3 of [The matrix multiplication exponent is nine fourths](https://github.com/openai/math/tree/main/preprints/The-matrix-multiplication-exponent-is-nine-fourths-November-24-2026) (24 November 2026).
- That such a tripod of prices exists, with that three-way price, is the substance of the paper. The arithmetic above shows where the number 9/4 comes from. It is no proof of the lower bound.
- The paper credits the upper bound of 9/4 to an earlier OpenAI manuscript over the complex numbers and to Amanov, van den Berg and Zuiddam over every field. It lists a tensor-value proof and explicit algorithms by Shpilka as further routes.
- Its convention allows division gates, and it shows an exact bilinear recipe at side $n$ needs at least $\lceil n^{9/4}\rceil$ products. At side 4 this estimate gives a lower bound of 23. The independent finite bound on page 869 of Volume I gives 31. Neither count asserts that the bound is attainable.

### Question for further reading

Volume I, page 59 found the half-perimeter by weighting three cut tests. Which step of that argument uses a flat triangle? What would have to change for a three-way label to cost less than half the perimeter?

## 4. Where the theory goes next

These manuscripts in the [OpenAI mathematics repository](https://github.com/openai/math) develop or apply arithmetic tensor geometry. The summaries follow the abstracts and the repository's [release history](https://github.com/openai/math/blob/main/history.md). **Review status** — abstracts and introductions read. No proof has been checked for this bibliography. The repository describes its results as being at different stages of verification.

| Date | Manuscript | What a reader of this course can look for |
| --- | --- | --- |
| 24 Nov 2026 | Euclidean geometry in the asymptotic spectrum of tensors | The costs used throughout. A shared bit costs the mean width of the convex hull of its sites. |
| 11 Dec 2026 | Arithmetic tensor geometry | The two-error bound of Volume I, pages 59–60, and the trace argument that carries it between places. |
| 14 Dec 2026 | Simultaneous adelic comparison and arithmetic tensor geometry | One geometric functional and one probability law per prime, compared with the Frobenius norm at infinity. Read after Chapter 4's product formula. |
| 14 Dec 2026 | Absolute spectral height inequalities on the projective line | How closely algebraic points can approach rational targets at several finite places. Read after Chapter 5, which builds the height of a point on the projective line. |
| 14 Dec 2026 | Beal’s conjecture and primes of order three | An application of the height inequalities to sums of perfect powers. |
| 14 Dec 2026 | The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions | A product formula for measurements on frequency intervals gives a height bound. Two cases are finished by a computer search over pairs of lattices. Chapters 7 and 9 introduce short vectors in a lattice. |

Chapter 5 ends with two uses of the product formula on the projective line. The fourth manuscript is the natural next reading from there.

## Universal asymptotic rank

[Alman, Michałek and Vassilevska Williams](https://hexagonmath.org/pdf/2611.01211v1) establish the matching lower bound. [Alman, Conner, Michałek and Vassilevska Williams](https://hexagonmath.org/pdf/2612.05793v1) give the sharp upper bound and rectangular formula. [Chapter 11 supplement](chapters/11a-universal-rank.md) · [Further reading](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/From-independent-copies-to-observable-histories)
