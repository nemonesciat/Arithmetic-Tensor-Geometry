# CVII · What can an observer safely forget?

[Paper CVII](../notes/online-retention/paper-cvii.pdf) · [Working example](../notes/online-retention/README.md) · [Lean](../lean/ATG/OnlineRetention.lean)

## Keep the relationship

You know two bits, a and b, and have room for one. Tomorrow one of them will be cheap to look up and the other expensive. You don't know which. Keep a+b modulo two. Either cheap answer then recovers both.

There is a precise failure case. Suppose tomorrow's cheap reading could instead be the parity itself. Then any saved bit, even a nonlinear function, makes two of the four states look the same. One of a, b or a+b must also agree on that pair. If that is the cheap reading, the expensive instrument becomes necessary.

For Volume III, draw the four states as a square. Across three panels group by columns, rows and opposite corners. Every pair of states appears in exactly one group together. The three panels show why no one-bit summary separates every future ambiguity.

## Five questions carried forward from [CV](Progressive-record.md)

1. **Cost of changing coordinates.** If each expensive lookup costs M, a cheap one costs one and storing the parity costs c extra, parity beats keeping a raw bit in the two-schedule example when c < M−1. General recombination costs remain open.
2. **A shared mathematical memory.** Fix the state to reconstruct. For q possible price schedules over a field with q elements, one common record can reach the best completion price for each. This is a worst-case guarantee for announced schedules. Some larger families work too.
3. **What to forget.** At each price threshold, remove everything already obtainable from cheap readings. Keep as many independent remaining directions as will fit. The same stored rows must work at every threshold.
4. **Reusing evidence across derivations.** Two proof modules observing the same hidden state can merge their summaries if they use the same menu family. The retained values need not be identical to what a central observer would have kept. The completion price agrees.
5. **Learning over time.** Update the file from its current contents and each new batch. Fixed or decreasing memory works. Enlarging memory later does not automatically restore a lost direction.

## A price formula

Let n be the state dimension, U the span of historical readings, E(t) the span of forms priced at most t, and k the storage limit in field symbols. For integer prices sum, from t = 0 through one below the maximum price, the larger of two deficits.

* n − dim(E(t) + U) counts directions missing even with full history.
* n − dim(E(t)) − k accounts for the memory limit.

This gives the exact minimum worst-case price for full reconstruction. The benchmark knows the eventual schedule and sees the entire past before compression. A streaming observer matches it under the hypotheses above. It need only track the retained readings and public labels. With a single schedule it can select original readings. Two binary schedules may require adding them.

## When the learning objective changes

Divide the input into three blocks of L bits. First observe the two adjacent pair sums of block parities. Then two blocks arrive in full. Ask only to reproduce the observation history. Any deterministic one-bit policy can face a continuation costing at least 3L−2 fresh coordinate readings. A one-bit observer who knows the continuation can finish for 2L. For L = 10 this gives at least 28 versus 20. The difference concerns the goal of replaying a changing record. The full-state guarantee remains intact.

[Bonin and Kung](https://arxiv.org/abs/1210.0626) describe the Higgs lift behind the rank formula. [Tingley](https://doi.org/10.1080/0025570X.1991.11977584) and [Gruica and Ravagnani](https://doi.org/10.1137/21M1428947) give the common-complement background. [Agarwal and colleagues](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/html/AgarwalCormodeHuangPhillipsWeiYi12.html) study mergeable summaries. The paper relates these ideas to the cost of rereading evidence. Applying them to actual proof libraries requires pricing labels, verification, arithmetic and data-dependent choices.
