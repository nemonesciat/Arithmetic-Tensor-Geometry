# Poisson summation and the dual lattice

## Remove every other lamp

Place a lamp at every integer on a line. Give the lamp at position x the brightness g(x) = e^(−πx²). Add the brightnesses.

Now switch off the lamps at odd integers. The surviving lamps are twice as far apart. Did the total brightness fall by half?

![The same bell sampled at every integer and at every second integer. The central lamp stays on in both rows.](figures/lamps34.svg)

The brightest lamp, at zero, survives. Its brightness alone is one. The total before we switched anything off was only about 1.0864, by page 617. Halving that number is impossible.

### A factor of one half really does appear

On the frequency side we will multiply by one half. But we will also have to include twice as many sample positions per unit length.

We already have the tools to explain both changes. By the end of the chapter we will be able to do the same calculation on a grid whose rows have slipped sideways.

## Stop the waves at zero

Recall the identity on page 616. Write b(x) = e^(−πtx²), with t positive. Its whole-line Fourier transform at frequency v is

> B(v) = (1/√t) e^(−πv²/t).

The letter B will always refer to the transform of the particular bell b in this chapter. With E(u) denoting a turn through u revolutions, our identity reads

> Σ b(x + n) = Σ B(k) E(kx).

The indices n and k run independently over all integers. Both series converge absolutely. Put x = 0. Every wave on the right is making the same contribution it would make at the start of a turn.

> Σ b(n) = Σ B(k).

### Poisson summation on the integer grid

The total of the sampled heights equals the total of the sampled Fourier readings. This is Poisson summation for a Gaussian on the unit grid.

At t = 1 the two lists are identical term by term. For t = 4 the central height on the left is one and the central height on the right is only one half. How can their totals agree?

The agreement becomes easier to see if we keep the bell fixed and change the grid.

## Change the measuring stick

Suppose neighboring positions are a units apart, with a positive. To reach the position x + an on the original line, walk to x/a + n on a rescaled line, then multiply the coordinate by a.

The bell on this rescaled line is h(u) = b(au). By the strip calculation on page 581, its transform at k is B(k/a)/a.

![An interval of length a becomes one unit. A marked point x becomes x divided by a, and the neighboring mark becomes one unit farther along.](figures/stick34.svg)

### Use the unit formula once

Apply page 616 to h at position x/a. The left side is the sum of h(x/a + n), which is exactly the sum of b(x + an). Substitute the transform on the right.

> Σ b(x + an) = (1/a) Σ B(k/a) E(kx/a).

Setting x = 0 gives the grid formula

> Σ b(an) = (1/a) Σ B(k/a).

The spacing inside B and the multiplier outside the sum each came from the same change of variable. They have different jobs.

## Spacing and weight

A wave of frequency v agrees with itself after a shift by a precisely when av is an integer. The allowed frequencies are k/a. That is the dual lattice calculation from Chapter 18.

![The grid with spacing two and the dual grid with spacing one half drawn using the same unit of length.](figures/grids34.svg)

### Why divide by a?

The stack on page 623 repeats after a units. Its constant Fourier coefficient is its average height over one period. Translate each summand back to its own interval of length a. The adjacent intervals tile the line. A finite stack fills a growing window, and the tail estimate on page 623 lets us pass to the limit. The area under one period is the whole area B(0) of the original bell.

Average height is area divided by width. Hence the constant coefficient has to be B(0)/a. The same averaging convention applies to every corrected wave.

At spacing two, each allowed frequency receives half the weight. The allowed frequencies themselves are half a unit apart. Dropping either change gives a different formula.

We can check the result with actual numbers before going any further.

## Where the missing half goes

For the standard bell g, the transform is g again. At spacing two the formula says

> Σ g(2n) = (1/2) Σ g(k/2).

Pair positive and negative addresses. A pair on the right contributes twice a height, then the factor of one half cancels the two.

![Contributions from zero and the first four pairs on the even grid and on the weighted half grid.](figures/bills34.svg)

The first row is a single lamp on each side. Each later row contains a pair. The two columns reach nearly the same total by very different routes.

### An independent check

The left sum through n = ±1 is 1 + 2e^(−4π), about 1.000006975. The first omitted pair has size 2e^(−16π). Each later pair is smaller by a factor at most e^(−20π), since the next increase of 4n² is at least 20.

The right sum needs more terms. Its first omitted pair after k = ±4 has size e^(−25π/4), less than four billionths. Subsequent ratios are at most e^(−11π/4).

## Slide the grid half a step

Keep the same spacing a. Place the first lamp at a/2 instead of zero. Put x = a/2 into the shifted formula on page 623. The phase is E(k/2), which alternates between one and minus one.

> Σ b(a/2 + an) = (1/a) Σ (−1)^k B(k/a).

![The dots show lamp positions. Reading the top indices as frequency labels k, the last row gives the odd grid phase at k/2.](figures/slide34.svg)

The dots mark lamp positions. For the last row read the indices as k. It shows the phase of the shifted grid at k/2.

At a = 2 the first sum uses precisely the odd integers. Add it to the even sum on page 625, using the standard bell for both.

### Two descriptions of the same reunion

On the line the two grids fill in each other’s gaps. On the frequency side the odd indices cancel and the even ones double. Doubling removes the factor of one half. Writing k = 2j leaves the frequencies j.

We are back at the integer grid. A spatial shift has become a change of phase, and adding two shifted grids has become a test of divisibility.

## When may we use this argument?

Our proof used two properties of the Gaussian that other functions can share. Here is one sufficient set of assumptions for a continuous function f on the real line. Call its Fourier transform F and fix a spacing a > 0.

### First, control the strips

On each interval from an to a(n + 1), let M(n) be the largest value of |f|. Assume the sum of all M(n) is finite.

This pays for the whole integral of |f|, since each strip costs at most aM(n). It also bounds the tails of the stack uniformly on a full period. The same cutoff works at every position in that period.

### Second, control the waves

Assume the sum of |F(k/a)| over all integers k is finite. The wave expansion then converges absolutely and uniformly because every phase has length one.

### A sufficient form of Poisson summation

Under these two assumptions we claim that for every real x,

> Σ f(x + an) = (1/a) Σ F(k/a) E(kx/a).

As before both indices run over all integers. These hypotheses give a test we know how to prove. There are other versions with different hypotheses.

## Why the two tests suffice

Let P be the stack on the left and Q the wave sum on the right. Both are continuous by the three comparisons on page 591. Both have period a. For P a shift moves the indices by one, which absolute convergence permits. For Q each wave completes an integer number of turns.

### Listen to P

Choose an integer j. Multiply by E(−jx/a), integrate from zero to a and divide by a. We can replace the stack by a finite stack with arbitrarily small error because the omitted heights are bounded by the sum of the omitted M(n).

Unfolding the strip with address n introduces the factor E(jn) = 1. Joining all the strips therefore gives the reading F(j/a)/a.

### Listen to Q

Uniform control of the wave tail again permits calculation with a finite sum followed by a limit. The correcting wave leaves frequency (k − j)/a. On a strip of width a this makes k − j full turns. Only k = j survives the average. Its contribution is F(j/a)/a.

### Return to a ring of length one

The functions P(au) and Q(au) have period one. Their ordinary coefficients are exactly the averages we just found, since a strip of width du corresponds to width a du. Fourier uniqueness on page 615 gives equality everywhere.

## A rectangular cell

Let the grid steps be a horizontally and b vertically, both positive. For the next few pages b denotes a length. We use the standard bell g and the circular hill

> G(x,y) = g(x)g(y) = e^(−πx² − πy²).

![A rectangular grid with steps two and one and its dual with steps one half and one. One cell on each grid is shaded.](figures/rect34.svg)

Sum the hill over the grid positions (an,bm). On each finite box of addresses the sum separates into the product of two sums. This is the same tensor product calculation as on page 583. Taking limits gives

> Σ G(an,bm) = [Σ g(an)] [Σ g(bm)].

Apply page 623 to each factor and multiply back out.

> Σ G(an,bm) = (1/ab) Σ G(k/a,j/b).

The indices on either side range over all pairs of integers. The factor ab is the area of one original cell. The dual cell has area 1/(ab).

Slide each row sideways a little farther than the last. The cell area stays fixed. Will the same formula survive?

## Let the rows slip

Take steps (a,0) and (s,b). Address (n,m) now marks the position

> (an + sm, bm).

The row at height bm is displaced by sm. A horizontal slice still has spacing a, whatever the displacement.

![A sheared grid. Consecutive rows begin at offsets zero, s and twice s. A parallelogram has the same base and height as the original rectangle.](figures/shear34.svg)

### Predict the frequency grid first

A frequency (u,v) belongs to the dual lattice precisely when its dot product with each step is an integer. Write those integers as k and j.

> au = k,      su + bv = j.

Solving gives u = k/a and v = (j − sk/a)/b. The second coordinate must compensate for the first. The minus sign has a geometric job.

The original cell still has area ab. Can we recover both that area factor and this unexpected correction by summing one row at a time?

## A shift read backwards

We will need a sum of bell heights carrying different phases. For any real number w we claim

> Σ g(bm) E(wm) = (1/b) Σ g((j − w)/b).

There is no new integration to do. Use the shifted formula on page 623 with spacing 1/b and starting position −w/b. It gives

> Σ g((j − w)/b) = b Σ g(bm) E(−wm).

Replace m by −m. The bell is even, so the heights stay the same while the phases switch sign. Divide by b. This proves the claim.

### Why this helps with the slipped rows

When we sum horizontally on row m, the shift sm contributes a phase E(ksm/a) to horizontal frequency k/a. With k held fixed this is exactly E(wm) for w = sk/a.

The rule above trades that phase for a displacement in the vertical frequency. The displacement has precisely the minus sign predicted by the dot product test.

Before we regroup the rows, we need to check that changing the order of addition is legitimate.

## Can we change the order?

Start by summing the hill along row m. Separate its vertical height g(bm). The horizontal sum is the shifted stack of g at sm with spacing a. Applying page 623 gives the row total

> [g(bm)/a] Σ g(k/a) E(ksm/a).

Every term here is an arrow. Its length is g(bm)g(k/a)/a. Sum these lengths over a finite box of addresses. They separate into two sums of bell heights divided by a. Both sums have finite limits.

### A direct bound on the missed terms

Choose cutoffs for m and k. Outside their box either m is outside its range or k is outside its range.

![The complement of a central box is covered by two vertical strips and two horizontal strips. The corner squares belong to both covers.](figures/tails34.svg)

Bound the missing length by the m tail times the full k sum, plus the full m sum times the k tail, all divided by a. Both tails tend to zero. Counting the corners twice only enlarges the bound.

Thus either order of summation gives the same result. The original row totals are also summable because each is bounded by its row of lengths.

## The determinant returns

Now sum the rows from page 632, grouping by k first. For each k the factor g(k/a)/a stays outside. The remaining sum is

> Σ g(bm) E(wm),      w = sk/a.

Page 631 turns this into the sum of g((j − w)/b) divided by b. Reattach the horizontal factor. With u = k/a and v = (j − su)/b the whole calculation reads

> Σ G(an + sm,bm) = (1/ab) Σ G(u,v).

The pairs on the right are exactly the dual lattice points we found on page 630. The divisor ab is the absolute determinant of the two original steps.

### Any lattice in the plane

For any two independent steps, rotate the first onto the positive horizontal axis. Reflect across that axis if necessary to put the second above it. We now have the form just studied, with a and b positive.

These motions preserve lengths and dot products. The hill keeps the same height at each moved point, and moving the frequency arrows with the grid preserves the integer pairing test in both directions. Absolute cell area also stays fixed.

We have therefore proved Gaussian Poisson summation for every full lattice in the plane.

## What the cell area tells us

Write L for the lattice, L* for its dual and V for the area of a fundamental cell. Write G(p) for the standard circular hill evaluated at a point p. The result of page 633 is

> Σ G(p) = (1/V) Σ G(q).

On the left p runs through L. On the right q runs through L*. The formula uses the actual points on each side. Knowing V alone cannot determine the sum.

### A check with two cells of area one

Compare the square grid with the rectangular grid of steps 2 and 1/2. For the square grid the total is the square of the one-dimensional sum from page 617. It is below 1.09², hence below 1.19.

For the rectangle keep just the origin and its two vertical neighbors. These three terms already give

> 1 + 2e^(−π/4) > 1.9.

The same cell area permits quite different readings. The area fixes the conversion factor. The arrangement of the points determines which heights enter the sum.

The rectangular grid here has a dual obtained by a quarter turn. The two totals agree by rotation, just as the formula requires.

## A shortcut with a guarantee

Suppose we need the sum of the standard bell at every multiple of 1/10. There are twenty-one sample positions just between −1 and 1, including the endpoints.

The dual grid has spacing ten. Page 623 gives

> Σ g(n/10) = 10 Σ g(10k).

![A dense sampling of the standard Gaussian and its sparse dual on the same horizontal scale. Only the central dual sample is inside the viewing window.](figures/shortcut34.svg)

Keep only k = 0. The approximation ten falls slightly short. For k ≥ 1 use k² ≥ k and include both signs. Writing q = e^(−100π), the omitted total is at most

> 20q / (1 − q).

By page 563, e^(1/3) ≥ 4/3, so e³ ≥ (4/3)⁹ > 10. With π > 3 this gives q < 10^(−100). The error is less than 21 × 10^(−100).

We changed the grid on which we calculated the answer. The identity is exact. The approximation entered only when we dropped the distant terms on the new grid.

## Workshop • a grid and its echo

### 1   Which factor is missing?

A proposed formula for the standard bell says the sum at spacing three equals the sum at spacing 1/3. Use the area factor to correct it. Why can the two unweighted totals never be equal?

### 2   Every third lamp

Split the integers into the grids starting at 0, 1 and 2 with spacing three. At frequency k/3, add the three phase factors. Which indices survive? Explain what happens to the multiplier 1/3.

### 3   Find the tilted dual

Take steps (2,0) and (1,3). Find two steps for the dual grid. Verify all four pairings and compute both cell areas.

### 4   A whole step of slip

In the grid of page 630 replace s by s + a. Show that the lattice has not changed. Where did the extra shift go in the formula for the dual?

### 5   Which side is cheaper?

For the sum of g(n/4), use just the central term on the dual grid. Give the approximation and prove that its error is below one millionth.

## Solutions • spacing and phase

### 1   Which factor is missing?

The sum at spacing three equals one third of the sum at spacing 1/3. The latter is positive since the origin alone contributes one. It cannot equal one third of itself.

### 2   Every third lamp

Write z = E(k/3). The three factors sum to 1 + z + z². If k is divisible by three then z = 1 and the total is three. Otherwise z³ = 1 but z differs from one. Multiplication by 1 − z gives 1 − z³ = 0, so the total is zero.

Only k = 3j remains. The surviving frequency is j, and the factor three cancels the factor 1/3. This is the same finite filter that separated wave addresses in the lamp experiment.

### 3   Find the tilted dual

The equations are 2u = k and u + 3v = j. Set (k,j) first to (1,0) and then to (0,1). The dual steps are (1/2,−1/6) and (0,1/3).

The first pairs with the original steps to give 1 and 1/2 − 3/6 = 0. The second gives 0 and 1. Integer combinations account for every solution. The original area is six and the dual area is 1/6.

## Solutions • changing the address

### 4   A whole step of slip

With the new step, the horizontal coordinate is

> an + (s + a)m = a(n + m) + sm.

On each row the new address n + m still runs through every integer exactly once. The vertical coordinate is unchanged.

On the dual side u stays k/a. The new vertical coordinate is

> [j − (s + a)u]/b = [(j − k) − su]/b.

For each fixed k this merely changes the address from j to j − k. A change of basis on the original grid has produced the compensating change on its dual.

### 5   Which side is cheaper?

The central dual term gives four. The error is bounded by 8q/(1 − q) with q = e^(−16π). Since 16π > 48 and e³ > 10, we have q < 10^(−16). Even 9 × 10^(−16) is below the required tolerance.

### A question to carry forward

Keep the integer grid fixed and vary the width of the bell instead. At each positive t, add e^(−πtn²) over the integers n. What happens to this sum when we replace t by its reciprocal?
