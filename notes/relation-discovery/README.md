# LXXXVIII · What can a compiler learn from relationships between operations?

[Review draft](paper-lxxxviii.pdf) · [Source](paper-lxxxviii.typ) · [Tested TensorScript revision](https://github.com/nemonesciat/TensorScript/tree/8b863d219c8d3e869484dbb7f269cc205e1d512c/tools/relations) · [Volume III](../../volume-iii/Relation-discovery.md)

Ben Krueger supplied the research question and direction. OpenAI Codex developed the arguments, experiments, software and exposition. The commutator, Jacobi, proper polynomial theory and the standard matrix identity are established mathematics.

## Run and audit

Follow the pinned laboratory instructions using Node 24. The [worked example](interaction.tsr) evaluates a product of two brackets whose trace distinguishes it from every nested bracket. The [generated concepts](concepts.jsonl) give the independent terms in the order chosen and a ternary relation. In each term join=true means ordered product, while false applies the inferred signed binary rule.

Run python audit.py here with Python 3.9+ to check the bases by independent integer expansion and modular elimination and summarize [the paired ledger](paired.csv). The output columns are arity, policy, mean deletion rank, mean stacked rank and counts reaching each target. The design is deterministic. Each arity uses matched budgets of scalar readings. Precomputation, arithmetic and time are outside that budget. The Node --concepts command additionally checks the complete small-matrix rank and the five repair probes.

## Proof status

From the book lean directory run lake build ATG.RelationDiscovery and lake env lean ../notes/relation-discovery/GeneratedLaws.lean. The [handwritten module](../../lean/ATG/RelationDiscovery.lean) checks binary uniqueness, shift, Jacobi and abstract repair uniqueness. The [generated file](GeneratedLaws.lean) checks identity insertion for every retained expression and a three-term relation over arbitrary rings. The finite ranks are computational results. The general repair and observation arguments are given in the draft.

During development the dependency extractor initially computed a kernel in word coordinates. It was corrected to find dependencies among the proposed expressions by transposing the coefficient matrix. The tests check every ternary dependence. The published signed relation also passes independent integer expansion and Lean.
