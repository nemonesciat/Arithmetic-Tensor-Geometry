# A guide to the six parts

## Geometry and invariance

Draw a shape and change it. Which measurements tell the two drawings apart? Select a chapter below to begin.

### Try it first

Two arrows each have length 5. Their sum has length 8. Can you find the area of the parallelogram they span without knowing their coordinates? Can you tell whether the second arrow lies clockwise from the first?

### Work it out

The squared length of the sum is 64. The two arrows contribute 25 each. That leaves 14 for the two copies of their dot product, so the dot product is 7.

The area identity from Chapter 1 now gives

> area² = 25 × 25 − 7² = 576.

The area is 24. Reflect the whole drawing in the line through the first arrow. All three lengths survive, but the orientation reverses. The data settle the area and leave the orientation undecided.

### Take this into Part II

Before using a measurement to rule out a construction, find two objects it cannot tell apart. That habit will matter when rank becomes our measurement.

## Tensors, rank and computational cost

A recipe shows that a price is achievable. A lower bound explains why every recipe must pay at least a certain amount. Learn to recognize which kind of evidence you have.

### Try it first

A machine starts with u = (1, 0, 1) and v = (0, 1, 1). Each new column must be a weighted sum of old ones. After a thousand steps could the machine have produced (2, 3, 6)?

### Work it out

Every available column obeys z = x + y. Adding two such columns preserves the rule. Scaling a column preserves it too. The proposed column fails because 6 differs from 2 + 3.

The machine can make (2, 3, 5) with 2u + 3v. In fact it can make every column satisfying the rule, by taking xu + yv. We now know the exact set of outputs.

### Take this into Part III

The single row (1, 1, −1) detects the obstruction by a dot product. Suppose the columns came from observations and nobody told us the row. How could we discover it?

## Polynomial relations and approximation

Turn a possible equation into a list of unknown weights. Keep track of the allowed coefficients, how large they are, and what your test points can actually establish.

### Try it first

A device returns 1, 3 and 7 at inputs 0, 1 and 2. Find a quadratic rule through those readings. Must the next reading be 13?

### Work it out

Write the rule as a + bx + cx². At zero we get a = 1. The next two rows give b + c = 2 and 2b + 4c = 6. Subtraction gives c = 1 and then b = 1. This rule gives 13 at input 3.

But add x(x − 1)(x − 2) to the rule. The three observed values stay fixed. At 3 the new answer is 19. The prediction depended on the degree restriction.

### Take this into Part IV

The constant, linear and quadratic coefficients gave us a point in three dimensions. Insisting that they be integers turns the search for small coefficients into a geometric search among dots.

## The geometry of numbers

Use a cell to measure density, find a short arrow and eventually count the points on a circle. The hard step is often deciding how many descriptions of a point you have counted.

### Try it first

The integer moves (3, 1) and (−1, 3) form a square. Is the dot (1, 3) reachable? All three arrows have the same length.

### Work it out

The two moves are perpendicular with squared length 10. Dot the target with the first move and divide by 10. The first address is 6/10. Whole moves cannot reach the target.

The circle of squared radius 10 has eight dots, since the only squares adding to 10 are 1 and 9. Starting from (3, 1), quarter turns find four. Starting from (1, 3), they find the other four.

### Take this into Part V

One fractional reading ruled out membership. Turn that fraction into a rotation. Which dots return the hand to its starting position? For a review of the first four parts, visit page 290.

## Dual lattices and waves

A dot product supplies a turn count. A collection of turns can keep exactly the points you want. Here you will learn to design a test by deciding first which points must pass.

### Try it first

Keep a dot (x, y) of the integer grid precisely when x − y is even. Can two unit arrows give the answer with a single average?

### Work it out

Keep one arrow pointing right. Turn the other through (x − y)/2 turns. An even difference gives a whole turn count. An odd difference gives a half turn beyond a whole number.

> average = (1 + E((x − y)/2))/2.

The average is 1 for the desired dots and 0 for every other integer dot. The frequency arrow (1/2, −1/2) has integer dot product with each move of the selected grid, including (1, 1) and (1, −1).

### Take this into Part VI

Try multiplying the filter by weights before adding. For a finite picture the order is ours to choose. With infinitely many dots we will need a reason why our rearrangement is safe.

## Infinite series and Fourier analysis

A total can hide individual terms. Learn when changing the weights lets us recover them, and which changes of order preserve a sum.

### Try it first

A machine weighs dots by q raised to their squared distance, with 0 < q < 1. You know the line total θ(q). Can you find the weight on the square grid of all dots with even horizontal coordinate?

### Work it out

Write x = 2m. The squared distance is 4m² + y². The vertical list stays unchanged. The horizontal list uses q⁴ in place of q. The total is

> θ(q⁴) θ(q).

The finite rectangles factor first. Their totals converge because both line sums converge. As a second solution, multiply each original weight by the even-position filter on page 385. It keeps precisely the same dots.

### Bring the methods together

On page 422 you will build a table that detects a rule about three numbers. Find a short recipe for it, prove the price is optimal, and see what changes when the rule changes.
