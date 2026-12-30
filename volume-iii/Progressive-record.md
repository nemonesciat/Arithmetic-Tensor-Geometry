# CV · What should a proof retain?

[Paper CV](../notes/progressive-record/paper-cv.pdf) · [Lean](../lean/ATG/ProgressiveRecord.lean) · [Verification and code](../notes/progressive-record/README.md)

## The next question changes the value of the proof

In [CIV](Certificate-lift.md), the observer wanted a primitive after testing exactness. Now the next task is unknown. Suppose a, b and c are hidden bits. A reader pays one per reading from a, b, a+c, b+c. All addition is modulo two. The test asks whether a=b.

| Evidence kept | Further readings for a | Further readings for a+c |
|---|---:|---:|
| a and b | 0 | 1 |
| a+c and b+c | 1 | 0 |
| Only the verdict | 1 | 1 |

Each full file establishes the same verdict at minimum price. For the differential (s,t) ↦ (s,s,t), equality of the first two coordinates is the condition for a primitive. Even after success, the first file alone cannot determine c, and the second cannot separate a from c. Either file needs one more reading for a primitive. Keeping just the verdict costs two more.

## A balance for acquisitions and erasures

Write d(E,T) for the least worst-case cost of fresh readings to answer T given evidence E. Keep the task fixed. A record's value is the cost of starting empty minus the cost with the record. With free computation and an unchanged input, each observation budget divides into the value gained and the amount that did not reduce the remaining price. Erasing evidence can then remove part of the gain.

**Initial value + purchases = final value + spending that did not advance this task + value erased.**

Changing the task changes the ledger. The greatest possible penalty from compressing U to W is exactly d(W,U), provided restoration itself is an allowed future question. This follows by restoring first, with equality when asked for U. For example, forgetting the parity of n bits raises the cost of reading the whole word by one, but the price of answering parity rises by n.

## What to save when memory can shrink

Over a finite field choose a basis of the r-dimensional space of recorded linear forms. For each budget b, count how many independent record directions can be learned by a best fixed set of fresh readings. Call that number d(b). Under uniform input the best success probability with k stored field symbols is q raised to minus max(0,r−k−d(b)), where q is the field size. Even nonlinear memory with adaptive probes obeys this bound. One carefully ordered basis realizes it at every prefix length, with fresh reading sets allowed to change.

For the diagram in Volume III draw nine positions. Row a shades 1,2,3. Row b shades 4,5,7,8. Row c shades 6,7,8,9. Save the evaluations in the order **a+b, c, a**.

| Prefix kept | Read these positions | How to finish |
|---|---|---|
| None | All nine | Evaluate a,b,c |
| a+b | 4 through 9 | Evaluate b,c and recover a |
| a+b, c | 1 through 3 | Evaluate a and recover b |
| All three | None | Recover b from a and a+b |

The second retained bit switches the cheapest readings to a disjoint part of the input. Nested storage can be optimal even when nested rereading cannot.

## Research boundaries

[Wei's generalized Hamming weights](https://doi.org/10.1109/18.133259) give the coordinate prices. [Byrne and Calderini](https://arxiv.org/abs/1506.00785) study coded side information. [Garg et al.](https://arxiv.org/abs/2609.18024) study preprocessing plus probes. [Gerhardy's proof mining case study](https://www.cambridge.org/core/books/abs/logic-colloquium-2007/proof-mining-in-practice/850C51CC6006EA65AEF914AF7266E088) concerns extracting bounds from proofs. CV deals with evidence observed on individual inputs. The distinction matters when moving to formal proof libraries.

The prefix theorem assumes public, precomputed linear forms, free recombination, a fixed reading menu and a single unchanged input. It does not price finding the best readings. A natural next test would charge for changing the reading set after compression and measure whether one order remains optimal.
