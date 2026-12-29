# Volume III · What a shared clock reveals

[Previous lesson](Observation-degrees.md) · [Paper LXXVIII](../notes/joint-observation/paper-lxxviii.pdf) · [Proof ledger](../notes/joint-observation/README.md)

## Begin with a false inference

If Alice sees 0110 somewhere and Bob sees 0110 somewhere, must they see it together? Draw the two rows below and slide a four-tick window.

    A    011000011000
    B    000011011000

The first separate occurrences start at ticks 0 and 3. The first common start is tick 6. Denote the sets of start times by H. The individual catalogues test whether each H is nonempty. Synchronization tests whether two H sets intersect. The input is a proposed word of arbitrary length. Each specified tick remains computable.

## An explicit two-lamp construction

For the pair alone, allow arbitrary solo words with the other lamp dark. For each program n, simulate it on empty input. If it halts, schedule a simultaneous run of 2n+2 ones. Repeat every admitted packet arbitrarily late with at least 2^j dark ticks before event j. Use additional simultaneous runs of all odd lengths at least three for truncation. The framed joint pulse for n occurs exactly if the program halts. In particular a run of eight between simultaneous zeros tests program 3. This illustrative width convention differs from the general tagged encoding.

Why can the scheduler do this without solving the halting problem? It only reacts to positive evidence. Every separate binary word occurs. The joint question can still be undecidable. Finite synchronized records do not decide nonoccurrence.

## Two budgets

The count of impossible pairings at length L is the product of the two marginal counts minus the joint count. With both marginal catalogues, computing this deficit is equivalent to deciding the joint language. Equivalently, can those catalogues bound the latest first appearance of any occurring length-L joint word? The number missing can be enormous but easy to calculate. Two copies of the same full-language word exclude 4^L − 2^L pairs by a simple equality test.

## Connect the chapters

LXXVI-B spaces individual pulses so joint degree equals the join of the separate degrees. LXXVIII uses the same quiet intervals but permits a shared pulse. All finite monotone degree profiles with decidable singletons can occur on different blocks of one array. This is an existence theorem with a programmed scheduler. The smaller-alphabet question remains open. The affine obstruction concerns prime fields, fixed local sensors and a finite disturbance of a constant background. A finite-dimensional orbit observed only modulo one fixed integer eventually cycles.
