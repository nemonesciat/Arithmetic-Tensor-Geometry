# What travels along a wire?

## Two ends of a piece of string

Put a switch at each end of a piece of string. Allow the settings 1 and 2. Pay one unit whenever the ends agree, zero otherwise. Beside it put our familiar signed wire.

![The equality table and alternating table on two settings.](figures/tables46.svg)

The tables look different. Turn the two coordinates at the second end through a right angle, choosing the direction that sends the first unit vector to the second. The equality table becomes the signed table. Even the change of basis has determinant one.

So why did we never measure the distance between the ends of the signed wire?

In one experiment the wire was part of a supply we were trying to buy. In the other it was an instruction for measuring what we had already bought. Let us put a price on the supply and write the instructions separately.

## A label at a distance

Place A and B one unit apart. Give them the same label j with d possible values. The table has a one at (j, j) for each j and zero elsewhere. As a matrix it is the identity of size d.

A can replace its jth unit vector by a column u(j). B can independently replace its jth unit vector by v(j). Their resulting table is

> sum over j of u(j) times transpose(v(j)).

![Three labels become three outer products at the receiving sites.](figures/supply46.svg)

The output has rank at most d. Conversely choose a basis of the column space of any rank d matrix. The coordinates of its columns in that basis give the rows needed at B. The shared label suffices.

Measured in bits, the charge at unit distance is log d. All logarithms in this part are to base two. At distance r the charge is r log d. For one bit at unit distance we pay one. On [page 661 (Chapter 31)](31-measurements.md) we paid log 2 in natural units. Divide by the natural logarithm of two to change units.

## What one site can do alone

Add a third site C. Supply a label i to A and B and another label j to A and C. A holds both local factors. Its basis is indexed by pairs (i, j). It may apply one linear map to that whole space. B sees only i and C sees only j.

![The two independent labels meet at A.](figures/fork46.svg)

For equal ranges let A send unequal pairs to zero and the pair (i, i) to the ith unit vector. Leave B and C alone. The surviving table has a one exactly when all three outputs agree.

This is a tensor restriction. We used a linear map at each site. A did not send a message after looking at either neighbor. It discarded basis elements of its own input.

At three corners of a unit equilateral triangle the two binary wires cost two. The old cut calculation on page 58 of Volume I gave a lower bound of one and a half. Where did that half come from?

## Pay each end once

Call the three side lengths c = AB, b = AC and a = BC. Give A a weight x, B a weight y and C a weight z. We want the weights at the ends of each side to pay exactly its length.

> x + y = c,    x + z = b,    y + z = a.

Thus twice x is b + c - a. The triangle inequality makes it nonnegative. The other two weights follow by cycling the letters.

![A triangle with side lengths three, four and five and vertex weights one, two and three.](figures/triangle46.svg)

To supply a common label of d settings, the product of the dimensions crossing each one-site cut must be at least d by matrix rank. Take logs. Multiply the three inequalities by x, y and z and add.

Each edge is now charged exactly its length per bit. The lower bound is half the perimeter times log d. For a unit triangle and a single bit this is 3/2. A single exact network of binary edges has integral cost there. It needs at least two. The construction on page 969 reaches two.

## Move the third pin

Keep A and B fixed, one unit apart. Place C halfway between. A label shared by all three costs half the perimeter per bit in the geometric measurement we are about to use. On the line this is one.

Lift C a height h above the midpoint. How much more does that measurement charge than for the original wire AB?

![A moving site above the midpoint of a unit segment.](figures/lift46.svg)

The two sloping sides both have length √(1/4 + h²). The extra charge per bit is therefore

> √(1/4 + h²) - 1/2.

Multiply top and bottom by the sum of the same two lengths. The difference becomes

> h² / (√(1/4 + h²) + 1/2).

Try the same displacement with a ruler that adds horizontal and vertical travel. The extra charge for the same half-perimeter rule would be |h|. With our Euclidean ruler divide by the square of h. The quotient tends to one. The sharing pattern never changed. Which ruler we used to measure a side has decided the power.

## Where the matrix product sits

On the three edges place independent labels i, j and k. Give A the pair (i, j), B the pair (j, k) and C the pair (k, i). Test the three local spaces with arrays a, b and c. The resulting number is

> sum over i, j, k of a(i,j)b(j,k)c(k,i).

First sum over j. Those are the entries of the matrix product ab. Summing against c closes the triangle and gives the trace of abc.

![The labels of matrix multiplication, with j shared by A and B.](figures/product46.svg)

Suppose we also give C a copy of j. This changes the local table at C. A free local map can forget the extra label. Recovering it is another matter. Per bit of j the geometric charge increases by half the detour AC + CB - AB.

Slide C back onto the segment. The extra charge disappears. Can C now recover j from (k, i)? Hold both letters still and vary j. A measurement can miss a distinction even when we know exactly how it changes.

## From a triangle to a hull

For a nonempty set I of sites in the plane write Δ(I) for half the perimeter of its convex hull. Use the length for a segment and zero for a single point. A shared label with d settings has weight Δ(I) log d.

![Adding the central site leaves the hull of a rectangle unchanged. Moving it above the top edge changes the hull.](figures/hull46.svg)

Turn the projection line of [page 654 (Chapter 31)](31-measurements.md) once more. Our three, four, five triangle still gives six. Here we follow the manuscript and write Δ(I) for that normalized mean width W(I). The Smith product Δ on [page 659 (Chapter 31)](31-measurements.md) was an integer.

Group independent labels at each site in their tensor product Y. Add their weights to get w(Y).

At a rectangle of sides three and four, one bit shared at all four corners has weight seven. Include the center and the weight stays seven. The new site receives information. This particular measurement registers no increase.

We have drawn another convex hull. Its points are physical sites in the plane. The corners of Chapter 43 were addresses in a space with one axis per switch. The same construction has answered two different questions.

## The result we borrow

For three sites we paid for one exact network by adding cut inequalities. To compare arbitrary sums we need a stronger result. We state the part of the planar spectral theorem we use, in the convention of reference 3.

For nonempty finite sets S of sites in the plane there are compatible measurements H of complex tensors. Every shared label has the weight on page 973. Adding or removing trivial one-dimensional sites leaves H unchanged.

### Result 46.1    Height from a spectral point

When Δ(S) is positive write

> H(X) = Δ(S) log f(X).

The nonnegative function f is one on nonzero simple tensors and zero at zero. It cannot increase under local linear maps. It multiplies on independent tensor products at the same sites. It adds on direct sums with separate blocks at every site. Give the zero tensor logarithmic value minus infinity.

Take the supremum of H over all such compatible systems on the plane and call it P. For a product Y of shared labels, all systems agree. Hence P(Y) = w(Y). For a general output we do not assume that they agree.

This P is neither a local reading P_v of Chapter 31 nor the invariant polynomial of Chapter 36. How much of Chapter 31 have we used? See page 982.

## How much can a sum conceal?

Give each of m competing constructions its own block at every site. These blocks form a direct sum. Map each block into the intended common output space at its site. The result is the ordinary sum of the outputs.

Suppose no input product of wires cost more than B. For each measurement on page 974 every output has f at most two raised to B divided by Δ(S). Adding the m block readings gives at most m times this amount.

Take logs, multiply by Δ(S), then take the supremum. If Z is the sum,

> P(Z) ≤ B + Δ(S) log m.

![For a unit triangle the allowance grows by three halves on doubling the number of terms.](figures/sum46.svg)

This is where the number of constructions enters. A thousand alternatives are expensive on a small problem. On a million copies even a million alternatives cost very little per copy.

The order matters. We used additivity of each f on separate blocks. We never assumed that a supremum of logarithms was additive on ordinary sums.

## Two tables that fool every cut

At the corners of a unit equilateral triangle take d settings, d at least two. Let Y be the common label. For U light exactly those addresses at which one site shows 1 and the other two agree on a setting from 2 through d.

![The three pairs of addresses of U at d equal to three.](figures/cuts46.svg)

Separate A from the other two. In Y the d rows are distinct unit vectors. In U the first row uses columns (j, j) for j above one. Each other row j uses (1, j) and (j, 1). All rows are nonempty with disjoint supports. The rank is d again.

The other two cuts give the same reports by symmetry. Yet U is a sum of just three constructions. Each fixes one site at 1 and supplies a wire of d - 1 settings to the other two. Apply page 975.

> P(U) ≤ log(d - 1) + (3/2) log 3.

For Y the price is exactly (3/2) log d. Can the upper bound for U fall below it?

## The twenty-fifth setting

Double the two logarithmic readings and exponentiate. We need only compare two integers.

> d³    and    27(d - 1)².

![The comparison reverses between twenty-four and twenty-five settings.](figures/price46.svg)

At twenty-five the margin is just 73. Yet that is enough to exclude a local construction of Y from U. Every permitted local map would keep the price from rising.

For repeated copies use one fixed H at a time. Its values add on tensor products. The upper bound on U holds for each H and every H has the full value on Y. So the discrepancy grows linearly with the number of copies.

All the cut ranks continue to agree. A collection of perfectly correct measurements can collectively miss the obstruction we need.

This argument still demands equality at the output. We are ready to let the two inspectors back into the room.

## Workshop    /    Draw the supply

### 1    A right angle

Write the two by two matrix sending the first coordinate vector to the second and the second to minus the first. Apply it at the second site of the equality table. Explain the sign of the upper right entry.

### 2    A site on the line

A is at zero, B at six and C at two on a line. Find all three endpoint weights on page 970. Which cut contributes nothing? Build the common bit with cost six.

### 3    A fourth point

Move the center of the three by four rectangle on page 973 to a point one unit above the midpoint of its horizontal side of length four. Find the increase in weight for a common label of eight settings.

### 4    A changed ruler

Use the sum of absolute coordinate differences to measure the sloping sides on page 971. Compute the extra half-perimeter. What happened to the quadratic behavior? Do we have permission to use the planar spectral theorem for this new distance?

## Workshop    /    Price the sum

### 5    The extra copy of j

Put A, B and C at a triangle with AB = 5, AC = 3 and BC = 4. Give i, j and k four settings each. Find the original price of the matrix multiplication supply and the new one if C also receives j.

### 6    No later reversal

For integers d at least 25 prove that d³ stays strictly larger than 27(d - 1)². One way is to compare consecutive differences.

### 7    A large menu

On the unit triangle let the number of terms at stage n be n². What is the menu charge per copy? What if there are two raised to n terms?

### 8    A claim that goes too far

At d = 24 can we conclude from page 977 that U converts to Y? Can we conclude that Y converts to U? Identify the direction of every inequality you use.

## Worked solutions    /    Draw the supply

### 1    A right angle

The rows are (0, -1) and (1, 0). The first term of the equality table now has first factor the first unit vector and second factor the second. Its entry in the upper right is plus one. The second term gives minus one at the lower left. Acting at the second site multiplies the table on the right by the transpose.

### 2    A site on the line

The weights at A, B and C are two, four and zero. The cut at C contributes nothing. Supply wires AC and CB. The local equality filter at C leaves one common bit. Their lengths add to six.

### 3    A fourth point

The two new segments each have length √5. They replace four units of boundary. Half the increase is √5 - 2. Multiply by three bits to get 3(√5 - 2).

### 4    A changed ruler

Each sloping length is 1/2 + |h|. The extra half-perimeter is |h|. The power changed when the distance changed. Our borrowed theorem assumes a Euclidean placement. The new perimeter calculation by itself gives no such theorem.

## Worked solutions    /    Price the sum

### 5    The extra copy of j

The three wires cost twice the perimeter, or 24. Replace the two-bit wire AB costing ten by a three-site label costing twelve. The new total is 26.

### 6    No later reversal

Write the difference as D(d). Then D(d + 1) - D(d) equals 3d² - 51d + 28. This is positive for d at least 25 because 3d(d - 17) is positive. Starting at 73 we can only go up.

### 7    A large menu

The first charge per copy is 3 log(n)/n, tending to zero. The second is 3/2 at every stage. The number of alternatives may grow without bound while its price per copy shrinks.

### 8    A claim that goes too far

At 24 the upper bound for P(U) exceeds P(Y). The actual P(U) might be smaller. Even a comparison of the actual values would only supply a necessary condition for a local map. These estimates establish neither conversion.

## The pin that moved and the pin that stayed

On page 971 moving a site changed a price. On page 976 we kept all sites still and changed which labels were shared. Every cut rank stayed fixed, yet the geometric measurement could distinguish the tables.

There is one more way to change the experiment. Keep the target and the sites. Allow the output to miss.

### The two readings called H

[Page 661 (Chapter 31)](31-measurements.md) gives one H over a number field K together with local readings at all its places. Page 974 uses a different theorem about complex tensors. Each H here adds on products and prices a shared bit by half the perimeter. When f adds on blocks, taking its logarithm and multiplying by Δ gives the soft maximum of [page 657 (Chapter 31)](31-measurements.md) in binary units.

These rules explain why the triangle agrees. We have neither identified the H of reference 38 with a member of this family nor used the adelic comparison to take our supremum.

### Notes and sources    /    Quoted result

[3] OpenAI, Arithmetic tensor geometry, 11 December 2026 manuscript. See the introduction on planar spectral functionals and the two-error bound. Page 974 invokes the existence and normalization of the measurements. The sum estimate follows from the direct sum argument there.

For the example of Y and U see section 2 of the annotated research bibliography accompanying this volume. The comparison at twenty-five is a sufficient obstruction. We do not identify the exact price of U.

The cost of moving a pin and the ordinary error in a tensor both use Euclidean geometry. Are we measuring lengths in the same space?
