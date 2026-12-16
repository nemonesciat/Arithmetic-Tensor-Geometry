# The Gaussian hears its own shape

## What does a bell sound like?

At frequency zero every strip under a bell contributes in the same direction. At frequency one, the strip at x = 1/2 points backwards. Why should any positive reading survive when we add up all the strips?

![Samples of the Gaussian at intervals of a quarter unit. At frequency zero all arrows point right. At frequency one each successive arrow turns clockwise by a quarter turn.](figures/listen31.svg)

Each arrow shows a height with a direction attached. To approximate the integral we multiply each arrow by the strip width and add. The picture shows just nine sample positions.

### A prediction we can test

Use the bell of area one from Chapter 25 and the wave of one turn per unit from Chapter 30.

> g(x) = e^(−πx²),      E(t) = e^(2πit).

We will show that the reading at every real frequency m is exactly g(m). At one turn per unit that leaves about 0.0432 of the original area. At two turns it leaves less than four millionths.

The surprise is the exact shape of the answer. How could we recognize a whole curve without evaluating a new integral at every point?

## From a list to a line

The five lamps gave five readings. On a single interval of length one we used integer frequencies so each wave closed up at the ends. On the whole real line there is no seam to match. We can ask for any real frequency.

### The Fourier transform

Throughout this chapter an integral without endpoints covers the real line. We take the limits on the left and right separately. For a continuous function f with finite integral of |f|, write

> F(m) = ∫ f(x) E(−mx) dx.

This is the Fourier transform of f in our convention. The minus sign unwinds a positive turn. The variable x marks position. The variable m counts turns per unit of position.

### Why the sum settles down

On any finite interval the length of an integral of arrows is at most the integral of their lengths. Apply the triangle inequality to the strip sums and pass to the limit.

Since |E(−mx)| = 1, extending either end of a window can change the reading by at most the area of |f| in the added strip. That remaining area tends to zero. The real and imaginary readings therefore settle to limits by completeness of the real numbers.

From now on take f = g. Chapter 25 gives ∫ g(x) dx = 1. Already we know F(0) = 1 and |F(m)| ≤ 1 for every m.

## Two arrows for the price of one

Pair each positive x with −x. They have the same height. Their turns have opposite signs, so the two arrows are mirror images across the real axis.

![Two conjugate arrows with equal horizontal components. The vertical components cancel. A second pair has a negative horizontal sum.](figures/mirror31.svg)

The pair contributes twice g(x) cos(2πmx) per unit width. Integrating on the positive half-line gives a real number. Changing m to −m only exchanges the partners. Thus F is real and even.

### A tempting wrong turn

Does pairing also show F is positive? Look at the second pair. Both horizontal components point left. Even an everywhere nonnegative input can leave a negative reading.

For example, at m = 1 take a small triangular tent supported between x = 1/3 and x = 2/3, with a positive peak at 1/2 and equal slopes in magnitude. Every interior strip has a negative horizontal component. The vertical components cancel by reflection about 1/2.

What distinguishes our bell from the tent? Its slope gives us one.

## The cost of moving a frequency

Hold x fixed. Increase m by h. The correcting arrow turns through −2πxh radians. Far along the line a tiny change of frequency can send the tip to the opposite side of its circle.

![Three unit circles. The same frequency increment produces angles of one eighth, one quarter and one half of a turn at positions one, two and four.](figures/leverage31.svg)

The chord between two points of a unit circle is no longer than the arc traveled, even if the path makes several turns. Every polygonal approximation to the arc is at least as long as the direct route.

### Divide by the step

Write P(x,m) = g(x)E(−mx). For h different from zero let

> D(x,h) = [P(x,m + h) − P(x,m)] / h.

The chord bound gives |D(x,h)| ≤ 2π|x|g(x). This holds simultaneously for every h and m. At any one position the wave rule on page 565 gives the limiting arrow

> L(x) = −2πix P(x,m).

Its length is exactly the same bound. Can the bell afford this extra factor of |x| over the entire line?

## The tails have a price tag

The factor that looked dangerous is one we have already met. To the right of zero, 2πxg(x) is exactly −g′(x). Its area from R to S, with 0 < R < S, is g(R) − g(S) by the fundamental theorem.

![The shaded right tail of the weighted bell has area equal to the height of the ordinary Gaussian at the cut.](figures/tail31.svg)

Send S to infinity. The last height tends to zero. Reflection gives the same area on the left. Together the two tails of 2π|x|g(x) beyond distance R have area exactly 2g(R).

### Pay for both arrows

The error D(x,h) − L(x) has length at most |D(x,h)| + |L(x)|. Thus the entire error outside the window costs at most

> 4g(R),     for every nonzero h.

At R = 2 the bill is less than 0.000014. We can choose the window before we know the step. That order of choices will matter.

## Inside the window

On the central interval we want a bound that shrinks with h. The pencil from page 560 gives precisely the estimate we need. For |u| ≤ 1 the unit turn differs from its tangent step by at most 2u².

> |e^(iu) − 1 − iu| ≤ 2u².

Put u = −2πxh. The true new arrow is P(x,m) times the unit turn. Its tangent prediction is P(x,m) times 1 + iu, which equals P(x,m) + hL(x).

### One estimate for the whole middle

Choose |h| ≤ 1/(2πR). Then |u| ≤ 1 throughout the window. Multiply the error bound by the original length g(x) and divide by |h|.

> |D(x,h) − L(x)| ≤ 8π²x² |h| g(x).

Inside the window replace x² by R². Now integrate. The portion of the bell in the window has area at most one, so the middle costs at most

> 8π²R² |h|.

This estimate improves as the step shrinks. It deteriorates if the window grows. The tail estimate has the opposite advantage. We can use both by making just one choice at a time.

## The order of two choices

Fix a frequency m. Our aim is to show that the difference quotient of the whole reading approaches the integral of L. By linearity the quotient is the integral of D. Both integrals exist by the bounds on pages 574–575.

![A central window with a step dependent error estimate and two separate tails whose combined cost is independent of the step.](figures/window31.svg)

The distance between the two answers is at most

> 4g(R) + 8π²R² |h|,    if 2πR |h| ≤ 1.

### Given any tolerance

First choose R large enough that 4g(R) is below half the tolerance. Keep that R fixed. Now choose |h| small enough to meet the step condition and put the second term below the other half.

Every smaller nonzero step also works. This proves differentiability and gives the formula

> F′(m) = −2πi ∫ x P(x,m) dx.

We have proved the exchange of derivative and integral for this particular family. Pointwise convergence alone would leave open the possibility of a moving spike, as on page 484.

## A second way to find the same sum

The derivative of F has left us with an unfamiliar integral. Give it a short name.

> M(m) = ∫ x P(x,m) dx.

Its absolute convergence follows from page 575 after division by 2π. We can now finish the calculation that stopped on page 567.

### This time move the position

Keep m still. As x varies, the slope of the bell contributes −2πxP. The wave contributes −2πimP. Integrate their sum over the interval from −R to R. By the fundamental theorem the answer is

> P(R,m) − P(−R,m).

Its length is at most 2g(R). Send R to infinity. The endpoints disappear and each of the two integrals on the other side converges separately. We obtain

> −2π M(m) − 2πim F(m) = 0.

Divide by −2π and move the second term across.

> M(m) = −im F(m).

We have found the first moment of the rotating arrows without computing the transform. The first moment is the sum obtained by weighting every strip by its signed position x.

## A slope determines the answer

Changing frequency introduced a factor of x. Changing position gave us a way to remove it. Put the two calculations together.

> F′(m) = −2πi M(m) = −2πi (−im) F(m).

The two minus signs cancel. The two copies of i multiply to −1. The slope is therefore

> F′(m) = −2πm F(m).

The bell g(m) obeys this same equation and has the same starting height. Could the two curves still drift apart?

### Make the drift visible

Multiply F(m) by e^(πm²). The new factor has derivative 2πm times itself, by the exponential and chain rules. In the product derivative the two contributions cancel exactly.

> The derivative of e^(πm²) F(m) is zero.

On any interval joining zero to m the mean value theorem makes this product constant. At zero its value is one. Multiplying by e^(−πm²) gives F(m) = g(m) everywhere.

Notice that we never divided by F. We had yet to establish that it could not vanish. Its positivity is now a consequence of the proof.

## The Gaussian is its own transform

For every real m, with frequency measured in turns per unit,

> ∫ e^(−πx²) e^(−2πimx) dx = e^(−πm²).

![The same Gaussian drawn in position and frequency with corresponding half-unit ticks.](figures/fixed31.svg)

### Read the equality in both directions

On the left we ask how much of a wave survives after weighting every point of the line by the bell. On the right we simply read the height of that bell at the frequency we chose.

At m = 1/2 the reading is about 0.456. Some strips have already turned backwards. At m = 1 the answer is still positive despite all the cancellation.

### Which ingredients did the work?

The area fixed the value at zero. The slope of the bell brought down one factor of position. The frequency derivative of the wave brought down that same factor. Finally, decay let us compare the two integrals as the endpoint terms vanished.

The coincidence of the two factors is why a question about all frequencies reduced to one slope equation.

## What if the bell is narrower?

Compress the horizontal axis by a positive factor a. The new height is g(ax). At a = 2 it reaches the old height at x = 1 after only half a unit.

![A compressed input with peak one and its broader transform with peak one half. Both plots use the same horizontal and vertical scales.](figures/width31.svg)

### Follow one strip

Let u = ax. A strip of width Δx becomes a strip of width Δu = aΔx. Its correcting turn −mx becomes −(m/a)u. Expressing the original sum in the new strips therefore gives

> ∫ g(ax) E(−mx) dx = (1/a) g(m/a).

The width argument applies to finite windows first. As R grows, aR also tends to infinity, so the equality passes to the whole line.

For a = 2 the new transform is half as tall and twice as wide as the original bell. At frequency zero its height must be the area of the compressed input. That checks the factor 1/a independently.

## Why the square root returns

A common way to describe a family of bells is to put a positive parameter t in the exponent.

> G(x,t) = e^(−πtx²).

To use the strip calculation, ask which a makes (ax)² equal to tx² for every x. The positive answer is √t. Thus the transform of G at frequency m is

> (1/√t) e^(−πm²/t).

![Values of the parameter, horizontal scale and transformed height at zero for three bells.](figures/scales31.svg)

The parameter changes from t to 1/t. A second transform restores t, and the two height factors multiply to one. This proves recovery for these bells directly.

### Existence and necessity

Among these bells of peak one, equality with the transform forces t = 1 just by comparing heights at zero. Page 580 proves that this necessary condition works.

We have made no uniqueness claim about all functions. Even adding two suitably chosen bells will give us another fixed function. Try it on page 584.

## When two directions separate

Place two copies of our bell on perpendicular axes. At (x,y) their product has height

> g(x)g(y) = e^(−πx² − πy²).

This is the circular hill from Chapter 25. To read frequency (m,n), multiply by E(−mx − ny). The wave splits into E(−mx)E(−ny).

### Return to the square grid

On a rectangular grid the sum of the weighted tiles is a product of two strip sums. Each tile has width Δx and depth Δy. Distributing the product uses each pair of strips exactly once.

> Σ A(j) B(k) = [Σ A(j)] [Σ B(k)].

The left sum runs over all pairs. Here A and B are the two corrected heights times their respective strip widths. First refine the grid on a fixed square, then expand the square. Each factor tends to its one-dimensional reading. The resulting answer is

> g(m)g(n) = e^(−πm² − πn²).

The omitted area is bounded by the sum of the two one-dimensional tail areas, since outside the square at least one coordinate is outside its interval and the other bell has total area one.

The tensor product explains why the calculation separates. The quadratic exponent explains why the separated answer also has circular level curves.

## Workshop • hearing a bell

### 1   A sign worth checking

Suppose a calculation gave F′(m) = 2πmF(m) with F(0) = 1. What function would it predict? Which estimate on page 572 rejects it immediately?

### 2   A budget for the tails

Use R = 2 and |h| = 1/1,000,000 in the bound on page 577. Is the step allowed? Can we guarantee an error below 1/1,000?

### 3   A narrow bell

Take f(x) = e^(−9πx²). Find the reading at zero and at frequency 3. What changes if we multiply f by 3 to restore the original area?

### 4   Another fixed function

Let A(x) = g(2x) and B(x) = g(x/2)/2. Find both transforms. Use linearity to construct a fixed function from their sum and a function whose transform is its negative from their difference. How can you tell that the sum is not simply a constant times g?

### 5   A rectangular hill

Take the height g(2x)g(y/2). Find its reading at (m,n). Compare the area and the two principal widths before and after the transform.

## Solutions • signs and scales

### 1   A sign worth checking

Multiplying the proposed solution by e^(−πm²) gives a constant by the product rule. Its value at zero is one. The predicted answer is e^(πm²), greater than one at every nonzero m.

The original sum of arrows has length at most the sum of their lengths, which is one. A sign error would violate that geometric bound.

### 2   A budget for the tails

The required product 2πR |h| is 4π divided by a million, far below one. The tails cost at most 4e^(−4π), below 0.000014. The middle costs at most 32π² divided by a million, below 0.000316.

Together they cost less than 0.000330. This bounds the error in the derivative estimate at every frequency, with the same window and step.

### 3   A narrow bell

The compression factor is 3. Page 581 gives the answer g(m/3)/3. At zero this is 1/3. At m = 3 it is e^(−π)/3.

Tripling the input triples every strip and hence every reading. The new answers are one and e^(−π). Restoring the area fixes the reading at zero while leaving the width of the transform unchanged.

## Solutions • pairs of bells

### 4   Another fixed function

The transform of A is B by page 581. With a = 1/2 the same rule gives the transform of B as (1/2) × 2g(2m) = A(m).

Thus A + B returns unchanged and A − B returns with its sign reversed. A nonzero function that returns multiplied by a constant is called an eigenfunction. Both examples qualify since their values at zero are 3/2 and 1/2.

If A + B were a multiple of g, the multiplier would be 3/2 by the value at zero. At x = 2 the B term alone is e^(−π)/2, larger than (3/2)e^(−4π). Indeed e^(3π) > 3. The shapes differ.

### 5   A rectangular hill

The two factors become g(m/2)/2 and 2g(2n). Their product is g(m/2)g(2n). At half height the first width is twice that of the standard bell and the second is half as large. The original factors had these proportions reversed. Both hills have total integral one.

### A question to carry forward

Lay a copy of the standard bell at every integer. The sum repeats after one unit. If we measure its kth wave over that single unit, can the strips from all the different bells be fitted together to recover one integral over the whole line?
