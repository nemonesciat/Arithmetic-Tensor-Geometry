# What Survives Transformation? · Volume II

*The Arithmetic of Tensors* · Reader draft 0.10

[Read Volume II](Volume-II.pdf)

This edition uses the same 500 × 780 point portrait pages as Volume I. For one page at a time, choose single-page view and fit to page in your reader.

| Chapter source | Opening | Workshop | Solutions |
| --- | --- | --- | --- |
| [How small can a large number be?](chapters/01-ruler.md) | 3 | 19 | 21 |
| [The triangle with a missing side](chapters/02-triangles.md) | 24 | 36 | 38 |
| [Completing the rational numbers](chapters/03-completion.md) | 40 | 55 | 57 |
| [The determinant at every scale](chapters/04-determinant.md) | 60 | 76 | 78 |
| [The height of a direction](chapters/05-height.md) | 81 | 98 | 100 |
| [The arithmetic of a plane](chapters/06-planes.md) | 103 | 128 | 130 |
| [Short arrows in a rational plane](chapters/07-short-arrows.md) | 133 | 154 | 156 |
| [The height of what is missing](chapters/08-complements.md) | 159 | 177 | 179 |
| [How many short solutions?](chapters/09-minima.md) | 182 | 199 | 201 |
| [Can cancellation win?](chapters/10-cancellation.md) | 204 | 223 | 225 |

The contents on page 2 link to selected sections. The PDF outline lists every page. Notes and sources appear on pages 23, 59, 80, 102, 132, 158, 181, 203 and 227.

The [annotated research bibliography](research-bibliography.md) follows selected examples beyond the course. Its first entry takes Chapter 7's triangular lattice into a disk-covering problem. The second and third work through two examples from the arithmetic tensor geometry papers. The fourth lists the papers that develop the theory.

The five turns of the gold path on the cover follow the integer 5 through finer remainder tests. At each fork the left branch preserves the old least nonnegative remainder and the right branch adds the previous modulus. Starting modulo 1, the remainders are 0, 1, 1, 5, 5, 5.

From this directory use the dependencies in the parent project's requirements.txt and the same fonts as Volume I.

```sh
python build.py
python check.py
```

The scripts only rebuild and inspect this volume. The exact-arithmetic checks test examples. The chapter supplies the general arguments.

For the optional exact count on pages 218–220, set the environment variable `CHECK_TENSOR_COUNT` to `1` when running `check.py`. The test squares the one-coordinate counting polynomial ten times, retaining squared lengths through 1504.
