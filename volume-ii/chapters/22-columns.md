# The same map twice

## Two different ways to disappear

X and Y are matrices again. Before measuring a product at each prime, let us see which directions multiplication can erase. Put the column (1, 1) into a machine. It returns (6, 3). Put in (3, 0). It returns (6, 3) again.

Inside sits a matrix X with rows (2, 4) and (1, 2). Its rule is

> (u, v) goes to (2u + 4v, u + 2v).

![Two different columns have the same image. Their difference maps to zero.](figures/lost22.svg)

Subtract the inputs. The difference (2, -1) disappears. Any multiple of it may be added to an input without changing the answer.

Now give the machine a matrix Y with two columns. It returns XY. We may change the first column by one invisible multiple and the second column by another. Neither change disturbs the other column.

A single invisible direction in the original plane has given us two independent invisible directions among matrices.

## A matrix becomes a four-entry list

Return to the letters of Chapter 17. The rows of X are (a, b) and (c, d). The rows of Y are (e, f) and (g, h). Write P, Q, R and S for the four entries of XY in row order.

This time keep X fixed and read Y one column at a time.

![The first column e,g goes to P,R. The second column f,h goes to Q,S under the same matrix X.](figures/routes22.svg)

The first column of the answer is (ae + bg, ce + dg). The second is (af + bh, cf + dh).

Call the operation on the whole matrix L, for left multiplication by X. It takes the four numbers e, g, f, h to P, R, Q, S in that order.

### Why the order matters on paper

If we read across the rows, the two calculations are interlaced. Reading down the columns puts the two entries that travel together side by side. We have only changed where we write the numbers.

## A board with two copies of X

Read each output as one row of coefficients. In the row for P put a under e and b under g. The other two positions are zero. Repeat for R, Q and S.

![The matrix of left multiplication has two copies of X on the diagonal and zero off the diagonal.](figures/blocks22.svg)

The upper right block is zero because the second input column has no effect on the first output column. The lower left block is zero for the reverse reason.

### Read the rank before the determinant

Suppose the columns of X span a space of dimension r. In the upper half of the board we have r independent column directions. In the lower half we have another r.

A vector supported only in the upper half cannot cancel a nonzero vector supported only in the lower half. The two dimensions add.

> rank L = 2 times rank X.

The possible ranks are 0, 2 and 4. We saw the middle case on page 441. Four input coordinates left only two independent output directions.

## How the square appears

A term of the determinant chooses one entry from each row and uses each column once. Look again at the board on page 443.

Any choice crossing into a zero block contributes nothing. Within each copy of X there are two choices. Take the diagonal for ad or exchange the two columns for -bc.

![Two independent choices in the upper and lower blocks give the four signed determinant terms.](figures/signs22.svg)

A swap in either block reverses the sign. Two swaps restore it. The four choices therefore give

> det L = (ad)^2 - 2abcd + (bc)^2.

Factor the expression.

### Result 22.1    The determinant of left multiplication

> det L = (ad - bc)^2 = (det X)^2.

The exponent counts how many times the same map acts on independent columns. No lengths have been squared in the calculation.

If det X is zero, both sides vanish. We never divided by det X, so the argument includes the machine we began with.

## Which determinant did we just take?

Let X have rows (0, 2) and (1, 0). It sends (u, v) to (2v, u). Follow the two marked sides of a unit square.

![The horizontal unit arrow becomes vertical. The vertical unit arrow becomes horizontal and doubles. Their ordered area changes sign.](figures/flip22.svg)

The two arrows have exchanged their order around the origin. Their signed area has changed from 1 to -2. Left multiplication on all two-by-two matrices has determinant 4.

Now feed in Y with rows (3, 0) and (0, 1). The product XY has rows (0, 2) and (3, 0).

> det(XY) = -6,        det L = 4.

The first number belongs to one particular answer. It equals det X times det Y. The second belongs to the rule that takes every possible Y to its answer.

One describes signed area in a plane. The other describes signed volume in the four-dimensional space of inputs. Two reversals preserve the orientation of that space.

## A third column changes the power

Keep the same two-by-two X with determinant -2. Give its partner three columns. The output also has three columns. The operation is a linear map from six coordinates to six coordinates.

![One, two and three independent column positions produce one, two and three diagonal blocks.](figures/repeat22.svg)

There are three copies of X on the diagonal of its board. Each contributes -2. The determinant is -8. With only one column it was -2. With two it was 4.

### The general rule

An n-by-n matrix X can act on an n-by-m matrix Y. List the entries of Y column by column. Each of the m groups of n entries receives the same transformation X.

> det L = (det X)^m,       rank L = m times rank X.

For the determinant, a surviving choice stays inside every diagonal block. Its sign is the product of the signs within the blocks because different blocks never cross. For the rank, the output groups occupy disjoint positions.

The shape of the partner decides which exponent we see.

## A double root without two different roots

Let the first row of X be (1, 1) and the second row be (1, 1 + t). Subtract the first row from the second. The result is (0, t), so det X = t.

For two columns the determinant of left multiplication is t^2.

![The line t crosses zero. The parabola t squared touches zero. The two input columns each lose one direction at zero.](figures/touch22.svg)

The line changes sign at zero. The parabola touches zero and turns back. Both vanish at the same parameter value. We say the second polynomial has a double root there because it contains two factors of t.

### What actually disappears?

At t = 0 the column (1, -1) is sent to zero. Place this column in either position of Y and fill the other position with zeros. The two resulting matrices are independent and both disappear.

Here the root count and the number of lost directions agree. Before using one to predict the other, we should change the experiment.

## The same polynomial, a different loss

Compare two families of diagonal matrices. In the first family the diagonal entries are 1 and t^2. In the second they are t and t.

Both have determinant t^2. On two-column inputs both give determinant t^4 for left multiplication.

![At zero the first family keeps the top row of Y. The second family sends every entry to zero.](figures/loss22.svg)

Set t = 0. The first family keeps the top row of Y and erases the bottom row. Its operation has rank two. The second family erases both rows. Its operation has rank zero.

### Two kinds of information

The power of t records how the determinant vanishes along the chosen family. The dimension of the kernel counts the independent inputs lost at the chosen point. In one family a single coordinate per column is multiplied by t twice. In the other, both coordinates are multiplied by t once.

The determinant multiplies those factors together. To see where they went, keep the columns in view.

## What the prime sees

In the two families on page 448 put t = 3. The matrices now have diagonals (1, 9) and (3, 3). Both operations on two-column inputs have determinant 81. Work modulo 3.

The first operation keeps the top row. Each of its two entries has three possible values. The second operation gives only the zero matrix.

![Modulo three there are nine outputs for the first operation and one for the second. Modulo nine each gives eighty-one outputs.](figures/count22.svg)

Now work modulo 9. In the first operation the top row has nine choices in each position. In the second operation each entry can be 0, 3 or 6. There are four entries.

> 9^2 = 81,        3^4 = 81.

The output counts have caught up. Even now the sets differ. A 1 in the upper left is possible only for the first operation. A 3 in the lower left is possible only for the second.

A single determinant can agree at every prime while the attainable outputs differ.

## Freeze one side of a recipe

An algorithm for XY may first take a weighted sum of the entries of X and another of the entries of Y. It multiplies these two numbers and distributes the result among the output positions with fixed weights. Chapter 17 called this one product.

Freeze X. Its weighted sum is now a fixed scalar. Call it c. Put the four output weights into a column w. Write b(Y) for the weighted sum of the entries of Y.

> One contribution to L(Y) is c b(Y) w.

![Four varying input entries feed a single number. The resulting output is confined to the line through w.](figures/wire22.svg)

Every possible contribution lies on the line spanned by w. If c is zero this product contributes nothing at all. Call a product active when its frozen scalar is nonzero.

If only three products are active, every output belongs to the span of at most three columns w. It cannot fill four-dimensional space.

Whenever X is invertible, page 444 gives a nonzero determinant for L. At least four products must then be active. This is a test we can perform on a proposed recipe one input at a time.

## Seven products, four active

Take X with rows (1, -1) and (1, 0). Its determinant is 1. Substitute those four entries into the seven products on page 356. Keep Y free.

![The first, second, third and seventh products remain active. The other three left factors vanish.](figures/active22.svg)

Only four products remain active. Call their values m1, m2, m3 and m7, keeping the original numbering. Follow the distribution of signs on page 356.

> P = m1 + m7,        Q = m3,

> R = m2,        S = m1 - m2 + m3.

Substitution gives P = e - g, Q = f - h, R = e and S = f. These are exactly the entries obtained by multiplying directly.

Four active products meet the dimension bound. Here several frozen factors are 1 or -1. An implementation that already knows X can simply copy or negate a value. The active count measures how the original bilinear recipe carries the answer.

## Could four always be enough?

Suppose a single recipe used just four products for every pair of two-by-two matrices. Each of its four left factors would have to stay nonzero at every invertible X. Silencing even one would leave at most three active products.

Take the first left factor. It is a linear expression in the four entries of X. Write X as two rows u and v. Group the terms from each row.

> First factor = F(u) + G(v).

We can choose independent rows that make this expression zero. First suppose neither F nor G is zero.

Choose u with F(u) = 1. The equation G(v) = -1 describes a line missing the origin. It cannot be contained in the line through u and the origin. Pick a point v on it outside that line.

![The line G(v) equals minus one has a point outside the line spanned by u.](figures/avoid22.svg)

The rows are independent, so X is invertible. Yet its first factor vanishes. The proposed recipe cannot work.

## Even with only two choices

In the plane over the field with two elements, a line has just two points. Does the argument on page 452 still work?

The equation G(v) = -1 still has two solutions. Choose a coordinate with nonzero coefficient. Set the other coordinate freely to 0 or 1 and solve for the chosen coordinate. Neither solution is zero.

![The two solutions of the second coordinate equal to one are distinct and nonzero. At most one lies on the line through u.](figures/binary22.svg)

The line through u contains only zero and u. At least one solution remains outside it. More generally, over any field a multiple of u satisfying G(v) = -1 is unique if it exists, while the free coordinate gives at least two choices.

### What if one row is missing?

If only F is nonzero, choose a nonzero u in its kernel and complete it with any independent row v. If only G is nonzero, reverse the roles. If both vanish the product was silent from the start.

This finishes a second proof that four products cannot suffice. Page 359 reached the same conclusion by studying the space of output boards. Chapter 17 needed further work to reach seven. The square in the determinant alone never counted seven products.

## Workshop    /    Seeing the blocks

### 1    Find both missing directions

Use X from page 441. Write two independent two-by-two matrices that it sends to zero by left multiplication. Explain why every matrix it sends to zero is a combination of those two.

### 2    Read across instead

Order the input coordinates as e, f, g, h and the outputs as P, Q, R, S. Write the four rows of the new coefficient board. Which two exchanges take the board on page 443 to this one? What happens to its determinant?

### 3    A third reversal

An operation on two-entry columns has determinant -3. It acts on each column of a two-by-five matrix. What is the dimension of the input space? Find the determinant of the whole operation and the determinant of its inverse.

### 4    Multiplication from the right

Fix a two-by-two matrix Z and let Y vary over three-by-two matrices. The rule sends Y to YZ. Which entries should travel together? Find the determinant of the six-dimensional operation.

## Workshop    /    Counting what survives

### 5    The number of preimages

Return to the two operations on page 449. Modulo 3, how many input matrices give the zero matrix in each case? Repeat modulo 9. Explain your answers by counting the choices for individual entries.

### 6    A root of any order

Let X have diagonal entries 1 and t^5. Find the determinant of left multiplication on two-by-two matrices. How many independent directions disappear at zero? What changes if the exponent 5 is replaced by a positive integer k?

### 7    Test the seven products again

Freeze X at the identity matrix. Which of the seven left factors on page 356 are active over the rationals? Which are active over the field with two elements? Does the dimension bound distinguish the answers?

### 8    Silence a particular product

A proposed recipe contains a left factor a + 2b + 3c + d. Find an invertible integer matrix that silences this factor and has determinant 1 or -1. Why does the same example work modulo every prime?

## Worked solutions    /    1 through 4

### 1    Find both missing directions

Use the column (2, -1) in the first position and zeros in the other. For the second matrix put that column in the second position instead. To disappear, a column must satisfy u + 2v = 0, so it must be a multiple of (2, -1). The two multiples can be chosen separately. They are exactly the two coefficients in the desired combination.

### 2    Read across instead

The rows are (a, 0, b, 0), (0, a, 0, b), (c, 0, d, 0) and (0, c, 0, d). Exchange columns two and three to change the input order. Exchange rows two and three to change the output order. Each exchange negates the determinant. Together they leave it unchanged.

### 3    A third reversal

There are ten entries. Five independent copies give determinant (-3)^5 = -243. The inverse has determinant -1/243 because composing the two operations gives the identity.

### 4    Multiplication from the right

Keep the entries of each row together. If we write a row as a column, its new entries are obtained by applying the transpose of Z. There are three copies. Transposition preserves the determinant, so the result is (det Z)^3.

## Worked solutions    /    5 through 8

### 5    The number of preimages

Modulo 3 the first operation requires a zero top row and allows any bottom row. That gives 9 inputs. The second sends all 81 inputs to zero.

Modulo 9 the first allows any bottom row and requires a zero top row, giving 81 choices. In the second, each entry must be 0, 3 or 6. The four choices of position give 3^4 = 81 inputs.

### 6    A root of any order

The determinant is t^10. Exactly two directions disappear at zero, one for each column. Replacing 5 by k gives t^(2k) and still only two lost directions.

### 7    Test the seven products again

The left factors in order are 2, 1, 1, 1, 1, -1 and -1. All seven are active over the rationals. In characteristic two the first vanishes and the other six survive. Both counts meet the lower bound of four. The bound alone cannot predict the exact count.

### 8    Silence a particular product

Take the diagonal entries 1 and -1 and both other entries zero. The left factor is zero and the determinant is -1. Reduction preserves the zero and keeps the determinant nonzero at every prime, including 2.

## Three exponents worth separating

For the operation on two-column inputs the determinant is squared. That 2 counts columns. A third column changes it to 3.

For the family on page 448 the determinant of the whole operation vanishes to order four at zero. That 4 counts factors of t along the chosen path. A different path can change it without changing the matrix at zero.

The exponent of matrix multiplication asks how the cost of the best algorithms grows as the side length grows. We have kept the side length fixed through most of this chapter. Neither of the preceding counts settles that question.

### What a single product can change

Hold X fixed once more. The board of an active product has every column on the same line. Add a multiple of this board to the board of the whole operation.

The determinant of a four-by-four board might seem able to produce four powers of that multiple. But what happens to any determinant term in the column expansion that takes two columns from the added board?

Those two columns are proportional. A determinant with both of them vanishes.

The next step is to see how much of an entire recipe can be recovered by varying its products one at a time.

### Notes and sources    /    Derived here

[27] V. Strassen, Gaussian Elimination Is Not Optimal. The seven products on page 356 supply our example. The squared determinant follows from the two columns alone.
