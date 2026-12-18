# Interlude

## A right angle in the printer

Four labels arrive with frequencies

> p = (3,1,2,2)/8.

A printer has two drawers. The first holds labels one and two. The second holds three and four. Within either drawer the printer insists on equal allowances. We may choose how much room to give each drawer.

![The demand puts half in each drawer. The first drawer has unequal demand inside it.](figures/drawers68.svg)

Start with q = (1,1,3,3)/8. Slide the partition until each drawer gets half. Call the new list m. Every entry is now 1/4.

The adjustment corrects the drawer totals perfectly. It cannot remove the disagreement between three and one. Is the bill for those two errors exactly the sum of their separate bills?

## Pull out the common ratio

In each term of K(p,q) split the logarithm by passing through m.

> log(p_i/q_i) = log(p_i/m_i) + log(m_i/q_i).

The first part gives K(p,m). In the second the ratio is constant inside each drawer. It equals two in the first and two thirds in the second. Only the total weight on each drawer matters. But p and m have the same drawer totals. Replace the weights p by m in this second part.

> K(p,q) = K(p,m) + K(m,q).

![In natural units, rounded at the end.](figures/ledger0x2.svg)

| Disagreement | Cost |
| --- | --- |
| Inside the drawers | 0.065406 |
| Between drawers | 0.143841 |
| Total | 0.209247 |

The same proof works for any partition into nonempty drawers and any fixed positive proportions inside each drawer. Give m the observed totals and the prescribed proportions. Every competing q with those proportions pays the extra K(m,q).

We have found the best printer and the exact penalty for leaving it, as on [page 1237 (Chapter 62)](62-noise.md) when we added a perpendicular arrow.

## How much of a right angle?

Exchange the order in the two slots of K. The ratio inside the logarithm reverses easily enough. The weights outside it change as well. The argument about equal totals no longer applies in the same way.

Try a small change instead. Start with equal halves. Move a fraction t of the whole allowance from one side to the other, with |t| less than a half. Keep the demand still.

> K = −log(1 − 4t²)/2.

![At small displacements the logarithmic cost follows the parabola twice the square of the displacement.](figures/bend68.svg)

Divide by t² and let t tend to zero. The answer is two since −log(1 − x)/x tends to one. Close to agreement the cost begins with a square. Farther away the parabola stays finite at a half while the logarithmic charge escapes to infinity.

### Notes and sources    /    Classical

The drawer calculation is the finite partition form of the chain rule for relative entropy. The exact addition on [page 1329 (interlude after Chapter 68)](68b-right.md) depends on the intermediate choice m. We have neither symmetry nor a Euclidean distance on the whole set of printers.

In our next experiment the perpendicular is once more an actual subspace. It will take the place of a player.
