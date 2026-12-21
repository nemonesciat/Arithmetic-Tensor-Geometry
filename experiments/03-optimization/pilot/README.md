# Arithmetic and the order of learning

Exploratory ATG pilot. Research direction and curation by Ben Krueger. Experiment design, analysis, code and writing by OpenAI Codex. No external review or novelty claim.

Open report.html for the standalone report. From the extracted directory use Node 24 and Python 3.11+ with no added dependencies.

    node pilot.mjs
    node pilot.mjs --wine
    python report.py

The last command imports analysis.py. The CSV files record individual runs, paired summary statistics, reversal diagnostics, arithmetic clearances and synthetic harmonics. The harmonic calculation is independent of the two real datasets. All run IDs are zero-based. The reference is fresh random reshuffling. Its wins column is zero by definition because a strict comparison with itself is false. Test loss is half squared error summed over three one-hot outputs and averaged over test examples, without weight penalty. No results estimate wall-clock speed.

The .data files are unmodified UCI originals under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Standardization and sampling are performed in memory. Source hashes are checked by the runner.

- R. A. Fisher, [Iris](https://archive.ics.uci.edu/dataset/53/iris), UCI Machine Learning Repository. [Original data](https://archive.ics.uci.edu/ml/machine-learning-databases/iris/iris.data).
- S. Aeberhard and M. Forina, [Wine](https://archive.ics.uci.edu/dataset/109/wine), UCI Machine Learning Repository. [Original data](https://archive.ics.uci.edu/ml/machine-learning-databases/wine/wine.data).

The initial Iris subset used 1, 7 and 73. The 32-stride sweep and Wine replication followed. The low-frequency score is post hoc. During extension to Wine, a hardcoded feature count in test evaluation and a CSV naming error were fixed. All shipped outputs were regenerated with the corrected code. See the report for assumptions and limits.
