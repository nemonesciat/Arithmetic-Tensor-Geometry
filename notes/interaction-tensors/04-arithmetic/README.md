# The Arithmetic of Positive Realization

Interaction Tensors · Study 4 · 28 December 2026 · Draft for review

This is a companion to Admissible Contraction. It has no main ATG paper number. No earlier paper is replaced. Read Positive.pdf for definitions, proofs and the computational record.

## Reproducing the computer-assisted proof

Extract to a fresh writable folder. Use CPython 3.10 or newer with assertions enabled and a Rust compiler on PATH. The proof requires no third-party Python packages. Run the following from the extracted directory, substituting the local Python command as necessary.

    cd proof
    python check_examples.py
    python check_faces.py
    python check_counts.py
    python control.py

Run sequentially. The control and counts programs write temporary files in this folder. The binaries are built locally from the included sources. Rust overflow checks are enabled. The complete computation takes several minutes on the development machine. Compare outputs with examples.log, faces.log and counts.log. The control program should recover both known supports when the candidate universe is restricted to the witness. Its large integers are bit masks.

* check_examples.py verifies 47 positive deterministic weights and a partition of the other 48 into 24 compatible pairs. It checks the probability tables directly.
* check_faces.py and faces.py check the symmetry reductions, all dual inequalities in certs.json and the three homogeneous face enumerations. The certificate key for a tuple refers to its column indices. Each dual vector is stored with a positive integer scale. No solver verdict is trusted.
* check_counts.py compiles loads.rs and search.rs. The former accumulates slope loads with one four-bit field per setting. moments.py enumerates parity-fibre moments, restoring complete tables. The latter Rust kernel does the binary search and attempts only sound equality eliminations on the original real weights. An unresolved branch fails the check. The log totals count terminal supports visited and need not be counts of inequivalent supports.
* control.py exercises the support kernel on known feasible data. It substitutes a separate driver and leaves the arithmetic routines unchanged.

The full check uses real-weight exclusions. Numerical optimization was used to discover candidates. It is unnecessary for replay. There is no claim of Lean verification or independent refereeing.

## Typesetting

The SVG figures are supplied. To regenerate them run python figures.py from the top level. Run python build.py with the Python typst package version 0.15.2 and appropriate system fonts, or compile positive.typ using the Typst CLI. The PDF uses Libertinus Serif, Arial and Consolas. The typesetting environment is independent of proof replay.
