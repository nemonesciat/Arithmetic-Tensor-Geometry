# A guide to both volumes

[Jump to Volume II](#volume-ii)

# Volume I

## Geometry and invariance

Draw a shape and change it. Which measurements tell the two drawings apart? The chapter links above return to the original arguments.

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

One fractional reading ruled out membership. Turn that fraction into a rotation. Which dots return the hand to its starting position? For a review of the first four parts, visit page 292.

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

Which measurements recover a signal? When may we rearrange an infinite sum?

### Try it first

A machine weighs dots by q raised to their squared distance, with 0 < q < 1. You know the line total θ(q). Can you find the weight on the square grid of all dots with even horizontal coordinate?

### Work it out

Write x = 2m. The squared distance is 4m² + y². The vertical list stays unchanged. The horizontal list uses q⁴ in place of q. The total is

> θ(q⁴) θ(q).

The finite rectangles factor first. Their totals converge because both line sums converge. The filter on page 387 keeps the same dots.

### Take this into Part VII

On page 472 the spikes kept their height while losing area. What if the width of the measuring strip could change too?

## Change, differentiation and reconstruction

Can a collection of area measurements tell us what happens at a single position?

### Try it first

A meter has reading A(x) = x² + 4. A second meter reads B(x) = x². Compare the changes in both readings between 1 and 1 + h. Which measurement can distinguish the meters?

### Work it out

The first meter goes from 5 to 5 + 2h + h². The second goes from 1 to 1 + 2h + h². Both changes are 2h + h². Their quotient by the step is 2 + h for h different from zero. Both slopes at 1 are therefore 2.

The extra 4 vanishes from every difference. A single reading at zero would tell the meters apart.

### Bring the methods together

In the workshop on page 755 a table records a rule about three numbers. Try to detect which information a cheaper representation of that table would have to lose.

## Fourier duality and summation

A bell and its frequency readings have the same shape. Which changes to the bell survive this comparison?

### Try it first

Make the standard bell three times as wide, then divide its height by three. What happens to its area? Predict the height of its transform at zero and at frequency one.

### Work it out

The horizontal and vertical changes cancel in the area. The transform at zero must therefore be one. The scaling rule on page 581 gives the whole answer. The widened bell alone has transform 3g(3m). Dividing by three leaves g(3m).

At frequency one the reading is the original height at position three. A wide input has a narrow transform, even after the area is restored.

### Bring the methods together

Try the two directions independently on page 583. Can one direction broaden while the other narrows without changing the total area?

## Zeta and the functional equation

Which part of the completed integral prevents us from reading both sides of the scale mirror directly?

### Try it first

At s = 2 the upper part A(2) uses ordinary width. The reflected label is −1. Does A(−1) exist? Does the full scale integral at −1 exist?

### Work it out

The upper part starts at one. Exponential decay pays for every fixed power there, so A(−1) exists. Below one the positive lamp stack grows like a reciprocal square root. The weight at −1 adds another reciprocal square root and the relative width contributes a further factor 1/t. The resulting size is comparable to 1/t².

The full integral diverges at zero. The formula on page 684 nevertheless gives B(−1) = A(−1) + A(2) + 1/2.

### Bring the methods together

Why does the proof on page 782 compare three heights at once? Try the two-height experiment on page 785.

## Volume II

### I · Arithmetic distance · Chapters 1–10

How can a large integer be small? Measure a determinant at every prime, then use the ordinary ruler to bound what the primes can take. Keep one nonzero minor in view. It will return in Chapter 31.

### II · Tensor powers and limits · Chapters 11–16

One wrong lamp and sixteen wrong lamps make different demands on the ruler. Put the sixteen errors at different addresses, then at the same address. Which answer survives repetition? Return to this experiment on page 986.

### III · Matrix multiplication · Chapters 17–30

Begin with seven products. Change one digit of the recipe. Did the output change? Did we merely choose new coordinates? By the end we can ask whether a sequence of reversible changes can approach a table from which there is no way back.

### IV · Measuring tensors · Chapters 31–44

Two cubes give the same cut ranks. Try a polynomial, then try squeezing each cube. If the origin lies outside a convex hull, draw the perpendicular from zero to its nearest point. What does its direction tell us? What does its length tell us? Keep the distinction when counting copies in Chapter 43.

### V · Geometry and arithmetic · Chapters 45–51

A bit travels around a three, four, five triangle for a price of six. A single error of size three beside one of size four costs five in ordinary length. Draw both pictures before asking where the two measurements enter the same inequality. Then ask how much squared length is needed to satisfy several primes at once.

### VI · The arithmetic of singularity · Chapters 52–57

The perpendicular to (1, 2) is (−2, 1). Their determinant is five. Reduce both arrows modulo five and find the multiple that carries one to the other. The same question follows us into fast multiplication. When two readings collapse into one, how many digits will separate them again?

### VII · The geometry of measurement · Chapters 58–65

Place three visitors on a line. Which placement best protects a single answer? Which maximizes the determinant? [Teaching guide and workshops](volume-ii/PART-VII.md).

### VIII · The height of what survives · Chapters 66–75

A fifth visitor turns a redundant report into an indispensable one. Follow the signed minors into height, entropy and complementary spaces. [Teaching guide and workshops](volume-ii/PART-VIII.md).

### IX · The geometry of compression · Chapters 76–85

A shorter relation can need more room. Start with the two rows from Chapter 75. Distinguish the space for the coordinates from the work of undoing a transformation. On pp. 1544–1546 ask who knows the signs when the trees are built. [Workshops and proofs](volume-ii/PART-IX.md).

### X · The arithmetic of interference · Chapters 86–97

Follow the middle pair of slips into the same drawer. The same meeting decides a discriminant, counts equal products and lets a listener measure a diagonal. [Reading routes and register of limits](volume-ii/PART-X.md).
