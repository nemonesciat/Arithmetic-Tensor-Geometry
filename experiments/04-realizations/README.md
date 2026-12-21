# Can rounding retain what a contraction forgets?

[Paper XXXV](../../notes/visibility/paper-xxxv-realizations.pdf) · [TeX](../../notes/visibility/paper-xxxv-realizations.tex) · [Lean](../../lean/ATG/RoundedDynamics.lean) · [TensorScript](https://github.com/nemonesciat/TensorScript/wiki/Arithmetic-Realizations) · [Research wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XXXV-Arithmetic-realizations)

An exact affine step writes into the kernel of its own readout. After two exact steps all inputs agree. Rounding each write near a half-grid center restores a duplicated sign and lets a linear table implement any finite deterministic rule on designated code states. A rational rotation removes the effect. Grid arithmetic is unbounded with exact intermediates and nearest rounding, ties up.

## Reproduction

Use Python 3.10 or newer from this directory with assertions enabled. No external packages or downloads are needed.

~~~sh
python finite.py
python register.py
~~~

- [finite.csv](finite.csv) tests all 3,413 labeled self-maps on sets of sizes 1 through 5. For each of the 16,739 coded inputs the program checks the affine and quadratic updates and a pair of positive definite updates. It uses twice-centered grid coordinates and integer numerators. In the quadratic case the zero second numerator remains zero under rescaling. It makes no assertion about arbitrary off-code states.
- [surd.csv](surd.csv) counts fixed points of the one-third contraction centered at √2 − 1 across 2,048 binary grids. Integer square roots avoid floating-point approximations. The third column is one plus the exclusive-or of the two binary digits packed in the second column. Algebraic irrationality and the infinite complexity bound are mathematical inputs to the paper, not finite-test conclusions.
- [graphs.csv](graphs.csv) records 108 functional graphs on binary corners for the two-phase shift register across all nine fractional offsets and both frames. Each entry p:c counts c cycles of least period p in complete passes. The trapping argument in the paper accounts for other integer states. The register is a separate construction from the arbitrary transition table.

Build the formal companion with `lake build ATG.RoundedDynamics` from [lean](../../lean/). The module proves injectivity, the table transition, the square-zero numerator identity, simulation at every time, and a rational fixed-point threshold. TensorScript verifies four read/write identities. See the manuscript for written proofs and limits. Ben Krueger directed and curated the investigation. OpenAI Codex developed the experiments, mathematics and selected formalizations.
