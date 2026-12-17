# What Survives Transformation? · Volume II

*The Arithmetic of Tensors* · Reader draft 0.23a

[Read Volume II](Volume-II.pdf)

This edition uses the same 500 × 780 point portrait pages as Volume I. For one page at a time, choose single-page view and fit to page in your reader.

| Chapter source | Opening | Workshop | Solutions |
| --- | --- | --- | --- |
| [How small can a large number be?](chapters/01-ruler.md) | 4 | 20 | 22 |
| [The triangle with a missing side](chapters/02-triangles.md) | 25 | 37 | 39 |
| [Completing the rational numbers](chapters/03-completion.md) | 41 | 56 | 58 |
| [The determinant at every scale](chapters/04-determinant.md) | 61 | 77 | 79 |
| [The height of a direction](chapters/05-height.md) | 82 | 99 | 101 |
| [The arithmetic of a plane](chapters/06-planes.md) | 104 | 129 | 131 |
| [Short arrows in a rational plane](chapters/07-short-arrows.md) | 134 | 155 | 157 |
| [The height of what is missing](chapters/08-complements.md) | 160 | 178 | 180 |
| [How many short solutions?](chapters/09-minima.md) | 183 | 200 | 202 |
| [Can cancellation win?](chapters/10-cancellation.md) | 205 | 224 | 226 |
| [The cost of repetition](chapters/11-repetition.md) | 229 | 246 | 248 |
| [The price of a prescribed pattern](chapters/12-pattern.md) | 251 | 267 | 269 |
| [Exact and approximate reconstruction](chapters/13-approximation.md) | 272 | 290 | 292 |
| [The cost of error](chapters/14-error.md) | 295 | 310 | 312 |
| [Two ways to be wrong](chapters/15-split.md) | 315 | 325 | 327 |
| [Interlude · Who chose the square root?](chapters/15b-square-root.md) | 330 | — | — |
| [Repeating an imperfect construction](chapters/16-imperfect.md) | 335 | 345 | 347 |
| [Why seven products are necessary](chapters/17-seven.md) | 350 | 368 | 370 |
| [What survives reduction?](chapters/18-reduction.md) | 373 | 383 | 385 |
| [When two products agree](chapters/19-collision.md) | 388 | 399 | 401 |
| [The price of cancellation](chapters/20-price.md) | 404 | 416 | 418 |
| [One account for all places](chapters/21-height.md) | 421 | 434 | 436 |
| [The same map twice](chapters/22-columns.md) | 439 | 452 | 454 |
| [Inside the determinant](chapters/23-dial.md) | 457 | 472 | 474 |

The contents for Parts I, II and III are together on pages 2 and 3. The PDF outline lists every page. Notes and sources appear on pages 24, 60, 81, 103, 133, 159, 182, 204, 228, 250, 271, 294, 314, 329, 334, 349, 372, 387, 403, 420, 438, 456 and 476.

The [annotated research bibliography](research-bibliography.md) follows selected examples beyond the course. Its first entry takes Chapter 7's triangular lattice into a disk-covering problem. The second and third work through two examples from the arithmetic tensor geometry papers. The fourth lists the papers that develop the theory.

The five turns of the gold path on the cover follow the integer 5 through finer remainder tests. At each fork the left branch preserves the old least nonnegative remainder and the right branch adds the previous modulus. Starting modulo 1, the remainders are 0, 1, 1, 5, 5, 5.

From this directory use the dependencies in the parent project's requirements.txt and the same fonts as Volume I.

```sh
python build.py
python check.py
```

The scripts only rebuild and inspect this volume. The exact-arithmetic checks test examples. The chapter supplies the general arguments.

For the optional exact count on pages 218–220, set the environment variable `CHECK_TENSOR_COUNT` to `1` when running `check.py`. The test squares the one-coordinate counting polynomial ten times, retaining squared lengths through 1504.
