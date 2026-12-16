# Can two meters drift apart?

## A wager about two meters

Two meters start at 7. At every instant between noon and one, their rates of change agree. Both readings vary continuously through the hour, including its ends. Could one finish ahead?

A technician offers to compare their rates once a minute. Before accepting the offer, consider what a minute leaves out.

![A level line and a rising curve have horizontal tangents at each of four marked times. The rising curve gains height between checks.](figures/checksVII.svg)

The second meter could gain a little between checks and flatten out at every appointment. The wager says the rates agree at every instant. No finite schedule of appointments says that.

### Turn two graphs into one

Write F and G for the readings. Let H(x) = F(x) − G(x). At noon H is zero. If the meters ever disagree, H must get away from zero.

We shall ask what the derivative of H would have to do somewhere along that journey. The word somewhere is the difficult part.

## Subtract before taking the limit

For a fixed nonzero step h, write Q(F) for the secant slope of F starting at x. Keep the same x and h throughout the calculation.

> Q(F) = [F(x + h) − F(x)] / h.

Form the difference F − G at both ends of the step. Rearranging four readings gives

> Q(F − G) = Q(F) − Q(G).

If both derivatives exist at x, the two quantities on the right approach finite limits. The limit of their difference is the difference of their limits. The same calculation allows arbitrary constant weights a and b.

> (aF + bG)′ = aF′ + bG′.

### A familiar kind of map

Write D for the operation sending a differentiable function to its derivative. The last equation says D is linear. We are back in the setting of page 162, with functions in the places where we once put columns of numbers.

In the wager we know F′ = G′. We now know H′ = 0 at every interior point. Every constant function has this property.

Are the constants the only ones? Answering that requires a passage from the behavior at each point to a statement about an entire interval.

## Where a graph must level out

Stand at a highest point c of a graph. Suppose there is room to walk in either direction and the derivative exists there.

A step to the right gives a change in height at most zero. Divide by a positive step. The secant slope is at most zero.

A step to the left also gives a change in height at most zero. Divide by a negative step. Now the secant slope is at least zero.

![Secants from both sides of a smooth maximum have opposite signs. Their limiting tangent is horizontal.](figures/peakVII.svg)

The two families of slopes must approach the same number. The only number both at least zero and at most zero is zero. Thus F′(c) = 0. Turning the graph upside down gives the same conclusion at a lowest point.

### Why insist on room?

The ramp x on the closed interval from 0 to 1 reaches its highest point at 1. Its one-sided slope there is 1. At an endpoint we lose one of the two inequalities.

There is another question. How can we be certain that the highest point is ever reached?

## Does the top belong to the graph?

On the open interval from 0 to 1 the ramp gets as close to height 1 as we please. No point has that height. The least upper bound need not be a value of the function.

We shall prove that a continuous real function on a closed bounded interval [a,b] reaches both extremes. The square brackets include both ends. We use a fact about repeatedly halving an interval.

![Nested closed intervals retain a common position while their lengths halve.](figures/nestVII.svg)

### Follow the left ends

At each cut keep either closed half. The left ends never decrease. They have a least upper bound c since the original right end bounds them all.

Each retained right end bounds every left end. Earlier left ends lie to its left and later ones stay inside its interval. Therefore c lies between the two ends of every retained interval.

The lengths halve at each cut and tend to zero. Two distinct positions could never stay in every interval. So c is unique, and eventually the entire retained interval lies as close to c as we please.

This is where completeness of the real line enters the argument.

## Keep the half that matters

Let F be continuous on [a,b]. We will use the same halving trick twice, changing only the promise we keep.

### First find a ceiling

Suppose F were unbounded above. At least one closed half would still be unbounded above. If both had ceilings, the higher ceiling would work for both. Keep an unbounded half at every step.

At the common point c, continuity gives a neighborhood in which all heights are less than F(c) + 1. Eventually an entire retained interval fits inside it. That interval has a ceiling, contradicting the promise.

### Then reach the ceiling

Let M be the least upper bound of the heights. Bisect again. At least one closed half has the same least upper bound M. Otherwise the larger of the two smaller bounds would already bound the whole interval. Keep a half with bound M each time.

At the new common point d, suppose F(d) < M. Choose the height halfway from F(d) to M. Continuity puts every nearby value below this halfway height. A sufficiently small retained interval would then have a bound strictly below M.

Consequently F(d) = M. Apply the result to −F to obtain a minimum as well. This is the extreme value theorem.

We can now arrange a meeting with a horizontal tangent.

## Return to the starting height

A continuous real graph starts and ends at the same height on [a,b], with a < b. Suppose it is differentiable at every point strictly between the ends.

If the graph is constant, every interior slope is zero. Otherwise it rises above the common height or falls below it somewhere.

![One curve rises above equal endpoints and one dips below them. Each has a horizontal tangent at an interior extreme.](figures/rolleVII.svg)

In the first case its maximum is attained by page 493 and must be interior. In the second case use its minimum. Either way page 491 supplies a point c with

> a < c < b     and     F′(c) = 0.

This is Rolle’s theorem.

### The corner that spoils it

Take F(x) = |x| from −1 to 1. Its endpoints agree. Its minimum is attained at zero. Everywhere else the slope is either −1 or 1.

At the one place the proof needs a derivative, there is a corner. The centered measurement on page 488 gave zero there, yet no derivative exists at that point.

## Tilt the ruler

What if the two endpoints have different heights? Draw the straight line through them. Its slope is

> m = [F(b) − F(a)] / (b − a).

At each position subtract the height of that line. The remaining graph measures the vertical gap between the curve and its chord.

![A parabola and its chord have parallel tangent and chord at the marked point. Subtracting the chord gives equal endpoint heights and a horizontal tangent.](figures/tiltVII.svg)

Write L(x) = F(a) + m(x − a). Every secant of L has slope m. The difference F − L is continuous on [a,b], differentiable inside, and zero at both ends.

Rolle’s theorem gives an interior c where the derivative of the difference is zero. Linearity makes this F′(c) − m = 0.

### The mean value theorem

For a real function continuous on [a,b] and differentiable inside, there is some c strictly between a and b with

> F(b) − F(a) = F′(c)(b − a).

An observation across a whole interval has forced an exact reading somewhere inside it.

## A meeting we can locate

Take F(x) = x² between 1 and 3. The chord rises from 1 to 9 over two units of width. Its slope is 4.

The secant slope starting at x with step h is 2x + h by expansion. Thus F′(x) = 2x. In this example we can solve 2c = 4. The meeting occurs at 2, exactly halfway along.

### Was the midpoint inevitable?

Try F(x) = x³ between 0 and 1. Expand the cube, subtract x³ and divide by h.

> [(x + h)³ − x³] / h = 3x² + 3xh + h².

The derivative is 3x². The chord slope is 1, so the meeting occurs at 1/√3, a little to the right of 1/2.

![The cubic on the unit interval with its diagonal chord and a parallel tangent at one over the square root of three.](figures/cubicVII.svg)

The theorem promises at least one meeting. It need not supply its location or its uniqueness. For a straight line every interior point works.

## Settle the wager

Let H = F − G be the difference of the meter readings. Choose any two times u < v in the hour. By the mean value theorem there is a time c strictly between them such that

> H(v) − H(u) = H′(c)(v − u).

The rates agree at every interior time. The right side vanishes. The difference between the readings is therefore the same at every time. Since they start together, they finish together and agree throughout.

### The kernel of differentiation

The kernel of a linear map consists of the inputs that it sends to zero. On an interval, among functions continuous through the ends and differentiable inside, we have proved

> ker D = {constant functions}.

We proved both directions. Constants disappear by subtraction. The mean value theorem rules out any further loss.

### What if the promise is approximate?

Suppose instead that |F′ − G′| ≤ K everywhere inside the hour. The same equation gives

> |H(v) − H(u)| ≤ K(v − u).

If the meters start together and their rates differ by at most 0.02 units per minute, they can be at most 1.2 units apart after 60 minutes. Two constant rates differing by exactly 0.02 attain the bound.

## A gap in the track

Remove the middle of the track. Keep the two closed intervals [0,1] and [2,3]. A meter reads 4 throughout the first and 9 throughout the second.

![Two level segments at different heights separated by a gap in the domain. No secant across the gap qualifies for the mean value theorem.](figures/gapVII.svg)

Its derivative is zero in the interior of each interval. On its domain the meter is continuous, even at the edges of the gap. Yet it takes two different values.

### Where did the proof break?

Try to apply the mean value theorem from 1/2 to 5/2. The graph would have to be defined and continuous throughout that whole closed interval. We have no readings between 1 and 2.

There are now two independent constants to recover. One reading on the first piece says nothing about the level on the other.

This is a small example of the domain affecting the kernel. If the track has k disjoint closed pieces of positive length separated by gaps, one constant per piece is necessary and sufficient.

## Put the missing number back

Work on [0,1]. Suppose F has a continuous derivative, using the one-sided derivatives at the ends. Write f = F′. Construct a second graph from the rates alone.

> A(x) = ∫₀ˣ f(t) dt.

By page 478, A′ = f. Thus F and A have identical slopes. Their difference is constant by page 497. At zero, the meter A reads zero, so the missing constant is F(0).

> F(x) = F(0) + A(x).

![A graph beginning at zero and its vertical translate by three share every slope. The vertical gap is three at each position.](figures/liftVII.svg)

### The fundamental theorem, second part

Subtract the readings at a and b, where 0 ≤ a < b ≤ 1. The initial value cancels. Additivity gives

> F(b) − F(a) = ∫ from a to b of F′(t) dt.

The proof works on any closed bounded interval. Continuity of the derivative guarantees its integrability.

## Which operation undoes which?

Let C be the space of continuous real functions on [0,1]. Let C¹ consist of functions with continuous first derivative there, using one-sided derivatives at the ends. Write I for accumulation from zero.

Begin with any f in C. The first fundamental theorem says that If belongs to C¹ and

> D(If) = f.

Begin with any F in C¹. The second theorem gives

> I(DF) = F − F(0).

Here F(0) stands for the constant function with that value. The two orders differ by a whole direction in the space of functions.

### A genuine inverse

Restrict the starting graphs to those in C¹ with F(0) = 0. Differentiation now sends these graphs one-to-one onto C, and I is its inverse.

Or keep every graph and report the pair (F(0), DF). Given any number r and continuous rate f, the unique graph producing those data is

> F(x) = r + (If)(x).

Existence comes from building the graph. Uniqueness comes from the wager. The extra measurement supplies exactly the coordinate that differentiation erased.

## Integrate by finding a witness

What is the area under t² between 1 and 2? In Chapter 24 we used the difference of two cubes to sum many thin rectangles. Now one function can do the accounting.

On page 496 we proved that the derivative of t³ is 3t². By linearity, the derivative of F(t) = t³/3 is t². A function whose derivative gives the desired height is called an antiderivative.

> F(2) − F(1) = 8/3 − 1/3 = 7/3.

![The region under the square function from one to two lies between the rectangles of heights one and four.](figures/areaVII.svg)

### Check the scale

The strip has width one. Every height lies between 1 and 4. The answer 7/3 fits those bounds. On the interval from 0 to 1 the same calculation gives 1/3, recovering page 425.

We could have used t³/3 + 100. The hundred would appear twice and cancel. The kernel tells us why every antiderivative on this interval gives the same definite integral.

## A matrix with a missing column

Restrict attention to quadratic polynomials, including the lower degrees. Write F(x) = a + bx + cx² as a column of coefficients (a,b,c). Its derivative is b + 2cx. Record the output in the basis 1, x.

![The two by three differentiation matrix sends the coefficient column a,b,c to b,2c. Its first column is zero.](figures/matrixVII.svg)

The two rows report b and 2c. The first column is zero because the derivative of 1 is zero. The other columns are independent, so the rank is two. The kernel consists of multiples of (1,0,0).

### Add a measurement

The initial reading F(0) = a supplies the row (1,0,0). Place it above the two derivative rows. The resulting square matrix is diagonal with entries 1, 1 and 2. Its determinant is 2.

Given the three readings (7,4,6), recover a = 7, b = 4 and c = 3. The graph is 7 + 4x + 3x².

Would measuring F(1) instead also restore the missing direction? What about measuring F′(1)? Try both before turning the page.

## Workshop • which readings suffice?

### 1   Replace the initial reading

For the matrix on page 502, put the row for F(1) above the two derivative rows. Compute the determinant. Repeat with F′(1). Explain the difference without a determinant.

### 2   A meeting at the wrong time

A proposed reading rises from 2 to 11 in three minutes. The meter is continuous and differentiable throughout. Its rate is claimed to stay strictly below 3 units per minute at every interior time. Is the report possible?

### 3   Two pieces, one total

A graph has derivative zero inside each of [0,1] and [2,3] and is continuous on each piece. The sum of its two signed areas is 10. Give two possible graphs. Which single additional reading would settle the matter?

### 4   Can area replace a point?

Two continuously differentiable functions on [0,1] have equal derivatives and equal signed areas. Prove they agree. If the common derivative is 2x and the area is 5, recover the graph.

### 5   A moving outer product

Take the column (1,t) and multiply it by the row (1,t). Write the four entries. Differentiate them separately at zero using only this chapter. Compare the rank of the product at zero with the rank of the matrix of derivatives.

## Solutions • which readings suffice?

### 1   Replace the initial reading

The row for F(1) is (1,1,1). With the other rows below it the matrix is triangular with determinant 2. The row for F′(1) is (0,1,2). The first column is now entirely zero. A height detects a constant shift. A further slope cannot.

### 2   A meeting at the wrong time

The chord slope is (11 − 2)/3 = 3. The mean value theorem forces this rate at some interior time. The proposed strict bound is impossible.

### 3   Two pieces, one total

Each graph consists of two constants. Each piece has length one, so the constants add to 10. Both (4,6) and (7,3) work. A height anywhere on either piece fixes that constant, and subtraction gives the other.

### 4   Can area replace a point?

The difference is constant and has area zero. On an interval of length one this area equals the constant. The graph with derivative 2x is x² plus a constant. Subtract 1/3 from 5 to get the missing constant 14/3.

### 5   A moving outer product

The first row is (1,t) and the second is (t,t²). At zero only the top left entry survives, giving rank one. The derivative rows at zero are (0,1) and (1,0). Their determinant is −1, so the rank is two.

Every snapshot has rank one. How can the direction in which the matrix moves have rank two?
