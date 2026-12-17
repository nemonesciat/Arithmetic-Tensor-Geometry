# Part VIII · The height of what survives

[Part VIII](Part-VIII.pdf) · [Complete volume](Volume-II.pdf) · [All chapter sources](README.md)

A square turns in the plane. The report once supplied by averaging two neighbors becomes the one report we must keep. The last page returns to the same two relations. Squaring their coefficients gives two different ways of distributing a unit of length among the visitors.

## Independent study

Start with [the fifth visitor](chapters/66-fifth.md). Draw the old square on tracing paper and the two lines of zeros on a fixed sheet. Move the paper while keeping the lamps fixed. Before reading the signed-minor table, decide which four tickets you would keep in each drawing. Try problem 3 before trusting a check equation to locate an error.

| Pages | Question to settle before turning the page | Earlier tools |
| --- | --- | --- |
| 1277–1289 | Why does the edge midpoint outperform the center? | Chapters 60, 65 |
| 1290–1302 | How much of a volume belongs to the two surviving spaces? | Chapters 8, 24–25 |
| 1303–1317 | What did each use of the arithmetic and geometric means discard? | Chapter 31, pages 655–656 |
| 1318–1320 | Which adjustment makes two relative entropies add? | Projection in Chapters 49 and 62 |
| 1321–1333 | How can one missing cube settle the cost of seven boards? | Chapters 35–36 |
| 1334–1346 | What information about the signs survives a cut? | Chapters 67–69 |
| 1347–1359 | What survives a different order of saturation? | Chapters 25, 36–37 |
| 1360–1372 | How many whole valuation steps can be shared? | Chapter 69 and local elimination |
| 1373–1385 | Does an extension supply a size, a direction or both? | Chapter 35 and pages 1247–1250 |
| 1386–1398 | Can the values represented by a pencil forbid a position? | Reduction modulo a prime |
| 1399–1411 | What remains after the rational product formula? | Chapters 68, 73–74 |

Each workshop begins eight pages after its chapter opens, except Chapter 68, where it begins ten pages later. Problems 1–6 have worked solutions. Problem 7 is left for independent work. Problem 8 invites investigation. An unsolved exercise is a question left to the reader and carries no claim of research novelty.

## Two routes for a seminar

For the entropy route, use pages 1280–1284, 1293–1297, 1303–1312, 1318–1320 and 1406–1411. At page 1306 cover the two numerical results. Have one group count piles and another count tickets. Ask which group measures the logarithmic gap between the means. Have them trade the two frequency lists and explain why their answers differ. On page 1411 compute the height and entropy of both relations before looking at the text.

For the local route, start with the two lamps on page 1249. Predict a product for scores one and twenty-five. Compare a three-board invariant on page 1367 with the binary quartic on page 1374. Ask for an example where the grid already has the right mark but the required directions are missing. The two colors on page 1388 settle that question. Return to page 1403 for the role of the sign at two.

## Notation and limits of the results

- The Smith product δ is the positive gcd of the nonzero minors of order equal to the rank. The discriminant of a determinant pencil is Δ.
- V is the Euclidean length of the list of rank-sized minors. E is the length of the corresponding primitive list for a rational subspace. The quotient V/δ gives the product of the heights of the row and column spaces.
- H is entropy and K is relative entropy with natural logarithms. The first argument of K supplies the averaging weights. The exact account on page 1311 uses the uniform distribution as first argument at every place. The real term carries a half because the shares come from squared stretches.
- The complementary identity on page 1327 uses a full independent row list and the entire integer lattice of its perpendicular. Taking a smaller lattice changes the index. The cut examples concern scalar data and fixed groupings.
- Lowercase c allows one row player. Capital C allows all players. The finite price uses the square of the maximum absolute entry. The real normalization depends on format. The geometric reading G allows a finite extension with the original normalization of the prime.
- Pages 1402–1403 assume a rational binary cube with nonzero discriminant. The integer N records additional missed steps and may differ for equal discriminants. The identity does not classify local orbits, calculate all nonsplit minima from the discriminant or prove the general comparison theorem discussed in Chapter 31.

## Provenance and checks

The [matrix comparison discussion](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/16), the [local product question](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/22), the [height and capacity discussion](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/issues/23) and the companion research notes on height, volume and local tensor capacity informed this part. The reader can follow the arguments without opening the discussions. The extension of a complete local absolute value, its uniqueness and discreteness in finite extensions are used as background in Chapters 73–74.

Run `python height_checks.py` for the numerical examples. The tests include all minors in the visitor example, both orders of relative entropy, the drawer identity, the two complementary indices, the sign pair, negative valuations, the small-prime pencils and the binomial bounds through 241 visits. These computations check examples. The chapters supply the general proofs.

## Reading routes

We have one more visitor. The square has turned, the mixed lamp has gone silent and the four old visitors cannot help us. Where should we put the fifth?

The pencil and the paper will suffice for the first experiment. Bring the list of minors from Chapter 24 and the integer steps from Chapter 25 when we begin to count.

### Two ways in

For the question of error, follow the fifth visitor to the arithmetic and geometric means. Keep the excess in each estimate. The interlude asks whether these excesses obey a familiar law of addition.

For the question of capacity, bring the three boards of Chapter 36 to Chapter 69. The last three chapters return to the two opposite lamps of [page 1249 (interlude after Chapter 63)](chapters/63b-places.md). The planar comparison theorem can wait.
