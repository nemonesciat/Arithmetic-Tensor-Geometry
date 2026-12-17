# 01 · One product, many recipes

Volume II, Chapter 29, pages 588–601. Run `python run.py` here. Inspect [census.csv](census.csv) for the full enumeration.

## Predict

If every change of basis is reversible, should seven products always require the same number of additions? Try the identity in all three positions. Then replace only the middle identity by the shear with rows (1,1) and (0,1).

## Build the experiment

All arithmetic is modulo two. A matrix is written across its rows, so 1001 is the identity and 1101 is the shear. Start with X having rows (a,b), (c,d) and Y having rows (e,f), (g,h). Strassen’s products in this field are

| Product | Left | Right |
|---|---|---|
| p | a+d | e+h |
| q | c+d | e |
| r | a | f+h |
| s | d | g+e |
| t | a+b | h |
| u | c+a | e+f |
| v | b+d | g+h |

The output rows are (p+s+t+v, r+t) and (q+s, p+q+r+u). A minus sign is a plus sign in this field.

Choose invertible A, B, C. Run the formula with A⁻¹XB and B⁻¹YC. Multiply the answer on the left by A and on the right by C⁻¹. Adjacent inverse pairs cancel, leaving XY.

For example, to find the new left reading for p, send each of the four single-entry matrices through the transformed left input. The four values at p are its four coefficients. Repeat for the other readings. Activate the seven product wires one at a time to find their output columns. This recovers the transformed instructions without the trace formulas used in the book.

## Read a record

The first three columns identify the changes. Each term is left mask / right mask / output mask, always row by row. Thus 1001/1001/1001 multiplies two diagonal sums and sends the result to both diagonal entries. A collection number identifies the sorted list of terms, retaining duplicates. The numbers are local to this file.

| A | B | C | Left sums | Right sums | Output sums | Total |
|---|---|---|---:|---:|---:|---:|
| 1001 | 1001 | 1001 | 5 | 5 | 8 | 18 |
| 1001 | 1101 | 1001 | 7 | 7 | 8 | 22 |

A sum with k positive summands costs k−1 additions. Count each input reading and each output coordinate separately. Basis changes have already been incorporated into the masks. No additional basis-change operations are charged. Sharing partial sums would require a separate optimization.

## Explain the count

An invertible binary matrix has three choices for its first column and two for its second. Three independent matrices therefore give 216 triples. The script finds them by searching for inverses. It then checks the complete multiplication table for every recipe.

The program also tests that a triple preserves the original unordered collection precisely when A = B = C. There are six such triples, so each collection occurs six times. There are 36 collections. Four cost 18, twenty-four cost 22 and eight cost 24. Counting the listed changes instead gives 24, 144 and 48.

This census covers the orbit of the displayed recipe under this group. Whether every possible seven-product recipe belongs to it is a further question.

## Try a falsification

Change the first output formula by deleting p. For X and Y both equal to 1000 the top left entry becomes 0 where the answer requires 1. The test suite makes this change in memory.

For a second explanation of the costs see the heavy-arrow rule on pages 599–601. For each of A, B and C find the nonzero vector sent to (1,1). Start at 18 and add two per unequal pair around the triangle. The suite checks this prediction separately on every triple.

Further reading: [Burichenko, On symmetries of the Strassen algorithm](https://arxiv.org/abs/1408.6273). Here the three slot roles stay fixed.
