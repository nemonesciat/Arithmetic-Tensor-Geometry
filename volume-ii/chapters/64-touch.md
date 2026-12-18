# When the visitors meet

## Two identical envelopes

Sit two visitors at two. Ask each to read the line a + bx. Both send a + 2b. Two envelopes arrive. We can throw one away.

Now give the second visitor a different instruction. Take one step h, send the change divided by the step and come back.

![The raw difference shrinks with h while the divided difference stays at b.](figures/step64.svg)

| Step | Change | Quotient |
| --- | --- | --- |
| 1 | b | b |
| 1 / 2 | b / 2 | b |
| 1 / 4 | b / 4 | b |

Every nonzero step gives b exactly over the rationals. When h reaches zero the quotient as written disappears. The answer has a perfectly good place to stand.

From Chapter 56 we know what a meeting can cost. Can we keep the missing report by changing the instructions before the meeting?

## Substitute a little letter

Take f(x) = 1 + 3x + 2x². Write x = 2 + u and leave u alone.

> f(2 + u) = 15 + 11u + 2u².

![At the new origin two the three scores are fifteen, eleven and two.](figures/local64.svg)

| Origin | Constant | Linear | Quadratic |
| --- | --- | --- | --- |
| 0 | 1 | 3 | 2 |
| 2 | 15 | 11 | 2 |

The first score is the ordinary report at two. The second is the slope there. The third is the coefficient of the square of the step.

Over the reals we can find the second score by looking at the quotient of the change by u. It is 11 + 2u. Let the step shrink.

At five we can find the same score by expanding the polynomial and reading the coefficient of u. There is no division. We could even begin with all coefficients given as remainders.

## Who stole the two?

Work at two with the message x². Its ordinary derivative 2x is zero everywhere in this field. Its second ordinary derivative is also zero. Yet at one

> (1 + u)² = 1 + u²    modulo two.

![The three local coefficients of x squared at one versus its value and ordinary derivatives modulo two.](figures/two64.svg)

| At one, modulo two | Order 0 | Order 1 | Order 2 |
| --- | --- | --- | --- |
| Local coefficients | 1 | 0 | 1 |
| Ordinary derivatives | 1 | 0 | 0 |

The quadratic score survived. A visitor reporting derivatives alone has lost it.

Write D_k f(t) for the coefficient of u^k in f(t + u). To get this report from a single power x^m, choose the k factors that contribute a u. All the other factors supply t.

Over the integers the kth ordinary derivative at t is k! times this reading. The factorial on [page 1255 (Chapter 63)](63-residues.md) is back. Dividing it out after reduction may be impossible. Asking for the coefficient from the beginning works at every prime.

## Give one chair two jobs

Read a quadratic at a, ask for its slope at a and read its value at b. Set d = b − a. Change the lamps to 1, x − a and (x − a)².

![The two rows at a pick out the first and second scores. The last row reads one, d and d squared.](figures/twice64.svg)

| Report | 1 | x − a | (x − a)² |
| --- | --- | --- | --- |
| Value at a | 1 | 0 | 0 |
| Slope at a | 0 | 1 | 0 |
| Value at b | 1 | d | d² |

The determinant is d². We expected a gap of zero between the two chairs at a. Instead the two gaps from a to b have both remained and the gap within a has disappeared.

See it before the meeting. Seat the visitors at a, a + h and b. Their determinant is h d(d − h). Subtract the first row from the second and divide by h over the rationals. The new determinant is d(d − h).

Let h tend to zero. The middle row has become the slope row. The entire determinant has kept the price of both crossings.

## Two chairs at each end

At zero and one ask for the value and slope. A cubic has four scores. Use the lamps

> 1,    x,    x²,    x²(x − 1).

![The four local reports on the four lamps give a lower triangular board with unit diagonal.](figures/ends64.svg)

| Report | 1 | x | x² | x²(x − 1) |
| --- | --- | --- | --- | --- |
| Value at 0 | 1 | 0 | 0 | 0 |
| Slope at 0 | 0 | 1 | 0 | 0 |
| Value at 1 | 1 | 1 | 1 | 0 |
| Slope at 1 | 0 | 1 | 2 | 1 |

The first two reports determine the first two scores. Subtract their contributions at one. The third lamp supplies value one and slope two there. The fourth supplies value zero and slope one.

Give the reports 2, 3, 9 and 16 in that order. We need four copies of the third lamp. Their slope contribution is eight. We still need 16 − 3 − 8 = 5 copies of the fourth.

The recovered cubic is 2 + 3x − x² + 5x³. No division has been required. Even at two the same instructions recover the four reduced scores.

## How many crossings?

### Result 64.1    The crossing rule

Write the addresses in a queue, repeating each once for each report wanted. On the first occurrence of t ask for its value. On the next ask for the coefficient of u. Continue in order of increasing powers at that address.

For each arrival use the lamp made from all earlier addresses as in Chapter 59, including repetitions. It has enough factors at each earlier address to silence all earlier reports.

![The queue a, b, a, b, b pays for six crossings between the two groups.](figures/queue64.svg)

| Visitor | a | b | a | b | b |
| --- | --- | --- | --- | --- | --- |
| Local order | 0 | 0 | 1 | 1 | 2 |
| New crossings | 0 | 1 | 1 | 2 | 2 |

If t has occurred r times already, the current lamp contains (x − t)^r. At t + u this contributes exactly u^r. To read its coefficient we must take the constant from every remaining factor.

The diagonal payment is therefore the product of the gaps to the earlier visitors at other addresses. With m chairs at a and n at b we pay mn crossings between them. Group the chairs at a first and their joint contribution with b is (b − a)^(mn).

## Do we get the slope for free?

Send f(x) = x² at zero and at five. The divided change is five. Ask for the reports only modulo twenty-five. The two zeros look exactly like the reports of the zero polynomial.

![Two raw reports identical at twenty-five can conceal divided changes zero and five.](figures/lost64.svg)

| Message | At 0 | At 5 | Step quotient |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 0 |
| x² | 0 | 25 | 5 |
| 5x | 0 | 25 | 5 |

Even for a line the same problem occurs. The lines 0 and 5x agree at both visitors modulo twenty-five and their slopes differ there. From the raw reports we can recover the slope of a line only modulo five.

The coefficient visitor has access to the message before that rounding. We have altered the experiment. A meeting can preserve a measurement if we arrange for the right information to arrive. It cannot restore a digit we have already thrown away.

## What becomes of the product?

Return to the visitors at a, a + h and b. Square the ordinary determinant. There is a factor h² from the approaching pair. Divide this out before the meeting and the surviving squared product tends to d⁴.

![Two crossing gaps each tend to d. Their product tends to d squared, its square to d to the fourth.](figures/limit64.svg)

| For d = 2 | h = 1 | h = 1/2 | h = 1/4 | Limit |
| --- | --- | --- | --- | --- |
| Raw volume | 2 | 1.5 | 0.875 | 0 |
| Divided volume | 2 | 3 | 3.5 | 4 |

At the meeting the original cubic of addresses has a repeated root. Its discriminant is zero. The new experiment has determinant d². We should expect two different answers. The old test asked for three values. The new one asks for two values and a slope.

One more distinction matters. In Chapter 60 the same square could be measured with a Gram board. Here we changed a row by a division. The product law of Chapter 58 would require us to record that division at every prime.

## Workshop    /    A little letter

### 1    Four local scores

For f(x) = x³ − 2x + 4 give all four local coefficients at two. Reduce your answer modulo three and compare with the first three ordinary derivatives and the value.

### 2    A quadratic at five

At one we receive value three and slope four. At six we receive value 73. Recover the quadratic in powers of x − 1. How many extra digits at five are needed for its highest score?

### 3    Three chairs at one point

Write the board for the first three local coefficients at a on the lamps 1, x, x². What is its determinant? What happens if we insist on the ordinary second derivative?

### 4    Which sign?

Use the queue a, b, a, b, b of page 1265. Calculate every diagonal factor and the sign relative to the order a, a, b, b, b.

## Workshop    /    A longer queue

### 5    Two slopes at a distance

Give two chairs each to zero and d, in that order. Use 1, x, x² and x²(x − d). Compute the determinant. For d = 5, how many extra digits at five does the last lamp actually require?

### 6    The disappearing function

At prime p consider x^p − x. Why do value reports at every residue give zero? Which local coefficient at zero first detects the message? Can any number of additional value reports at those same residues do the job?

### 7    No solution printed    /    A missing order

Ask for value and second local coefficient at zero and value at one. Which quadratic scores come back? Replace one by a variable address and find the failing moduli.

### 8    Investigation    /    Three chairs twice

At zero and at an odd prime p ask for the first three local coefficients. Find the exact extra precision for the leading score of a quintic. Does the answer change at three?

## Worked solutions    /    A little letter

### 1    Four local scores

Expansion gives 8 + 10u + 6u² + u³. At three the list is 2, 1, 0, 1. Multiply the entries by 1, 1, 2 and 6 to get the ordinary readings. The last one disappears.

### 2    A quadratic at five

The first two terms give 3 + 4(x − 1). At six we need fifty more. Divide by twenty-five. The last score is two.

Two extra digits suffice for the last score. Adding 5^(k−1) times (x − 1)² hides a change at precision k from all reports at precision k + 1. Thus the two extra digits are necessary.

### 3    Three chairs at one point

The rows are (1,a,a²), (0,1,2a) and (0,0,1). The determinant is one. Doubling the last row gives determinant two. At two the last report becomes useless.

### 4    Which sign?

Write d = b − a. The payments are 1, d, −d, d² and d². Their product is −d⁶. We exchanged two neighboring chairs from different sites once.

## Worked solutions    /    A longer queue

### 5    Two slopes at a distance

The diagonal is 1, 1, d², d². Let U and V be the residual value and slope at d after removing the linear part. The third score is U/d². The last is

> V/d² − 2U/d³.

At five three extra digits suffice. For necessity change the message by 5^(k−1)x²(2x − 15). Its slope at five is zero and the value there is −125 times 5^(k−1). The leading change is visible modulo 5^k. Two extra digits fail.

### 6    The disappearing function

Fermat’s little theorem gives every value zero. At zero the linear coefficient is −1. Repeating the same value tests cannot distinguish the message from zero.

## The lamp we had to invent

On page 1271 the determinant paid four digits. The leading score cost three. No individual diagonal payment in our construction cost more than two. A debt can pass from one step to the next.

The two slopes at a distance make a useful warning. A triangular board is excellent for computing a determinant. Reading its diagonal alone as a list of Smith factors would have led us astray.

### Notes and sources    /    Derived here

The coefficients D_k are Hasse derivatives. The queue on page 1265 proves the confluent Vandermonde formula in this normalization. For values and ordinary first derivatives the interpolation on page 1264 is cubic Hermite interpolation. Chapter 56 gives the earlier meeting of two roots.

We have given one visitor several jobs. Now give a visitor two coordinates. Will a collection of well separated pins still promise a good measurement?
