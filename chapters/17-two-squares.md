# Counting sums of two squares

## What did the extra three buy us?

Try to write 15 as a sum of two integer squares. Now try 45. The second number is three times as large, yet it gives up a solution almost immediately.

> 45 = 6² + 3².

Both numbers use exactly the same ordinary primes. We have 15 = 3 × 5 and 45 = 3² × 5. What difference could one more copy of 3 make?

![Two circles of squared radii 15 and 45 on the integer grid. The first misses every grid point and the second passes through eight.](figures/twocircles17.svg)

### A test that sees only part of the answer

Page 228 gives a quick reason to reject 15. It leaves remainder 3 on division by 4. Two squares cannot do that.

But try 21. It leaves remainder 1, just like 45. Try subtracting 0, 1, 4, 9 and 16 from it. None of the remainders is a square.

We need a test that can distinguish 21 from 45 without searching around either circle. Start with the prime 3 itself.

## A prime that stretches both coordinates

An integer square leaves remainder 0 or 1 modulo 3. If 3 divides x² + y², the two remainders must add to a multiple of 3. The largest possible sum is 2. So both must be zero.

In particular, 3 divides both x and y. Write x = 3a and y = 3b. Then

> x² + y² = 9(a² + b²).

A single factor of 3 in the sum has forced a second one. This rejects 21 immediately. It is divisible by 3 but not by 9.

![Scaling the eight lattice points of squared length 5 by a factor of three gives the eight points of squared length 45.](figures/scaleboth17.svg)

### A reversible move

Starting with 45, divide both coordinates by 3. Every solution becomes a solution for 5. Starting with 5, multiply both coordinates by 3. Every solution becomes one for 45.

The circles have different radii and exactly the same number of lattice points. We have proved that without counting the points on either one.

Could we use the same reasoning for 7, 11 and 19? Listing the possible square remainders for each prime would soon get tiresome.

## Which primes stay prime?

Let q be an ordinary prime leaving remainder 3 modulo 4. We will prove that q stays prime among the Gaussian integers.

Its Gaussian norm is q². If q were a product of two nonunits, their norms would be integers greater than 1 multiplying to q². The only possibility is q times q.

But a Gaussian integer of norm q would give a sum of two squares equal to q. Page 228 ruled that out. Hence q is irreducible. By page 265 it is prime.

### Recover the stretching argument

Suppose q divides x² + y². Write the sum as

> (x + yi)(x − yi).

Because q is Gaussian prime, it divides one of the factors. Division by the ordinary integer q requires both coordinates to be divisible by q. Either factor therefore gives the same conclusion. We can divide x and y by q and the sum by q².

We can repeat as long as q divides the new sum. Every step removes exactly two copies of q. An odd number of copies would eventually leave a single one, which is impossible.

Primes that stay prime on the larger grid are called inert. The name is a useful reminder that conjugation leaves the factor q itself unchanged.

## Which primes split in two?

Now let p be an ordinary prime leaving remainder 1 modulo 4. Chapter 14 gives integers a and b with p = a² + b². Thus

> p = (a + bi)(a − bi).

Each factor has norm p. Both are irreducible and hence Gaussian prime. Such a prime p is said to split.

### Are the two pieces genuinely different?

For p = 5 put A = 2 + i and B = 2 − i. Draw A and all its quarter turns. The point B misses them all.

![The four associates of 2 plus i and the four associates of 2 minus i are the two different sets of four points on the circle of squared radius five.](figures/splitfive17.svg)

For any such odd p, neither coordinate can be zero. Otherwise p would be a square. Nor can their absolute values be equal, since then p would be twice a square.

A half turn would require a = 0. A quarter turn either way requires a = b or a = −b. Doing nothing requires b = 0. The factors are not associates.

This distinction lets us count representations.

## Why two needs its own rule

Every odd prime has now gone into one of two groups. What about the even prime?

> 2 = (1 + i)(1 − i).

Both factors have norm 2, so both are Gaussian prime. This time the reflection is also a quarter turn.

> 1 − i = (−i)(1 + i).

Thus 2 is a unit times the square of a single Gaussian prime. We say 2 ramifies in the Gaussian integers.

![Three cases. Two gives a repeated prime up to a unit. Five gives two distinct conjugate primes. Three stays prime.](figures/primeclasses17.svg)

### What do these words tell us to do?

For an inert prime q we have to pay for two copies in the sum before we can put one copy of q into each coordinate.

For a split prime p, one factor of norm p is already available. Either of two different choices works.

For 2, a single factor of norm 2 is available too. Its conjugate gives the same choice up to a unit.

We are ready to decide which circles contain integer points.

## The full two-square theorem

A positive integer n is a sum of two integer squares, allowing zero, exactly when every prime leaving remainder 3 modulo 4 occurs to an even exponent in the ordinary prime factorization of n. [19]

An absent prime has exponent zero. Zero is even.

### Why the condition is necessary

Page 274 showed that every inert prime dividing a sum of two squares comes out in pairs. Here is the same fact seen through unique factorization.

Suppose n is the norm of z. Factor z into Gaussian primes. If an inert prime q occurs k times, conjugating the factorization leaves those k copies of q unchanged. No other prime can turn into an associate of q, since conjugating again would turn it back.

The product of z with its conjugate therefore contains exactly 2k copies of q, counting associates together.

### Why this is the ordinary exponent

Factor n first as an ordinary integer, then split its ordinary primes according to the table on page 276. Only q itself can supply Gaussian factors associated to q. The pieces of a split prime and the pieces of 2 have ordinary prime norms, whereas q has norm q².

Both factorizations describe the same Gaussian integer n. Unique factorization makes their counts agree.

## Build a point from the factors

Suppose every inert prime has even exponent. We must produce a Gaussian integer of norm n. Start with 1 and go through the ordinary prime factors.

![For each two multiply by 1 plus i. For each split prime choose a factor of norm p. For each pair of inert primes q multiply by q.](figures/buildnorm17.svg)

Each step contributes exactly the amount we removed from the ordinary factorization. Norms multiply, so when no factors remain the result has norm n. Its two coordinates give the required squares.

This proves sufficiency and completes the theorem. For n = 1 the empty list of steps leaves 1, giving 1² + 0².

### What information did we use?

The prime theorem of Chapter 14 supplied a point for every split prime. The multiplication rule of Chapter 15 combined the points. Chapter 16 let us prove that a lone inert factor could never slip through.

The proof also gives a method. Given the ordinary factorization and a representation of each split prime, we can build a point without searching the whole circle.

## A circle with squared radius 1,170

The number 1,170 has factorization 2 × 3² × 5 × 13. It includes all three kinds of primes. Here is one set of choices.

> z = (1 + i) × 3 × (1 + 2i) × (2 + 3i).

The last two factors are old friends from page 244. Their product is −4 + 7i. Multiplication by 1 + i changes this to −11 + 3i. Finally, multiply by 3.

> z = −33 + 9i       and       33² + 9² = 1,170.

### Change one choice

Use 2 − 3i instead of 2 + 3i. Now the last two factors multiply to 8 + i. Multiplying by 1 + i and then by 3 gives 21 + 27i.

![The two products end at minus 33 plus 9i and 21 plus 27i. Each has norm 1,170.](figures/two1170.svg)

The two answers have different absolute coordinates. A change of sign or a swap cannot turn one pair into the other.

How do we know when we have found every answer? Before counting, we need to settle exactly what counts as one answer.

## Count the dots, including the axes

Write r₂(n) for the number of ordered pairs of integers (x, y) satisfying x² + y² = n. Each point counts once. A negative coordinate is allowed. A zero coordinate is allowed.

Try n = 25. The point (3, 4) gives eight points by signs and swaps. The point (5, 0) gives only four. Changing the sign of zero does nothing.

![Twelve points on the circle of radius five. Four are on the axes and the other eight have absolute coordinates three and four.](figures/twelve25.svg)

So r₂(25) = 12. You can check completeness by trying the six possible absolute values of x from 0 through 5.

### A grouping that always has the same size

Take any nonzero point and use quarter turns alone. The four points are always distinct, even on an axis or a diagonal. Multiplication by the four units makes exactly this group.

Instead of counting signs and swaps case by case, count one representative from each group of associates. Then multiply by four. For 25 there must be three groups. Where are they in the factorization?

## Three ways to use two fives

Write A = 2 + i and B = 2 − i. Each has norm 5. We need two factors of norm 5 to build a number of norm 25.

![Choosing zero, one or two copies of A gives B squared, AB or A squared. Their values are 3 minus 4i, 5 and 3 plus 4i.](figures/threechoices17.svg)

Why three choices instead of four? Choosing A then B gives the very same product as choosing B then A. What matters is how many copies of A we chose.

### Why these are all the possibilities

If z has norm 25, then z times its conjugate is 25. So z divides 25 on the Gaussian grid. The prime factorization of 25 there is A²B². Only A and B can occur in z, apart from a unit and changes to associates.

Counting norms says the total number of factors in z is two. Unique factorization tells us the three rows cannot differ merely by a unit. Their counts of the prime A are different.

Three groups of four give twelve points, exactly as in the drawing. The middle row put us on an axis, and we never needed a special rule for it.

## Count without drawing the circle

Factor the positive integer n. If any inert prime has odd exponent, the answer is zero. Otherwise begin with the number 4 for the four units.

For each split prime, take its exponent, add one and multiply the running count by that number. This gives r₂(n). [19]

### Why add one?

Suppose a split prime p occurs k times in n. Write p = AB with A and B conjugate Gaussian primes of norm p. Any z of norm n divides n. In z the two factors A and B together must supply exactly k copies of p in the norm.

Choose the number of A factors from 0 through k. There are k + 1 choices. The number of B factors is then fixed. The power of 1 + i is fixed by the exponent of 2. Each inert prime contributes exactly half its ordinary exponent to z.

### Why multiply?

Factors belonging to different ordinary primes cannot be associates. Their norms distinguish them. The choices for one split prime place no restriction on any other. Every list produces a number of norm n, and unique factorization keeps different lists in different groups.

For 1,170 there are two choices for 5 and two for 13. We get 4 × 2 × 2 = 16 points. The two answers on page 279 each generate eight by signs and swaps. Together they account for all sixteen.

## Try the rule on 325

Since 325 = 5² × 13, the predicted count is

> r₂(325) = 4 × 3 × 2 = 24.

To see the six groups, take the three representatives of norm 25 from page 281 and multiply each by either 2 + 3i or 2 − 3i.

![Three choices of norm 25 crossed with two choices of norm 13 produce six Gaussian integers.](figures/six325.svg)

Check the top left entry. Multiplying (3 − 4i) by (2 + 3i) gives 6 + 12 in the real coordinate and 9 − 8 in the imaginary coordinate.

### A second count

Ignoring signs and order leaves the three pairs (1, 18), (6, 17) and (10, 15). Each pair gives eight points. All three sums of squares are 325.

The table has the same organization as a tensor product. One address chooses a row, another chooses a column, and their entries multiply. The new ingredient is unique factorization. It guarantees that the six addresses really do represent six different groups of associates.

Can we recover the same count by looking only at the ordinary divisors of 325?

## Give each divisor a vote

Give a positive divisor a vote of +1 if it leaves remainder 1 modulo 4. Give it −1 if it leaves remainder 3. Even divisors get zero. Call this rule χ, the Greek letter chi, and write χ(d) for the vote of d.

Try 45. Its six positive divisors are 1, 3, 5, 9, 15 and 45.

![The votes of the divisors of 45 are plus, minus, plus, plus, minus and plus. The total is two.](figures/divisorvotes17.svg)

The votes sum to 2. Multiply by 4 to get 8, the number of points on the circle of squared radius 45.

Try 21. The votes of 1, 3, 7 and 21 are +1, −1, −1 and +1. They sum to zero. The circle was empty.

### Why these signs?

The vote of a product is the product of the votes. An even factor makes both sides zero. For odd factors, the only possible remainders are 1 and −1 modulo 4. They multiply just like the signs themselves.

> χ(ab) = χ(a)χ(b).

This multiplication rule lets us add the votes of all divisors by making one short calculation for each prime.

## The same answer by cancellation

A positive divisor of 45 = 3² × 5 is made by choosing one entry from (1, 3, 9) and one from (1, 5), then multiplying. Distribute the product of the two vote totals.

> (1 − 1 + 1)(1 + 1) = 2.

Every divisor occurs once because ordinary prime factorization is unique. The same expansion works for any positive integer. Each prime contributes the sum of the votes of its powers, starting at power zero.

![Powers of two contribute only one, powers of a split prime all vote plus one, and powers of an inert prime alternate in sign.](figures/powervotes17.svg)

For a split prime of exponent k the total is k + 1. For an inert prime it is 1 when k is even and 0 when k is odd. For 2 it is always 1.

These are precisely the instructions on page 282. Thus for every positive n,

> r₂(n) = 4 × the sum of χ(d) over positive divisors d of n.

A failure to find even one lattice point has become an exact cancellation of ordinary integer signs. The two proofs explain different sides of the same count.

## What does dividing by four count?

A group of four associates determines one grid. Start with a nonzero Gaussian integer z and mark every Gaussian integer multiple of it. Denote this set by (z). Multiplying z by a unit leaves the grid unchanged.

Conversely, if two grids (z) and (w) coincide, then each generator divides the other. By page 259 they are associates. So r₂(n)/4 counts distinct grids of multiples with cell area n.

### Could there be other grids to count?

Consider a set I of Gaussian integers that contains zero, is closed under addition and subtraction, and contains every Gaussian integer multiple of each of its elements. Such a set is called an ideal. Assume it contains a nonzero point.

Choose a nonzero z in I of smallest norm. Divide any a in I by z using page 256.

> a = zq + r       with       N(r) < N(z).

The remainder a − zq belongs to I. By minimality it must be zero. Thus every a in I is a multiple of z. All multiples of z belong to I by definition. Hence I = (z).

Every nonzero ideal on this grid is generated by one point. The proof used exactly the decrease in squared distance that made the Euclidean algorithm work.

## Count the spaces between the dots

Take z = 2 + i. The grid (z) has basis (2, 1), (−1, 2) and cell area 5. Sort the ordinary grid points by their remainder in a half-open cell as on page 201.

![A half-open square generated by (2,1) and (−1,2) contains the origin and four other integer points.](figures/idealcell17.svg)

The five representatives are (0, 0), (0, 1), (0, 2), (1, 1) and (1, 2). Each stands for one class of points differing by a multiple of z.

### Why area gives the count

For any nonzero z, take the integer points in one half-open cell of (z). Put a half-open unit square at each, using that point as its lower left corner. The union is another fundamental region for (z).

Indeed, any point of the plane has a unique integer part and a unique fractional part in the unit square. Move the integer part to its representative and carry the fractional part along. This gives exactly one representative in our union.

Two bounded polygonal fundamental regions for the same lattice have the same area. Cut one along the tiles of the other and translate the pieces back. Uniqueness means no overlaps or gaps. Thus the number of unit squares is the cell area N(z). This count is called the norm of the ideal (z).

## A first look at a zeta function

For each positive n, put c(n) = r₂(n)/4. Pages 286–287 show that this counts the nonzero ideals of norm n in the Gaussian integers. Here are the first few counts.

![For n from one to ten the numbers of ideals are one, one, zero, one, two, zero, zero, one, one and two.](figures/zetacount17.svg)

Give each ideal of norm n weight 1/n². The sum begins

> 1 + 1/4 + 0 + 1/16 + 2/25 + …

Equivalently, give each nonzero dot (x, y) weight 1/(x² + y²)² and divide the total by four. The four quarter turns generate one ideal. This is the Dedekind zeta value at 2 for the numbers a + bi with rational a and b. They form a field. We can add, subtract, multiply and divide by nonzero members. [20]

### Count by square borders

For k = 1, 2, … the square with corners (±k, ±k) has 8k dots on its border. Count 2k per side, skipping the last corner. Each squared length is at least k². The border contributes at most 8k × (1/k⁴)/4 = 2/k³.

Group k from 1 through 1, then 2 through 3, then 4 through 7, doubling each time. A group starting at m has m terms, each at most 2/m³. Its total is at most 2/m². These bounds shrink by a factor of four each time, giving a finite geometric sum.

Page 345 justifies regrouping these positive weights.

## Workshop • count before you search

### 1   Is the circle empty?

For each of 27, 50, 63 and 98, decide whether the number is a sum of two squares. Give the exact count of ordered, signed representations and one witness whenever possible.

### 2   A count that survives doubling

Explain why multiplying a positive integer by 2 never changes the number of representations. Then prove it again without factoring. Multiply x + yi by 1 + i. Can you undo that move on every representation of the doubled number?

### 3   Find a cancellation partner

List the eight divisors of 42 and give each a vote. Can you pair the odd divisors so that the two votes in each pair cancel?

### 4   One cell by hand

For the basis on page 287, use dot products to find the two address coordinates of an integer point (x, y). Verify that each of the five listed representatives has both coordinates in the interval from 0 inclusive to 1 exclusive.

### 5   A circle with twenty points

Find the smallest positive integer n with r₂(n) = 20. Use the count to prove minimality before looking for a representation.

## Solutions • count and construct

### 1   Four circles

The number 27 = 3³ has no representations because its inert exponent is odd.

For 50 = 2 × 5² the count is 4 × 3 = 12. One witness is (1, 7). The diagonal pair (5, 5) contributes the four points left after the eight obtained from (1, 7).

For 63 = 3² × 7 the exponent of 7 is odd. The count is zero. A pair of threes cannot repair a single seven.

For 98 = 2 × 7² there is no split prime. The count is 4. They are the four choices of signs on (7, 7).

### 2   Double the squared length

The exponent of 2 never enters the counting rule. Geometrically, multiplication by 1 + i sends (x, y) to (x − y, x + y). Its squared length doubles.

Suppose (u, v) has squared length 2n. The two squares must have the same parity, so u and v are both odd or both even. We can therefore recover integer coordinates

> x = (u + v)/2       and       y = (v − u)/2.

Every output comes from exactly one input. This is the sum-and-difference calculation from page 19 with a new question. Here the parity of the outputs tells us when division by 2 stays inside the grid.

## Solutions • count by remainders

### 3   Pair the votes

Even divisors 2, 6, 14 and 42 vote zero. Pair 1 with 3 and 7 with 21. Multiplication by 3 reverses each vote.

### 4   Five addresses

The perpendicular basis arrows both have squared length 5. Dotting with each and dividing by 5 gives (2x + y)/5 and (−x + 2y)/5. In the order on page 287, the pairs of numerators are

> (0, 0), (1, 2), (2, 4), (3, 1), (4, 3).

All numerators lie between 0 and 4 inclusive.

### 5   The first twenty

We need 20/4 = 5. Since 5 is prime, just one split prime occurs, with exponent 4. The smallest is 5. Thus n is at least 5⁴ = 625, which works. One point is (25, 0).

### Further reading

[19] UC San Diego, Math 104C, Lecture 4, Theorem 4.6. See the count by conjugate factors.

[20] Paul Garrett, Waveforms, I, page 11. See the factor of one quarter in the Gaussian zeta sum.

### A question to carry forward

Try (2/5, 1/5) in exercise 4. Why does it give an integer dot product with every point of the lattice? Find all such arrows. Start on page 294.
