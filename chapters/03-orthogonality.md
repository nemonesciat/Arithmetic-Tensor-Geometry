# Orthogonality and cancellation

## What can two lengths tell us?

Someone has drawn two arrows on a card and covered them with a sheet of paper. They will tell you just two things. The sum of the arrows has length 5. The difference has length 3.

Can you tell whether the arrows lean toward one another, meet at a right angle or lean apart? You cannot see their coordinates. You do not even know how long either arrow is.

![Two measuring strips of lengths five and three, each divided into unit segments](figures/strips.svg)

### A prediction before the proof

Picture two people pushing a cart. If they push in nearly the same direction, combining their efforts helps. Reverse one push and the two work against each other. If they push at right angles, reversing one leaves the size of the combined push unchanged.

Our longer reading came from adding. That suggests an acute angle. But how much information can two lengths really contain?

> Keep 5 and 3 in mind. By the next page we will know one exact number about the hidden arrows. Then we will draw two different pictures that fit the same evidence.

## Keep the term that disappeared

Call the arrows u and v. Write Q(u) for the square of the length of u. For now, length means ordinary Euclidean length. Write B(u, v) for their dot product. In the plane, multiply the horizontal coordinates together and the vertical coordinates together, then add.

If the first coordinates are a and c, squaring their sum gives a² + 2ac + c². The other coordinates behave the same way. Collecting the terms gives two familiar expansions.

> Q(u + v) = Q(u) + Q(v) + 2B(u, v)

> Q(u − v) = Q(u) + Q(v) − 2B(u, v)

### The choice that changes the question

Add the lines and the mixed terms disappear. We did this with the microphones on page 17. This time subtract the second line from the first. The separate squares disappear instead. The mixed terms combine into four times the dot product.

> B(u, v) = [Q(u + v) − Q(u − v)] / 4

This is the real polarization identity. For our covered drawing the answer is (25 − 9)/4 = 4. Its sign is positive, confirming the acute angle. The number 4 measures alignment together with the lengths of the arrows.

> Adding the squared readings hides alignment. Subtracting them recovers it. Both operations use exactly the same two measurements.

## The same clues, two drawings

Here are two possible drawings. In each one, begin both arrows at the same point. The long diagonal of the parallelogram runs from the starting point to the opposite corner. The other diagonal connects the two arrow tips.

![Two parallelograms with diagonal lengths 5 and 3, one a rhombus and the other skewed](figures/twins.svg)

### Left drawing

Take u = (2.5, 1.5) and v = (2.5, −1.5). Their sum is (5, 0), their difference (0, 3). Their dot product is 6.25 − 2.25 = 4. Their squared lengths are both 8.5.

### Right drawing

Take u = (3.4, 1.2) and v = (1.6, −1.2). Their sum is still (5, 0). Their difference is (1.8, 2.4), whose squared length is 3.24 + 5.76 = 9. The dot product is 5.44 − 1.44 = 4. Their squared lengths are 13 and 4.

Both pairs give the same dot product and the same total squared length, 17. To recover the angle itself we need the product of the individual lengths. The two drawings supply different products.

## From alignment to a shadow

Put u along a horizontal line. Drop a perpendicular from the tip of v to that line. We seek the point tu where it lands.

![A slanted vector splits into a projection along u and a perpendicular remainder](figures/foot.svg)

Call two vectors orthogonal if their dot product is zero. Thus B(v − tu, u) = 0. Multiplying out gives B(v, u) − tQ(u) = 0. For u nonzero this fixes the shadow completely.

> t = B(v, u) / Q(u)

Try u = (2, 0) and v = (3, 4). The dot product is 6 and Q(u) is 4. The shadow is 1.5 copies of u, ending at (3, 0). The remainder is (0, 4).

### A limit on alignment

The squared length of the shadow is t²Q(u). It cannot exceed Q(v), because the squared length of the remainder is nonnegative. Substitute our value of t and multiply by Q(u).

> B(u, v)² ≤ Q(u) Q(v)

## How much can two arrows agree?

The last inequality is Cauchy–Schwarz. If either vector is zero, both sides vanish. Otherwise equality means the perpendicular remainder vanishes. One arrow then lies along the same line as the other.

Divide the dot product by the product of the lengths. The result always lies between −1 and 1. In ordinary Euclidean geometry this number is the cosine of the angle, the signed fraction of one arrow’s length that lies along the other.

![Three pairs of arrows give cosine values minus one, zero and one](figures/agree.svg)

### Return to the covered drawing

For the first pair the cosine is 4/8.5, about 0.47. For the second it is 4/√52, about 0.55. Both angles are acute, and the second is smaller. This is the missing information from page 24.

### Why this works beyond the plane

With a thousand coordinates we can still multiply corresponding entries and add. The expansion, projection and bound use only sums and products. The shadow argument goes through without a drawing. We can even use this ratio to define an angle between two arrays of numbers.

## Four rulers, four outlines

Return to the street grid. For a point (x, y), put a = |x| and b = |y|. They are the two distances traveled along the coordinate axes. Consider four familiar or nearly familiar ways to combine them.

![Four unit balls with a common scale, a diamond, a circle, a rounded square and a square](figures/balls.svg)

The street ruler adds a and b. The Euclidean ruler takes the square root of a² + b². The fourth-power ruler takes the fourth root of a to the fourth plus b to the fourth. The maximum ruler takes whichever of a and b is larger.

For a finite exponent p at least 1, raising each distance to p, adding, then taking the pth root gives the p-norm. We use the standard fact that these rules satisfy the triangle inequality. The general proof is called Minkowski’s inequality.

### Boundary or filled region?

The outline consists of points of length exactly 1. Fill it in and you have the closed unit ball, all points of length at most 1. Walk along the diagonal x = y. The four boundaries meet it at coordinates about 0.50, 0.71, 0.84 and 1.00 on each axis.

## What the convex hull remembers

Stretch a rubber band around a collection of points. The region it encloses, including its edge, is their convex hull. More precisely, take the smallest region containing the points and the entire straight segment between any two points in the region.

![The same four compass points in a diamond, and two Euclidean unit points connected by a chord](figures/hull.svg)

Take the four compass points one unit from the origin. Their convex hull is the street ruler’s diamond. That construction used just four points. Taking the convex hull of the entire Euclidean unit circle gives the filled disk.

### Why every norm passes this test

Write N for any norm. Choose two points u and v inside its unit ball. A fraction t of the way from u to v, with t between 0 and 1, the point is (1 − t)u + tv. The triangle inequality and scaling give

> N((1 − t)u + tv) ≤ (1 − t)N(u) + tN(v) ≤ 1.

The whole segment stays inside. Thus every norm ball is convex. Taking its convex hull again changes nothing. Convexity alone cannot explain why one ruler lets us recover a dot product. We need a test that some perfectly good norms fail.

## The diagonal experiment

Choose u = (1, 0) and v = (0, 1). Each side of the resulting square has length 1 for all four rulers. The sum of the four squared side lengths is always 4. Now measure the two diagonals with each ruler.

![Squared diagonal totals equal 8, 4, twice the square root of two and 2, compared against the target 4](figures/testbars.svg)

For the street ruler each diagonal is 2, so the total is 8. The maximum ruler reads 1 twice, giving 2. The fourth-power ruler reads the fourth root of 2 twice. Squaring those readings gives a total of 2√2, about 2.83. Only the Euclidean ruler gives 4.

### Every finite p in one calculation

Each diagonal has pth power of length 2. For their squared lengths to add to 4, each length must equal √2. Raising √2 to the power p gives 2 exactly when p = 2. This one square rules out every other finite p in this family.

The fourth-power outline has no corners. Even a smooth, rounded shape can fail the test. We have ruled out a particular identity, while ordinary cancellation such as u + (−u) = 0 still works everywhere.

## A wrong answer worth keeping

The polarization formula accepts any squared norm Q as input. What happens if we feed it the square of street length? Call what comes out F. If F really measures alignment like a dot product, it should add when we join two steps.

> F(u, v) = [Q(u + v) − Q(u − v)] / 4

Let e = (1, 0) and f = (0, 1). Hold the second argument fixed at e. Compute three readings.

![Street-length polarization gives 1 and 0 for separate steps but 2 for their sum](figures/failure.svg)

For the joined step, (e + f) + e = (2, 1) has street length 3. The other input is f, with length 1. The reading is (9 − 1)/4 = 2. The separate readings add to just 1.

### What went wrong?

A dot product must satisfy B(e + f, e) = B(e, e) + B(f, e). Our candidate gives 2 on the left and 1 on the right. We can subtract the squared readings, but the resulting rule fails to be linear.

Could every norm that passes the diagonal test avoid this failure? We have reached the hard direction of a classical theorem.

## The Jordan–von Neumann theorem

An inner product on a real vector space is a rule B that measures two vectors together. It is symmetric, so switching their order changes nothing. It is linear in each input, so sums and scale factors pass through. Finally B(u, u) is positive for every nonzero u.

An inner product induces a norm when the length of u is the square root of B(u, u). We now start with a norm N and ask whether such a B exists. Write Q(u) = N(u)².

### The theorem, real version

A norm comes from an inner product exactly when every pair of vectors satisfies the parallelogram law

> Q(u + v) + Q(u − v) = 2Q(u) + 2Q(v).

When it exists, the inner product is unique. The formula on page 23 recovers it. No assumption about a complete space or a finite number of coordinates is needed.

### One direction is already done

If an inner product gives the lengths, linearity and symmetry give the two expansions on page 23. Add them to get the displayed law. Subtract them to get the unique candidate for B.

### The surprise

In the other direction there is no dot product to expand. We must make linearity emerge from an equation about lengths alone. Follow the next two pages for the proof, or skip to the ellipse on page 34 for the geometric payoff.

## Proof I   The midpoint trick

Assume the parallelogram law. Fix a vector y. For any z define

> F(z) = [Q(z + y) − Q(z − y)] / 4.

We want F(a + b) = F(a) + F(b). The trick is to work with two points equally far from a common center x. Call those points x + h and x − h.

![The two shifted pairs centered at x plus y and x minus y have the same offset h](figures/midpoint.svg)

Apply the parallelogram law first to x + y and h, then to x − y and h. Each row of the picture gives one equation.

> Q(x + y + h) + Q(x + y − h) = 2Q(x + y) + 2Q(h)

> Q(x − y + h) + Q(x − y − h) = 2Q(x − y) + 2Q(h)

Subtract the lower row from the upper. The last terms, both 2Q(h), disappear. Pair the two terms containing +h, then the two containing −h. Divide by four. By the definition of F, this leaves

> F(x + h) + F(x − h) = 2F(x).

The value at the midpoint is the average of the endpoint values. We got this far using only the law we assumed.

## Proof II   From halves to all scales

First, F(0) = 0 because opposite vectors have equal length. Set h = x in the midpoint equation. It gives F(2x) = 2F(x). Now pick the midpoint and offset to suit any two endpoints a and b.

> x = (a + b)/2       h = (a − b)/2

Then x + h = a and x − h = b. The midpoint equation and doubling rule together give F(a) + F(b) = 2F(x) = F(a + b). That is additivity.

### Scaling by an arbitrary real number

Repeated addition gives F(nz) = nF(z) for positive integers n. Additivity gives F(−z) = −F(z). Apply the integer rule to z/n, then multiply by an integer m. This proves F(tz) = tF(z) for every rational t = m/n.

Why can we pass to irrational t? The triangle inequality gives |N(a) − N(b)| ≤ N(a − b) by bounding each length by the other plus their separation. Thus nearby inputs give nearby lengths. Squaring and subtracting preserve continuity, so F is continuous too. Approximate t by fractions and take the limit on both sides.

### Put the second argument back

Set B(z, y) = F(z). We proved linearity in z. Since Q(z − y) = Q(y − z), switching z and y leaves B unchanged. Symmetry now gives linearity in y as well. Finally,

> B(z, z) = [Q(2z) − Q(0)] / 4 = Q(z).

This is positive for nonzero z and recovers N exactly. The proof is complete.

## The ellipse that passes every test

Here is a ruler that charges twice as much for motion along the horizontal axis. To measure (x, y), stretch the paper horizontally by a factor of two and then measure ordinary length.

> Q(x, y) = 4x² + y²

![An ellipse with horizontal radius one half becomes a circle after horizontal stretching by two](figures/ellipse.svg)

The unit ball is an ellipse. A quarter turn changes the reading of (1, 0) from 2 to 1. Yet every parallelogram passes the diagonal test. Stretching everything first still gives a parallelogram, and the ordinary Euclidean law holds in the stretched picture.

### Its hidden inner product

If u = (a, b) and v = (c, d), the dot product after stretching is 4ac + bd. Try u = (1, 1) and v = (1, −1). Their ordinary dot product is zero. The new one is 3. Even the question of which directions are perpendicular depends on the ruler.

Chapter 2 asked for invariance under all ordinary rotations of the original paper. That singles out a round disk up to scale. This chapter asks for an inner product. In the real plane every centered, nondegenerate ellipse works, including a circle.

## A first Fourier experiment

Picture four equally spaced marks around a dial. Record the horizontal coordinate at each mark, starting at the right and moving counterclockwise. Then record the vertical coordinates. Call these two lists c and s.

![Four samples each of horizontal and vertical coordinates on the unit circle](figures/waves.svg)

### Read a mixture

Suppose a machine records 3c + 2s. It gives (3, 2, −3, −2). Can we recover the two original amounts? The dot product of c and s is zero. Each list has squared length 2. Take the dot product of the recording with c. You get 6, entirely from the first part. Divide by 2 to recover 3. Repeat with s to get 4/2 = 2.

### Make the cancellation visible

In these lists every individual cross product is zero. Turn the pair into c + s and c − s. Now the lists are (1, 1, −1, −1) and (1, −1, −1, 1). Each entry contributes a nonzero cross product. Their sum is 1 − 1 + 1 − 1 = 0.

This is the projection idea behind Fourier analysis. One can recover the amount of a known pattern in a mixture when the other patterns are orthogonal to it. Our two patterns span only part of the space of four readings.

## Can pairs miss a three-way rule?

Here is a puzzle about three lamps. Each is off or on, written 0 or 1. Choose one of the following four rows with equal probability. Cover any column and read only the other two.

![The four equally likely triples 000, 011, 101 and 110, with even sums](figures/lamps.svg)

Every pair of columns shows 00, 01, 10 and 11 exactly once. The visible lamps behave like independent fair coins. Yet the third lamp is determined. It lights up precisely when the first two disagree. Each row has even sum.

### An orthogonal disguise

Replace each 0 by +1 and each 1 by −1. The dot product of any two columns is 1 + 1 − 1 − 1 in some order. It vanishes. Multiply all three entries in any row, however, and the result is always +1.

A complete table of joint probabilities would have three indices, each taking two values. Four entries are 1/4 and four are zero. If all three lamps were independent, all eight entries would be 1/8. The two tables agree on every pair.

> This example separates pairwise information from a three-way constraint. The relation is parity, arithmetic modulo 2. It gives us a reason to study tensors without assuming a theorem about primes.

## Two places geometry enters

A tensor has entries we can measure and indices we can place at sites. The two uses of Euclidean geometry give different answers.

### Entries as coordinates

List the entries of a tensor as one long vector. Squaring, adding and taking the square root gives its Euclidean size. The Waterloo reading guide to the extended Riemann hypothesis manuscript describes an inequality in which the logarithm of this size bounds a sum of drops in tensor measurements at primes. Page 12 has a simpler comparison for a determinant. [2]

### Indices at locations

The abc manuscript assigns tensor indices to points of an auxiliary plane. For a shared label with m possible values, the geometric quantity described there is half the perimeter of the convex hull of its sites, multiplied by log m. Moving the sites can change the quantity while leaving every entry unchanged. [3]

For three sites forming a unit equilateral triangle the half-perimeter is 1.5. Double all the distances and it becomes 3. The array still has the same Euclidean size. This hull encloses sites. The norm balls on page 27 enclose vectors of bounded length.

### What we can conclude

Failure of the parallelogram law rules out an inner product giving those exact lengths. It cannot rule out proofs using other norms, other inequalities or different constructions. Neither research comparison here establishes that the Jordan–von Neumann theorem is necessary for RH or abc.

## Workshop   Five tests

### 1   The covered arrows

You learn that u + v has length 6 and u − v has length 8. Find the dot product and the sum of the squared lengths. Could these arrows be perpendicular?

### 2   An invisible ruler

A ruler uses Q(x, y) = x² + 9y². Write its inner product. Find a vector perpendicular to (1, 1) in that geometry. Does a quarter turn preserve all lengths?

### 3   A test that proves too little

For street length, try u = (1, 0) and v = (2, 0). Check the parallelogram law. Explain why your result is consistent with page 29.

### 4   Recover the signal

Use the patterns c = (1, 0, −1, 0) and s = (0, 1, 0, −1). A recording is (5, 1, −1, 3). Find its two projection coefficients. Subtract the mixture you recover. What remains, and how can you tell that neither pattern detects it?

### 5   Three lamps, a different prime

Choose x and y independently and uniformly from 0, 1 and 2. Let z be the remainder of x + y on division by 3. Write all nine triples. How often does each pair (x, z) appear? Can you predict z after seeing only x? After seeing x and y?

> For a further challenge, decide which part of the argument really needs the modulus to be prime.

## Solutions   Rulers and signals

### 1   The covered arrows

The dot product is (36 − 64)/4 = −7. The sum of the squared lengths is (36 + 64)/2 = 50. A negative dot product gives an obtuse angle. For a concrete example take (3, 4) and (3, −4).

### 2   An invisible ruler

Stretch the vertical coordinate by 3. The inner product becomes ac + 9bd for the pair (a, b), (c, d). The vector (9, −1) is perpendicular to (1, 1) because 9 − 9 = 0. A quarter turn takes (1, 0) of length 1 to (0, 1) of length 3.

### 3   A test that proves too little

The two diagonal lengths are 3 and 1. Their squares add to 10. Twice the sum of the squared side lengths also equals 10. Every norm behaves like a scaled copy of ordinary length along one line. The theorem requires the identity for every pair. A single failing pair settles the matter.

### 4   Recover the signal

The dot products with c and s are 5 + 1 = 6 and 1 − 3 = −2. Divide each by 2 to obtain 3 and −1. The recovered part is (3, −1, −3, 1). Removing it leaves (2, 2, 2, 2). Its dot product with either pattern is zero.

Check the squared sizes as well. The recording has squared size 36. The recovered part has 20 and the remainder 16. Perpendicular pieces add exactly as Pythagoras predicts.

## Solutions   Where primality matters

### 5   The complete table

Read each triple in order x, y, z. Moving across a row increases y by one, with z wrapping around when it reaches 3.

> 000       011       022

> 101       112       120

> 202       210       221

Each row contains each value of z exactly once. Given x, all three values of z are equally likely. Given x and y, only one is possible. For any fixed x and z there is exactly one compatible y, the remainder of z − x modulo 3.

### Did we need a prime?

No. Adding a fixed value merely rearranges the remainders for any modulus above 1. Now replace addition by multiplication. Can we always undo multiplication by a nonzero remainder? Modulo 4, doubling either 1 or 3 gives 2. Modulo a prime every nonzero remainder has a multiplicative inverse.

### What survives a change of rule?

A pair can miss a three-way constraint even over a composite modulus. The prime becomes essential only for the stronger requirement that every nonzero multiplier be reversible. When you see a theorem about primes, look for the exact step where the proof needs that extra freedom.

## When a change of ruler adds up

Take the two-entry list (1, 1). Make a new list by multiplying every entry of one copy by every entry of another. There are four products, all 1. Repeat with a third copy and there are eight. This is a tensor product written out as a list.

![After one, two and three copies the numbers of unit entries are two, four and eight](figures/copies.svg)

After n copies there are 2 to the power n entries. For a list of m ones, street length is m, Euclidean length is √m and maximum length is 1. Put m = 2 to the power n and take base-two logarithms.

> Street     n          Euclidean     n/2          Maximum     0

### Why the difference can matter

Divide by the number of copies. The three answers stay at 1, one half and 0, even as n grows. If an argument needs an error per copy that tends to zero, swapping these readings without a correction will fail on this example.

A different argument might supply such a correction or take advantage of extra structure. This example identifies exactly what a proposed substitution would have to address. It makes no claim about which norms a proof must use.

## A map for the second reading

### Rebuild the proof

Start at page 23. Cover the polarization formula and derive it from the two expansions. Then visit page 30. Which property of an inner product failed for the street ruler? On pages 32 and 33, find the moment when the midpoint rule repairs that failure.

### Follow the geometry

Compare the fourth-power ball on page 27 with the ellipse on page 34. Both have smooth boundaries. Only one comes from an inner product. A good check of your understanding is to explain the difference without using the word “round.”

### Sources and scope

[1] P. Jordan and J. von Neumann, “On inner products in linear, metric spaces,” Annals of Mathematics, 1935. Pages 31–33 give the real case. Recovering the full complex inner product requires additional measurements.

[2] A guide to reading the OpenAI proof of the Riemann Hypothesis, version 1.1, December 14, 2026. See the first two pages of the guide hosted by Michael Rubinstein at Waterloo.

[3] OpenAI, The abc conjecture, December 11, 2026 manuscript. See the introductory discussion of the auxiliary plane and the geometric tensor functional.

The numbered entries above link to their sources in the PDF. Page 37 describes reported methods. The arguments in this chapter stand independently of those research claims.
