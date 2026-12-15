# How many primes can geometry accommodate?

*Opening question proposed by the reader who initiated this book. Edited for mathematical precision. Draft for a later chapter.*

If a zero of the Riemann zeta function lay off the critical line, could the resulting excess of primes force an arithmetic object to have less independent information than we can prove it contains?

## A puzzle we already know how to solve

I have a two-by-two matrix of integers. The squares of its four entries add to 200. Its columns become dependent when I reduce their entries modulo 3, modulo 5 and modulo 7. Can the columns be independent over the real numbers?

Try arguing from both ends. Chapter 1 puts a ceiling of 100 on the absolute determinant. Each loss of independence makes the determinant divisible by another prime. If the determinant is nonzero, its absolute value must be at least 3 × 5 × 7 = 105.

The columns must therefore be dependent over the reals. The matrix can exist. For example, take two identical columns (10, 0). What cannot exist is a matrix satisfying all those conditions **and** having independent columns.

## What would a zero change?

The matrix puzzle hands us three primes. In the Riemann hypothesis argument, finding a suitable collection of primes and making them matter to the same object is much of the work.

By symmetry, an off-line zero would give a zero to the right of the critical line. The argument described in the Waterloo reading guide extracts, at arbitrarily large scales, collections of intervals with an excess in the sum of log(p)/p over their primes. Ordinary fluctuations are expected. The issue is whether the excess, after amplification, can overwhelm the margin in a size estimate.

The tensor analogue asks how much new information selected outputs add to a table. The guide calls this increase in a generalized logarithmic rank the gain G. Under the hypothetical excess, one argument puts a uniform upper bound on G. A separate construction at those scales makes G arbitrarily large. Both claims concern the same quantity under the same conditions. That is the contradiction.

In the matrix puzzle the conclusion was a zero determinant. In the tensor argument the conclusion needed for the upper bound is bounded gain. No literal tensor determinant is required.

## Question for the reader

Which step would fail if we could prove that the gain was bounded but could only construct examples with positive gain?

A positive number can still lie below a fixed ceiling. We need a construction that can exceed the ceiling, however high it is.

## Source for the proof outline

[A guide to reading the OpenAI proof of the Riemann Hypothesis](https://math.uwaterloo.ca/~mrubinst/openai_erh/openai-rh-guide.pdf), version 1.1, opening two pages. This is a reading aid. Check the precise definitions, quantifiers and bounds against the primary manuscript before expanding this draft.
