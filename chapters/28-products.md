# Products, tensor products and infinitesimal change

## The moving square

The last exercise on page 504 left us with a puzzle. Make a column from 1 and t. Multiply it by the row with the same entries. Call the resulting matrix M(t).

![The outer product at zero, at a positive step h, and the quotient after subtracting the first matrix and dividing by h.](figures/snapshot28.svg)

Every column of M(t) is a multiple of the first, and the first is never zero. Each photograph has rank one. Yet the last matrix in the picture approaches a matrix with determinant −1. Its rank is two.

### Which operation changed the rank?

We subtracted two photographs. Their columns need not point along the same line. In fact the last matrix has determinant −1 for every nonzero h, even before we take a limit.

The change quotient remembers the motion of the column and the motion of the row. We shall learn to separate these contributions. Then we shall try the same calculation in arithmetic where adding a quantity to itself gives zero.

## The corner from Chapter 26

Suppose a rectangle has sides u and v. Change them by amounts p and q. Subtract the old area from the new one.

> (u + p)(v + q) − uv = pv + uq + pq.

![Two side strips and a corner on a rectangle. The strips have areas pv and uq and the corner has area pq.](figures/strips28.svg)

The old sides multiply the changes in the opposite sides. The little corner sees both changes at once. We drew this picture for positive lengths and increases. The algebra also works for decreases and for signed quantities.

### Which small number?

On page 486 both changes were h. Here h is a step in time. One side may grow twice as fast as the other, or hardly move at all.

Write u and v for the values at time t. Put p = u(t + h) − u(t) and q = v(t + h) − v(t). To find a rate we must divide all three pieces by the same time step h.

## Why the corner disappears

Assume both sides are differentiable at t. Divide the identity on page 506 by a nonzero h. The first strip gives (p/h)v and the second gives u(q/h). The corner gives

> pq/h = (p/h)q.

The first factor tends to the finite number u′(t). The second tends to zero because differentiability implies continuity, as we proved on page 480. Their product tends to zero.

### The product rule

The limit of the sum is the sum of these three limits. With the time argument understood we obtain

> (uv)′ = u′v + uv′.

Try u(t) = t² and v(t) = t. The two strips contribute 2t² and t². Together they give 3t², the cubic derivative found by expansion on page 496.

### Why the hypotheses matter

For positive steps let both changes equal √h. The corner has area h. Dividing by h leaves 1. Both changes shrink to zero, but neither change divided by h approaches a finite number.

Smallness alone does not justify erasing a term. We needed to know how it compared with the step.

## A rectangle of entries

Let u(t) and v(t) be lists of lengths m and n. A derivative of a finite list is formed by differentiating each entry. Form their tensor product, displayed as an m by n rectangle. In row i and column j put the product of entry i of u with entry j of v.

We use u ⊗ v for this array, with u indexing the rows and v the columns. Every cell is an ordinary product. Apply page 507 to that cell. Then collect all first contributions in one rectangle and all second contributions in another.

> (u ⊗ v)′ = u′ ⊗ v + u ⊗ v′.

![For the moving square at zero, the two outer products put a single one in opposite off-diagonal positions. Their sum is the derivative.](figures/split28.svg)

For the list (1,t) at zero, the value is (1,0) and the derivative is (0,1). Motion of the first list contributes the lower left entry. Motion of the second contributes the upper right.

Each contribution has rank at most one. The derivative therefore has rank at most two. The opening example attains the bound.

## Which directions are available?

Freeze the moving matrix at time zero. Its only nonzero entry is a 1 in the upper left. Call this matrix P. Imagine drawing all possible differentiable paths of rank-one matrices through P.

The derivative of such a path is its velocity. Which two-by-two matrices can occur as velocities?

![A matrix with entries a,b,c,d and a candidate velocity with entries r,s,t,0. The lower right cell is highlighted.](figures/gate28.svg)

Write the rows of a path as (a,b) and (c,d), with the entries depending on time. Rank one forces the determinant to vanish at every time.

> ad − bc = 0.

Differentiate both products. At the instant we pass through P we have a = 1 and b = c = d = 0. Hence

> a′d + ad′ − b′c − bc′ = d′ = 0.

The lower right entry cannot move to first order. That gives a necessary condition. Could there be another hidden restriction?

## Build every allowed motion

Choose any three real numbers r, s and t. This time use h as the parameter along a path. Make a column (1 + hr, ht) and a row (1, hs). Multiply them.

![The two factors give a matrix with rows one plus hr, hs plus h squared rs, and ht, h squared ts.](figures/path28.svg)

At zero the product is P. For sufficiently small |h| its upper left entry is nonzero, so the product has rank exactly one. Its derivative at zero has rows (r,s) and (t,0).

Every candidate from page 509 occurs. These velocities form a vector space with three free coordinates. It is the tangent space to the rank-one matrices at P.

### A tangent can leave the surface

Take r = 0 and s = t = 1. Follow the straight line with that velocity, keeping the lower right entry zero. The determinant becomes −h².

The actual rank-one path puts h² in that corner. This term has derivative zero at the origin, yet it keeps the determinant exactly zero throughout the motion.

A tangent vector tells us how to start. Staying on the surface can demand information of higher order.

## An arithmetic with two slots

All through this argument we kept asking for two numbers, the value at zero and the coefficient of the first power of the step. Can we keep just these two slots throughout a polynomial calculation?

Write a pair (a,b) as a + bε. The symbol ε is the pair (0,1). Add corresponding slots. To multiply, expand as usual and keep degrees zero and one.

> (a + bε)(c + dε) = ac + (ad + bc)ε.

![A two by two multiplication table. The constant times constant contributes to the first slot, the two mixed entries to the second, and the last entry vanishes.](figures/slots28.svg)

These are the dual numbers. Their defining rule is ε² = 0, although ε itself is nonzero. In this chapter ε is a formal symbol. On page 477 the same letter denoted a positive tolerance.

### Why may we discard the rest?

In a product of polynomials, a term of degree at least two can only meet terms of degree zero or higher. It can never return to either retained slot. Truncating after each addition and multiplication therefore gives exactly the same two slots as truncating once at the end.

## A derivative without a small step

Compute the value and slope of f(x) = x³ + 2x at x = 3. Feed the pair 3 + ε into the same recipe that computes the value.

> (3 + ε)² = 9 + 6ε.

Multiply again by 3 + ε. The two contributions to the second slot are 9 and 18.

> (9 + 6ε)(3 + ε) = 27 + 27ε.

Add twice the input. The result is 33 + 29ε. The first slot is f(3). The second is 3 × 3² + 2 = 29, exactly the slope.

### Why it always works for polynomials

A constant enters with second slot zero. The variable enters with second slot one. Addition preserves the sum rule. Multiplication preserves the product rule by page 511. Starting from constants and the variable, every polynomial built by these operations therefore carries its derivative along.

Starting with 3 + 5ε instead would multiply the second slot by five. The input slot specifies a velocity.

This is a small example of forward-mode automatic differentiation. No step size was chosen, so there is no subtraction of nearly equal readings. Ordinary machine arithmetic can still introduce rounding error.

## A number we cannot divide by

If ε had an inverse, multiplying ε² = 0 by that inverse would give ε = 0. This contradicts the definition of our two slots. Even with real entries the dual numbers do not form a field.

There is no division by ε in the procedure on page 512. We simply read the second coordinate.

### What can we invert?

Over the reals, suppose a is nonzero. To make (a + bε)(c + dε) equal to 1, first solve ac = 1. Then solve ad + bc = 0.

> c = 1/a,       d = −b/a².

For example, (2 + 3ε)(1/2 − 3ε/4) = 1. If a is zero the first slot of every product is zero. No inverse is possible.

### Back to the moving matrix

Use the list (1,ε) twice. Its outer product has rows (1,ε) and (ε,0). The matrix of first slots is P. The matrix of second slots is the rank-two velocity on page 505.

Here the ranks refer to the two ordinary real matrices we extracted. We have no need to define rank over the ring of dual numbers.

## Change the arithmetic

Keep two slots, but now each slot contains either 0 or 1. Compute modulo two. In this field, written F₂, we have 1 + 1 = 0. More generally a field has characteristic two when its unit added to itself gives zero.

The dual numbers over F₂ have just four elements. Try squaring each.

![The four dual numbers over the field with two elements. Squaring sends zero and epsilon to zero, and one and one plus epsilon to one.](figures/four28.svg)

For any a and b the expansion reads

> (a + bε)² = a² + (ab + ba)ε + b²ε².

The last term disappears by the dual-number rule. The middle term disappears for a different reason. The two equal contributions add to zero in characteristic two.

### Did the product rule fail?

It predicted exactly this result. The two contributions are both present in the calculation. Their sum is zero.

There is no shrinking sequence of nonzero steps in F₂. From here, a derivative of a polynomial over this field means its formal first-order coefficient, obtained by inserting x + ε.

## Two identical tables, two slopes

A small field presents an unexpected trap. Compare the polynomials x and x². At the two possible inputs in F₂ their values agree.

![The value columns for x and its square agree on zero and one. Their formal derivative columns are one and zero.](figures/tables28.svg)

As functions on these two points both rules are the identity. Yet at the input 1 + ε the first recipe returns 1 + ε and the second returns 1.

### What information did we add?

A table specifying only the two ordinary values does not determine a formal derivative. The polynomial supplies a rule for evaluating on a larger system of inputs. Two polynomials with the same small table can give different extensions.

For an especially sharp example, add the two recipes. The polynomial x² + x reads zero at both ordinary inputs. At ε it reads ε² + ε = ε. Its formal derivative is 1.

On page 497 a vanishing derivative forced a real graph to be constant on an interval. Over F₂ the polynomial x² has zero formal derivative and takes both values. The real mean value theorem has no role in this calculation.

## Does the tensor square disappear?

Let e and f be the coordinate columns (1,0) and (0,1). Use the same moving column e + εf in both positions of an outer product. Expand entry by entry, now in characteristic two.

The constant term is e ⊗ e. The coefficient of ε, obtained by moving one factor at a time, is

> f ⊗ e + e ⊗ f.

![Two different cells survive in the tensor product. Multiplying the two formal basis labels in a commutative polynomial ring sends both cells to the same monomial.](figures/merge28.svg)

The two terms occupy different cells. The coefficient matrix still has rows (0,1) and (1,0). Its determinant is −1, which equals 1 in F₂. Its rank is two.

### Make one further measurement

Give e the label X and f the label Y. Send each ordered pair to the product of its labels in ordinary commuting variables, and extend by addition. The two cells now give YX and XY. Their sum is 2XY = 0.

Cancellation occurred when the measurement identified the two orders. The tensor itself kept them distinct. A zero reading can conceal a full-rank direction.

## What the second slot missed

Return to the straight path on page 510. Its determinant was −h². Replacing h by ε makes the determinant zero. Is that enough evidence that the whole path has rank one?

Keep a third slot. Use a symbol z with z³ = 0, retaining constant, linear and quadratic terms. Now z² is nonzero.

![The straight path and curved path agree through the linear term. The quadratic slot distinguishes determinants minus one and zero.](figures/third28.svg)

The straight path gives determinant −z². The curved path has rows (1,z) and (z,z²), so its determinant is z² − z² = 0. In characteristic two the first determinant is z² and still survives.

### A coefficient is a measurement

In characteristic two, (x + z)² = x² + z². The quadratic slot detects a change missed by the first slot. Applying the formal first derivative twice gives zero, since the first derivative was already zero.

Over the reals the second derivative of x² is 2. To recover the quadratic coefficient we divide by 2. In characteristic two that division is impossible. Recording the coefficient directly still works.

## A third factor enters

Return to real numbers and keep the coordinate columns e and f. Make a tensor T(h) by taking three copies of e + hf in three ordered positions. Each snapshot is a single simple tensor.

Use eee as shorthand for the address choosing the first coordinate in all three positions. The address fee chooses the second coordinate only in the first position. At h = 0 only the entry with address eee is nonzero. What is the velocity? For a term linear in h, choose f in exactly one position. There are three possibilities.

> W = f ⊗ e ⊗ e + e ⊗ f ⊗ e + e ⊗ e ⊗ f.

![Eight addresses grouped by the number of f positions. The three addresses with exactly one f form the velocity.](figures/addresses28.svg)

Each address with two copies of f contributes h². The last address fff contributes h³. Subtract T(0) and divide by h. Those four contributions vanish in the limit, leaving W.

This gives a recipe with three simple terms. The recipe proves rank at most three. How do we know two could never suffice?

## Look through two slices

Hold the first position of W fixed at e. Arrange the other two positions as rows and columns in the order e, f. Call the resulting matrix A. Do the same with the first position fixed at f to obtain B.

![Slices A and B of W, followed by their combination with rows y,x and x,0.](figures/slices28.svg)

A and B are independent. A has off-diagonal entries and B has only the upper left entry. Examine every matrix in the plane they span.

> det(xA + yB) = −x².

A nonzero combination has rank one exactly when x = 0. Thus the whole plane contains only one line of rank-one matrices, the multiples of B.

### What would two simple terms supply?

A simple tensor has two slices that are scalar multiples of the same outer product. The two scalars are the entries of its first factor. A sum of two simple tensors would therefore put both A and B in the span of two outer products.

Since A and B are independent, those outer products would have to be independent and span exactly our plane. We would have two different rank-one lines in a plane that has only one. This contradiction proves that W has rank three.

## Two terms get arbitrarily close

The velocity calculation on page 518 gives, for each nonzero real h, the approximation

> W(h) = [T(h) − T(0)] / h.

This is a sum of at most two simple tensors. Absorb each scalar multiplier into one factor. By page 519 no such sum can equal W.

### How close do we get?

In W(h) the three wanted entries are already exactly 1. The error consists of three entries equal to h and one equal to h². The squared Euclidean length of the error is

> 3h² + h⁴.

For |h| ≤ 1 the error length is at most 2|h|. A step of 1/1000 guarantees error at most 1/500.

### Border rank

Over the reals, call the smallest r allowing arbitrarily close approximation by tensors of rank at most r the real border rank.

Could even one term approximate W? Every first slice of a simple tensor has determinant zero. Entrywise convergence preserves that equation because the determinant is made of sums and products. Yet the first slice A has determinant −1.

Thus W has rank three and real border rank two. In the displayed recipe the multipliers grow as the error shrinks. An approximation guarantee alone says little about the numerical cost of cancellation.

## Three questions about one motion

Consider the family T(h) once more. It gives three answers because we asked three questions.

![One simple snapshot, a velocity requiring three simple terms, and arbitrarily close approximations using two.](figures/costs28.svg)

### What is present now?

At each real h we chose one vector in each position and took their product. This is a rank-one snapshot.

### Which direction do we see?

The first-order slot records three distinct choices of the factor that moves. The slice determinant proves the three terms are necessary. The same slice proof works over F₂, where −1 and 1 coincide but neither is zero.

### How closely can we imitate it?

Over the reals, two snapshots and a rescaling suffice for arbitrary accuracy. That proof uses arbitrarily small nonzero real steps. The four dual numbers on page 514 alone provide no such limiting process.

Keeping an infinitesimal coefficient, computing an exact rank and approaching a tensor by a sequence are distinct operations. In this example a single polynomial family connects them.

## Workshop • which terms survive?

### 1   Follow the slots

For P(x) = x² + 3x + 1, evaluate P(2 + 4ε) over the reals. Explain the second slot using the velocity of the input.

### 2   Test a proposed velocity

At P on page 509 someone proposes a velocity with rows (2,3) and (−1,0). Construct a rank-one path realizing it. Find the determinant of the straight path obtained by dropping all quadratic terms.

### 3   Count the invisible polynomials

Over F₂ take a polynomial of degree at most three, written a + bx + cx² + dx³. Which coefficients must vanish for the formal derivative to be the zero polynomial? How many polynomials remain?

### 4   Keep the addresses

Work over F₂. At e, move in direction v = ae + bf. Compute the first-order term of the tensor square. For which directions does it vanish? For which does it vanish after the commuting measurement on page 516?

### 5   A price for accuracy

In the recipe on page 520 use h = 1/100. What are the two scalar multipliers? Find the exact squared error. Give a nonzero step guaranteeing error below 1/10000.

## Solutions • two slots and a tangent

### 1   Follow the slots

Squaring 2 + 4ε gives 4 + 16ε. Three times the input gives 6 + 12ε. Add the final 1 to obtain

> P(2 + 4ε) = 11 + 28ε.

The derivative at 2 is 2 × 2 + 3 = 7. The input velocity is 4, so the output velocity is 28. The value 11 does not depend on which velocity we choose.

### 2   Test a proposed velocity

Use the column (1 + 2h, −h) and the row (1, 3h). Their outer product has rows

> (1 + 2h, 3h + 6h²)     and     (−h, −3h²).

The coefficient of h is the proposed velocity. The determinant is identically zero and the two factors are nonzero near the origin. The straight path has rows (1 + 2h, 3h) and (−h, 0). Its determinant is 3h².

### 3   Count the invisible polynomials

The first-order coefficient of (x + ε)³ is 3x², which equals x² in F₂. The square contributes nothing. The derivative is b + dx². It vanishes as a polynomial exactly when b = d = 0.

Each of a and c can be chosen independently. The four survivors are 0, 1, x² and 1 + x².

## Solutions • addresses and accuracy

### 4   Keep the addresses

The two moving positions contribute v paired with e and e paired with v. Together the two copies of a at the upper left give zero. The off-diagonal entries both equal b.

> v ⊗ e + e ⊗ v = b(f ⊗ e + e ⊗ f).

It vanishes exactly when b = 0, allowing v = 0 or v = e. After the commuting measurement the two surviving addresses both report bXY. They cancel for every direction.

### 5   A price for accuracy

The multipliers are 100 and −100. The squared error is

> 3/10000 + 1/100000000 = 30001/100000000.

For the stricter target take h = 1/40000. The error length is at most 2/40000 = 1/20000, strictly below the requested tolerance. The multipliers have grown to 40000 and −40000.

### A question to carry forward

A point moves around the unit circle. Its position is a pair of changing coordinates x and y. Its squared distance x² + y² remains 1.

Use the product rule on that unchanging quantity. What angle must a nonzero velocity make with the position vector?
