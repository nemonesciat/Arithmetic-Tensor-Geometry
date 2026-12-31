# CXI · The first deletion that reveals a difference

[Paper](../notes/deletion-order/paper-cxi.pdf) · [Proof boundary and tests](../notes/deletion-order/) · [Lean](../lean/ATG/DeletionOrder.lean) · [CX on price curves](Spectral-contact.md)

## Which inputs share an instruction?

[Neo (@amazedsaint)](https://x.com/amazedsaint/status/2138290798735020434) proposed comparing 000111 and 010101 after deleting individual inputs. Both give 18 ordered equal-output pairs including self-pairs. Removing any input leaves 13. Each position belongs to a class of size three. We still cannot tell which positions belong together.

Erase positions one and two together. The first table now has classes of sizes one and three, the second two and two. Their collision counts are 10 and 8. Subtract both single readings from the original and add the double reading. This leaves 2 or 0. Only the ordered pairs between the two positions survive cancellation. Repeating gives the complete partition up to output names.

This is the Hessian of a quadratic collision count in continuous input weights. On the Boolean cube it is a mixed finite difference. CX differentiated placement of a fixed tensor. Here we perturb which inputs participate. The two parameters carry different meanings.

## A hidden interaction

Consider three labels a,b,c. A row with mask M pays one exactly when every deleted label is in M. One table contains masks ∅, ab, ac, bc. Another contains a, b, c, abc.

| Labels deleted | First response | Second response |
|---|---:|---:|
| None | 4 | 4 |
| Any one | 2 | 2 |
| Any two | 1 | 1 |
| All three | 0 | 1 |

There are four rows on each side. Cancelling every proper deletion forces all eight possible intersections with the triple to occur in the signed difference. This explains the exponential cost of hiding a difference to high order. It concerns the number of active rows, even if each row involves many variables.

## Three budgets

- **Order** asks how many inputs must be varied together. With up to s active rows it is at most floor(log₂(2s)), capped by the number of labels.
- **Count** asks how many tests buy an identification. A pairing of 2m inputs needs m(m−1) tests in the worst case with only pair and singleton deletions.
- **Arithmetic** asks which differences survive. Ordered pair counts lose the partition modulo two. Counting unordered distinct pairs restores the mixed coefficient one.

The exact fixed menu proof uses a separate pair of tables for each required probe. Those pairs can lead an adaptive observer down different branches. The minimum total adaptive charge for general label prices is a separate question.
