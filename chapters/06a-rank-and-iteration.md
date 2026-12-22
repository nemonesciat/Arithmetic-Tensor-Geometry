# What counts as a copy?

*Volume I · Reading after Chapter 6* · [Four-page illustrated insert](../companions/Rank-and-iteration.pdf)

Write two numbers on each of two cards. A machine reads the first numbers, multiplies them, and does the same for the second numbers. It adds the two products, writes the sum in the first slot of a fresh card, and writes zero in the second.

$$
F(x,y)=(x_1y_1+x_2y_2,0).
$$

The output always points the same way. Does one multiplication suffice? A single multiplication of two linear readings would have a coefficient matrix of rank one. Our coefficients form the two-by-two identity. We need both products.

## Four cards, two experiments

With two pairs of cards we can keep the two answers as a tensor product, or we can feed them straight back into the same machine. In the second experiment the first slot reads

$$
(x_1y_1+x_2y_2)(u_1v_1+u_2v_2).
$$

Group the four products of one coordinate of $x$ and one of $u$ as the left input. Group $y,v$ the same way on the right. The expression pairs four matching coordinates. The identity matrix has grown from size two to size four. In this cost model the two groups are supplied already formed.

Now turn the second input card around at every machine. It reads $x_1y_2+x_2y_1$. Each machine on its own still costs two products. Independent copies still have exactly the old cost because we can reverse each swap. But both cards reaching the next machine have zero in their second slot. The new answer is zero whatever we started with.

**The test to remember.** Can the change of coordinates be undone on every internal wire? This question distinguishes two experiments that agree at the first step.

## The largest exponent for independent copies

For side length $n$, take the rank of $j$ independent copies, take its $j$th root and let $j$ grow. The result is the asymptotic rank. The [sharp exponent theorem](https://hexagonmath.org/pdf/2612.05793v1#page=3) bounds this by $n^{2/\sqrt3}$ over every field. Any smaller universal exponent eventually fails on some examples. This upper bound need not hold for a single copy.

For a first picture, draw three segments of length one from a hub at equal angles. They cost three in total. The triangle of tips has side $\sqrt3$, so its half-perimeter is $3\sqrt3/2$. Divide the first cost by the second. Why does this picture control *every* tensor? The difficult step is justifying the use of this flat picture for a possibly curved space of costs.

[Volume II · The comparison argument](../volume-ii/chapters/11a-universal-rank.md) · [Volume III · Rank under feedback](../volume-iii/Rank-under-feedback.md)
