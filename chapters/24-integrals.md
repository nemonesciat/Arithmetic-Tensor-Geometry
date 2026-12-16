# From five lamps to continuous waves

## What was between the lamps?

On page 395 we recovered five brightnesses. Unroll the ring into an interval of length one. The last mark repeats the first lamp so that we can see the join.

> 4,   1,   3,   0,   2,   then back to 4.

Join consecutive readings by straight lines. Now imagine a second strip that agrees at every lamp but rises one extra unit halfway between the first two. Draw that rise as a little triangular roof.

![A straight interpolation of the five readings and a second curve with an extra triangular roof agree at all five sample locations.](figures/roof24.svg)

Both strips produce exactly the same five Fourier readings. Yet the second has a little more light. The extra triangle has base 1/5 and height 1. Its area is 1/10.

### What should we measure?

If brightness were constant on each piece, we could multiply by the piece’s width and add, as on page 415. Here brightness changes inside each piece.

Our first job is to give a precise meaning to the total light along a strip. Then we can ask how well a finite row of lamps estimates it.

## A ramp with a known answer

Take a strip whose brightness at position x is f(x) = x, from zero to one. Its graph makes a triangle of base one and height one. We know its area is 1/2.

Divide the strip into five equal pieces. For each piece use the brightness at the left end to draw a rectangle. Repeat using the right ends.

![Five left rectangles lie under the rising line. Five right rectangles cover it. The two areas are two fifths and three fifths.](figures/ramp24.svg)

The left heights are 0, 1/5, 2/5, 3/5 and 4/5. They sum to 2. Each rectangle has width 1/5, so the total area is 2/5.

The right heights sum to 3. Multiplying by the same width gives 3/5. The true area lies between the answers.

### Why did we multiply by the width?

With ten samples we would have twice as many pieces to add. Each would cover half as much of the strip. Width records the share of the interval assigned to a reading.

What is the gap between the two estimates with ten pieces? Can you find it without adding ten fractions?

## A gap we can make small

For the ramp, the right height of each piece is the left height of the next piece. Subtract the two totals of heights. Every interior height cancels. The two heights left over are 1 and 0.

With N equal pieces the width is 1/N. So the gap in areas is exactly 1/N.

![For five, ten, one hundred and one thousand equal pieces the lower and upper ramp sums close in on one half.](figures/gaps24.svg)

Any sample taken inside a piece gives a height somewhere between its two end heights. The sum of sample heights times widths is trapped between the same two bounds.

### Set a tolerance

To guarantee an error strictly below one hundredth, make the gap smaller than one hundredth. Taking 101 pieces works. The guarantee covers every choice of one sample per piece.

For the ramp we knew the area in advance. In general the two bounds may be all we have. We need to know that they are closing around a single number.

There is also a catch. A curve can rise above both of its endpoint readings. We saw one do exactly that on page 416. What should replace the endpoint heights?

## A floor and a ceiling on each piece

A partition cuts an interval into finitely many pieces. Their widths may differ. Take a bounded real function f on the unit interval.

On each piece take the greatest lower bound of all its heights and the least upper bound of all its heights. Call them the floor and ceiling. Page 332 introduced the least upper bound. The greatest lower bound is the same idea turned upside down.

![A peaked curve is divided into unequal pieces. Horizontal segments mark each piece’s floor and ceiling, including a peak away from a cut.](figures/floors24.svg)

Multiply each floor by its own width and add. This is the lower sum L. Using ceilings gives the upper sum U. Any choice of one sample per piece gives a sum S between them.

> L ≤ S ≤ U.

A cut belongs to both neighboring pieces but has zero width.

### Try adding a cut

Splitting one piece in two can raise its floors or leave them alone. Neither new ceiling can exceed the original one. So adding cuts can only narrow the interval of possible totals.

## When do we have an integral?

One reader cuts at thirds and another at halves. Could the first lower sum exceed the second upper sum?

![Combining the cuts at thirds and halves creates a common partition with four pieces.](figures/refine24.svg)

Use all the cuts together. The first lower sum can only rise. The second upper sum can only fall. On the combined partition the lower sum still lies below or at the upper sum.

This proves that every lower sum is at most every upper sum, even for unrelated partitions.

### Close the gap

The set of lower sums has a least upper bound. The set of upper sums has a greatest lower bound. The two numbers occur in that order and both lie between L and U for every partition.

If we can make U − L smaller than any prescribed positive tolerance, those two numbers must coincide. Their common value is the Riemann integral. We write

> ∫₀¹ f(x) dx.

The tall symbol recalls a sum. The 0 and 1 mark the ends. The letters dx name the variable supplying the widths. The ramp has integral 1/2.

## How to trust a sample

A sum made by choosing a point in each piece and adding its value times the width is called a Riemann sum. We can control its error if we know how fast the heights can change.

Suppose that for every pair of positions x and y,

> |f(x) − f(y)| ≤ C |x − y|.

This is called a Lipschitz bound. For the ramp we can take C = 1. A line that falls three units per unit of horizontal travel has C = 3.

### One piece, then the whole strip

On a piece of width w the difference between ceiling and floor is at most Cw. Multiply by the width again. This piece contributes at most Cw² to the gap in areas.

Let h be the width of the widest piece, called the mesh of the partition. Since w ≤ h, each contribution is at most Ch times w. All the widths together make 1. Therefore

> U − L ≤ Ch.

This proves that the integral exists. It also proves that any Riemann sum on this partition misses the integral by at most Ch. For N equal pieces the bound is C/N.

A single constant has given us both a proof and a way to choose a sampling rate.

## Return to the original five

For a straight segment the average height is halfway between its end heights. To see this, take a second copy of the area under the segment and rotate it half a turn. The two copies fill a rectangle whose height is the sum of the end heights.

![Two matching trapezoids complete a rectangle. The area of one is the width times half the sum of its two heights.](figures/trapezoid24.svg)

On the first strip from page 416 the five average heights are

> 5/2,   2,   3/2,   1,   3.

They sum to 10. Multiplying by the common width 1/5 gives 2. The strip with the little roof has total 2 + 1/10 = 2.1.

### Was it luck that the first answer was 2?

At every join a lamp supplies half its height to each neighboring segment. Over a whole trip around the ring every lamp therefore contributes its height once to the sum of the averages.

For a straight join between successive equally spaced lamps, the mean of the lamp settings gives the exact integral around the unit ring. An extra bend between lamps can defeat that shortcut.

## A curved example from arithmetic

Take f(x) = x² on the unit interval. The heights rise from 0 to 1. By the same endpoint cancellation as on page 418, equal pieces give a gap of 1/N. So the integral exists.

How do we find its value? Take the left end x of a piece and call the common width h = 1/N. Expand a difference of cubes.

> (x + h)³ − x³ = 3x²h + 3xh² + h³.

Add over all N pieces. On the left, consecutive cubes cancel. The result is 1³ − 0³ = 1. On the right the first terms give three times the left rectangle sum for x².

### What happens to the rest?

Every x is between zero and one. So the N terms of the form 3xh² have total at most 3Nh² = 3h. The N copies of h³ add to h². Both error bounds tend to zero.

The left rectangle sums approach the integral. Their triple must therefore approach 1. We have proved

> ∫₀¹ x² dx = 1/3.

The algebra of consecutive differences supplied an area. We needed neither a formula for the sum of the first N squares nor a rule for derivatives.

## Does every bounded signal work?

Imagine a device that reads 1 at every rational position and 0 at every irrational position. Take samples at 0, 1/N, 2/N and so on. Every sample is rational. Every equal-width left sum is 1.

Could a different sampling rule give zero every time?

### Inside any piece

Take a piece of positive width. Choose an integer M so large that 1/M is smaller than that width. Some multiple of 1/M lies strictly inside the piece. This gives a rational position r.

Add √2 divided by a sufficiently large positive integer to r. The new point is still inside the piece and is irrational. Otherwise subtracting r and multiplying back would make √2 rational.

So every piece has floor 0 and ceiling 1. No matter how many cuts we make,

> L = 0       U = 1.

The Riemann integral does not exist for this device. Even perfect agreement among all our equal-width left sums failed to settle the question.

The waves ahead will behave much better. We will measure how much an arrow can move when its turn count changes by a small amount. That will give us the control missing here.

## Areas with signs and directions

For a real signal that dips below zero, use the same floor and ceiling rule. A negative height times a positive width gives a negative contribution.

![The line rising from minus one to one has two triangles of equal area and opposite signs. Its integral is zero.](figures/signed24.svg)

The line 2x − 1 forms two triangles on the unit interval. Each has base 1/2 and height 1. One contributes −1/4 and the other contributes 1/4. The integral is zero. The total geometric area between the line and axis is 1/2.

### Give each position an arrow

Suppose a signal z(x) has horizontal component u(x) and vertical component v(x). If both components are integrable, define its integral by integrating them separately.

> ∫₀¹ z(x) dx = ∫₀¹ u(x) dx + i ∫₀¹ v(x) dx.

In the rectangle sums, this is just the rule for adding arrows. Multiply each arrow by its piece’s width and add the horizontal and vertical entries separately.

The answer is a single arrow. It might vanish even when every arrow in the original signal has length one.

## How slowly does a wave turn?

Recall E(t) from page 309. Start at 1 pointing right and rotate t turns, counterclockwise for positive t. For an integer k put E(kx) at position x.

![A straight chord joins the ends of a short arc. The length of the chord does not exceed the distance traveled around the circle.](figures/arc24.svg)

A circle of radius one has circumference 2π. From x to y the tip travels |k| times |x − y| turns. The direct distance between its two positions cannot exceed that travel distance.

> |E(kx) − E(ky)| ≤ 2π |k| |x − y|.

This remains true when the tip goes around more than once. Each coordinate changes by at most the distance between the tips.

### The integral exists

The horizontal and vertical coordinates have the bound from page 421 with C = 2π |k|. So both integrals exist. Taking more and more equal pieces, we may calculate the wave integral by the limit of its left sums.

A rapidly turning wave may require many samples for this general error estimate. For a whole number of turns we can do considerably better by using symmetry.

## What survives one whole turn?

Divide the unit interval into N equal pieces and take the arrow at each left endpoint. For k = 1 these are exactly the hands of an N-position clock. The average vanishes for every N greater than one.

![Three, four and five equally spaced unit arrows give a zero sum in each case.](figures/circles24.svg)

For any fixed integer k the left sum is

> (1/N) Σ E(kj/N),   j = 0 through N − 1.

The width 1/N has turned this into the average from page 319. It is 1 when N divides k and 0 otherwise.

### Hold the wave fixed

If k is nonzero, choose N greater than |k|. Then N cannot divide k. All later sums are exactly zero. Their limit is zero.

If k = 0 every arrow is 1 and every sum is 1. We have proved

> ∫₀¹ E(kx) dx = 0 for every nonzero integer k.

This is our first integral of a continuous wave. A finite cancellation theorem did almost all the work. The estimate on page 426 justified taking the limit.

## Where did the alias go?

Consider six turns around the unit ring. With five samples this wave agrees with one turn, as we saw on page 405. To compare the two waves, undo one turn at every position. That leaves five turns.

![Sampling a five-turn wave at five left endpoints gives five rightward arrows. Six samples give a full set of six directions.](figures/alias24.svg)

At N = 5 every sampled arrow equals 1. At N = 6 the sampled arrows visit all six directions and cancel. In fact every N greater than 5 gives zero.

### Could we fool every sample count?

For each N choose the wave E(Nx). At all the points j/N its arrow is 1. The integral of that wave is zero, yet its N-sample estimate is 1.

There is no contradiction. On page 427 we fixed one wave, then increased the sample count. Here we changed the wave every time we added samples. Its rate of turning increased along with N.

This is why a guarantee for each fixed signal can fail if we ask for one guarantee covering every possible frequency at once.

## A measurement for a chosen wave

Suppose f(x) is a signal on the unit ring. We want to know how much of the wave E(mx) it contains. Do what we did to recover lamp 2 on page 393. At each position undo the turn of the desired wave before adding.

For an integer m define the Fourier coefficient, whenever the integral exists, by

> c(m) = ∫₀¹ f(x) E(−mx) dx.

Here c(m) names a wave measurement. In Chapter 20 we used c(n) for a count of ideals. We will keep the two settings separate.

### Test one pure wave

Take f(x) = E(kx), where k is an integer. Multiplication adds turns. The integrand becomes E((k − m)x). Page 427 now gives

> c(m) = 1 if k = m, and 0 otherwise.

Two different whole-number waves are orthogonal over one complete interval. We have used exactly the same comparison as in the Gram matrix on page 401. The continuous interval takes the place of a finite list of rows.

The minus sign is a choice of convention. To match our earlier positive-turn measurements we must explain both this sign and the factor of N.

## Match the two conventions

Take N equally spaced samples b(j) = f(j/N). Our device from page 397 reported F(k) by multiplying sample j by E(jk/N) and adding. It did not divide by N.

The left rectangle sum for c(m) is

> (1/N) Σ b(j) E(−jm/N) = F(−m)/N.

Reduce −m modulo N to get a label between 0 and N − 1. For five lamps the reading for step −1 is F(4).

![At five positions the steps used for wave numbers zero through four are zero, four, three, two and one.](figures/sign24.svg)

### Why divide by N?

Each reading now represents a width of 1/N. For a constant signal of brightness 3 we have F(0) = 3N. The integral over a strip of length one must be 3.

We used √N on page 412 to preserve the Euclidean length of a list. Here we are approximating an integral. Those are different jobs. The sample width decides which factor we need.

## Reconstruct a continuous signal

Combine a constant with two opposite waves.

> f(x) = 2 + E(x) + E(−x).

The two arrows are mirror images. Their vertical components cancel. The brightness is real, ranging from 0 to 4. At x = 0 it is 4. At x = 1/2 both arrows point left and it is zero.

![The brightness starts at four, falls to zero at the middle and returns to four. Four quarter-turn samples have values four, two, zero and two.](figures/lampwave24.svg)

### Listen for each turn

For m = 0 the two moving waves have integral zero, so c(0) = 2. For m = 1 the three terms after correction are 2E(−x), 1 and E(−2x). Only the middle term contributes. Thus c(1) = 1.

Similarly c(−1) = 1. Every other integer frequency gives zero. We can put the three surviving terms back together and recover f at every point.

We added integrals term by term here. On a common partition, each finite sum of arrows distributes exactly. Taking a limit preserves addition of finitely many converging sums. That is all the linearity we needed.

## What five lamps can guarantee

Suppose we know in advance that a signal is a sum of whole-number waves with frequencies from −2 through 2. There are five possible coefficients. Could five equally spaced samples really determine the entire curve?

![The integers minus two through two occupy five different remainder classes modulo five. The next frequency three shares a class with minus two.](figures/classes24.svg)

Compare each possible input frequency k with a target m in this same range. Their difference lies between −4 and 4. The only multiple of five there is zero.

So the five-point average of E((k − m)j/5) is 1 precisely when k = m. Otherwise it is zero. For a finite mixture, each corrected average therefore returns exactly the same coefficient as the integral.

### The price of the guarantee

Admit frequency 3 and we can no longer distinguish it from −2 by these samples. The two frequencies differ by 5.

On page 416 we allowed an extra roof between the lamps. Nothing in that problem restricted the signals to these five waves. We can now say exactly which extra promise would have made five samples sufficient in the wave model.

## The square root returns

For our signal f(x) = 2 + E(x) + E(−x), what is its root mean square brightness? The interval has length one. We need the integral of the squared brightness and then its square root.

Let u = E(x) and v = E(−x). Their product is 1. Expand the square.

> (2 + u + v)² = 6 + 4u + 4v + u² + v².

Every moving term makes a nonzero whole number of turns. Only the constant survives integration. The mean square is 6 and the root mean square is √6. The ordinary mean was 2.

### Where did the six come from?

The three coefficients were 2, 1 and 1. Their squared lengths add to 6. Here is the general reason for a finite mixture.

Multiply the signal by its complex conjugate. Each pair of terms gives a coefficient times a conjugate coefficient, multiplied by the wave whose frequency is the difference of the two frequencies. Every nonzero difference integrates to zero. At difference zero we get the squared magnitude of each coefficient, after collecting like frequencies.

This is the continuous counterpart of page 402 for finite sums of waves. A series with infinitely many frequencies will require a separate argument.

## What the interval has given us

We have followed one experiment through three settings. In the first, the complete object was a list. In the second, it was a strip whose brightness varied from point to point. In the third, a finite list of frequencies described an entire curve.

![A five-entry list, a strip with a hidden bend and a periodic wave illustrate three different input assumptions.](figures/models24.svg)

### Which question can we answer?

Given a list of five lamps and the five exact readings, we can recover the list. Given five samples of an unrestricted continuous strip, we cannot even guarantee its total brightness. Given five samples and the frequency restriction on page 432, we can recover every point.

### What remains to be built?

The bell on page 384 extends in both directions along the whole real line. Its tails never quite reach zero. It has no compulsory return to the starting height after one turn.

Before measuring such a bell with waves, we will need to enlarge the interval and control what lies outside it. We will also need a way to measure how a smooth curve changes when its argument moves a tiny distance. Those two problems lead us toward the Fourier transform on the line.

## Workshop • how much light?

### 1   The weights of unequal pieces

Cut the unit strip at 1/4 and 3/4. For the ramp f(x) = x, find the lower and upper sums. What answer do the midpoints give when each reading receives its proper width?

### 2   A misplaced roof

On page 416 move the peak of the extra triangular roof from the middle of the first gap to a point one quarter of the way across. Keep its height one above the original line. Does the total light change? Do the five samples change?

### 3   A guarantee before measuring

Suppose |f(x) − f(y)| ≤ 3|x − y|. How many equal pieces suffice to guarantee an error strictly below 0.01 using page 421? Does the bound imply that fewer pieces must fail?

### 4   An invisible turn

Take f(x) = E(7x). Estimate c(2) with five equally spaced left samples, then with six. Find the exact integral. Which estimate is wrong and why?

### 5   A lamp with two ripples

Let g(x) = 3 + E(2x) + E(−2x). Find its mean, its mean square and its root mean square on the unit interval. What would two equally spaced left samples suggest about its mean?

## Solutions • pieces and errors

### 1   The weights of unequal pieces

The widths are 1/4, 1/2 and 1/4. The floor heights are 0, 1/4 and 3/4. The ceilings are 1/4, 3/4 and 1.

> L = 0 + 1/8 + 3/16 = 5/16.

> U = 1/16 + 3/8 + 1/4 = 11/16.

The midpoint heights are 1/8, 1/2 and 7/8. Their weighted sum is 1/32 + 1/4 + 7/32 = 1/2. The ramp is straight, so each individual midpoint rectangle gives exactly the area of its own trapezoid.

### 2   A misplaced roof

The extra height is still zero at both ends of the gap. All five readings stay fixed. The two smaller triangles on either side of the peak have the same height one and their bases add to 1/5. Their combined area is still 1/10.

### 3   A guarantee before measuring

The error is at most 3/N. For this bound to be strictly below 1/100 we need N greater than 300. So 301 pieces suffice.

A constant signal satisfies the proposed inequality too. One sample is enough for that signal. The guarantee was designed to cover every function obeying the bound and every allowed choice of samples.

## Solutions • waves in disguise

### 4   An invisible turn

Undoing two turns leaves five. At positions j/5 the corrected arrows have turn counts j. They all equal 1. The five-point estimate is 1.

At positions j/6 they have turn counts 5j/6. These visit all six directions, so their average is zero. The integral of the five-turn wave is zero by page 427. The first estimate confused five turns with no turn at all.

### 5   A lamp with two ripples

Both moving terms integrate to zero. The constant gives the mean 3. The mean square is the sum of the squared coefficient lengths, 9 + 1 + 1 = 11. The root mean square is √11.

The two left samples occur at 0 and 1/2. The moving terms each complete an integer number of turns at both positions. Each sample therefore gives 5. Their average overstates the true mean by 2.

### A question to carry forward

Take a bell of height q raised to x², with 0 < q < 1. On page 376 we bounded the missing dots beyond the edge of a finite window. Can we also bound the area under the continuous bell beyond that edge?

Sketch the part to the right of x = 1. Place a rectangle of width one over each successive interval. Which end should supply the height if we want a ceiling?
