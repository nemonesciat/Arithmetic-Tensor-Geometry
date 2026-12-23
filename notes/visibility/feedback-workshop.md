# Memory and the price of feedback

Can a learner with a slow return channel compensate by remembering the corrections it still owes? Before changing the network, try changing the deadline.

[Volume III reading map](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/research/volume-iii/) · [Deadline games](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/library/l/) · [Feedback experiments](https://nemonesciat.github.io/Arithmetic-Tensor-Geometry/library/li/)

## A calculation with four messages

Suppose four requested updates each add a quarter. The channel sends integers, rounded to nearest with ties to even. Start at zero and add the unsent remainder to the next request.

| Step | Request plus remainder | Sent | Remainder | Target so far | Delivered so far |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1/4 | 0 | 1/4 | 1/4 | 0 |
| 2 | 1/2 | 0 | 1/2 | 1/2 | 0 |
| 3 | 3/4 | 1 | −1/4 | 3/4 | 1 |
| 4 | 0 | 0 | 0 | 1 | 1 |

The final total is exact. Every earlier total misses its deadline, by as much as half a unit. Rounding the stored remainder to integers resets it to zero at every step. Then all four messages are zero. On this particular stream four distinct remainder values suffice for exact storage in a fixed two-bit code. That count excludes the codebook and says nothing about a minimum for other algorithms.

## Where did the missing unit go?

Write $d_t$ for the requested correction, $u_t$ for the decoded message and $e_t$ for the stored remainder before step $t$. Let $Q$ include all storage rounding, clipping or decay. With steps numbered from zero, define

$$
r_t=e_t+d_t-u_t,\qquad e_{t+1}=Q(r_t),\qquad \ell_t=r_t-e_{t+1}.
$$

Rearrange and sum the one-step equality. The intermediate stored values cancel.

$$
\sum_{t=0}^{T-1}(d_t-u_t)=e_T-e_0+\sum_{t=0}^{T-1}\ell_t.
$$

For exact storage this is the residual identity in Paper LI. Integer storage in the exercise loses a quarter at each step, so a zero final remainder hides a full unit of discarded updates. With a norm, the discrepancy is at most the norm of the remainder change plus the sum of the norms of all storage losses. Signed losses can cancel. Neither the bound nor the equality assigns a price in bits to the losses.

**Why the deadline matters.** In the four-leaf star of Paper L the largest isolated demand is four bits. Satisfying all four deadlines costs eight because the early answers must arrive before the free disclosures. A late correction cannot fix an answer already due. The star is an exact disclosure game. The learner instead tolerates some error and can overshoot. These are different tasks even with the same ledger.

## What to measure next

The pilot reversed the relative cost of two routes through a fixed network. With residual memory, message traffic still favored the cheaper route while the mean accuracy gap between using the cheaper half alone and the dearer half alone fell from 26.44 to 0.64 percentage points. Removing a bank tests whether its counterpart can predict alone. A small gap could also mean both perform poorly, so report both accuracies and the intact model.

1. **Replay first.** Use the same requested updates, initial weights, route prices, per-step bit-hop allowance and decoder. Compare a memoryless sender, the pilot's full-precision buffer and finite buffers. Specify the code, range, tie rule and overflow treatment. Include indices, headers and scales in transmitted cost. Record peak local bits separately, including any stored scales.
2. **Move the deadline.** Measure final and maximum prefix discrepancy on each paired run, discarded corrections and clipping frequency. Sweep precision at fixed range before changing range or retention. Report achieved traffic as well as the allowance. Never exchange a bit of storage for a bit-hop without declaring a conversion price.
3. **Close the loop.** Repeat training with matched minibatches and initializations. Gradients can now diverge. Report paired differences and uncertainty for intact and ablated accuracy alongside traffic and weight shares. Hold topology fixed before allowing a paid change of connections.

A useful counterexample would be a buffer that improves terminal agreement on replay while worsening early errors or downstream prediction. If finite buffers match the full buffer at every tested deadline, the experiment gives an upper bound on sufficient storage for those streams. It does not establish a sharp threshold.

## Evidence and scope

[Protocol](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/feedback_protocol.md) · [Replay code](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/feedback_routing.py) · [Bank removal](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/feedback_ablation.py)

The calculation is a teaching example and the sweep is a proposal. The published pilot uses one dataset, twelve paired seeds and a fixed architecture. Its route asymmetry does not demonstrate the emergence of a topology. The separate question of assembling infinitely many compatible choices belongs to the foundations track in Paper L.
