# Prediction and the cost of internal updates

[Paper XXXVII](../../notes/visibility/paper-xxxvii-prediction.pdf) · [Interactive sweep](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/applied/xxxvii-4/) · [Lean scope](../../lean/ATG/Predictive.lean)

Run `python predict.py > rerun.json` from here with Python 3.13 and assertions enabled. No packages, training downloads or network calls are needed. The archived run used CPython 3.13.5. Minor floating-point differences are possible across platforms.

- `exact` enumerates unlabelled partitions. Its two stable counts require translations and then translations plus shifts. Each budget in `min_errors_of_24` is a **label count**. Columns give best error counts for snapshots, translations and translations with shifts.
- `trials` separates widths. Each `by_seed[seed][step]` gives angle in degrees, distinct sign records, oracle correct answers out of 24, compensated linear correct answers out of 24, and optimal update errors out of 192 state/action pairs. These latter counts use all 24 affine actions. CKA and score summaries are minimum, mean and maximum. The oracle assigns the best answer to every cell using the entire population.
- Hidden width and stored bits increase together. Only the first two axes rotate. Four even-parity inputs suffice to identify the linear function. The other four are antipodes, so this tests representation freedom and quantization, not learning unseen concepts. The predictor reads three successive cyclic positions from the initial signs. No network is trained to update a compressed record.

The finite sweep checks the proposed orbit bound on this cube. Its general justification is the paired-mask proof in the paper.
