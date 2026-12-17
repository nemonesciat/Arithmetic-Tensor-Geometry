# Why two? A tensor product and a pair of lamps

*Reading note for Chapter 29, pages 533–537, with the mixer from Interlude III, page 459. The classification is a published result. The calculation with the lamps is an application for the reader. No claim of novelty or priority is made.*

Suppose the label on a measuring instrument has worn off. We can feed it a finite list of real numbers and read its size. We know that the instrument measures a norm. We do **not** know whether it squares anything.

## What can we infer from composition?

Write \(N(x)\) for the reading on a list \(x\). We assume that the following rules hold for all finite lists, of every positive length.

1. Reordering the entries or inserting zeros leaves the reading unchanged.
2. Make a new list from all the products \(x_i y_j\), one for every pair of positions. Its reading is \(N(x)N(y)\).

For example, combining \((1,2)\) with \((3,4)\) gives \((3,4,6,8)\). The second rule says this four-entry list costs exactly as much as the product of the two separate readings.

**Published result.** Guillaume Aubrun and Ion Nechita prove that these rules force one common exponent \(p\) across all list lengths. For finite \(p\) the reading is

\[
N(x)=\left(\sum_i |x_i|^p\right)^{1/p},\qquad 1\le p<\infty.
\]

The remaining possibility, denoted by \(p=\infty\), is the largest absolute entry. See Theorem 1.1 and its finite-set formulation on page 639 of [Aubrun and Nechita (2011)](https://doi.org/10.1142/S1793744211000485). We use their classification here without proving it.

It is easy to check the forward direction. Each finite power gives
\(\sum_{i,j}|x_i y_j|^p=(\sum_i |x_i|^p)(\sum_j |y_j|^p)\).
The largest absolute product is also the product of the two largest magnitudes. The difficult direction is showing that these examples exhaust the possibilities. The authors examine repeated tensor powers to do so.

## A mixer with an unknown gain

On page 459 we divided the sum and difference by \(\sqrt 2\). This time take the raw readings

\[
H(a,b)=(a+b,a-b).
\]

Suppose this device multiplies the measured size of every two-entry input by the same positive number \(k\). We have given the device no prescribed normalization. Apply it twice.

\[
H(H(a,b))=(2a,2b).
\]

For any nonzero input the norm has therefore doubled. Each pass has the same gain, so \(k^2=2\). This is where the square root enters.

Now follow one particular input through both passes.

| Input | After one pass | After two passes |
|---|---|---|
| \((1,0)\) | \((1,1)\) | \((2,0)\) |
| Size \(1\) | Size \(\sqrt 2\) | Size \(2\) |

Among the classified norms, the maximum norm would give 1 in the middle. Every finite exponent gives \(2^{1/p}\). The only match is \(p=2\).

To check that the survivor works on **every** input, expand
\((a+b)^2+(a-b)^2=2(a^2+b^2)\).
The gain in length is indeed \(\sqrt 2\).

## What did each assumption contribute?

The classification lets us draw a conclusion about lists of every length from a test on pairs. The additional mixing assumption does real work. If we remove it, both the sum of absolute values and the maximum magnitude still pass the composition tests.

Conversely, even a fixed gain for this mixer alone leaves other possibilities. On pairs, define

\[
M(x)=\|x\|_1+\frac{\|Hx\|_1}{\sqrt 2}.
\]

This is a norm because it adds two norms, the second obtained using an invertible linear map and a positive factor. Substituting \(H^2x=2x\) gives \(M(Hx)=\sqrt 2 M(x)\). Yet \(M(1,0)=1+\sqrt 2\) and \(M(3/5,4/5)=7/5+8/(5\sqrt 2)\) differ, although both inputs have Euclidean length one. One mixer by itself does not determine Euclidean geometry.

The combined argument specifies no angles. It does assume a norm, compatibility across dimensions, multiplicativity for every tensor product of lists and uniform gain for a particular sum-and-difference map. It gives a sufficient set of conditions. Whether each can be weakened is a separate question. It makes no assertion about arbitrary costs assigned to general tensors.

## A related route through orthogonality

For a real norm \(N\), the Birkhoff–James relation \(x\perp_B y\) means \(N(x+ty)\ge N(x)\) for every real \(t\). In Euclidean geometry, expansion of the square shows that this is exactly the usual perpendicularity condition.

[Chmieliński, Corollary 2.3, page 119](https://eudml.org/serve/54022/accessibleLayeredPdf/0#page=3) gives a stronger comparison than the smooth case. If every orthogonal pair for one norm is orthogonal for a second in this sense, the norms are proportional.

To see the connection with motion, suppose \(x\ne0\) and the rate of change of \(N(x+ty)\) at \(t=0\) vanishes whenever \(x\) and \(y\) are Euclidean perpendicular. The function of \(t\) is convex by the triangle inequality. If it were smaller anywhere else, the line segment to that lower value would force a strictly negative rate in that direction at zero. Hence zero is a minimum. The corollary applies with the Euclidean norm first. This route starts with Euclidean perpendicularity. The lamp calculation starts with an arithmetic operation on a pair.

## Sources and scope

- Guillaume Aubrun and Ion Nechita, [The multiplicative property characterizes ℓp and Lp norms](https://www.numdam.org/item/10.1142/S1793744211000485.pdf), *Confluentes Mathematici* **3** (2011), 637–647. Theorem 1.1 and the reformulation on page 639 concern lists. Theorem 1.2 concerns simple random variables on a rich probability space under distribution invariance and multiplicativity for independent products.
- Jacek Chmieliński, [Remarks on orthogonality preserving mappings in normed spaces and some stability problems](https://eudml.org/serve/54022/accessibleLayeredPdf/0), definition on page 117 and Corollary 2.3 on page 119.

These references establish prior mathematical results relevant to the question. They do not settle historical priority for every formulation or identify a single explanation for all appearances of the quadratic exponent.
