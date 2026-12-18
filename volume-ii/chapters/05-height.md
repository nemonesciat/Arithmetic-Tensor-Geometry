# The height of a direction

## Where does the line begin?

Draw the line through the origin and (2,3). Mark (10,15) on the same line. Now put a dot halfway from the origin to (2,3).

![The points negative two negative three, one and three halves, two and three, and ten and fifteen lie on the same line.](figures/line5.svg)

Which marked dot is closest to the origin? The answer will change as soon as someone adds a dot halfway to the winner. Among all the nonzero rational points on the line there is no nearest one.

### Change one word

Ask for the nearest nonzero integer point. Now the answer is (2,3), together with its opposite. To see why, take any integer point (x,y) on the line. It satisfies 3x = 2y. Thus x is even. Writing x = 2t forces y = 3t with t an integer.

We have found a way to choose a scale by asking where the line first meets a lattice. What became of the prime measurements on page 83?

## One name for all the dots

Write [2 : 3] for the whole line of rational multiples of (2,3). The brackets tell us that we are free to change both entries by the same nonzero rational factor.

> [2 : 3] = [10 : 15] = [−1 : −3/2].

An ordinary vector has a length and a sense of travel. Our direction is unoriented. Reversing the arrow leaves the line alone.

### The rational projective line

A pair (x,y) of rational numbers, at least one nonzero, gives a projective point [x : y]. The entries are called homogeneous coordinates. Two pairs give the same point exactly when one is a nonzero rational multiple of the other.

When y is nonzero we can divide both entries by y. This leaves [x/y : 1]. In this convention the fraction is x/y. On a drawing of the line, x/y is the horizontal coordinate where it crosses the horizontal line of height 1.

One direction is missing from this list. The horizontal axis never crosses that line. It gives the extra point [1 : 0], called the point at infinity. Together these points form the rational projective line.

## The first square that reaches the line

Center a square at the origin with sides parallel to the axes. Grow its half-width from zero. Look for a nonzero lattice point of our line inside the square or on its boundary.

![Concentric boxes of half-width one, two and three. The first nonzero integer points on the line occur on the third boundary.](figures/box5.svg)

The point (2,3) first enters at half-width 3. Its ordinary Euclidean length is √13. The square measures the larger absolute coordinate.

### The first definition

The height H of a rational direction is the smallest half-width for which the square contains a nonzero integer representative. Thus

> H([2 : 3]) = 3.

This is the multiplicative height with the maximum convention. Our choice of square fixes the convention. A circle would give another useful measurement. We will return to that choice after we understand why the square works.

## Removing the common factor

Find the height of [−6/5 : 9/10]. Clearing the denominators gives (−12,9). Dividing by 3 gives (−4,3). There is no prime left that divides both entries. We call such an integer pair primitive.

![Multiplying both coordinates by ten and dividing both by three gives a primitive representative of height four.](figures/reduce5.svg)

### Why can we stop?

Take a primitive pair (a,b). Suppose multiplying it by m/n gives another integer pair, where n is positive and the fraction is reduced.

Then n divides ma and mb. Since n shares no prime with m, it divides a and b. Primitivity forces n = 1. Every integer representative is an integer multiple of (a,b).

The only primitive choices are therefore (a,b) and (−a,−b). Both give the smallest square. In general,

> H([a : b]) = max(|a|, |b|)   for a primitive pair.

This also works on the axes. The primitive representatives there have one zero coordinate and one coordinate equal to 1 or −1.

## A prime inspects the pair

Return to (−12,9). The ordinary maximum is 12. Which prime can tell that this number is too large?

![The readings at two and three show why only the prime three reduces the maximum of the pair.](figures/inspect5.svg)

At 2 the first coordinate is small, but the second is odd. The maximum stays at 1. At 3 both coordinates are small. The larger reading is 1/3. Multiplying the ordinary maximum by this correction gives 4.

### Why take the larger reading?

Imagine the two entries contain r and s factors of p. We can remove only the number of factors common to both. That is the smaller of r and s.

But the readings are reciprocals of powers of p. The smaller exponent gives the larger reading. In a single expression,

> max(|a|ₚ, |b|ₚ) = 1 / p^m

Here m is the smaller exponent. If one entry is zero, use just the exponent of the other. Every power divides zero.

## The denominators speak too

What if we never clear the denominators? Give each ruler the original pair (−6/5,9/10). Write M for the larger of the two readings obtained with that ruler.

![For the pair negative six fifths and nine tenths the local maxima are six fifths, two, one third and five.](figures/fraction5.svg)

The prime 2 sees a denominator in the second entry. The prime 5 sees one in both. Each supplies a factor that enlarges the answer. The prime 3 sees a common numerator factor and shrinks it.

> (6/5) × 2 × (1/3) × 5 = 4.

This is exactly the height on page 87. Clearing denominators and removing common factors have both happened inside the product.

### Where does the table end?

There are infinitely many primes. Outside the prime divisors of the numerators and denominators of the nonzero coordinates, every nonzero coordinate has reading 1. A zero coordinate always reads zero. All omitted maxima are therefore 1.

## Why the representative disappears

Use the letter v for a place, meaning the ordinary ruler or one of the prime rulers. For a nonzero rational vector X, write Mᵥ(X) for the largest absolute value of its coordinates at that place.

Multiply X by any nonzero rational q. Every coordinate reading acquires the same positive factor at a given place. Taking the maximum pulls that factor outside.

> Mᵥ(qX) = |q|ᵥ Mᵥ(X).

Now multiply these equalities over all places. We use the capital Greek letter Π for a product. Only finitely many factors differ from 1.

> Πᵥ Mᵥ(qX) = (Πᵥ |q|ᵥ) (Πᵥ Mᵥ(X)).

The first parenthesis equals 1 by the product formula on page 76. The product of the maxima therefore depends only on the direction.

### Result 5.1    Height is independent of scale

Choose a primitive integer representative. Its prime maxima are all 1 by page 88. Its ordinary maximum is the height from the square. We have proved

> H([X]) = Πᵥ Mᵥ(X).

The proof never used the number of coordinates. It works for every finite list of rational numbers, provided at least one is nonzero.

## Why the answer can exceed one

Here is a tempting objection. For each nonzero coordinate its own product of readings is 1. Why should putting two such coordinates together ever give anything else?

![The three places choose different coordinates in the pair two and three. Each coordinate row has product one but the row of maxima has product three.](figures/winner5.svg)

Look down the columns. At the ordinary place 3 wins. At 2 the odd entry 3 wins again. At 3 the winner changes to 2.

Taking the maximum separately in each column lets the winner change. Multiplying along a fixed row would miss that change.

### What the product formula cancels

A common rescaling affects both contestants equally at every place. It cannot change who wins. Its effect on the final product cancels.

Changing just one coordinate can change the winners. For example, replacing (2,3) by (2,2) brings the height down to 1. The new pair points along a different line.

## How many directions can fit?

Rational points crowd every interval of the ordinary line. A bound on height changes the question. How many projective points have height at most 2?

![The square of radius two contains sixteen primitive points paired by reversal. The origin is excluded and eight other points are nonprimitive.](figures/finite5.svg)

Choose the representative with positive second coordinate, or (1,0) for the horizontal axis. For second coordinate 1 we can take −2, −1, 0, 1 or 2 as the first. For second coordinate 2 only −1 and 1 survive. Add the horizontal axis. There are eight directions.

### A finite search

In any fixed number of coordinates a bound on height confines the primitive representatives to a finite box of integers. There are only finitely many rational directions of bounded height in that space.

This proof even tells us how to list them. The box can become enormous. Knowing that a search ends and knowing how to search efficiently are different achievements.

## Height and ordinary size

Which fraction has greater height, 1/1000 or 999/1000? In lowest terms both need a box of half-width 1000. Their ordinary sizes are quite different.

A second surprise comes from two fractions that are close. Write them in lowest terms as a/b and c/d, with b,d positive. Subtraction gives

> |a/b − c/d| = |ad − bc| / (bd).

For distinct fractions the numerator is a nonzero integer. It is at least 1 in absolute value. If both heights are at most B, then both denominators are at most B. Consequently

> |a/b − c/d| ≥ 1/B².

### A gap you can almost attain

Take 1/9 and 1/10. The determinant is 10 − 9 = 1 and the gap is 1/90. The general guarantee at height 10 is 1/100. We lost a little by replacing both denominators by the same upper bound.

The determinant has already returned. Can it measure closeness without requiring either direction to be written as a fraction?

## Two lines and one parallelogram

Take two nonzero rational vectors X = (a,b) and Y = (c,d). Draw the parallelogram they span. Its ordinary area is |ad − bc|.

If we double just X, the area doubles. We want a comparison of directions, so divide out the size of each vector. At any place v put

> Dᵥ = |ad − bc|ᵥ / (Mᵥ(X) Mᵥ(Y)).

![Scaling one side by two doubles the area and its corresponding size factor, leaving the ratio unchanged.](figures/normal5.svg)

Scale X by q and Y by t. The determinant picks up qt. The denominator picks up exactly the same absolute-value factor. Each Dᵥ is already independent of both choices of representative.

### A local comparison

The reading vanishes exactly when the two directions coincide. At a prime it is at most 1 by the strong triangle inequality. Indeed, each of ad and bc has reading at most the denominator. At the ordinary place adding these bounds gives at most 2 for the ratio. With the square convention this ratio need not equal the sine of the angle.

## A second use of the product formula

Assume the directions P and Q are distinct. Their determinant is a nonzero rational number. Its readings multiply to 1. The two products in the denominator of page 94 are the two heights. Thus

> Πᵥ Dᵥ = 1 / (H(P) H(Q)).

The first use of the product formula removed the choice of scale from a single vector. This time it removes the determinant of two vectors.

### Read the identity with integers

Let X and Y be primitive integer pairs. Every prime denominator in Dᵥ is now 1. Each prime contributes just its reading of the determinant.

For X = (1,9) and Y = (1,10) that determinant is 1. Every prime contributes 1, and the ordinary contribution is 1/90.

What if some prime sees an especially close pair? Holding the two heights fixed, a small factor must be compensated elsewhere. Since the other prime factors cannot exceed 1, the ordinary reading must be large enough to compensate.

For example, if the heights are 3 and 5 and the reading at 2 is 1/16, the ordinary reading must be at least 16/15. Can equality occur?

## Four identical binary digits

Try P = [3 : 1] and Q = [−1 : 5]. In ordinary arithmetic 3 and −1/5 differ by more than 3. Yet the fractions have the same remainder modulo 16.

![The fractions three and negative one fifth agree at moduli two, four, eight and sixteen, then split at thirty-two.](figures/agree5.svg)

Indeed, 5 × 3 = 15 is congruent to −1 modulo 16. The determinant of the primitive pairs is 3 × 5 − (−1) × 1 = 16.

### Check every factor

The heights are 3 and 5. The ordinary reading from page 94 is 16/15. The reading at 2 is 1/16. Every other prime contributes 1. Their product is 1/15, exactly as predicted.

Why can the ordinary reading exceed 1? We divided area by two maximum norms. With Euclidean lengths the area ratio would be the absolute sine of the angle and could never exceed 1. The choice of ruler is visible in the answer.

## How much agreement is possible?

Suppose a/b and c/d are distinct reduced fractions of height at most B. Assume their denominators are odd. Could they keep agreeing through an arbitrarily long string of binary digits?

If the two fractions agree modulo 2^k, multiplying by the odd denominators shows that 2^k divides ad − bc. Meanwhile each of the four integers has ordinary absolute value at most B. Hence

> 2^k ≤ |ad − bc| ≤ 2B².

### A certificate of equality

Two such fractions that agree modulo a power of two strictly greater than 2B² must be equal. At height at most 5, agreement modulo 64 suffices because 64 exceeds 50.

We have proved a sufficient test. We have not claimed that it uses the fewest possible digits. The example on page 96 shows why four digits would be unsafe at this height.

### Remove the height bound

For any k, the distinct integers 1 and 1 + 2^k agree through k digits. Their heights grow apart. The size restriction is what turns finitely many observations into a proof of equality.

## Does the ruler have to be square?

Keep the maximum at every prime. At the ordinary place replace the maximum by Euclidean length. Call the resulting product E.

![The vector three four meets a square of half-width four and a circle of radius five.](figures/circle5.svg)

Both ordinary measurements scale by |q|∞. The proof on page 90 works without alteration. For the primitive pair (3,4), we get H = 4 and E = 5.

### How different can they be?

If the larger absolute coordinate is m, the sum of squares lies between m² and 2m². Take square roots, then multiply by the common prime factors.

> H ≤ E ≤ √2 H.

The two heights agree on the axes. The upper bound is attained on [1 : 1]. The product formula permits both conventions. A demand such as ordinary rotational invariance concerns the real factor and requires a separate argument.

## Two directions make a tensor

Take X = (2,3) and Y = (3,−1). Form the table of all products, one coordinate from each vector. This is the tensor product X ⊗ Y in the chosen bases.

![The products six, negative two, nine and negative three form a rank-one table with maximum nine.](figures/outer5.svg)

Read the table as one list of four coordinates. Rescaling either input rescales the entire list, so its projective point depends only on the two original directions.

### One place at a time

At any place the largest product reading is at most the product of the two maxima. Choose a coordinate attaining each maximum. Their intersection in the table attains the bound.

> Mᵥ(X ⊗ Y) = Mᵥ(X) Mᵥ(Y).

Multiply over the places. With brackets suppressed for readability,

> H(X ⊗ Y) = H(X) H(Y).

Here the height is 3 × 3 = 9. This passage from a pair of projective points to their table of products is called the Segre embedding.

## A hinge in the argument

Why did the tensor calculation give an equality? The winning row and winning column always meet in a cell. If we add two tables, a large entry in one can be canceled by the other.

Take X = (3,5) and Y = (3,−5). Each vector has height 5. Their sum (6,0) has height 1.

### A more basic difficulty

Replace Y by 2Y. Its direction is unchanged, yet now X + 2Y = (9,−5), of height 9. Adding representatives has produced two different directions from the very same input lines.

![Keeping X fixed and doubling Y changes the direction of the sum from horizontal to steeply descending.](figures/sum5.svg)

Tensoring directions was well defined. Adding them requires further choices. When we pass to projective points we give up the relative scale between the two vectors.

A plane offers another possibility. Both choices of Y above span the same plane together with X. How can we keep the plane while forgetting the basis?

## Workshop · measuring a line

### 1   Which points coincide?

Group [4 : −6], [−2/3 : 1], [2 : 3], [0 : 7] and [−5 : 0] by direction. Give each group a primitive representative and a height. Which point is absent from the ordinary fraction chart x/y?

### 2   Check both routes

Find the height of [5/6 : −7/9] by clearing denominators. Then compute the ordinary maximum and the maxima at 2, 3, 5 and 7. Explain why all remaining factors are 1.

### 3   The next square

Page 92 found eight directions of height at most 2. List all the new ones of height exactly 3. Follow the same sign convention. How many directions have height at most 3?

### 4   A different ruler

At the ordinary place use |x| + |y|. Keep every prime maximum. Does the result depend on the representative? Compare it with H and give directions attaining the best possible lower and upper ratios.

## Workshop · comparing directions

### 5   A shared remainder

Take [1 : 3] and [2 : 1]. Find their heights and their determinant. Compute the local comparisons from page 94. At which prime do the fractions agree through the first digit? Verify by multiplication.

### 6   Two rulers at once

Two reduced fractions have heights at most 10. Their denominators are coprime to 6. They agree modulo 8 and modulo 27. Must they be equal? Give a proof using one ordinary estimate.

### 7   An unreliable sum

Find two representatives of [1 : 1] which, when added separately to (1,0), give directions of heights 2 and 3. Then tensor each representative with (1,0). Do the two tensor directions still differ?

### 8   Three shadows

Use U = (1,0,2) and V = (0,1,3). Keep coordinates 1 and 2 and take the determinant with U as first row and V as second. Repeat with coordinates 1 and 3, then 2 and 3. Treat the three answers as a single projective point. What is its height?

Replace the rows by U + V and U − V. Compute the three determinants again. Which number multiplies all three?

## Worked solutions    /    the first square

### 1   Four lines

The first two points both have representative (−2,3) and height 3. The third has representative (2,3) and height 3 but a different direction. The last two have representatives (0,1) and (1,0), both of height 1. The last point lies outside the fraction chart.

### 2   The denominators return

Multiplication by 18 gives (15,−14), already primitive. The height is 15. The ordinary maximum is 5/6. At 2 the maximum is 2 from the first coordinate. At 3 it is 9 from the second. At 5 and 7 a numerator is divisible by the prime but its partner is a unit. Both maxima are 1. No other prime occurs. The product is (5/6) × 2 × 9 = 15.

### 3   Eight more

With second coordinate 1 or 2 we can take first coordinate 3 or −3. With second coordinate 3 we can take −2, −1, 1 or 2. This adds eight directions, giving sixteen altogether.

### 4   Sum of absolute values

The ordinary factor scales by |q|∞, so the product is independent of the representative. The sum lies between the maximum and twice the maximum. The same comparison survives multiplication by all prime factors. The ratios 1 and 2 occur at [1 : 0] and [1 : 1].

## Worked solutions    /    the shared factor

### 5   Agreement at five

The heights are 3 and 2. The determinant is 1 − 6 = −5. The ordinary comparison is 5/6, the one at 5 is 1/5, and all others are 1. Indeed 3 × 2 = 6 leaves remainder 1 modulo 5. The product is 1/6.

### 6   A determinant squeezed to zero

The determinant is divisible by 8 and by 27. These are coprime, so their product 216 divides it. Its absolute value is at most 2 × 10² = 200. Only zero works. The fractions coincide.

### 7   Relative scale

Use (1,1) and (2,2). The sums are (2,1) and (3,2). The tensor lists are (1,0,1,0) and (2,0,2,0) in row order. They differ by a factor of 2 and give the same direction of height 1.

### 8   One change across three shadows

The first three determinants are (1,3,−2), of height 3. The new rows are (1,1,5) and (1,−1,−1), producing (−2,−6,4). Each determinant has acquired a factor of −2. The two-by-two matrix that changed the rows has rows (1,1) and (1,−1). Its own determinant is −2.

## What survives a change of basis?

Picture two arrows spanning a plane in three-dimensional space. Shine light straight down on the coordinate planes. Each shadow of the parallelogram has a signed area, measured by one of the determinants in Problem 8.

![The three signed coordinate areas one, three and negative two change to negative two, negative six and four after the same change of basis.](figures/shadows5.svg)

Keep any two coordinate columns. Changing the two rows by a matrix C and then keeping those columns gives exactly the same result as keeping the columns first and then multiplying by C. The determinant of each little square therefore picks up det C.

For independent rational rows some pair of columns has nonzero determinant. Otherwise, fixing a column with a nonzero entry would force all the others to be proportional to it. A change of basis is invertible, so its determinant is nonzero. The three signed areas define a projective point independent of the chosen basis.

### Notes and sources    /    Classical

[7] Ziyang Gao, An Introduction to Diophantine Geometry, §1.2. Compare projective heights and the Segre embedding. This chapter uses multiplicative heights throughout.

[8] Walter Gubler, Basic Properties of Heights of Subvarieties, §1.1. The opening example puts the rational product formula in a broader setting.
