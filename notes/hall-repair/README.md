# XCV · The price of repairing a Hall obstruction

[Draft](paper-xcv.pdf) · [TeX](paper-xcv.tex) · [Lean](../../lean/ATG/HallRepair.lean) · [Volume III](../../volume-iii/Hall-repair.md) · [LXXI](https://hexagonmath.org/pdf/2612.10966v1)

The rows and columns are the terms of an integral split frame. At the best individual prime scales, some subsets of rows may compete for too few columns. Record the extra exponent needed at each prime to open each edge. An exponent paid once applies to all edges. The least multiplicative repair is D/L.

**Candidate contribution.** Every nonempty upward-closed subset of a finite product of at least two prime chains occurs, even with weights given by differences of column and row valuations and each prime separately calibrated. The number of rows may grow. The draft derives NP-completeness for variable dimensions and prime support. No priority claim.

## Reproduce

Run `python -I check.py` for [the recorded counts](results.json) and `python -I -B cover.py` for 346 budget checks on all 71 nonempty labelled simple graphs on 2–4 vertices. Python 3.10+, standard library. The first test reconstructs actual positive integers, recomputes local heights and uses augmenting paths. It checks 2,995 points over 205 regions, 250 seeded clause cases, 600 feasible instances against permutation enumeration, and the two LXXI targets. The cover test takes the minimum over all distinct graph thresholds and compares with a brute-force minimum vertex cover. The files are small verification programs, not performance benchmarks.

From lean/ run `lake build ATG.HallRepair` with the pinned 4.24.0 dependencies. Within ATG.HallRepair, hall specializes mathlib's Hall theorem, preserve and clauses prove block separation and the clause criterion, strides supplies the spacing inequality, solo and ceiling calibrate one prime, and realize proves equivalence given a cofinal family of forbidden points and separated bases. No proof placeholders. Selection of maximal corners, empty-list and padding cases, the passage to integer tensors via LXXI, the complexity reduction and the entropy interpretation are manuscript arguments.

## Literature boundary

[Hall](https://doi.org/10.1112/jlms/s1-10.37.26) supplies the matching test. [Burkard, Dell'Amico and Martello, chapter 6](https://doi.org/10.1137/1.9781611972238.ch6) discuss bottleneck assignment. [Gorski, Klamroth and Ruzika](https://www.sciencedirect.com/science/article/pii/S0167637712000302) consider multiple bottleneck objectives. [Laskov and Marinov](https://llaskov.github.io/Papers/LaskovMarinov_2023_POSBBAP.pdf) study biobjective assignment. [Monnot](https://doi.org/10.1016/j.ipl.2005.06.009) minimizes the number of labels in a perfect matching. Arbitrary edge labels do not by themselves give a representation by prime valuations. The draft constructs that representation for the feasible region. Review should look especially for equivalent realization theorems in separable multiobjective assignment, intersections of nested-neighborhood graphs and inverse Pareto problems.
