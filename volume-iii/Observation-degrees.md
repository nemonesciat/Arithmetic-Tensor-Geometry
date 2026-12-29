# Volume III teaching note

## One orbit and many observation degrees

**Volume III placement.** Follow the chapter on finite observational quotients with this example, then turn to the cost of limits. Paper LXXVI-B is a companion label. LXXVI remains the joint-conjugacy paper.

Start with three questions about a fixed binary sensor on an unbounded integer line.

1. Is the lamp lit at time t? Simulate its finite backward light cone.
2. Will a specified finite recording ever occur? Positive instances have finite witnesses. A negative instance may require an unbounded search.
3. How many different recordings of length L occur? An exact answer is as powerful as the language. Scan the orbit until that many distinct windows have appeared. Conversely query all words of that length.

**Blackboard example.** Allow odd pulses of lengths 3, 5, 7, … and an even pulse of length 2(n+1)² for each enumerated n. A recording of eight ones between zeros witnesses 1. A string of eight ones alone proves nothing about 1 because a longer background pulse contains it. To stop the gaps from leaking more information, serialize emissions globally and require at least 2^j quiet ticks before event j. A length-L window with two pulses must catch an early event. Simulate through the first L events plus L ticks.

**What to draw.** Use a time axis with two readout tracks. Shade the full eight-tick pulse and an eight-tick crop of a longer pulse differently. Then draw the same fixed-length viewing window sliding toward later events. It eventually sees at most one pulse.

**Five conclusions.** The spectrum of these site languages contains all computably enumerable degrees and hence has no least nonzero member by Sacks density. Moving the sensor can give strict descent even with effective pointwise convergence to a decidable language. Keeping the old sensor as well gives a finite join here. The common leading count L²/4 at one site conceals the exact degree. A quotient recording only occurrence has two classes although assigning a class can be undecidable.

**Caution.** Along the descending sites a common noncomputable column moves to new addresses. Any fixed question eventually stabilizes, but the questions needed to recover that column change with the site. The pointwise limit need not be a lower bound of maximum degree. Uezato varies automaton resources inside the definition of the selected word. His reverse reducibility question remains separate.

[Draft](../notes/observer-degrees/paper-lxxvi-b.pdf) · [Proof scope](../notes/observer-degrees/README.md) · [Uezato, Theorems 1–2](https://hexagonmath.org/pdf/2612.07767v1)
