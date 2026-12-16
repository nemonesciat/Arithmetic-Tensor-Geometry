# Workshop I · Build a test and prove its cost

## Three dials, one light

A box has three dials. Each shows 0, 1 or 2. A light turns on when the third dial shows the remainder of the sum of the first two upon division by three.

> T(a, b, c) = 1 if a + b ≡ c modulo 3, and 0 otherwise.

Set the first dial to 1. With rows labeled by b and columns by c, the bright cells are (0, 1), (1, 2) and (2, 0). Draw the other two slices before going on.

![The center slice has three marked entries. Fill the two outside slices by the same addition rule.](chapters/figures/dials27.svg)

### What counts as a recipe?

One term is a product f(a)g(b)h(c). Each function sees just one dial and returns a complex number. We can choose the functions freely and add terms. The answer must agree exactly with the light on all 27 settings. The cost is the number of terms.

This is the tensor rank question from page 94, now allowing complex entries. We count products of lists.

### Start with a price you can defend

One term can mark a single bright cell. Give each dial a list that is 1 at its required setting and 0 elsewhere. Multiply the three lists. There are nine bright cells, so nine terms suffice.

Can you do better? Before turning the page, write down an upper bound and a lower bound. Even a wide gap gives you two places to work.

## Make a cheaper recipe

Look at the test a + b − c. We want 1 on multiples of three and 0 on the other integers. Page 321 gives a three-arrow average that does exactly that.

Let w = E(1/3). Then w³ = 1 and 1 + w + w² = 0. For n = a + b − c the light is

> (1 + w^n + w^(2n))/3.

At (2, 2, 1) the exponent n is 3. The average is 1. At (2, 2, 0) it is 4. Removing whole turns gives the three directions 1, w and w². The average is zero.

### Does this meet the rules?

The expression still mentions all three dials together. For j equal to 0, 1 or 2 split the jth term by the exponent law.

> (1/3) w^(jn) = (w^(ja)/3) × w^(jb) × w^(−jc).

Now each parenthesized list sees only its own dial. The j = 0 term is constant, and it counts as one term. We have an exact recipe of cost three.

### What is still missing?

We used the symmetry of the problem. A cheaper recipe might use lists with no visible symmetry at all. To rule out cost two, we need a measurement that works on every allowed recipe. Return to the flattening on page 50.

## Rule out every cheaper recipe

Make a matrix with three rows labeled by a and nine columns labeled by the pair (b, c). Keep only the three columns with b = 0. The first block is highlighted below.

![A three by nine matrix has the three columns of the identity highlighted. The remaining two blocks permute those columns.](chapters/figures/cut27.svg)

Indeed, when b = 0 the light is on precisely when a = c. The three columns are independent. The full matrix has rank at least three.

### What can one term do?

For fixed b and c, the column supplied by f(a)g(b)h(c) is a multiple of the same list (f(0), f(1), f(2)). The multiplier is g(b)h(c).

If there were two terms, every column would lie in the span of two lists. That contradicts the three independent columns we found. Together with page 498 this proves the exact cost is three.

### State the scope of the answer

We proved tensor rank three over the complex numbers. The lower bound works over the reals too. The three-term recipe uses complex entries. It does not settle the minimum if every list must be real.

### A question for your own notebook

Give the dials six settings, 0 through 5. Change the rule to 2a + b ≡ c modulo 6. Try to beat six terms. Which dial gives the strongest lower bound? Decide before checking the next page.

## The choice of cut matters

If we put a alone on the row side, we see only three distinct rows. Adding 3 to a leaves 2a unchanged modulo 6. A weak lower bound here might tempt us to search for a three-term recipe.

Put b alone on the row side instead. Keep the columns with a = 0, in order of c. The resulting six columns form the identity matrix. The price is at least six.

The six-arrow average from page 321 works with n = 2a + b − c. Use w = E(1/6) and j from 0 through 5. Each term splits into the three factors

> (w^(2ja)/6) × w^(jb) × w^(−jc).

So six terms suffice. The change in the first dial weakened one test while leaving the true cost unchanged.

### Take this method to another problem

Write down the input sets, the permitted coefficients and the price of one term. Build a table small enough to check by hand. Give a first recipe, even an expensive one.

Next look for a symmetry that splits a joint rule into separate factors. For a lower bound, try more than one flattening. Record which columns certify independence. If the prices disagree, say exactly what gap is left.

### Try one more change

Keep six settings and change the rule to 2a + 2b ≡ c modulo 6. Which outputs are impossible? Can you shrink the table, solve a smaller problem and extend the answer back to all six settings?

## A smaller problem hiding inside

When the rule is 2a + 2b ≡ c modulo 6, every odd output c is impossible. For even c write c = 2d. The rule becomes

> a + b ≡ d modulo 3.

To see why, the original condition says 6 divides twice the difference a + b − d. That is equivalent to 3 dividing the difference itself.

### Extend the smaller recipe

Use the three terms from page 498. On the first two dials repeat each list twice, so the settings 3, 4 and 5 act just like 0, 1 and 2. On the third dial place the old entries at positions 0, 2 and 4. Fill positions 1, 3 and 5 with zeros.

This is a legal three-term recipe. It gives zero at every impossible output. To prove optimality, fix b = 0 and compare a = 0, 1, 2 against c = 0, 2, 4. The resulting identity matrix has rank three.

### A project to try independently

Choose a positive integer N for the number of settings and integer multipliers r and s. Explore the rule ra + sb ≡ c modulo N. First predict the cost for N = 12 with r = 4 and s = 6. Can the two input dials together reach more outputs than either one can reach alone?

Try putting c on the row side. For each reachable output, keep a column that produces it. What lower bound does that give? To match it, look for a clock whose number of positions equals the number of reachable outputs.
