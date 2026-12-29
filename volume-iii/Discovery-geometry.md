# How a proof changes the next search

[Paper XC](../notes/discovery-geometry/paper-xc.pdf) · [Evidence](../notes/discovery-geometry/) · [Previous lesson](Lemma-planning.md)

## Draw two graphs on the same page

On the left show the states reached by adding coordinates modulo 11. On the right show the words that can be proposed in three tokens. Add a name A for LLR. On the left a new edge skips intermediate states. On the right the previously inaccessible five-letter proposal LLRRL enters the three-token ball as A R L. The meaning of each primitive operation stays fixed.

## A pair of useless shortcuts for one goal

Draw 64 points on a circle. Start at zero and aim for seven. Initially move one step clockwise. Offer a stride of eight or one step counterclockwise. With either addition alone the shortest path still takes seven moves. With both, go to eight and back to seven. Replace eight by m and 64 by m² to obtain an unbounded saving of m−3.

Now change the question. Across all destinations, do the individual savings add? The stride and the reverse move cover many of the same expensive trips. For m at least eight the sum of their separate savings strictly exceeds their joint saving. Averages hide where the two rules depend on one another.

## Experiment to accompany the illustration

For every pair of short shear rules, compare the individual and joint savings on each goal before summing. All 66 pairs have goals exhibiting strict complementarity and all 66 have negative total interaction. Lean checks one example. The exhaustive table is computational evidence.

Keep three questions distinct. Which words can be proposed? Which paths become short? Which short paths will a budgeted planner find? A practical next step is to rank candidate pairs by the goals on which neither constituent suffices and test that ranking on fresh tasks.
