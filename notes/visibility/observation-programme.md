# What can an observer build from inside a system?

Start with the [two printing devices](paper-xxxii-arithmetic.pdf). They agree on every one- and two-symbol observation. Three consecutive ones give an observer with exact comparison access to a number that no amount of restarting after two symbols could supply.

## Six questions in reading order

| Draft | What the observer can do | What follows | Lean source |
|---|---|---|---|
| [XXVII](paper-xxvii-observation.pdf) | Apply allowed continuations and read an invariant | Histories with the same future answers define a minimum observation space. | [ObservationCore](../../lean/ATG/ObservationCore.lean) |
| [XXVIII](paper-xxviii-geometry.pdf) | Compare probes with or without their addresses | The information retained about distances and partitions depends on alignment. | [ObservationDistance](../../lean/ATG/ObservationDistance.lean) |
| [XXIX](paper-xxix-dimension.pdf) | Update bounded memory, sometimes reversibly | Learning dimension can require retaining information about the path. | [InternalDimension](../../lean/ATG/InternalDimension.lean) |
| [XXX](paper-xxx-exchange.pdf) | Count the overlap and exchange of finite instruments | Balance conditions constrain dimensions compatible with a specified instrument. | [DimensionExchange](../../lean/ATG/DimensionExchange.lean) |
| [XXXI](paper-xxxi-reconstruction.pdf) | Follow tagged returns and use their probabilities | Tags reveal graph structure. Cycle probabilities constrain the uniform input budget. | [ExchangeReconstruction](../../lean/ATG/ExchangeReconstruction.lean) |
| [XXXII](paper-xxxii-arithmetic.pdf) | Restart independently and compare success probabilities exactly | Signed experiments construct the visible field. Positive minimal models can hide more arithmetic. | [ConstructedArithmetic](../../lean/ATG/ConstructedArithmetic.lean) |

Each row changes the experiment. A conclusion in one row does not automatically supply the assumptions in the next. The links identify companion lemmas. See the [statement catalogue](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Theorem-catalogue) for proof coverage.

## Four questions to carry forward

1. **Arithmetic.** Which operations can replace the exact comparison in XXXII? Distinguish constructing a code, comparing two codes and deciding whether one generates a field extension.
2. **Locality.** A short suffix can distinguish predictions. Which interventions would also distinguish the hidden states that produced them?
3. **Scale.** At rank two the last new parameter can enter at depth three. Compare uninterrupted depth with sample size when the change is arbitrarily small. Start with the parity event on page 6.
4. **Invisible information.** Determine what remains of the hidden coefficient fields if an observer can prepare selected initial states. A similarity preserving one distribution may fail to preserve a family of preparations.

For review, start with the triangular moment calculation on page 5 and the recovery of the basis change on page 7. Run `python constructed_arithmetic.py` here to check small rational examples. The draft makes no inference about physical spacetime or the origin of transcendence from rational data.

[All manuscripts](../ternary-growth/README.md#standalone-manuscripts-for-review) · [Research notes](README.md) · [Volume III outline](../../volume-iii/README.md)
