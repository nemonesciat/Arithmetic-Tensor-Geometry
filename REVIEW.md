# Editorial and mathematical review · 0.1

## What our opening example establishes

For two real columns the identity on page 7 follows by expanding squares. The determinant bound holds for arbitrary real entries. The prime bound on page 8 needs integer entries and a nonzero determinant. A sign reversal alone does not explain a change of absolute area. Changing one entry can change both alignment and orientation.

Page 11 checks an orthogonal transformation along one index. The sum of squared entries is invariant. Its integrality is insufficient to guarantee that each individual entry is integral. The example makes no assertion about tensor rank, arithmetic tensor inequalities or zeta zeros.

## Review record

- The elementary derivations are included in the text. The numerical checks in tools/check.py are regression tests. They cannot establish a universal theorem.
- Exercise 2 asks about simultaneous divisibility. Its answer uses the fact that distinct primes are coprime. Exercise 3 deliberately drops nonvanishing.
- Page 6 assumes the standard perpendicular direction (−b, a). Ask the first reader whether a drawing of a quarter turn would help.
- The authoring model also performed this first review. Human feedback and independent mathematical review remain open.
- Check the PDF page references after changing headings. Compare the online figure descriptions with the drawings.

## Research reading list for later chapters

These are starting points for subsequent research. Chapter 1 does not depend on them.

- [Arithmetic tensor geometry, December 11 edition](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex). Start with the definitions of wires and shared indices and the hypotheses of the two-error bound.
- [Research release history](https://github.com/openai/math/blob/main/history.md). Check revisions and withdrawals before citing an application.

Before introducing a research claim, record the exact source revision, theorem number, assumptions, proof status, dependencies and what has been checked independently. Distinguish the authors’ claim, any formal statement and the interpretation offered to a learner. Keep heuristics separate from proofs. Recheck current sources at release.

## First reading

1. After page 3, can you reconstruct the two arrows from a matrix?
2. On page 7, can you explain the three colors in the chart without looking back?
3. At the end, what can change even when the total squared size stays fixed?
