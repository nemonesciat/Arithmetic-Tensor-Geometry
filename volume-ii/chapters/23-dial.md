# Inside the determinant

## The missing identity

Feed two identity matrices into Strassen’s seven-product recipe. The answer should be the identity matrix. Put a dial on the first product alone. At full strength it passes the product unchanged. At half strength it passes half the product to both of its destinations.

Set the dial to three quarters.

![The first product supplies four to each diagonal position. The other products subtract three from each. At three quarters both diagonal entries become zero.](figures/dial23.svg)

The entire answer disappears.

Why does reducing one contribution by a quarter erase the whole matrix? And if we sent in a different matrix, could we still recover it from the answer?

Keep the left input fixed at the identity. Leave the other six products at full strength throughout the experiment. Before varying the right input, we shall account for the missing ones.

## Where the four came from

Write I for the two-by-two identity matrix. With both inputs equal to I, the first product on page 356 is

> (a + d)(e + h) = (1 + 1)(1 + 1) = 4.

It goes to both diagonal entries P and S. Here is the complete calculation. The last four columns include the routing signs.

![Seven products with their signed contributions to P, Q, R and S for two identity inputs.](figures/ledger23.svg)

Cover the first row. The remaining entries sum to -3 in each diagonal column and zero in each other column. To restore the identity we need the whole 4. To make zero we need just 3.

At a dial setting t the answer is therefore (4t - 3)I. At t = 3/4 we have found a nonzero input I that gives the same answer as the zero matrix. This is enough to prove that the operation is singular.

## A question for every input

Let Y have rows (e, f) and (g, h). The left matrix is still I. Without interference the output is Y. Only the first product changes as we turn the dial.

The first product is 2(e + h). Replacing it by t times that amount changes each diagonal entry by 2(t - 1)(e + h).

The sum e + h is called the trace of Y. Write it as tr(Y). Call our altered operation F(t).

> F(t)Y = Y + 2(t - 1) tr(Y) I.

![The off-diagonal entries pass through. The same correction goes to both diagonal entries.](figures/trace23.svg)

Try rows (5, 2) and (-1, 3). The trace is 8. At three quarters the correction is -4. The new rows are (1, 2) and (-1, -1).

The trace is now zero. The difference between the diagonal entries is still 2. What was lost was the amount they had in common.

## One direction lost, three untouched

Work over the real numbers. Split Y into two pieces by setting m = tr(Y)/2 and Z = Y - mI. The trace of Z is zero because the trace of I is 2.

> Y = Z + mI,        F(t)Y = Z + (4t - 3)mI.

The dial leaves every trace-zero matrix fixed. How many independent ways can a matrix have trace zero?

![Three independent trace-zero matrices and the identity form a basis. Only the identity direction changes.](figures/basis23.svg)

The first three boards allow the two off-diagonal entries and the diagonal difference to vary freely. The last board adds the same amount to both diagonal entries. Together they give a basis of the four-dimensional space.

At three quarters the entire line of inputs Z + mI, with m varying, gives the same answer Z. Different trace-zero matrices still give different answers.

The kernel is exactly the line of scalar matrices. The image is the three-dimensional space of trace-zero matrices. Applying the altered machine a second time changes nothing. Such a map is called a projection.

## Past the point of collapse

On diagonal inputs there are just two coordinates to watch. Plot e horizontally and h vertically. Movement along the line e = h adds the same amount to both entries. Movement along e = -h keeps their sum zero.

![A square in the diagonal plane collapses onto the trace-zero line and then opens with the opposite orientation.](figures/fold23.svg)

In the basis on page 462, the full four-dimensional operation is diagonal. Its factors are 1, 1, 1 and 4t - 3. Their product gives

> det F(t) = 4t - 3.

Turn the dial down to 1/2. The last factor is -1. One direction has reversed and the operation is invertible again. For diagonal inputs the new pair is (-h, -e).

The machine at half strength gives the wrong matrix in general. It does, however, retain enough information to recover the input. Applying it twice returns the original matrix.

## How can a matrix have two ranks?

The first product contributes a multiple of I. As a two-by-two matrix, I has rank two. Yet page 450 says that an individual product gives a map of rank at most one. Where did the other rank go?

![The two-by-two identity is the output direction. The four-by-four contribution board has two identical nonzero columns.](figures/ranks23.svg)

The first rank asks how many independent columns occur inside a single output matrix. The second asks how many independent output matrices the product can produce as Y varies.

List the entries of Y in column order, e, g, f, h. The first product alone sends that list to

> 2(e + h) times (1, 0, 0, 1).

All its outputs lie on one line in four dimensions. The identity matrix is one point on that line. Its two independent columns can only grow or shrink together.

This distinction lets us replace Strassen’s first product by any device that reads one number and sends it along one fixed output direction.

## A rule for one changing product

Let A be a square matrix with columns a(1) through a(n). Let u be a fixed output column. Let b be a row of weights, so b(x) is one number obtained from a column x.

The product ub is the matrix whose jth column is b(j) times u. Give it a dial s and form A + s ub.

![In a three-column determinant one can take zero, one, two or three new columns. Every choice with two or more new columns vanishes.](figures/choices23.svg)

The determinant is linear in each column separately. Expand by choosing the old or the new part in each column. Taking two new parts produces two multiples of u in the same determinant. That term vanishes.

### Result 23.1    A rank-one change gives an affine law

The all-old choice gives det A. Every surviving change uses s exactly once. We have proved

> det(A + s ub) = det A + sD,

where D is the sum of the single replacements, including their weights b(j). No assumption about invertibility entered the proof. The graph is a straight line, possibly horizontal.

## Find the slope without expanding

Begin with A equal to the identity. If we replace column j of the identity by u, its determinant is u(j). Expand u in the coordinate directions. Every direction except j repeats another column.

Multiply by b(j) and add over j. This gives b(u), so

> det(I + s ub) = 1 + s b(u).

Now suppose A is invertible. Solve Ax = u. We may factor the altered map as

> A + s ub = A(I + s xb).

Taking determinants gives the matrix determinant lemma in the form we need.

> det(A + s ub) = det A times (1 + s b(x)).

### Which input disappears?

The altered map sends x to u times (1 + s b(x)). If b(x) is nonzero, setting s = -1/b(x) kills x. Conversely, any input y sent to zero satisfies y = -s x b(y). It lies on that same line.

In our experiment A is the identity operation on matrices, u is the matrix I, b(Y) is twice the trace and s = t - 1. Thus b(u) = 4. The formula returns 1 + 4(t - 1).

## A dial the determinant cannot hear

Send the pair (x, y) to (x + sy, y). Here u points horizontally and b reads the vertical coordinate. Reading the horizontal direction gives b(u) = 0.

![A unit square shears right as the parameter changes. Base and height stay one.](figures/shear23.svg)

The determinant stays 1 for every s. The upper side can travel as far as we please. We can undo the motion by using -s.

### Start instead with a singular board

Take a board with rows (1, 0) and (0, 0). A contribution with rows (0, 0) and (0, s) gives determinant s. A contribution with rows (0, s) and (0, 0) leaves the determinant zero.

In the first case the new product restores a missing direction whenever s is nonzero. In the second case every answer is still horizontal.

Both determinants obey page 465. The shortcut on page 466 that solves Ax = u requires an invertible A. The column argument keeps working even when that shortcut fails.

## Give every product a dial

Imagine a device with n input coordinates, n output coordinates and r products after one side of the recipe has been fixed. Product i reads b(i) from the input, multiplies the reading by a scalar c(i) and sends it along a column u(i).

Place the columns u(i) side by side in U. Stack the reading rows b(i) in B. Put the scalars down the diagonal of a square matrix C with zeros elsewhere.

![An input list goes through the reading matrix B, the diagonal matrix C and the output matrix U.](figures/path23.svg)

> A = U C B.

We read the operations from right to left. For Strassen’s recipe the four input entries produce seven readings, then seven scaled readings, then four outputs.

Page 465 says no individual dial can occur twice in a surviving determinant term. Each of the n columns supplies one dial. A surviving term must therefore draw upon n distinct products.

Which groups of n can carry a nonzero contribution? We shall first look at a device with two inputs and three products.

## Three routes through a plane

Take the three readings x, y and x + y. Send them along the directions (1, 0), (0, 1) and (1, 1), with strengths a, b and c respectively.

![The columns of the output board are sums of two arrows. Choosing the diagonal arrow twice gives zero area.](figures/plane23.svg)

The output board has rows (a + c, c) and (c, b + c). Its determinant is

> (a + c)(b + c) - c^2 = ab + ac + bc.

The three surviving terms correspond to the three pairs of products. In the last pair, the output columns (0, 1) and (1, 1) have determinant -1. The reading rows (0, 1) and (1, 1) also have determinant -1. The signs cancel.

### Disable one pair without removing a product

Change the third reading to x and keep its diagonal output direction. Products one and three now read the same coordinate. The new board has rows (a + c, 0) and (c, b).

Its determinant is ab + bc. Two independent output arrows cannot compensate for two identical input readings. The term ac is gone.

## Two determinants for each choice

Choose n products and call their set S. Keep them in increasing order. Form U(S) from the corresponding columns of U and B(S) from the corresponding rows of B. Both are square.

Turn off every other product. The determinant of the remaining device is

> det U(S) times det B(S) times the product of c(i) in S.

Why can we add these answers to recover the original determinant?

### Sort the expansion by its chosen products

Column j of the full board is a sum. Its contribution from product i is u(i) times c(i) times entry j of b(i). Expand the determinant one column at a time. Any repeated product gives proportional columns and disappears.

Group the surviving choices by the set of products they used. Switching off all products outside S keeps exactly the group for S. Indeed, n distinct choices from n available products must use every one of them.

Thus every surviving term belongs to precisely one group. Adding the displayed expression over all sets S gives det A. This is the Cauchy–Binet formula with the diagonal weights shown separately.

The order convention keeps the signs consistent. Exchanging two selected products reverses the signs of both smaller determinants and leaves their product unchanged.

## Four routes out of seven

Return to the identity as left input. Products 1, 2, 3 and 7 formed the active set for a different left input on page 451. Select those same four here. Put the other three dials at zero.

![The selected output columns and reading rows for products one, two, three and seven in column order.](figures/minors23.svg)

The output order is P, R, Q, S. The input order is e, g, f, h. The strengths are 2, 1, 1 and -1. These are the left factors of the original recipe at the identity.

The output determinant is -1. Expand along its last column. The only entry is the 1 at the top, with a negative sign and a remaining determinant of 1. The reading determinant is 1, as the workshop checks.

> (-1) times 1 times (2 times 1 times 1 times -1) = 2.

The group contributes 2 to the full determinant, although the full answer is 1. The other groups must have total contribution -1.

In particular, a group's contribution is a signed number. It need not lie between zero and the total.

## The quarter returns

Seven products offer 35 choices of four. With the identity on the left, only eleven choices give a nonzero contribution. The digits in each label are product numbers. The table groups equal contributions.

![Two groups containing product one contribute two each. Three further groups contribute one and six contribute minus one.](figures/groups23.svg)

The two groups containing product 1 contribute 4 together. Give product 1 its dial t again. Each of these groups contains its strength once, so their total becomes 4t. All other groups together supply 3 - 6 = -3.

> det F(t) = 4t - 3.

We first found the zero at three quarters by watching a single matrix disappear. We have now recovered it by counting signed contributions to four-dimensional volume.

### What had to cooperate?

A group needs independent input readings and independent output directions. Even when it has both, its contribution can be canceled by another group. The determinant sees the resulting sum.

This is why counting active products gave only part of the story in Chapter 22.

## What happens at the prime 2?

The identity det F(t) = 4t - 3 was obtained over the reals. The calculation on page 472 uses only integer coefficients, so we may reduce the polynomial modulo any prime.

![The critical dial setting in the fields with two, three, five and seven elements.](figures/prime23.svg)

Modulo 5 the inverse of 4 is 4. The critical setting is therefore 3 times 4, or 2. Substitution gives 4 times 2 minus 3, which is 5. It vanishes as required.

Modulo 2 the first product is already zero when the left input is I. Its left factor is 1 + 1. Turning its dial has no effect. The whole map stays the identity, and 4t - 3 reduces to the constant 1.

### Which argument travels?

On page 462 we divided the trace by 2. That proof cannot be copied into the field with two elements. Even the identity matrix has trace zero there. The line we separated from the trace-zero space now lies inside it.

The independent expansion on page 472 still applies. Two proofs of the same real identity have taught us different things about changing the arithmetic.

## Workshop    /    Turning one dial

### 1    Find the missing line

At three quarters a device returns the matrix with rows (2, 5) and (-1, -2). Give three different inputs with that output. Describe all of them. Could the same device return the identity matrix?

### 2    Reverse the dial

At half strength the device reverses one direction. Find the setting that undoes the operation at t = 2. Can the inverse be realized by a setting between zero and one?

### 3    A new direction

Start with the identity on the plane. Let u = (2, -1) and b(x, y) = x + 3y. Find the determinant of the operation that sends a vector v to v + s b(v) u. Where does it become singular? Exhibit a lost direction.

### 4    Repair a singular board

A three-by-three board has diagonal entries 1, 0, 0 and all other entries zero. Can one added rank-one board make it invertible? Explain without expanding the determinant.

## Workshop    /    Reading the groups

### 5    A sign check

On page 471 use the row e of the reading calculation, namely the row (1, 0, 0, 0), to remove one column. Compute the remaining determinant, including the sign of the expansion.

### 6    An absent group

Show that products 1, 2, 3 and 4 contribute zero together in the Cauchy–Binet sum. Look for a dependence among their output directions. You need not evaluate the reading determinant.

### 7    Two dials at once

Keep the identity on the left. Give product 1 strength t times its original strength and product 7 strength u times its original strength. All other settings remain at one. Use page 472 to determine the polynomial in t and u. Find the singular setting of t when u is zero.

### 8    One more prime

At the ordinary integer setting t = 4 the machine is invertible over the rationals. For which prime does the resulting matrix become singular after reduction? Find a nonzero input that disappears there.

## Worked solutions    /    1 through 4

### 1    Find the missing line

Call the displayed matrix Z. It has trace zero. The inputs Z, Z + I and Z - I all work. Every possible input has the form Z + mI with m real. The identity has trace 2, so it cannot occur as an output.

### 2    Reverse the dial

At t = 2 the scalar direction is multiplied by 5. To restore it we need a setting r with 4r - 3 = 1/5. Solving gives r = 4/5. This is between zero and one. All trace-zero directions remain fixed in both steps.

### 3    A new direction

Reading u gives 2 - 3 = -1. Thus the determinant is 1 - s. At s = 1 the vector u goes to u - u, the zero vector. Its multiples form the kernel.

### 4    Repair a singular board

The original image is one line. An added rank-one board supplies at most one more line. Every output of the sum belongs to their span, of dimension at most two. Three independent directions would be needed.

## Worked solutions    /    5 through 8

### 5    A sign check

The 1 is in row two and column one. The sign is negative. The remaining rows are (0, 0, 1), (0, 1, -1) and (1, 0, 1). Expanding along the top row gives 0 times 0 minus 1 times 1, or -1. With the original sign the answer is 1.

### 6    An absent group

In output order P, R, Q, S the first two directions are (1, 0, 0, 1) and (0, 1, 0, -1). They add to (1, 1, 0, 0), the fourth direction. Thus the output determinant vanishes.

### 7    Two dials at once

Group 1237 gives 2tu. Group 1456 gives 2t. Among groups with 7 but without 1, two give +u and four give -u. The remaining groups give 1 - 1 - 1 = -1.

> det = 2tu + 2t - 2u - 1.

For u = 0 the determinant is 2t - 1. It vanishes at t = 1/2. Setting u = 1 instead recovers the original 4t - 3.

### 8    One more prime

The determinant is 16 - 3 = 13. Only reduction modulo 13 kills it. The identity input gives 13I, which becomes zero in that field.

## Returning the left input to the problem

Until now the left matrix has been fixed at I for our dial experiments. Let it vary again. Each of the seven strengths becomes a linear expression in a, b, c and d. The reading rows and output directions stay fixed.

For example, the contribution from group 1237 on page 471 becomes

> -(a + d)(c + d)a(b - d).

Its two small determinants still multiply to -1. We have simply restored the four left factors. Adding all groups must reproduce (ad - bc)^2 by page 444.

### A test that can miss a mistake

Exchange the two output columns of every answer. In the four-entry list this exchanges two pairs of coordinates. The determinant is unchanged because the two sign reversals cancel.

Yet the identity times the identity now gives the matrix with rows (0, 1) and (1, 0). The recipe is wrong.

The matrix determinant lemma and the Cauchy–Binet formula gave us a necessary test. Even testing the determinant for every left input leaves errors that it cannot see.

Which smaller parts of a board should we inspect if we want to detect a mistake before it disappears into the full determinant?

### Notes and sources    /    Derived here

[30] Andrew Putman, The Cauchy–Binet formula, Theorem 0.1. Compare his proof with page 470. Our seven weights can be absorbed into the columns of U.
