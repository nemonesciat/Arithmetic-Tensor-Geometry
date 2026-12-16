# From equations to tensor powers

## A curved rule in a straight table

Start with a number x. Double it, square the original number, and ask whether the two results agree. You can probably find both solutions in your head. Keep them to yourself for a moment.

Imagine a machine that can only multiply its inputs by fixed weights and add. Give it x and it cannot square x. Give it a list containing x and x², though, and it can perform this test in one step.

> (−2, 1) dotted with (x, x²) gives x² − 2x.

![The parabola through (0,0), (1,1) and (2,4) meets the line of slope two at the two solutions.](figures/curvecheck.svg)

The points (x, x²) trace a parabola. The machine tests whether a point is on the straight line through (0, 0) and (2, 4). Those are precisely the intersections. The numbers we wanted were 0 and 2.

### What did the machine get for free?

Someone had to supply x². Recall the two copies of a list on page 43. Make the same construction with (1, x) and you get (1, x, x, x²). Now the square is an entry we can select. As with the three lamps on page 39, choosing what to put in a longer list lets a linear measurement detect a nonlinear rule.

## A restriction on the weights

Now ask whether x² = 2. To test a constant term as well as a square, add a permanent first coordinate equal to 1.

> (−2, 0, 1) dotted with (1, x, x²) gives x² − 2.

Try x = √2. The result is exactly zero. We have found a relation among the three numbers 1, √2 and 2, using only integer weights.

### Why specify the weights?

Suppose we allow arbitrary real weights. Then for any real x we can take the pair (−x, 1) and pair it with (1, x). It always gives zero. We have hidden the number we want to understand in the coefficients of the test itself.

From now on our tests use rational weights. A rational number is a ratio of two integers with nonzero denominator. If a finite list of rational weights gives zero, multiply every weight by the product of the denominators. We get integer weights giving zero too.

### The rule for a meaningful relation

The weights must not all be zero. This sounds harmless, but the next few pages will show how a test with nonzero weights can still say nothing about the input if we list the same quantity twice.

> Ask two questions whenever someone claims independence. What are the objects? Which numbers are allowed as weights?

## Why two entries are not enough

Could rational weights already make 1 and √2 cancel? If a + b√2 = 0 and b is nonzero, then √2 = −a/b. The right side is rational. Let’s prove this is impossible.

### The prime from Chapter 1 returns

Suppose √2 = m/n with the fraction reduced to lowest terms. Squaring gives m² = 2n². Thus m² is even. The square of an odd number is odd, so m must be even too. Write m = 2k and substitute.

> 4k² = 2n²       hence       n² = 2k²

Now n is even as well. Our supposedly reduced fraction still has a common factor of 2. That contradiction proves √2 is irrational.

If b is zero, the original relation forces a to vanish too. So the two entries are linearly independent over the rationals.

![The list 1 and square root of two has no rational cancellation. Appending the square makes the last entry twice the first.](figures/rootlist.svg)

The first two entries resisted every rational linear test. The third entry gives a relation immediately. The difference is the degree of the test we allowed.

## How far must we look?

A polynomial in one variable is a finite sum of powers of that variable multiplied by coefficients. Include the constant term as power zero, with value 1. The degree of a nonzero polynomial is the largest power whose coefficient is nonzero.

> 3x² − 5x + 1       has degree 2.

Fix a nonnegative whole number d. Write a list beginning at 1 and ending at the dth power of x. A rational weighted sum of this list is exactly the value at x of a rational polynomial of degree at most d, or the zero polynomial.

### Three different outcomes

A rational number m/n already satisfies a degree-one equation, nx − m = 0. The number √2 first satisfies one at degree two. Both are called algebraic over the rationals.

A number is transcendental over the rationals if no nonzero rational polynomial of any degree vanishes there. Equivalently, every finite list of its successive powers beginning with 1 must be linearly independent over the rationals.

### The word “every” again

On page 17 we saw how one rotation test could fool us. The same issue returns here. Excluding all relations of degree at most 100 would be a strong result. It would leave degree 101 open.

Can we build all the coordinates needed for a test of any chosen degree without inventing a new rule each time?

## A multiplication table of powers

Take the arrow v = (1, x). Form its tensor product with itself using the rule on page 46. Each entry is a row choice times a column choice.

![Tensor square of (1,x) has rows (1,x) and (x,x squared). The off-diagonal x entries are highlighted.](figures/powergrid.svg)

For three copies each address is a three-bit string. Each 0 contributes a factor 1. Each 1 contributes a factor x. Thus 101 selects x × 1 × x, which is x².

### The general recipe

Use d copies. An address containing j ones gives the jth power of x. Every power from zero through d occurs, since we can choose exactly j of the d positions to contain ones. This repeated tensor product is called a tensor power.

There are 2 raised to the power d addresses, but just d + 1 different formal powers. For particular inputs even these can coincide. At x = 1 every entry is 1.

The tensor power supplies all the coordinates needed for degree d. It also introduces a great deal of repetition. Now we must decide what those repeats mean.

## A cancellation that proves nothing

Read the four entries of the tensor square in row order. They are 1, x, x and x². Try this test.

> (0, 1, −1, 0) dotted with (1, x, x, x²) = 0

We used nonzero integer weights. Did we just prove that every number is algebraic?

### Collect like terms first

The polynomial obtained from those weights is x − x. After collecting terms, every coefficient vanishes. The relation holds because of how we arranged the table. It reveals nothing special about the particular number x.

![The weights of the two x entries add to zero. All three collected coefficients vanish.](figures/gather.svg)

Compare the weights (−2, 0, 0, 1). The collected coefficients are −2, 0 and 1. This polynomial survives as a nonzero expression. Its value vanishes exactly when x is √2 or −√2.

### A distinction from Chapter 7

When checking an algorithm we wanted a polynomial identity, true for every input. To certify a number as algebraic we need a nonzero polynomial that vanishes at that particular input. The same cancellation that helped us on page 108 can now mislead us.

## Symmetry has a price

Reorder the three slots of a tensor cube of (1, x). The entry at 101 moves to an address with the same number of ones. Its value stays x². An array unchanged by every permutation of its slots is called a symmetric tensor, with the same coordinate space used in every slot.

![The eight addresses of the tensor cube fall into four groups of sizes one, three, three and one.](figures/cubegroups.svg)

To evaluate polynomials, we can keep a single copy of each formal power. Add the weights in its group. This keeps the value of every weighted test.

### Does it keep Euclidean size?

Set x = 2. The grouped list is (1, 2, 4, 8). Its squared length is 1 + 4 + 16 + 64 = 85. The eight-entry tensor has squared length

> 1 + 3 × 4 + 3 × 16 + 64 = 125.

We can preserve squared size by multiplying each representative by the square root of its group size. But now the middle entries carry a factor of √3. Grouping rational coefficients without that rescaling is often more convenient in arithmetic.

Our opening question returns. Which measurement are we trying to preserve?

## A circle becomes a plane test

Let the input be a pair (x, y). Form the tensor square of (1, x, y). We obtain a familiar multiplication table.

![The symmetric three-by-three table of products of 1, x and y has six distinct formal monomials.](figures/sixterms.svg)

A product of powers such as xy or x² is called a monomial. Its total degree counts all variable factors. Both xy and x² have total degree two. Keep one copy of each monomial in the order

> (1, x, y, x², xy, y²).

Use weights (−1, 0, 0, 1, 0, 1). The dot product vanishes exactly on the unit circle. In the six-coordinate space the same test is one linear equation. Its solutions there form a hyperplane, the higher-dimensional version of a plane through the origin.

This list is an affine form of the quadratic Veronese map. The name is useful for further reading. The construction is the tensor square followed by collecting repeated coordinates.

Not every point of the hyperplane comes from a point of the circle. A six-entry list must also obey the multiplication rules that produced it. For example, its fourth entry must be the square of its second.

## Two kinds of independence

A list of numbers is algebraically independent over the rationals if no nonzero polynomial in those variables, with rational coefficients, vanishes on the list. A polynomial may involve just one variable or several. [10]

### A pair you can check

Take x = √2 and y = 2. If ax + by = 0 for rational a and b, then a nonzero a would make √2 rational. With a = 0 we also get b = 0. So x and y are linearly independent over the rationals.

Yet y − x² vanishes on this pair. They are algebraically dependent. In fact y alone already satisfies the simpler relation y − 2 = 0. A relation need not use every variable.

### A stronger example without naming a number

Suppose t is transcendental. Then t and its square must both be transcendental. If a nonzero polynomial vanished at the square, replacing its variable by the square of a new variable would give a nonzero polynomial vanishing at t. The exponents would simply double.

Even these two transcendental numbers are algebraically dependent as a pair. The same equation y − x² catches them.

> Knowing that two numbers are individually transcendental still leaves open the possibility of a polynomial relation between them.

## Turn the question sideways

So far we fixed the input and varied the test. Now fix a degree and try several inputs. Suppose we need to recover a quadratic polynomial from its readings at 0, 1 and 2. Write its unknown coefficients as a, b and c in ascending order.

![Three rows record 1, x and x squared at x equal to 0, 1 and 2. The resulting readings are 1, 2 and 5.](figures/evaluation.svg)

The first row gives a = 1. The other two give b + c = 1 and 2b + 4c = 4. Subtract twice the first of these from the second. Then 2c = 2, so c = 1 and b = 0.

We have recovered the rule 1 + x². This process is called interpolation. The matrix of successive powers is a Vandermonde matrix.

### A familiar obstruction

What happens if we do the same calculation modulo 2? Now the input 2 is indistinguishable from 0. Two rows coincide. Dividing by 2 was exactly the step we could no longer perform.

This time the collapse comes from a collision of input labels. We can see all the primes that might cause such a collision by computing a determinant.

## A determinant made of differences

Take three real inputs a, b and c. The rows of the evaluation matrix are (1, a, a²), (1, b, b²) and (1, c, c²). Subtract the first row from each of the other two. By the rule on page 68 the determinant is unchanged.

![The lower two rows start with zero. Their remaining entries are b minus a and b squared minus a squared, and the corresponding differences at c.](figures/differences.svg)

The first column is now (1, 0, 0). The signed volume equals the signed area of the lower two-by-two block because the other columns may shed their first coordinates without changing the determinant. Factor b − a and c − a from the two lower rows, using b² − a² = (b − a)(b + a) and the same identity for c.

The remaining two rows in the small block are (1, b + a) and (1, c + a). Their determinant is c − b. Altogether,

> det V = (b − a)(c − a)(c − b).

At 0, 1 and 2 the determinant is 2. Only the prime 2 makes the rows dependent. For any three distinct integer inputs, a prime divides the determinant precisely when two inputs agree modulo that prime. That is Chapter 1’s question in a new form.

## A small arithmetic experiment

Choose three distinct integers between 0 and 10 inclusive. Could their evaluation matrix lose rank modulo 2, 3, 5 and 7 all at once? We can decide without listing all the triples.

Put the inputs in increasing order. Call the two gaps u and v. The outer gap is u + v, at most 10. Our determinant has magnitude uv(u + v).

![Three points on a segment, with adjacent gaps u and v and total span at most ten.](figures/gapbound.svg)

Since (u − v)² is nonnegative, 4uv is at most (u + v)². Thus the determinant is at most 10 cubed divided by 4, or 250. The four primes have product 210. Our first estimate leaves room.

### Use what the product forgot

The only positive multiple of 210 at most 250 is 210. To make the product divisible by 7, one of the three gaps must equal 7. If the outer gap is 7, the product is at most 7 cubed divided by 4. So an inner gap must be 7.

Take the other gap to be 3. The inputs 0, 7 and 10 work. Their differences are 7, 10 and 3. All four primes fit. Bounding the product guided the search. The explicit triple settled existence.

## What can a finite table settle?

At x = √2 the three entries 1, x and x² satisfy a rational relation. At the three inputs 0, 1 and 2 the three rows of our evaluation matrix are independent over the rationals. Why can both things happen?

### One row, one number

Pick a single number. Look for rational weights giving zero on its row of powers. One success with a nonzero polynomial settles algebraicity. A failure through degree two leaves degree three open.

For example, let t be the positive cube root of 2. The equation t³ − 2 = 0 gives an immediate success at degree three. Can we show that degree two really fails? Try the challenge on page 124.

### Several rows, one test

Pick three distinct real numbers. Now ask whether the same weights give zero on all three rows. The determinant on page 121 says that among polynomials of degree at most two, only the zero polynomial can do this. Here even real weights are allowed.

The two questions sound alike. The first asks what is special about a number. The second asks how many readings pin down a rule. Before using a determinant, write down what each row stands for and which weights are allowed.

## Workshop • which test survives?

### 1   A test with two jobs

On the four entries (1, x, x, x²) place the weights (−6, 5, −4, 1). Collect the coefficients. Which two real numbers pass the test by giving zero? Change both middle weights without changing either answer.

### 2   What did grouping lose?

Repeat the calculation on page 117 with x = 1. Find the squared lengths before and after grouping. What happens to the two lengths when x = 0?

### 3   A tighter interval

Can three distinct integers between 0 and 9 inclusive produce an evaluation determinant divisible by 2, 3, 5 and 7? Try to settle this with one inequality.

### 4   Challenge • the missing degree

Let t³ = 2 with t positive. Show first that t is irrational. Then suppose t² = a + bt with a and b rational. Multiply by t and replace t² a second time. What must the constant and linear coefficients be? The fact that t is irrational will do most of the work.

Give yourself a chance to try the first three problems before turning the page. The challenge has its own solution on page 126.

## Three ways to check your answer

### 1   Follow the weights

The middle weights add to 1. The polynomial is

> x² + x − 6 = (x + 3)(x − 2).

The two inputs are −3 and 2. For example, (−6, 2, −1, 1) gives the same polynomial. The difference between the old and new weights is (0, 3, −3, 0). It vanishes on the entire table of powers for every x. We have rediscovered the cancellation on page 116 inside a useful test.

### 2   Count the copies

With x = 1 the eight entries are all ones, so their squared length is 8. The four representatives give 4. Weighting the squares by 1, 3, 3 and 1 restores 8. At x = 0 only the first entry survives in either list. Both squared lengths are 1. Agreement on one input can hide a difference between two rules.

### 3   Keep the determinant nonzero

The gap bound gives at most 9³ divided by 4, or 182.25. The determinant is a nonzero integer, so divisibility by all four primes would require magnitude at least 210. This is impossible. Letting the largest input increase by just one made the example on page 122 possible.

Why insist on distinct inputs? Two equal rows give determinant zero, divisible by every prime. A zero determinant would tell us very little about which primes cause a new collapse.

## Why the cube needs degree three

Write t = m/n in lowest terms if possible, with n positive. Then m³ = 2n³. An odd cube is odd, so m is even. Substituting m = 2k gives n³ = 4k³, forcing n even too. This contradicts lowest terms.

Now any rational relation of degree two could be rearranged as t² = a + bt by dividing by the leading coefficient. Multiply by t.

> 2 = at + bt² = ab + (a + b²)t.

If a + b² were nonzero, we could solve for t as a rational number. Therefore a + b² = 0 and ab = 2. Substituting a = −b² gives (−b)³ = 2. That would make −b a rational cube root of 2. Impossible.

We have ruled out degrees one and two. A nonzero constant cannot vanish either. The first successful degree is exactly three.

### Further reading

[10] The Stacks Project, section 9.26, Transcendence. Compare Definition 9.26.1 with page 119.

[11] T. Netzer, Introduction to Classical Algebraic Geometry, Veronese maps. Look for the list of all monomials of a fixed degree. Setting the first variable equal to 1 gives the shorter powers we used on page 118.

### A question to carry forward

Transcendence would require ruling out every degree. How might a single estimate control a whole family of tests as the degree grows?
