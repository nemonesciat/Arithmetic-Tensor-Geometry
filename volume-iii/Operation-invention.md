# A new operation changes the search

After [Derived readings](Recursive-discovery.md) use [Paper LXXXIV-B](../notes/operation-invention/paper-lxxxiv-b.pdf) and its [two-task table](../notes/operation-invention/example.json).

**Two diagrams.** Draw a partition of states by sensor readings. A target is obtainable exactly when each block has one target value. Next draw a computation graph for g=x²+y followed by g². Naming g moves a useful node to the front of the search. The partition stays fixed. Adding a genuinely distinguishing sensor can split it.

**Proof.** Arithmetic preserves equality of the sensor tuple. Conversely the product over coordinates of 1−(sᵢ−aᵢ)⁴ picks out a tuple a over the field of order five. Sum these indicators weighted by the desired values. The proof works on any state set with finitely many sensors. [Lean](../lean/ATG/OperationInvention.lean) checks the criterion.

**Acquisition.** Mark pairs of states that currently agree but have different targets. An extra reading covers exactly those pairs it separates. Minimum additional observations form a minimum cover. Measure that price separately from finding an expression after the observations arrive.

**Experiment.** Each operation pays its expanded arithmetic cost. In the fresh-seed panel the growing library solved 148 versus 26 of 500 chained follow-ups, but 242 versus 303 shallow ones. Growth changed the cost of finding consequences in both directions. The restart policy partly protected the latter at the expense of the former.

**Next investigation.** Can a before-search predictor infer from a new target table whether to consult the library? Charge the predictor. Include a counterexample where a template works only on correlated inputs. Distinguish learning a reusable operation from learning when it applies.
