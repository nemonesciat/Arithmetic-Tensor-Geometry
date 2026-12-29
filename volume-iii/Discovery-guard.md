# When can a discovery procedure skip a search?

[Paper LXXXVII](../notes/discovery-guard/) · [General Lean results](../lean/ATG/DiscoveryGuard.lean) · [Generated proofs](../notes/discovery-guard/GeneratedBank.lean) · [Compiler](https://github.com/nemonesciat/TensorScript/tree/c8d3a997c6fbaf83e181febe7b659c5d0b743a16/tools/discovery)

After [recursive vocabulary](Recursive-vocabulary.md), draw LLL as four vertices with unit edges for L and two-step edges of cost one for LL. The parse L followed by LL already costs two. It contains no adjacent LL followed by L. Yet their concatenation covers the entire word. A single chosen parse can miss a good proposal.

Mark the old suffix distances 2, 1, 1, 0. The new edge from the first to the last vertex crosses two units of old potential at price one. Disjoint edges of this kind bound the total possible saving. If actual merges reach that bound, stop searching.

Next show two ways a dictionary changes. Adding a fresh name for LR preserves prior expansions. Rebinding the same name to RL changes its action even though determinant and trace agree for the two shears. Preserve the dictionary with the proof. A new meaning needs a separate specification.

Close with the negative control. Choosing checks from experience saved 42.81% of measured search work relative to exhaustive evaluation. One fixed check saved 55.89%. The policy's first-stage choice suggested a lemma about redundant liveness tests. This was a mathematical interpretation after inspecting the runs.
