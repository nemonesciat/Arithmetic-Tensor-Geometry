# The determinant at every scale

## Four lamps and two switches

Two switches supply the digits x and y. A pair of wires carries the result to a board with four lamps, one for each possible output pair. Only the units digit of each output reaches the board. The label 01 means the pair (0,1).

Wire the same switches in two different ways.

> A(x,y) = (x + 2y, 2x + y)

> B(x,y) = (x + y, x + 3y)

![Each input lights its own lamp under A. Under B the inputs with equal digits light 00 and the other inputs light 11.](figures/switch4.svg)

Run through all four settings. Under A each lamp lights once. Under B two lamps light twice each. The other two never light.

### What if the display is too narrow?

Give each wire a second digit. There are now sixteen settings and sixteen lamps. How many lamps will B reach? A first guess might be four. If half the choices disappear at each step, only a quarter should remain.

## The missing lamps

Write the outputs of B as a and b. Subtract them.

> b − a = 2y.

Their final binary digits agree. This eliminates half the lamps. To see whether any more disappear, try to reach a particular pair of the same parity, say (3,1) modulo 4.

![Among the sixteen output pairs the eight of matching parity are reachable. The highlighted pair is three and one.](figures/board4.svg)

We need 2y equal to −2 modulo 4. Both 1 and 3 work for y. Taking x = 3 − y gives the settings (2,1) and (0,3).

### The count at any resolution

For any same-parity representatives a,b choose y = (b − a)/2 and x = a − y. These are integers and give the desired outputs exactly. Reduce the inputs to fit the display.

At every positive number of digits precisely half the lamps light. One restriction has followed us through every enlargement of the board.

## Which digit was lost?

At three digits the settings (2,1) and (0,3) from page 64 give different readings. Their full outputs are (3,5) and (3,9), which reduce to (3,5) and (3,1) modulo 8. We have separated the pair.

But a new ambiguity has appeared. To reach (3,1) modulo 8 we need y equal to 3 or 7. The two settings are now (0,3) and (4,7).

![For target three and one the two possible values of y differ only in the highest visible bit at each resolution.](figures/hidden4.svg)

### Follow the ambiguity

At k digits the equation 2y = b − a modulo 2^k specifies y modulo 2^(k−1). The highest visible bit remains free. Once y is chosen, x is fixed modulo 2^k.

An extra output digit settles the old question and poses a new one. With the entire infinite output in hand we can recover every input digit. A map is injective if distinct inputs always give distinct outputs. B is injective on pairs of 2-adic integers. On each finite board some inputs collide.

## A ruler for pairs

Suppose two settings differ by u in the first coordinate and v in the second. How many digits do the two settings share before either coordinate gives them away?

Take u = 24 and v = 40. Each difference has three initial zeros when read from the units digit upward. If we replace 40 by 12, the second wire gives the game away after two places.

![Three differences written units digit first. The first one in each row marks the end of agreement with zero.](figures/pair4.svg)

The first disagreement corresponds to the larger distance. This suggests the maximum norm

> ‖(u,v)‖₂ = max(|u|₂, |v|₂).

The subscript here names the prime. We take the maximum because both coordinates must pass the test. The distance between two settings is the norm of their difference.

For a linear map M the output difference is M applied to the input difference. To check all pairs of settings we can therefore study one vector at a time.

## A measurement cannot grow

Allow any two-by-two matrix M whose entries belong to Z₂. In this binary setting we call such entries integral. Let its first row be (a,b) and put w = (u,v).

Both coefficients have reading at most 1. The first output satisfies

> |au + bv|₂ ≤ max(|au|₂, |bv|₂) ≤ ‖w‖₂.

The second row obeys the same bound. Together they give

> ‖Mw‖₂ ≤ ‖w‖₂.

There is a second way to see this. Every shared initial block of digits stays shared because addition and multiplication respect remainders. A matrix with integral entries can postpone a disagreement. It can never make one arrive earlier.

### Run the argument backward

Suppose an inverse N also has entries in Z₂. Apply the same estimate to the return journey.

> ‖w‖₂ = ‖N(Mw)‖₂ ≤ ‖Mw‖₂ ≤ ‖w‖₂.

Both inequalities must be equalities. The map preserves every distance. Such a map is called an isometry.

We need a way to recognize when the return journey uses only integral coefficients.

## The determinant comes back

Let M have rows (a,b) and (c,d). Suppose we know the outputs s = ax + by and t = cx + dy. Multiply the first equation by d and subtract b times the second. Repeat the elimination for y.

> ds − bt = (ad − bc)x

> at − cs = (ad − bc)y

The same number stands between us and either input. Write D = ad − bc, the determinant of M.

### An odd determinant

If D is odd it has a reciprocal in Z₂ by page 52. The two equations give an inverse with integral coefficients. Substitution verifies the inverse for every output pair. By page 67 the matrix preserves all distances.

For A we obtain D = 1 − 4 = −3. Its sign reverses orientation in the real plane. Its oddness lets us recover both inputs at every binary resolution.

For B the determinant is 3 − 1 = 2. We already know which subtraction forces a division by 2. Could some more ingenious route avoid the problem?

## One test is enough

Reduce both columns of M modulo 2. Only four columns are possible.

![The zero column and three nonzero binary columns. Every pair of distinct nonzero columns has odd determinant.](figures/columns4.svg)

If a column vanishes, the corresponding input (1,0) or (0,1) maps to zero modulo 2. If the columns agree, their sum vanishes modulo 2, so (1,1) does the same.

The only remaining possibility is two distinct nonzero columns. Check the three unordered pairs above. Each determinant is 1 or −1 before reduction. Exchanging columns changes the sign and leaves the parity alone.

### The criterion

An even determinant therefore supplies an input of norm 1 whose output has norm at most 1/2. It also makes two settings collide on the first board.

### Result 4.1    The determinant test modulo two

For a two-by-two matrix over Z₂ the following tests are equivalent. The determinant is odd. The first board lights every lamp. On every finite board the map is a permutation, reaching each lamp exactly once. The map preserves every distance.

The inverse on page 68 proves all the positive assertions at once. The collision proves all the failures.

## The same determinant, different boards

Consider two transformations C and E.

> C(x,y) = (x,4y)        E(x,y) = (2x,2y)

Both determinants are 4. Before looking below, predict how many lamps each reaches on the first board and on the second.

![Modulo two the maps reach two and one outputs. Modulo four both reach four outputs in different arrangements.](figures/equal4.svg)

C leaves one coordinate alone and delays the other by two places. E delays each coordinate by one. At one digit E leaves only the origin. At two digits each image occupies a quarter of the board.

### What can the determinant count?

The product 4 records two factors of 2. It gives no instructions about how to distribute them between the wires. Yet once the display is wide enough, both machines occupy the same fraction of it.

Does every integral matrix with determinant 4 eventually reach one quarter of the board? To find out, we need to straighten the wires.

## Changing the labels

Imagine placing a reversible machine before M. As we run through all settings, the machine merely changes their order. A reversible machine after M relabels the lamps. Neither changes the number of lamps reached.

![Reversible changes of input and output coordinates on either side of M preserve the size of its image.](figures/relabel4.svg)

Three operations will suffice. Interchange two coordinates. Add an integral multiple of one coordinate to the other. Multiply one coordinate by an odd unit.

Each operation has an integral inverse. Swap back, subtract the same multiple, or multiply by the reciprocal unit. Each determinant is a unit, so none changes the 2-adic reading of the determinant of M.

### Try it on B

Give the inputs new names u = x + y and v = y. We can recover x = u − v. The outputs become (u,u + 2v). Replace the second output by the second minus the first.

We are left with (u,2v). The checkerboard on page 64 becomes a board with every other row lit. Only the labels changed.

## A diagonal hidden inside a matrix

Take any two-by-two matrix over Z₂ with nonzero determinant. Among its nonzero entries choose one with the fewest initial zeros. Call that count r. Swap rows and columns to put the chosen entry first.

It is 2^r times an odd unit. Multiply its row by the inverse unit. Every entry is still divisible by 2^r, so the rows now have the form

> (2^r, 2^r b)      and      (2^r c, d).

Subtract c times the first row from the second. The lower left entry vanishes. Subtract b times the first column from the second. The upper right entry vanishes too.

The last entry d − 2^r bc is divisible by 2^r. It cannot vanish because the determinant has stayed nonzero. Remove its odd factor as before. The resulting map is

> (x,y)   maps to   (2^r x, 2^s y),     r ≤ s.

This is the two-dimensional case of Smith normal form over Z₂. Since each change multiplied the determinant by a unit, the original determinant contains exactly r + s factors of two.

## Counting the lamps

A wire multiplied by 2^r shows r initial zeros if the display is wide enough. On a k-digit display the number of forced zeros is the smaller of k and r. Every remaining digit can be chosen freely.

Apply this observation to both wires on page 72. The fraction of all lamps reached is

> 1 / 2^m      where m = min(k,r) + min(k,s)

For delays 1 and 3, a two-digit display has three forced zeros. Only one lamp in eight lights.

![For delays one and three the visible fraction drops from one quarter to one eighth to one sixteenth and then remains constant.](figures/delay4.svg)

Once k reaches s, the exponent is r + s. The fraction stays at

> 1/2^(r+s) = |det M|₂.

Counting finite sets has given us an arithmetic analogue of area scaling. Every finer board gives exactly the same proportion.

### A check

If the determinant is 4 then r + s = 2. Two digits always suffice. For E on page 70 one already suffices.

## A square in two geometries

Return to A. Its two columns are (1,2) and (2,1). Draw the parallelogram they span in the ordinary plane. Then use the same columns to label a board modulo 3.

![The real image parallelogram has area three. The three reachable output pairs modulo three are zero zero, one two and two one.](figures/area4.svg)

The real area is 3. On the board the second column is twice the first modulo 3. We reach just three of the nine lamps. The binary board on page 63 had no hint of this obstruction.

### Does the fraction stay at a third?

Write u = x + 2y and v = y. The outputs become (u,2u − 3v). Subtract twice the first output from the second. The resulting map is (u,−3v).

On every board modulo 3^k with k positive the second wire has one forced ternary digit. At every other prime, multiplication by −3 is invertible. The ordinary area factor and the fraction at 3 multiply to 1.

## Every prime gets a board

For a prime p use labels modulo p^k. Here k is positive. The first digit has p choices. Multiplication by p shifts each digit one place and inserts a zero. Multiplication by an integer coprime to p permutes all labels by the argument of page 44.

The proof on page 72 works here as well. To see this without constructing a new field, start with an ordinary integer matrix. During elimination allow fractions with denominators coprime to p. They have remainders at every level because their denominators are invertible there.

Choose the entry with the fewest factors of p, remove its unit factor and clear its row and column. Every operation and its inverse works on every board. The same count gives the eventual fraction |det M|ₚ.

### One example with two exceptional primes

![The matrix with diagonal eight and nine has area factor seventy-two, eventual binary proportion one eighth and ternary proportion one ninth.](figures/multi4.svg)

The binary board sees the first coordinate delayed by three places. The ternary board sees the second delayed by two. Every other prime sees a permutation.

## The product formula

Let q be a nonzero rational number. Use the ordinary absolute value for the real reading, written |q|∞. For the prime readings keep the normalization |p|ₚ = 1/p.

Factor the numerator and denominator. A prime p occurring with net exponent e contributes p^e to the ordinary size. That same prime contributes p^(−e) to its own reading and contributes 1 to every other prime reading.

![For minus twelve fifths the real factor is twelve fifths, the factors at two and three are one fourth and one third, and the factor at five is five.](figures/balance4.svg)

All contributions cancel in pairs. This proves the product formula.

### Result 4.2    The rational product formula

> |q|∞ × |q|₂ × |q|₃ × |q|₅ × … = 1.

Only finitely many factors differ from 1. The order of multiplication makes no difference.

### Put a determinant in place of q

For an integer matrix of nonzero determinant, the ordinary area factor times all the eventual board fractions equals 1. For a rational matrix of nonzero determinant the identity still holds, although a prime reading greater than 1 cannot be a fraction of lamps.

## What the balance leaves free

A shear sends (x,y) to (x + Ny,y). Let N run through the positive integers. The determinant remains 1. Every prime board is a permutation, and ordinary area stays fixed.

![Three parallelograms with base one and height one, sheared by zero, one and three units. Their areas are identical.](figures/shear4.svg)

The vertical unit vector becomes (N,1). Its ordinary length grows beyond any bound. A fixed product of determinant readings gives no upper bound on this length.

### Why the entries matter

Now take the diagonal map (x,y) to (2x,y/2). Its determinant is again 1. Over Q₂ it takes a vector of norm 1, namely (0,1), to a vector of norm 2. It sends (1,0) to a vector of norm 1/2.

The integral hypothesis on page 69 did real work. The second output may leave Z₂ altogether. A determinant of 1 alone does not make this map a permutation of the binary boards.

## Two copies of the same wire

Take the diagonal map T with diagonal entries 1 and 2. Think of the two coordinate directions as carrying delays 0 and 1. Make a tensor product of two copies of T.

Each new coordinate is labeled by a pair of old directions. The two multipliers multiply, so the delays add.

![A two by two array of tensor multipliers one, two, two and four with corresponding delays zero, one, one and two.](figures/tensor4.svg)

The new diagonal is (1,2,2,4). On the first binary board only the first coordinate can vary. Two lamps light out of sixteen. On a board with at least two digits we have four forced zeros altogether. The fraction is 1/16.

### Why did the first fraction fail to predict the second?

The fourth wire needs two places to reveal its entire delay. Once it does, the determinant 16 and the fraction 1/16 account for each other exactly.

Try predicting the delays for three copies before turning to the workshop. How often will the delay 2 occur?

## Workshop · test a transformation

### 1   A lamp that never lights

Use B from page 63. Find every input modulo 16 giving output (7,3). Give a nearby output with no possible input. How many solutions does (7,3) have in pairs of 2-adic integers?

### 2   Which disagreement survives?

The rows of F are (3,4) and (2,5). Two settings differ by (12,8). Predict the distance between their outputs before multiplying. Verify it. Why would testing just this one vector be insufficient to prove that F is an isometry?

### 3   Straighten the wires

The rows of G are (6,2) and (2,6). Find the two binary delays using the smallest entry valuation and the determinant. Then exhibit row and column operations giving the diagonal form. Count the lamps reached modulo 2, 4 and 8.

### 4   Read the board backward

A two-by-two matrix over Z₂ reaches the fractions 1/4, 1/8, 1/16 and 1/16 on its first four boards. Recover its two delays, assuming nonzero determinant. Could a later board reveal another forced digit?

## Workshop · compare the rulers

### 5   The exceptional primes

A matrix has rows (3,1) and (1,−3). Find the ordinary area factor and every prime at which some lamps go dark. At each exceptional prime, give the fraction lit on the first board. Will it change?

### 6   A rational determinant

A diagonal map has multipliers 9/2 and 5/3. Compute its determinant and all its nontrivial readings, including the real one. At which primes does a wire send some integral input outside the integral pairs? Does the determinant have to expand at such a prime?

### 7   Three tensor factors

For three copies of T on page 78 list the eight delays. Compute the fractions of reachable lamps at one, two and three binary digits. Check the final fraction against the ordinary determinant.

### 8   Does the product still equal one?

Measure a pair of rational numbers by the maximum absolute value of its coordinates at every prime and also at the real place, meaning the ordinary ruler. Multiply those readings for (2,3), then for (10,15). Does the product formula fail? Explain why scaling both coordinates by any nonzero rational preserves this new product.

## Worked solutions    /    the finite boards

### 1   Two settings and one limit

We need 2y equal to −4 modulo 16. Thus y is 6 or 14, giving (1,6) and (9,14). The lamp (7,4) is impossible by parity. With the full output we have y = −2 and x = 9 uniquely. This pair reduces to the second setting.

### 2   A prediction from parity

The determinant is 15 − 8 = 7, an odd unit. The distance stays at max(1/4,1/8) = 1/4. The output difference is (68,64), whose readings are 1/4 and 1/64. Even the map (x,y) to (x,0) preserves the norm of this particular difference while killing the second direction.

### 3   Two delays

The smallest valuation is 1. The determinant 32 has valuation 5, leaving delay 4 for the second wire. Swap the columns. Subtract three times the first row from the second, leaving rows (2,6) and (0,−16). Subtract three times the first column from the second and negate the second row. The counts are 1, 2 and 4 out of 4, 16 and 64.

### 4   No further drop

The first step forces two zeros, so both delays are positive. The second forces only one more, so the smaller delay is 1. The third still forces one more, and the fourth adds none. The larger delay is 3.

## Worked solutions    /    the product across places

### 5   Area ten

The determinant is −10. At 2 and 5 the delays are 0 and 1 because a coefficient is 1 and each prime occurs once. The fractions 1/2 and 1/5 hold from the first board onward. Every other board is full.

### 6   Expansion on one wire

The determinant is 15/2. Its readings at the real place, 2, 3 and 5 are 15/2, 2, 1/3 and 1/5. The entries have denominators at 2 and 3. At 3 the determinant suggests contraction even though the second wire expands. For complete concealment take the diagonal (3,1/3). Every determinant reading is 1.

### 7   Eight wires

The delays in order from 000 to 111 are 0, 1, 1, 2, 1, 2, 2, 3. At one digit seven wires force a zero. At two digits the three wires of delay 2 and the wire of delay 3 add four more. The last digit adds one more. The fractions are 1/128, 1/2048 and 1/4096. The determinant is 2^(12) = 4096.

### 8   A different invariant

The real maximum for (2,3) is 3. Every prime maximum is 1. For (10,15) the real maximum is 15, and only the maximum at 5 differs from 1, giving 15 × 1/5 = 3. Multiplying a pair by q scales each maximum by the corresponding reading of q. Those factors multiply to 1 by page 76.

## When the ruler measures a direction

The pairs (2,3) and (10,15) point along the same line through the origin. The last exercise found a measurement of that line that survives a change of representative.

Choose any nonzero rational pair. Clear the denominators and divide out the greatest common divisor. The resulting integer pair has no prime dividing both entries. At every prime at least one entry therefore has reading 1, and neither has a larger reading.

Only the ordinary maximum remains. This is the multiplicative projective height of a rational point on the projective line, with the maximum convention at the real place. We can compute it with two integers. The product formula explains why the answer belongs to the line.

### A question for the next chapter

A line needs one vector to describe it. A plane needs two, and we can change the basis in many more ways. Which numbers built from two vectors all change by the same factor when we replace that basis?

### Notes and sources    /    Classical

[5] Andrew V. Sutherland, MIT 18.785, Lecture 1 (2015), Theorem 1.9. The product formula uses the conventional normalization at each prime.

[6] Smith normal form over the integers, University of Notre Dame. Compare the integer diagonal form with the local argument on page 72. The allowed changes of coordinates depend on the ring.
