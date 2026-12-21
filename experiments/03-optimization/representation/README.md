# When a change of frame changes the winner

[Paper XXXIII](../../../notes/visibility/paper-xxxiii-order.pdf) · [Paper XXXIV](../../../notes/visibility/paper-xxxiv-resolution.pdf) · [Frozen plan](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/663272b/experiments/03-optimization/representation/PLAN.md) · [TensorScript](https://github.com/nemonesciat/TensorScript/wiki/Schedule-Order) · [Lean witness](../../../lean/ATG/Orientation.lean) · [Lean estimates](../../../lean/ATG/Residual.lean)

For two strongly convex quadratics, one grid can make order BC strictly preferable while a reflected representation favors CB. The unrounded problem prefers BC in both frames. The Lean witness uses exact integer scaling. Rotate the lattice along with the problem and the discrepancy disappears.

## Reproduce

From here, with Node 24 and Python 3.10 or newer, no packages or downloads required:

~~~sh
node run.mjs
node run.mjs --memory
python report.py
python check.py
~~~

The first run produces sweep.csv and timing.csv. Time varies. The second produces memory.csv with the exploratory residual-storage sweep and corrected-state bound. The report regenerates four aggregate tables and checks overlap. The check script independently regenerates the first ridge example for all three angles and checks reported counts. The data are synthetic. Bit index k specifies grid spacing 2^-k without overflow, not a total bit budget. Double precision handles intermediate operations.

- [Paired trials](sweep.csv) contain 16 seeds × 2 losses × 5 rates × 3 angles × 13 arithmetic conditions. The 32 candidate IDs alternate each ascending unit stride below 60 with its reverse. A w prefix protects the winning bit mask from numeric conversion. A one means within 1e-12 of the minimum. The scalar, two and full fields are predicted zero-based IDs. Rows are paired, not independent. The frozen shortlist was exploratory in the earlier UCI study.
- [Rate table](model-eta-mode-bits.csv) and [seed breakdown](seed-model-mode-bits.csv) average agreement over 496 pairs (half credit for ties), resolved pair fraction, endpoint drift from binary64, erased proposed moves and hit rates. RMS refers to the initial root mean squared norm of an update. Divide by grid spacing for the dimensionless ratio. The rankings of Paper XXXIII use the unrotated features in all frames because the predictors are orthogonally invariant over the reals.
- [Precision table](mode-bits.csv) reports changes of the winning set, flips between at least two uniquely resolved frames, and strict changes among triples with all three unique. At spacing 1/256 those counts are 117/160, 113/160 and 95/138 respectively. Binary64 showed none. At 1/65536 two of 160 triples still changed. No universal transition or neural performance claim follows.
- [Memory extension](memory.csv) rounds the stored residual at spacings 2^-10, 2^-12 or 2^-16 in addition to the original binary64 feedback arm. The feedback arm in this file also evaluates the new bound. Field cert is the count of pairs whose computed binary64 margin clears a theoretical sufficient bound with a 1e-12 cushion. Only applicable trials have entries in raw files. Empty aggregate contributions sum to zero. These diagnostics require reference trajectories and lack rigorous floating-point enclosures.
- [Timing](timing.csv) gives single calls in milliseconds, in fixed order. Direct includes both scalar and full one-insertion scoring. FFT includes unit-group correlations and two corrections. One 1,200-step trajectory was much cheaper in this two-dimensional setting. Feedback stores one additional vector per trajectory, simulated at different grid spacings with ordinary numbers. The benchmark does not measure packed storage or peak process memory.

The runner checks rotation invariance of binary64 losses, scalar transform agreement, endpoint bounds and every separated comparison. Random rounding uses a shared deterministic stream within each seed. Each label is generated before rotation. Only training objectives are assessed. See the papers for definitions and prior work. Ben Krueger directed and curated the study. OpenAI Codex developed the arguments, code and selected formalizations.
