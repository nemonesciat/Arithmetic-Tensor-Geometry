# Three integer sensors and the cost of a missing reading

[Applied ATG](README.md) · [Exact checks](sensors.py)

An instrument records $z_t=x+ty$ for $t=0,2,5$. The hidden inputs are integers. A designer wants a decoder using integer additions and multiplications, with no division. What is the price of discarding one reading?

## Theorem · Exact scaled recovery

For at least two distinct integer slopes $t_0,\ldots,t_k$, the smallest positive integer $d$ allowing integer linear recovery of both $dx$ and $dy$ is

$$
d=\gcd_{i>0}|t_i-t_0|.
$$

**Proof.** To isolate $dy$ a row of coefficients $a_i$ must satisfy $\sum a_i=0$. Its output coefficient on $y$ is then $\sum_{i>0}a_i(t_i-t_0)$, divisible by the displayed gcd. Conversely Bézout coefficients on the differences $z_{t_i}-z_{t_0}$ give $dy$. Subtract $t_0dy$ from $dz_{t_0}$ to recover $dx$.

| Readings kept | Smallest scale | Lost digits in the worst case |
|---|---|---|
| 0, 2 | 2 | One binary digit |
| 0, 5 | 5 | One base-five digit |
| 2, 5 | 3 | One ternary digit |
| 0, 2, 5 | 1 | None |

For instance $x=z_0$ and $y=z_0-2z_2+z_5$. Every pair suffices over the rationals. No pair suffices for unscaled recovery with integer linear maps. Even a nonlinear decoder cannot in general recover both inputs modulo two from the first pair modulo two.

**Precision convention.** Given readings modulo $p^m$, one recovers both inputs modulo $p^{\max(0,m-v_p(d))}$. This follows by removing the unit part of $d$ and dividing out the power of $p$. For sharpness change $y$ by $p^{\max(0,m-v_p(d))}$ and change $x$ by minus $t_0$ times that amount. Every reading stays fixed modulo $p^m$. This argument assumes unrestricted integer inputs.

## A second price in the ordinary absolute value

If each recorded value has an arbitrary additive error of absolute value at most one, the worst absolute error of a fixed linear estimate is the sum of the absolute coefficients, attained by matching signs. For $y$ the displayed integer decoder has cost four. A smaller integer cost is impossible. The sum of the coefficients is zero, so this cost is even. Cost two would require a difference of two readings with slope gap one. There is none.

If exact rational division is available, $(z_5-z_0)/5$ has error at most $2/5$. This is optimal for linear estimates since moving the origin of slopes to $5/2$ gives

$$
1=\left|\sum_t a_t(t-5/2)\right|\le(5/2)\sum_t|a_t|.
$$

An extra sensor removes the arithmetic loss while the integer restriction still costs a factor ten in this noise model. This compares linear estimators before any rounding.

## Where tensors enter

Let $A$ map inputs to the readings and choose integral $B$ with $BA=dI$. For an integral array $T$ let $v_p(T)$ be the least valuation of its entries. On one leg,

$$
v_p(T)\le v_p(AT)\le v_p(T)+v_p(d).
$$

The first inequality holds because integral combinations cannot lower the minimum. Apply it again to $B$ for the second. Across $n$ independent legs the bound becomes $n v_p(d)$. This is sharp on the pure power of $(-t_0,1)$ because the output entries on one copy are precisely the slope differences. Any decoder recovering a scaled identity on all $n$ legs must therefore pay at least $v_p(d^n)$ at every prime. Tensoring $B$ attains scale $d^n$.

This elementary certificate parallels the scaled inverse argument in [the exchange notes](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Birch-and-Swinnerton-Dyer-and-arithmetic-tensor-geometry). It needs no adelic existence theorem. It is a baseline for a harder experiment.

**Next test.** Suppose a designer may buy different sets of sensors on different tensor coordinates, with a bound on total coefficient size. Compare the optimal exact integer decoder with an estimator allowed to divide. Report the lost prime digits, worst absolute error, computation and number of readings separately. Test whether joint decoding improves on independent designs under the new constraints.
