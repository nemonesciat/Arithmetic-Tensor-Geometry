# Why ten occupation states may give only nine phase labels

[Paper XLI](../../notes/visibility/paper-xli-scale.pdf) · [Proof scope](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xli-3/)

With Python 3.10 or later and assertions enabled, run `python scale.py > results.json` in this directory, then `python check.py`. Use UTF-8 for the JSON. Both use the standard library.

Each row fixes D labels and f announced outages. The front lists triples [m, N, weights] for incomparable feasible choices of mode count and occupation. The solo record is [mN, weights, N]. The joint record gives [(m+p)(N+Q), weights, N, p, Q], where p and Q describe a separate reliable pointer. Multiply the square root of a product by twice the square root of ab to recover the equilibrium energy. Ties use the first tuple in Python order.

The search covers D from 2 through 15 without faults and through 9 with one unavailable mode. It suffices to delete exactly f entries since restoring modes cannot hurt. One representative may have a zero weight by translation. More than f+1 copies of a weight cannot help. Subtraction of any surviving weight allows padding shorter paths with zeros. Thus if all residues are reachable, at most D−1 steps suffice by simple paths. For one excitation every residue needs f+1 copies. Dominated pairs cannot improve either product.

The independent check enumerates occupations directly for 211 surviving lists and verifies Fourier overlaps numerically to 1e−12. It also checks all 715 four-mode weight multisets modulo ten without translation pruning. The modular checks are exact. No simulation here tests physical stability or the asymptotic argument.
