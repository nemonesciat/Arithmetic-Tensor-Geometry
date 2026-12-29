# What can a language safely forget?

[Paper LXXXV](../notes/evolving-vocabulary/) · [Formal statements](../lean/ATG/EvolvingVocabulary.lean) · [Executable example](https://github.com/nemonesciat/TensorScript/tree/4cb5001ed127aee00788d1600d69f428d3296c91/tools/vocabulary)

Follow the discussion of [operation invention](Operation-invention.md) with two different ways to shrink a library.

**Merge by proof.** At every pair (x,y), a pointwise transformation sees just the current value z. If the probes never supply some z at that cell, a context can change that one output invisibly. Five constant tables are therefore necessary in number and sufficient over five residues for unrestricted contexts. With the twelve specified programs, constant two at just (1,2) and (3,1) identifies the word. Ask which promise makes the difference.

**Retire by prediction.** Keep three active words and archive each used word in expanded form. A retired program remains reproducible. Its absence may make tomorrow’s search fail. Price a prefix by the unresolved weight times the next step cost. This is the bridge from observational equivalence to search order.

**Suggested figure.** Put the twelve two-digit signatures on a five-by-five grid. Highlight three cells as active. Change the highlights when demand changes, leaving the full grid intact. A second panel should give both loss and actual steps. The longest experiment lowered penalized loss while spending slightly more arithmetic after setup.
