# How long must we listen?

## Two neighboring clocks

Start lamps at 100 and 101 pointing together. Give each a unit reading. Close your eyes for one unit of time. Their relative angle has changed by log(101/100), less than one hundredth of a radian.

![The slow beat for 100 and 101 compared with the faster beat for 1 and 2.](figures/beat93.svg)

The squared magnitude at time t is 2 + 2 cos(t log(101/100)). Its long mean is two. An early reading near four is a faithful measurement of something else. It measures the agreement that still persists.

How much time buys us a specified accuracy for a whole board?

## Measure separation in places

Suppose a finite polynomial B uses addresses 1 through M, with zeros allowed. Write b(j) for its scores and S for the sum of their squared magnitudes.

For j < k the angle per unit time separating their hands is the area under 1/x between them. Throughout this interval 1/x is at least 1/M. Hence

> log(k/j) ≥ (k − j)/M.

Averaging their rotating cross term gives at most 2M divided by T(k − j) in magnitude before multiplying by the scores. Its conjugate costs as much again.

Pay for the pairs in order of their distance h = k − j. A pair ten places apart now costs a tenth of our allowance for neighbors.

## A bill for each distance

At distance h the sum of products of magnitudes is at most S. Indeed, twice each product is at most the sum of its two squares. A score occurs at most twice for one distance, once at each end.

### Result 93.1    The cost of a finite listening time

Let H_j be the sum of reciprocals through j, with H₀ = 0. Write V for the observed mean of |B|² from zero to T. Adding the allowances gives

> |V − S| ≤ (4M H_(M−1)/T) S.

The bound remains true if we begin at another time. That merely turns each score before we begin, preserving its magnitude.

We have paid for every possible disagreement as if it acted against us. The estimate is sufficient. It makes no claim to tell the earliest safe moment for a particular song.

![For two equal unit lamps the second mean approaches two in waves.](figures/wait93.svg)

## How many turns count as a long wait?

Let two unit lamps differ in angular speed by δ > 0. The square of their sum in magnitude is 2 + 2 cos(δt) when they start together. Its mean from zero to T is

> 2 + 2 sin(δT)/(δT).

Take δ = log(101/100). The close pair on our first page takes about 631 time units for one extra turn. Suppose the observer has only a hundred.

![The observed mean oscillates around two as the slower beat unfolds.](figures/trial1593.svg)

| T | 10 | 100 | 300 | 600 |
| --- | --- | --- | --- | --- |
| δT | 0.100 | 0.995 | 2.985 | 5.970 |
| Mean | 3.997 | 3.686 | 2.104 | 1.897 |

At three hundred the answer looks remarkably good. Stop instead when δT = 3π/2 and the mean has fallen to 2 − 4/(3π). A near hit at one stopping time gave us no promise about the next one.

For a guarantee within one tenth at every later time it suffices that δT ≥ 20. We bought this certainty by throwing away the phase and keeping the bound one on the sine. Now imagine paying for every pair of drawers this way. The harmonic sum measures the expense of that decision.

## Let the shelf grow

Use B = D² with D supported through N. The product shelf ends at M = N². Our relative error in the fourth mean is at most

> 4N²(1 + 2 log N)/T.

Taking T = N³ makes this tend to zero. With all scores one we now know that even on these finite intervals the fourth mean has order N² log N for large N.

Try T = N instead. The bound becomes useless. And something does go wrong. For 0 ≤ t ≤ 1/log N, all N hands have moved by at most one radian. Each real part is at least cos 1, greater than one half. Can that small beginning outweigh our entire long-time prediction?

## The opening chord

On that first interval the fourth power is at least N⁴/16. Divide its area by the full listening time T = N, taking N at least two.

> observed fourth mean ≥ N³/(16 log N).

Against a long mean at most N²(1 + 2 log N), the ratio grows without bound. We may listen longer and longer and get progressively worse relative agreement if we keep adding lamps at this speed.

The unequal terms eventually cancel for every fixed shelf. Their combined effect near zero cannot be dropped uniformly over these growing shelves. This is the same danger that a moving spike presented in Volume I, Chapter 26.

## Workshop

### 1    One period

Give a positive time that makes the two-lamp mean at 100 and 101 exact.

### 2    The other inequality

Bound log(k/j) from above by an expression using k − j and j.

### 3    Only one lamp

What happens to the estimate for M = 1?

### 4    An allowance

For a second mean with M = 3, find a sufficient T for one percent relative accuracy.

## Workshop    /    A longer look

### 5    A different starting time

Write out the scores after the clock starts at u. Why does the argument for the opening chord require more care after this change?

### 6    A faster shelf

With all scores one take T = N^(3/2). Prove the observed fourth mean divided by the long mean still tends to infinity.

### 7    No solution printed    /    An unpaid logarithm

Locate the step where our upper bound paid for the harmonic sum. Try to keep the signs of the unequal terms in that step.

### 8    Investigation    /    A window away from zero

For t between N and 2N, which of the two estimates in this chapter applies without change? What information would be needed for a new lower bound?

## Worked solutions

### 1    One period

Take T = 2π/log(101/100). The relative hand completes one turn and its cosine integrates to zero.

### 2    The other inequality

On the interval the integrand is at most 1/j. The bound is (k − j)/j.

### 3    Only one lamp

The harmonic sum is empty. There are no unequal pairs, so the error vanishes for every positive T.

### 4    An allowance

The bound is 4 times 3 times 3/2 divided by T. It suffices to take T at least 1800.

## Worked solutions    /    A longer look

### 5    A different starting time

Replace b(j) by b(j) exp(−iu log j). The magnitudes are fixed, so the upper estimate survives. The new arrows need not point together initially. The lower estimate from the opening chord requires a separate alignment argument.

### 6    A faster shelf

The first interval contributes at least N^(5/2)/(16 log N) to the mean. Divide by N²(1 + 2 log N). The resulting lower bound grows since √N dominates the square of log N.

### Where the time went

For 7. Look back at the factor 2 obtained by replacing the difference of the two endpoint arrows by its largest possible magnitude. Then look at the triangle inequality across different pairs. Even one full turn can make the first estimate wasteful.

For 8. A time shift preserves the upper bound. A lower bound from a short interval needs many arrows pointing in much the same direction somewhere inside the chosen window.

## A choice of limit

First let time grow and then enlarge the shelf. Or take a single journey on which both grow. On one journey we proved agreement and on another we proved disagreement. Neither was a numerical accident.

### Notes and sources    /    Derived here

The elementary bound uses the triangle inequality on the integrated cross terms. It loses information about their phases. We need only its stated sufficient range. All logarithms of addresses come from ordinary positive real numbers.

Can we allow infinitely many addresses while giving each new lamp so little light that the old measurements remain dependable?
