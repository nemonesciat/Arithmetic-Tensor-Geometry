# Volume II · Annotated research bibliography

*What Survives Transformation?* · Updated 16 December 2026

These notes follow questions beyond the chapters. Each entry identifies the calculation a reader can reproduce, the sources that document its history, and any claims still awaiting review. The chapter references in the PDF remain the starting point for the course.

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
