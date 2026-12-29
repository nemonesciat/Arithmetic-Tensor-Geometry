# XC · How lemmas change the geometry of discovery

[Eight-page review draft](paper-xc.pdf) · [Source](paper-xc.typ) · [TensorScript revision](https://github.com/nemonesciat/TensorScript/tree/143c758bec03d2b97e689f5569cfd74be3fe0207/tools/discoveryGeometry) · [Lean](../../lean/ATG/DiscoveryGeometry.lean) · [Volume III](../../volume-iii/Discovery-geometry.md)

Ben Krueger supplied the question and research direction. OpenAI Codex developed the arguments, formalization, software, experiments and exposition.

## Reproduce

Use the pinned TensorScript revision above and the four Node commands in its README. Copy audit.py next to the four regenerated UTF-8 CSV files. Run `python audit.py` with Python 3. It checks accounting and summarizes results. The generators perform the actual searches. Replay uses the previous synthetic Gram matrix without a model server or training.

* [streams.csv](streams.csv) aggregates each seed and stream. The audit prints completions, mean priced cost per query, all-pairs mean distance, mean count within three moves, recursive entries, retirement events, tasks with no budget, proofs using the second rule, scoring cells, packed tokens with setup and raw tokens. Geometry and fixed tiling are diagnostics of the installed library before retirement. Reference words come from independent forward breadth-first searches after task generation. The selector sees only the eight supplied traces.
* [pairs.csv](pairs.csv) gives four directed distance sums and their interaction for each pair. Positive counts every strict increase in marginal saving. Strict counts the subset with both individual savings zero.
* [transfer.csv](transfer.csv) records fresh-archive discovery, exact target recovery and out-of-sample tilings. The audit prints hits, total packed tokens including setup, total priced spend and evaluated dictionaries.
* [reverse.csv](reverse.csv) gives verified hits and actual checks at three per-query caps. Verification uses exact modular arithmetic.

## What Lean checks

From the pinned Lean project run `lake build ATG.DiscoveryGeometry`. The twoLevels declaration uses [LXXXIX expansion](../../lean/ATG/LemmaPlanning.lean). towerLength and towerAction check recursive composition. localComplement is a kernel computation of four finite radius tests. strideLower, reverseLower, together and aggregateGap check the arithmetic for the cycle. The correspondence of the counting conditions with graph walks, circular summation, finite census and experimental accounts are outside Lean. Priority of the exact separation has not been established.
