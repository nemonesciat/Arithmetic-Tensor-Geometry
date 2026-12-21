# Can rounding retain what a contraction forgets?

Run `python exchange.py` with assertions enabled for the 42,240 signed five-axis frames at one fractional bit, error corners, mesh transfers and all 10,000 decimal inputs on the eight-site path. Frame precision limits only the orientation. See [Paper XXXVI](../../notes/visibility/paper-xxxvi-radix.pdf), Theorems 3–7.

Run `python mesh.py` for offline nearest-neighbor permutations and NAND repair, including stored-bit damage and arithmetic error. Run `python radix.py` for rational frame witnesses in bases 2 through 100. Keep assertions enabled. The script checks existence witnesses and strict descent bounds where predicted. The impossibility arguments are in [Paper XXXVI](../../notes/visibility/paper-xxxvi-radix.pdf).

Run `python wire_frame.py` for the sparse orientation compiler. It tests 152 circuit/input cases in both frames using exact integer numerators, then compiles a 1,000-input, 1,000-gate example without enumerating inputs. To use `compile_frame(m, gates)`, number the inputs from zero, then append pairs of earlier vertex indices in gate order. It returns slot pairs for reflections and the last gate’s node index. Each node occupies 48 coordinates.

Run `python local_margin.py` for the represented Rule 110 thresholds on rings of sizes three through eight. It tests 2,016 combinations including the dummy bank and alternating errors strictly below the margin. This tests neither stored-bit faults nor the general PSPACE reduction.

Run `python frame_budget.py` with assertions enabled. Exact integer checks cover all 50,068 tables on two through six labels and the seven-cycle. The four padding entries are computed explicitly. Global capture uses the written norm estimate in Theorem 13.

[Paper XXXV](../../notes/visibility/paper-xxxv-realizations.pdf) · [TeX](../../notes/visibility/paper-xxxv-realizations.tex) · [Lean](../../lean/ATG/RoundedDynamics.lean) · [TensorScript](https://github.com/nemonesciat/TensorScript/wiki/Arithmetic-Realizations) · [Research wiki](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Paper-XXXV-Arithmetic-realizations)

An exact affine step writes into the kernel of its own readout. After two exact steps all inputs agree. Rounding each write near a half-grid center restores a duplicated sign and lets a linear table implement any finite deterministic rule on designated code states. A rational rotation removes the effect. Grid arithmetic is unbounded with exact intermediates and nearest rounding, ties up.

## Revision 3 · Classifying a fixed linear tensor

- [Fixed tensor](fixed_tensor.csv) tests every labeled rule in dimensions 2 through 6 with the same square-zero orthogonal similarity class per dimension. Normalized input and output directions are orthogonal and the singular value is 1/(8p). The proof permits changes of orthogonal frame and grid origin. The program checks the represented matrices by squared inequalities without computing any irrational rotation. It checks the decoded map on the whole binary cube. Trapping from the rest of the grid is a written argument.
- [Sharp cycles](sharp_cycle.csv) checks a separate rational construction attaining period p+1 at rank one. The last columns give the exact margin as numerator and denominator, then the number of distinct projected errors.
- [Coefficient sweep](coefficients.csv) rounds the dense matrix and bias independently, using exact accumulation and nearest rounding with ties upward. Success means every coded output is correct without a tie. No physical hardware, time, or energy measurements are claimed.
- [Lean](../../lean/ATG/RankOneOrder.lean) covers the prefix sum, threshold decoder, iteration and abstract error injectivity.

## Revision 2 · Entire recurrent graph and computation

Run `python entire.py` with assertions enabled. The new controller is a separate construction from the original signed encoder. [ATG.Entire](../../lean/ATG/Entire.lean) proves its one-hot transition, two-step absorption and exclusion of extra Boolean cycles.

- [Entire recurrent sets](entire.csv) compares the eventual image of the full duplicated Boolean cube with that of the prescribed map, rule by rule. 208,660 duplicated starts through five labels. The all_pair_starts column counts additional two-bank input checks through four labels (zero means skipped at five). The grid trapping proof covers arbitrary integer inputs. Additional transients are allowed.
- [Elementary cellular rules](rings.csv) checks every one of the 256 binary radius-one truth tables on all binary ring inputs through length six. Its 32,256 cases compare two rounded ticks with one cellular step including the pattern bank. Finite experiments do not establish infinite-tape universality.
- The scripts use only exact integers. The communication and precision costs of implementing the infinite tape in physical hardware are outside this model.

## Reproduction

Use Python 3.10 or newer from this directory with assertions enabled. No external packages or downloads are needed.

~~~sh
python finite.py
python register.py
python rank_one.py
python coefficients.py
python entire.py
~~~

- [finite.csv](finite.csv) tests all 3,413 labeled self-maps on sets of sizes 1 through 5. For each of the 16,739 coded inputs the program checks the affine and quadratic updates and a pair of positive definite updates. It uses twice-centered grid coordinates and integer numerators. In the quadratic case the zero second numerator remains zero under rescaling. It makes no assertion about arbitrary off-code states.
- [surd.csv](surd.csv) counts fixed points of the one-third contraction centered at √2 − 1 across 2,048 binary grids. Integer square roots avoid floating-point approximations. The third column is one plus the exclusive-or of the two binary digits packed in the second column. Algebraic irrationality and the infinite complexity bound are mathematical inputs to the paper, not finite-test conclusions.
- [graphs.csv](graphs.csv) records 108 functional graphs on binary corners for the two-phase shift register across all nine fractional offsets and both frames. Each entry p:c counts c cycles of least period p in complete passes. The trapping argument in the paper accounts for other integer states. The register is a separate construction from the arbitrary transition table.

Build the formal companion with `lake build ATG.RoundedDynamics` from [lean](../../lean/). The module proves injectivity, the table transition, the square-zero numerator identity, simulation at every time, and a rational fixed-point threshold. TensorScript verifies ten algebraic identities. See the manuscript for written proofs and limits. Ben Krueger directed and curated the investigation. OpenAI Codex developed the experiments, mathematics and selected formalizations.
