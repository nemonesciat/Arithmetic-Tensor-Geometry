# Which arrows read whole numbers?

## A dot with two addresses

Find the dot (1, 2) on graph paper. Now imagine that you can travel only by the two moves from page 198. You can take either move backward.

> a = (5, 0)       b = (−2, 1).

One a and two b moves get you there. The address in the new moves is also (1, 2). A lucky accident! Try (8, 1) instead. How many times must you use each move?

![Two horizontal moves followed by one slanted move reach the point (8,1) from the origin.](figures/walk18.svg)

Only b changes the height. You need one net b move, which carries you two steps left. You must have traveled ten steps right to finish at eight. That takes two copies of a.

### Keep the reasoning

Suppose w = (x, y) has address (m, n). You know n at once. Undo its sideways contribution to find m.

> n = y       m = (x + 2y)/5.

Try (0, 1). The formula still gives an answer. What is a fraction doing in an address?

## A fraction tells us where we are

The address of (0, 1) is (2/5, 1). A whole b move takes us to (−2, 1). Two fifths of a would carry us the rest of the way. Our rules allow only whole moves, so this point is missing from the lattice.

Now try the same formula along a horizontal row. Keep y at 1 and increase x by one step each time.

![At height one the address m increases from zero to one in fifths as x runs from minus two to three. Only the endpoints belong to the lattice.](figures/fifths18.svg)

The first address increases by one fifth per step. The second stays at 1. After five steps we have reached the next lattice point on this row.

### A test for membership

Take any point of the real plane. If both readings are integers, make that many of the two moves. You will reach the point. Conversely every point reached by whole moves has two integer readings.

> Try (0, 5) and (5, 0) before going on.

Their addresses are (2, 5) and (1, 0). Both belong. A single reading can miss a problem, though. The point (0, 1) passed the height test and failed the first test.

## Build a ruler for one move

We want an arrow u whose dot product with w gives the first address m. Suppose we have forgotten the formula. What must happen on a single a move? On a single b move?

> u · a = 1       u · b = 0.

Write u = (h, k). The first equation gives 5h = 1. The second gives −2h + k = 0. So h = 1/5 and k = 2/5.

![Three parallel lines x plus twice y equals zero, five and ten. Moving along b keeps the first reading constant.](figures/levels18.svg)

Each line joins points with the same first reading. A b move slides us along a line. An a move takes us to the next line. Notice which direction u must be perpendicular to.

### Your turn

Find v that reads the second address. Decide what v · a and v · b must be before you solve for its entries. Then check both arrows on (8, 1).

## A tempting shortcut fails

For the second reading we want v · a = 0 and v · b = 1. The first forces its horizontal entry to vanish. The second sets its vertical entry to 1. We have found

> u = (1/5, 2/5)       v = (0, 1).

On (8, 1) they give (8 + 2)/5 = 2 and 1, just as we found by walking.

### Why did we ever need equations?

On page 237 we simply divided a basis arrow by its squared length. Try it here. The squared length of a is 25. Dividing gives (1/5, 0). Its dot product with a is exactly 1. So far so good.

![The arrow a divided by 25 reads one on a but minus two fifths on b. The corrected arrow u reads one and zero.](figures/correction18.svg)

The false reading on b explains the error. Each b step would change our count of a steps. Adding 2/5 to the vertical entry compensates for the sideways motion of b.

The old shortcut worked because the other move was perpendicular. In a slanted cell we have to ask which move the measurement should ignore.

## How many arrows give integers?

Let L be our lattice. Consider all the arrows t in the plane with the following property.

> t · w is an integer for every w in L.

These arrows form the dual lattice, written L* and read “L star.” We will justify the word lattice in a moment. There seem to be infinitely many tests to run.

### Test just two points

If t passes every test, it passes on a and b. Call the two integer results r and s. Now start with just those two successes. For any integers m and n we get

> t · (ma + nb) = mr + ns.

That is an integer. Two successes guarantee all the others.

### Try the test by hand

Take t = (3/5, 1/5). Its dot products with a and b are 3 and −1. What does t read on the dot with address (2, 1)?

The address gives 2 × 3 − 1 = 5. The point is (8, 1), so we can check directly. The dot product is (24 + 1)/5 = 5.

There is another way to get exactly those two test results. Combine the two arrows we already found. Compute 3u − v. Does it merely give the same answers, or is it the very same arrow?

## Have we found all of them?

Three copies of u give (3/5, 6/5). Subtract v and we get (3/5, 1/5), exactly t. Let us see why that had to happen.

Suppose t passes the tests on a and b with readings r and s. Build a second arrow ru + sv. Compare them on the two moves.

![A table shows that t and ru plus sv both read r and s on the two moves. Their difference reads zero twice.](figures/equalread18.svg)

Their difference is perpendicular to both a and b. In the plane a nonzero arrow has only one line of perpendicular directions. Our two moves are independent. The difference must therefore be zero.

> t = ru + sv.

Conversely any integer combination of u and v passes both tests. And u and v are independent. If ru + sv is zero, dotting with a gives r = 0 and dotting with b gives s = 0.

We have proved that u and v are a basis of the dual lattice. We call them the dual basis to a and b.

### Pause here

Can you say why the words “in the plane” mattered? Imagine placing the entire drawing flat on a desk. An arrow pointing straight up from the desk would have escaped both tests.

## Put the four tests in a matrix

Put a and b in the columns of B. Put u and v in the columns of D. To dot each original arrow with each new arrow, turn the columns of B into rows. The prime mark means transpose, as on page 63.

![The transpose of B times D gives the identity. The transpose of B times B gives a Gram matrix with entries 25, minus 10, minus 10 and 5.](figures/pairing18.svg)

Read the top row of the first answer. The move a registers once on u and zero times on v. Together the four tests give the identity matrix I.

### Two questions for the same matrix

The Gram matrix B'B asks about the lengths and angles of the original moves. Its off-diagonal entry is −10. That number is the sideways effect we saw on page 299 before dividing by 25.

The matrix B'D asks how the new arrows read the old moves. We chose D precisely to give the identity.

A matrix that undoes multiplication by B' is called its inverse. Since our two moves span the plane, B' is invertible. Our equation says D is the inverse of the transpose of B. This is often called the inverse transpose.

## Two cells on one scale

Before using the matrix rule, calculate both areas from the arrows themselves. The old cell has base 5 and height 1. For the new cell use v as the base. Its length is 1. How far sideways does u go?

![Two cells on the same scale. The original has horizontal base five and height one. The dual has vertical base one and width one fifth.](figures/cells18.svg)

The horizontal reach of u is 1/5. That is the perpendicular height above a vertical base. The dual cell has area 1/5.

### What does covolume measure?

Covolume is the volume of one fundamental cell. Here volume means area. Five dual cells have the area of one ordinary unit square. How many have the area of one original cell?

> 5 divided by (1/5) equals 25.

The word “dual” can suggest two equal partners. The two areas can be very different. What we have seen so far is that their product is one.

Would this still happen if we chose a different pair of moves, with neither arrow horizontal or vertical?

## Why the product is one

Take any two independent moves in the plane. The four tests still say B'D = I. We can find D because B' is invertible. The argument on page 301 proves that its columns generate the entire dual lattice.

Take determinants, using page 205.

> det(B') × det(D) = det(I) = 1.

Transposing a two-by-two matrix exchanges the two off-diagonal entries. Their product stays the same, so the determinant stays the same. Taking absolute values gives

> |det B| × |det D| = 1.

The factors are exactly the two cell areas. This is the reciprocal covolume formula.

### The same argument in more dimensions

Take d independent moves in real space of dimension d, using the ordinary dot product. The inverse transpose supplies d arrows. Each one reads one move and ignores the rest. Matching the d readings determines an arrow uniquely. Indeed a difference perpendicular to every basis arrow is perpendicular to every combination, including itself.

In dimension d the same determinant rules hold for products and transposes. The calculation gives the same result for volumes.

### Check the assumption

A single line of dots in the plane has no two-dimensional basis cell. We could work on the line itself. We must say which space we are using.

## What happens on the return trip?

Start with the dual lattice. Which arrows have integer dot product with every point of that grid?

The original arrows a and b certainly work. The dot product is symmetric. Here is the table read in the opposite order.

> a · u = 1       a · v = 0.

> b · u = 0       b · v = 1.

In other words a and b do for u and v exactly what u and v did for them. By the full basis argument on page 301, every arrow that works is an integer combination of a and b. We have proved double duality.

> (L*)* = L.

### Could we have used area alone?

Two trips restore the original area. That observation alone leaves room for many different grids. For instance the square grid with moves (1, 0) and (0, 1) has area one. So does the rectangular grid with moves (2, 0) and (0, 1/2).

The point (1, 0) belongs to the first grid and is missing from the second. What identified our original lattice exactly was the table of pairings.

### A useful test

If a point is missing from L, at least one arrow of L* must give it a fractional reading. For (0, 1) on page 297, u gives 2/5.

## How does the dual move?

Turn an entire lattice through a quarter turn. What should happen to its dual? Turn the measuring arrows through the same angle. Every dot product survives. The turned arrows pass the four tests, so they are the new dual basis.

Now take the ordinary square grid and stretch it horizontally by three. The first move becomes (3, 0). To read that move as one, the horizontal measuring arrow must become (1/3, 0).

![Three panels compare the unit grid, a grid stretched threefold horizontally and its dual with horizontal steps of one third.](figures/stretch18.svg)

The vertical arrows stay put. The cell areas change to 3 and 1/3.

### Try a slanted arrow

Suppose a move is (x, y) and its measuring arrow is (h, k). Stretch the move to (3x, y) and change the measuring arrow to (h/3, k). Check the reading.

> (3x)(h/3) + yk = xh + yk.

This works for every pair. Rotation preserves readings when both partners turn together. A stretch preserves them when the measuring arrow compensates in the stretched direction. Reciprocal covolumes survive both experiments.

## Workshop • find the missing move

### 1   A dot that nearly belongs

Return to a = (5, 0) and b = (−2, 1). Test (4, 3) and (4, 2). For a point that fails, exhibit a dual arrow that detects it. Find the nearest lattice point on the same horizontal row.

### 2   Make a dual pair

Start again with a = (2, 0) and b = (1, 3). Find u and v by solving the four tests. Check the two areas. Show where the shortcut of dividing a by its squared length fails.

### 3   Change the moves

Keep the lattice in exercise 2. Replace b by b + 2a. Explain why the lattice stays the same. Find the new dual basis in terms of u and v before computing its coordinates.

### 4   Area one

A lattice is called self-dual when it equals its dual. Full rank means the lattice spans the ambient space. Must a full-rank self-dual lattice have covolume one? Does every lattice of covolume one qualify? Test the rectangle on page 305.

### 5   Hear a fraction

For the lattice in exercise 1 take t = (1/10, 1/5). Find its readings on a and b. Starting at zero, take repeated a moves and record only the fractional part of each reading. What is the shortest positive number of a moves that returns the fraction to zero?

## Solutions • finding the arrows

### 1   A dot that nearly belongs

The first reading at (4, 3) is (4 + 6)/5 = 2. The second is 3. We can check by making two a moves and three b moves.

At (4, 2) the first reading is 8/5. The arrow u = (1/5, 2/5) detects the failure. Along this row x + 4 must be a multiple of five. The neighbors are at x = 1 and x = 6. Moving right two steps to (6, 2) is the shorter trip.

### 2   Make a dual pair

Write u = (h, k). We need 2h = 1 and h + 3k = 0. Thus h = 1/2 and k = −1/6. For v the first entry must be zero and three times the second entry must equal one.

> u = (1/2, −1/6)       v = (0, 1/3).

The original cell has area 2 × 3 = 6. Using the vertical base of length 1/3 gives the dual area (1/3)(1/2) = 1/6. Dividing a by 4 gives (1/2, 0), which incorrectly reads 1/2 on b.

### 3   Change the moves

We can recover b by subtracting two a moves. The new second move reads 2 on u and 1 on v. Subtract twice v from u to cancel the unwanted 2. This leaves the reading on a unchanged.

> u − 2v = (1/2, −5/6)       v = (0, 1/3).

## Solutions • returning to zero

### 4   Area one

If a lattice equals its dual, its positive covolume C satisfies C × C = 1. Therefore C = 1.

The rectangle with moves (2, 0) and (0, 1/2) has area one. Its dual has moves (1/2, 0) and (0, 2). The first of these is missing from the original lattice. Equal covolumes leave open the question of which points belong.

### 5   Hear a fraction

Dotting t with a gives 1/2. Dotting it with b gives −2/10 + 1/5 = 0. After m copies of a the reading is m/2. The fractional parts alternate.

> 0,   1/2,   0,   1/2,   0,   1/2,   …

Two a moves bring the fraction back to zero. Any number of b moves can be added without changing the reading. Doubling t gives u, a member of the dual lattice.

### A question to carry forward

Imagine a hand on a clock. A reading of one means one complete turn. A reading of one half sends the hand to the opposite side. A negative reading turns it backward.

Start the hand pointing up. Choose a measuring arrow. At each lattice point, turn the hand from its starting position by the dot product with that point.

Which arrows leave the hand pointing up everywhere? What might we learn from the arrows that make it alternate between up and down?
