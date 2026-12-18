# Which lamp will suffer?

## Four blunt pencils

At −1, −s, s and 1 the visitors have each made an error of one unit. Can they spoil the cubic score?

Ask first how the errors were made. If every visitor added one, we have received a perfectly good message. Its constant score has grown by one. Its cubic score is untouched.

![Four errors in agreement and four errors with alternating signs. Both have squared length four.](figures/pencils62.svg)

Now let the first and third visitors erase one unit and the others add one. We shall see every error arrive at the cubic lamp with the same sign.

If we know only that each pencil misses by at most one, where should we seat the visitors? Let us keep the two walls and the symmetry. The pair inside can still move.

## One wrong answer

Make a message whose only nonzero report is a one at t. Start with the product of x − a over every other address a. All the wanted zeros are there. Divide by the value of this product at t.

![At the four half positions the message for the visitor at one vanishes at the other three pins.](figures/card62.svg)

Call this polynomial L_t. At the half positions the visitor at one uses

> (x + 1)(x + 1/2)(x − 1/2) / (3/2).

The coefficient of x³ is 2/3. An extra unit reported there changes the cubic score by 2/3.

Multiply each visitor’s polynomial by the report and add. The sum fits at every address. Its degree is at most three. The uniqueness argument of Chapter 59 makes it the recovered message. This is Lagrange interpolation.

## A reciprocal bill

For any arrangement the leading coefficient of L_t is the reciprocal of the product of t − a over all other visitors. That product is F′(t) from [page 1223 (Chapter 61)](61-pins.md). Write w(t) for its reciprocal.

![The two outer weights have magnitude one over twice one minus s squared. Each inner magnitude is larger by the factor one over s.](figures/weights62.svg)

| Address | −1 | −s | s | 1 |
| --- | --- | --- | --- | --- |
| Sign | − | + | − | + |
| Relative size | 1 | 1 / s | 1 / s | 1 |

At the right wall the three factors are 2, 1 + s and 1 − s. At s they are 1 + s, 2s and s − 1. Reflection reverses all three signs.

The four weights in order are therefore

> (−1, 1/s, −1/s, 1) / (2(1 − s²)).

Take their inner product with the four errors. This one row of the inverse tells us exactly what happens to the last lamp. Its entries sum to zero, as our four agreeing pencils promised.

## What the worst pencils can do

Bound every error by one in absolute value. The triangle inequality bounds the change by the sum of the absolute weights. Give each error the sign of its weight. We attain the bound.

> (1 + 1/s) / (1 − s²) = 1 / (s(1 − s)).

![The cubic error bound for the equal, volume maximizing and half arrangements.](figures/choice62.svg)

| Inner position | Volume | Worst error |
| --- | --- | --- |
| One third | 1.0535 | 4.5000 |
| Volume winner | 1.1449 | 4.0451 |
| One half | 1.1250 | 4.0000 |

The denominator is 1/4 − (s − 1/2)². Half wins. Its worst error is four. Our volume winner from Chapter 61 loses a little, giving 5/(√5 − 1).

Have we paid for symmetry by ruling out some still better arrangement? We have only proved a victory on one sliding dial. To settle the whole shelf we need a message that every possible choice of visitors will find hard to see.

## A wave no visitor can catch

### Result 62.1    The four-pencil bound

Draw the cubic

> T(x) = 4x³ − 3x.

Its derivative is 12x² − 3. The only interior turning points are −1/2 and 1/2. Check them and the walls.

![The cubic passes through minus one, one, minus one and one at the four half positions and stays in the strip.](figures/wave62.svg)

Everywhere on the shelf its absolute value is at most one. At any four distinct addresses we can arrange that the four errors are exactly the reports of T. The recovered cubic score then changes by four.

So every four-visitor placement has worst error at least four. Our half positions attain it. Even a different recovery rule exact on all cubics must accept these four reports as a genuine message.

The wave is the old triple-angle formula in disguise. Put x = cos θ. Which four angles put the pencil on the edges of its strip?

## One allowance for the room

Replace four individual allowances by a single one. The sum of the four squared errors must now be at most one. The worst absolute change is the Euclidean length of the weight row. Cauchy–Schwarz gives the bound. Choose the unit arrow in the direction of the weights to attain it.

![A square of individual allowances and a disk of shared allowance in two coordinates, with different supporting points.](figures/balls62.svg)

Write q = s². By page 1232 the squared worst change is

> (1 + q) / (2q(1 − q)²).

Differentiate its logarithm. After multiplication by the positive q(1 − q)(1 + q), the sign is that of 2q² + 3q − 1.

This time the winning q on our symmetric dial is (√17 − 3)/4. The positions that buy the greatest volume and those that protect one lamp under either error rule are three different pairs.

## A height inside a volume

Call the four columns of the evaluation board A, B, C and D. The weight row w annihilates the first three columns and reads one on D. Treat w as an arrow.

Drop D perpendicularly onto the span of A, B and C. Call the remaining arrow e. Then

> w = e / ‖e‖².

![A sloping column D has perpendicular remainder e. The measuring arrow points along e with reciprocal length.](figures/drop62.svg)

Indeed the proposed arrow kills the first three columns and its inner product with D is one. These four demands determine w uniquely.

The full volume is the three-column volume times ‖e‖. Our squared-error inspector wants the greatest height. The volume inspector also counts the base. How large can the base become while the height is shrinking?

## What survives an extra report?

A fifth visitor arrives. Four scores now give five reports. A mistake can take us outside the space of possible reports. The four conditions on a row that reads the cubic still make sense.

Drop D onto the first three columns in this larger space. The formula of page 1236 still works. Every other qualifying arrow differs by a vector z perpendicular to all four columns.

![The shortest reading arrow and a longer one with an invisible perpendicular component.](figures/extra62.svg)

The shortest arrow lies in the four-column span. Pythagoras gives

> ‖w + z‖² = ‖w‖² + ‖z‖².

No choice of the invisible part can help with the shared allowance. We have just constructed the best linear reader for one coefficient in a redundant experiment. The construction does not say that a fifth pencil will improve every reading strictly.

## Workshop    /    The pencil test

### 1    A single mistake

At −1, −1/2, 1/2 and 1 only the visitor at −1/2 misses, reporting three too much. Find the change in the cubic score. What is the change in the constant score?

### 2    A different lamp

Keep the symmetric positions. Find the four weights recovering the constant score. Determine the largest error under the four individual allowances of one. Where would you send the inner visitors if this were your only concern?

### 3    The four angles

Recover the four winning positions from cos(3θ) on the half turn. Why would a cubic with leading coefficient five and absolute value at most one on the shelf contradict page 1233?

### 4    The wrong equilibrium

Compute the squared length of the weight row for q = 1/5 and q = 1/4. Which does the shared allowance prefer? Verify that the new optimum lies between 1/4 and 1/3.

## Workshop    /    The shared allowance

### 5    A silent visitor

Add a fifth visitor at zero to the symmetric arrangement. Show that keeping the old weights and giving the newcomer weight zero still minimizes the squared length for the cubic score.

### 6    A second pencil

Instead add a second independent report at the right wall, keeping the same total squared allowance. How should the two visitors there divide the former weight? What is the saving in squared length when s = 1/2?

### 7    No solution printed    /    Tilted pencils

At the four half positions let the right wall report twice as accurately as the others. Find the exact worst cubic error. Can a small move of just one interior pin improve it?

### 8    Investigation    /    A different agreement

The four errors must sum to zero and each has size at most one. Which of the worst errors in this chapter remain possible? Repeat with the extra demand that the first moment of the errors vanish.

## Worked solutions    /    The pencil test

### 1    A single mistake

The second weight is 4/3. Three extra units send four to the cubic score. Evaluate the second visitor’s polynomial at zero. The numerator is 1 · (−1/2) · (−1) and the denominator is (1/2)(−1)(−3/2). The constant score gains two.

### 2    A different lamp

Average the reports at each opposite pair. The odd powers drop out. Subtract s² times the outer average from the inner one and divide by 1 − s². The weights are

> (−s², 1, 1, −s²) / (2(1 − s²)).

The absolute sum is (1 + s²)/(1 − s²). Send the inner pair toward zero. The limiting bill is one. At coincidence the four-lamp inverse fails, but one visitor at zero reads the constant perfectly on exact data.

### 3    The four angles

Take 0, π/3, 2π/3 and π. Their cosines give the four pins in reverse order. The proposed cubic could supply four admissible errors and move the cubic score by five where the bound is four.

### 4    The wrong equilibrium

The squares are 75/16 and 40/9. The second is smaller. The increasing polynomial 2q² + 3q − 1 is negative at 1/4 and positive at 1/3, proving the bracket.

## Worked solutions    /    The shared allowance

### 5    A silent visitor

The old row is odd under reflection. Append zero at the center. All four demands still hold. This row belongs to the column span since every odd pair of values on the two positive addresses can be fitted by ux + vx³. Divide by x and interpolate at s² and one. The resulting polynomial gives zero at the center too. Apply page 1237.

### 6    A second pencil

Their weights must sum to the former weight a by uniqueness on the four distinct sites. Write them as a/2 + t and a/2 − t. Their squared sum is a²/2 + 2t². Split equally. At the half positions a = 2/3. The saving is 2/9.

## Three answers to one question

Choose our four addresses. Give us the greatest volume. Protect the last lamp against four blunt pencils. Protect it against a single shared allowance.

![Three distinct positions on the positive half of the shelf, shown enlarged.](figures/three62.svg)

A question about the best experiment is incomplete until we know what must be recovered and how the errors will be charged.

### Notes and sources    /    Derived here

The wave on page 1234 is the third Chebyshev polynomial. Our proof concerns its leading coefficient on the real interval. The perpendicular construction on pages 1236–1237 is a least squares calculation for a single coefficient. No probability law for the errors has been used.

What replaces the perpendicular when an inspector counts missing digits?
