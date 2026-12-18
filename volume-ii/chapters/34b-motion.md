# Interlude

## From velocity to motion

Give a square two meters. One reads its area. The other adds the squares of its side lengths. Begin with sides of length one. Let the width grow at a rate equal to its current width, while the height falls at a rate equal to its current height.

At the first instant both needles have zero velocity. Cover the right half of each graph. Can the slopes at the dots tell us what the needles will do next?

![The area curve stays level. The sum of squared sides has a horizontal tangent only at the bottom of a valley.](figures/meters34b.svg)

By the time the width has doubled, the height has halved. The first meter still reads one. The second has climbed from 2 to 4 + 1/4.

The distinction matters for our tensors. A stationary reading can tell us where to stop adjusting a switch. An invariant can tell us what no adjustment could ever accomplish. How can a calculation confined to an instant distinguish them?

## A derivative that takes a step

Write D for the instruction to differentiate with respect to x. D² means performing that instruction twice. The identity operator I leaves a function alone. Try the exponential series with D in the place usually occupied by a number.

> exp(tD) = I + tD + t²D²/2! + t³D³/3! + ···

To find out what this instruction does, give it the function f(x) = x³. Evaluate each result at x = 2.

![The successive derivatives of the cube give the four terms of the translated cube after multiplication by the powers of t and division by factorials.](figures/powers34b.svg)

All further derivatives vanish. The sum is 8 + 12t + 6t² + t³. The binomial theorem recognizes that number as (2 + t)³. The calculation has moved the point at which we read the function.

> (exp(tD) f)(x) = f(x + t).

For polynomials this is a finite identity. For an analytic function it is Taylor’s formula within its interval of convergence about x. At x = 0 it is the Maclaurin series. The factorials are doing exactly their old job.

## When the arrows turn

A smooth manifold is a space we can describe locally by coordinates, with smooth changes of coordinates where descriptions overlap. A small stretch of a circle needs only one coordinate, even though we often draw it in a plane.

A vector field X assigns a velocity to each point. Start at p and follow those velocities for time t. Write Φ(t, p) for the point reached, for as long as the motion exists. This moving family of points is the flow of X.

![Parallel arrows produce a straight path. Tangential arrows on a circle carry the point along an arc.](figures/field34b.svg)

Let f be a meter on the space. Write Xf for its rate of change in the assigned direction at each point. The chain rule gives

> d f(Φ(t, p))/dt = (Xf)(Φ(t, p)).

Apply the same rule to the new meter Xf. The second derivative along the path reads X(Xf). Repetition gives the higher derivatives. When the reading is analytic in time, its local series is exactly the exponential series in X applied to f at p.

Smoothness alone does not guarantee that series recovers the reading. The chain rule still works. It is all we need for conservation.

## A clock for the squeeze

Return to the square. Let t now measure elapsed time. Write exp(t) for the positive number whose rate of growth equals its value and whose value at zero is one. The two sides are exp(t) and exp(−t).

![Three equal-area rectangles at times minus log two, zero and log two. The horizontal side doubles at each step.](figures/frames34b.svg)

The initial velocity rule sends (x, y) to (x, −y). Its matrix H has diagonal entries 1 and −1 and zeros elsewhere. Since H² = I, the powers alternate between H and I. In the series

> exp(tH) = I + tH + t²H²/2! + ···

the first diagonal position collects the series for exp(t). The second collects the series for exp(−t). Each off-diagonal position stays zero.

This is the squeeze from [page 720 (Chapter 34)](34-scaling.md) with a new clock. There the multiplier itself was called t. Here the multiplier is exp(t). Waiting another time s multiplies the width by exp(s), just as waiting a total time t + s should.

## How trace controls area

Let two moving columns u and v obey the same fixed matrix rule. Their velocities are Hu and Hv. Let A be their signed area det(u, v). Differentiate the determinant one column at a time.

> A′ = det(Hu, v) + det(u, Hv).

Write the rows of H as (a, b) and (c, d). If u = (x, y) and v = (z, w), expansion makes the terms b·y·w and c·x·z each occur once with each sign. The remaining terms give

> A′ = (a + d)(xw − yz) = tr(H) A.

![A squeeze, shear and uniform expansion starting at unit area. The first two velocity matrices have trace zero.](figures/trace34b.svg)

Nothing in the cancellation required the columns to begin at right angles. We can repeat it at every instant because the current columns obey the same rule. For trace zero the area is constant by the mean value theorem.

More generally, starting with the identity matrix gives A(0) = 1. The differential equation above yields det(exp(tH)) = exp(t tr(H)). The workshop gives a direct check of both steps.

## A velocity at right angles

Give a point (x, y) the velocity (−y, x). At (1, 0) the arrow points straight up. Following that first arrow forever would take the point off the circle. Following the field changes the arrow as we go.

![One tangent arrow beside five successive radius vectors along a quarter turn.](figures/tangent34b.svg)

At any position the squared radius has derivative

> 2x(−y) + 2y(x) = 0.

Thus every starting radius is preserved. The velocity matrix J now satisfies J² = −I. Group the even and odd powers in the exponential. Their alternating signs give

> exp(tJ) = cos(t) I + sin(t) J.

This is the familiar rotation matrix. The same argument for lengths works whenever the transpose of a real matrix is its negative. Such a matrix is called skew-symmetric. The dot product of x with Jx then equals its own negative, hence is zero.

A rotation keeps all lengths fixed. The squeeze on page 738 keeps signed area fixed. Each conservation law can be read from its velocity rule.

## Three slots start moving

The real two by two matrices of determinant one form a Lie group. Multiplication and inversion vary smoothly. The tangent space at the identity consists of the possible starting velocities of paths through I. It is called the Lie algebra of the group.

Differentiating the determinant at I gives the trace. Thus any such velocity has trace zero. Conversely, for every traceless A the path exp(tA) has determinant one and starts with velocity A. This proves both directions.

Give the three slots velocity matrices A, B and C. On a pure tensor xyz, in our short notation, the derivative at zero of the simultaneous action is the following sum.

![Three terms with one changed factor highlighted in each.](figures/slots34b.svg)

> (Ax)yz + x(By)z + xy(Cz).

Each term differentiates one factor and holds the others fixed. A change in two slots at once contributes only at second order or higher. This is the product rule we met with dual numbers in Volume I.

Extend by addition to every tensor. At a later time the same rule applies to the tensor then in front of us. This is what lets an infinitesimal calculation travel along the whole path.

## Reading a slope from two boards

Let just one switch move. Its slices are U and V. Use a, b, c for the two squared lengths and their overlap, in the order a = U · U, b = U · V, c = V · V. The squared length S is a + c.

For any moving board U, the derivative of U · U is twice U · U′. Apply this rule to both boards. For instance, if U′ = V and V′ = U, the two contributions add to 4b.

![Three pairs of velocities measure the diagonal difference, the overlap and the zero slope of a rotation.](figures/probes34b.svg)

Each row comes from a traceless matrix. The two boards can have equal lengths and still give a nonzero reading in the middle row. For the repeated unit boards on [page 696 (Chapter 33)](33-balance.md) we get 4. Reversing time gives −4, an immediate way downhill.

For the general traceless matrix H with rows (r, s) and (q, −r), substitute U′ = rU + sV and V′ = qU − rV. The result is

> S′ = 2r(a − c) + 2(s + q)b.

The Gram matrix has supplied every number needed to predict the initial slope.

## A minimum can have zero slope too

The slope on page 742 vanishes for every traceless H precisely when a = c and b = 0. Choose r = 1 and s = q = 0 to test the first equality. Use the middle row of the table for the second. Together they make every term vanish.

Apply the test at all three switches. We have recovered the balance criterion of Chapter 33. Its minimum theorem tells us more than a test of first derivatives alone could establish.

![For the first squeeze on W, the starting tangent slopes upward. The minimum lies at a negative time.](figures/valley34b.svg)

For the first switch of W the two weights are 2 and 1. Along our squeeze the meter reads

> S(t) = 2 exp(2t) + exp(−2t).

Its slope at zero is 2. Move toward negative t to shorten the tensor. The derivative vanishes when exp(4t) = 1/2, exactly the adjustment of [page 720 (Chapter 34)](34-scaling.md). Here S″ = 4S is positive everywhere. The meter is stationary at the bottom and rises on either side.

## How far does the argument travel?

Let F be a differentiable measurement. If XF vanishes at every point of a flow path, then F has equal readings at any two times on that path. Apply the mean value theorem to the reading between those times.

If the test holds at every reachable state for each of several allowed motions, the conclusion survives any finite succession of them. Each piece begins with the value left by the preceding piece.

Chapter 33 factored a real determinant-one move in a slot into rotations and a positive squeeze. We have written each of these as an exponential. Thus testing their velocities everywhere on the orbit suffices for invariance under our entire three-slot group.

![Invertible matrices with positive and negative determinants lie on opposite sides of a forbidden zero.](figures/paths34b.svg)

There is a limit to the argument. Allow all invertible real matrices and measure the sign of the determinant. Its derivative is zero everywhere in this space. Yet a reflection has sign −1 and the identity has sign +1.

A continuous path joining them would pass through determinant zero. No permissible path does that. Infinitesimal tests can establish constancy along every allowed path while leaving different components free to disagree.

## Problems    /    What the needle knows

### 1    Move the reading

Apply exp(tD) to f(x) = x² − 3x at x = 1. Write out the surviving terms and check by direct substitution.

### 2    Make the matrix move

For a constant matrix H, differentiate the series for exp(tH) term by term. Show that the velocity is H times the current matrix. You may use the fact that power series can be differentiated inside their interval of convergence. For a two by two matrix with entries of magnitude at most M, explain why each entry of the series converges for every real t.

### 3    Keep track of area

Suppose A′ = kA for a constant k and A(0) = 1. Differentiate exp(−kt) A(t). What does this prove about signed area on page 739?

### 4    A hidden slope

Take U = (1, 2) and V = (2, 1). Find a, b and c. Give a traceless velocity matrix for which the squared length decreases immediately. Does following that velocity forever keep decreasing the length?

### 5    One point or every point?

For the motion (x, y) going to (x + t, y), compare the readings x² and y² starting at (0, 1). Which test can be repeated at every point of the path?

## Worked solutions    /    The moving meter

### 1    Move the reading

The value at 1 is −2. The first derivative there is −1 and the second derivative is 2. The sum is −2 − t + t², exactly (1 + t)² − 3(1 + t).

### 2    Make the matrix move

Each multiplication sums two products per entry. By induction the entries of the nth power of H have magnitude at most (2M) raised to n for positive n. The exponential series for 2M|t| therefore bounds the absolute sums. Differentiation gives H + tH² + t²H³/2! + ···. Factor H out on the left to get H exp(tH).

### 3    Keep track of area

The product has derivative exp(−kt)(A′ − kA) = 0. Its initial value is one, so A(t) = exp(kt). For the moving columns take k equal to the trace.

### 4    A hidden slope

We have a = c = 5 and b = 4. Take rows (0, −1) and (−1, 0). The initial slope is −16. The sum U + V has velocity equal to its negative, while U − V has velocity equal to itself. Their squared lengths start at 18 and 2. By the parallelogram law the total is 9 exp(−2t) + exp(2t). Eventually the growing term wins.

### 5    One point or every point?

The readings are t² and 1. Both slopes vanish at time zero. Only the second slope vanishes along the whole path.

## What the Gram matrix predicts

The first two probes on page 742 gave us two numbers, 2(a − c) and 4b. We can now combine them. Square the slopes, add and divide by four.

> (a − c)² + 4b² = (a + c)² − 4(ac − b²).

The right side uses only the trace and determinant of the Gram matrix. Both survive an orthogonal turn of the two boards. A turn may hide the difference of the diagonal entries in the overlap, yet the combined reading stays fixed.

Try it on the boards from problem 4. Before the turn the entire reading comes from the overlap. After taking the normalized sum and difference, the boards are perpendicular and their squared lengths are 9 and 1. The same 64 now comes entirely from the difference of the weights.

### Notes and sources    /    Derived here

Roger Penrose, The Road to Reality, sections 14.3 and 14.6, discusses the tensor product rule and exponentiation of vector fields. Exercise 14.18 treats translation by exponentiating differentiation. The flow argument here concerns scalar readings and requires no choice of parallel transport.

For the minimum theorem see [page 717 (Chapter 33)](33-balance.md). Our last calculation leaves a quantitative question. How much squared length could the best move in a single slot save, given only the trace and determinant?
