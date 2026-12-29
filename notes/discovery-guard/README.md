# LXXXVII · Can a compiler improve its own discovery procedure?

[Paper](paper-lxxxvii.pdf) · [Source](paper-lxxxvii.typ) · [TensorScript at the tested revision](https://github.com/nemonesciat/TensorScript/tree/c8d3a997c6fbaf83e181febe7b659c5d0b743a16/tools/discovery) · [General Lean results](../../lean/ATG/DiscoveryGuard.lean) · [Generated proofs](GeneratedBank.lean) · [Volume III](../../volume-iii/Discovery-guard.md)

Review draft. Ben Krueger supplied the research question, direction and linguistic analogy. OpenAI Codex developed the arguments, programs, experiments and exposition. No training.

## Reproduction

Run the pinned laboratory commands with Node 24. The [main experiment](results.csv) contains five arms for 1,024 paired batches. The [follow-up](transfer.csv) compares two fixed checks on 256 other batches. Elapsed microseconds vary. Run python audit.py here for grid, caps, score summaries and paired transfer checks. The Node runner compares the full gain vectors, which are omitted from these compact ledgers. All arms use identical histories and caps. The previous [recursive vocabulary](../recursive-vocabulary/) is the reference procedure.

In the book lean directory run lake build ATG.DiscoveryGuard and then lake env lean ../notes/discovery-guard/GeneratedBank.lean. The example file is the output of the laboratory's --lean command on tools/recursive/example.json. The general proof assumes valid inequalities. Each generated identity is a standalone proof over monoids in that snapshot. No global claim of verified code generation or optimal grammar search.

## Accounting

The work column counts selected search probes and full fallback costs. Add shadow and selection for adaptive calibration. A full reparse pays the number of positions times the enlarged alphabet size. The other columns count candidate cells, full reparses, the four-digit policy by bank size and the ordered expansions. The equality of ordered bindings is checked in the runner. Timings include the common TensorScript score contractions. They omit out-of-band replay. The second study was chosen after seeing the first. Its policy advantage is in counted checks only.
