# The triangle with a missing side

## Three lamps, two readings

Three lamps stand at the integer addresses 5, 13 and 21. A screen hides their positions. A dial on the desk can measure the 2-adic distance between any two of them.

We ask for two readings and stop.

![Two readings from the lamp at five leave the distance from thirteen to twenty-one covered.](figures/lamps2.svg)

The first difference is 8 and the second is 16. Their readings are 1/8 and 1/16. Before lifting the cover, predict the third reading.

### What the dial remembers

To get from 13 to 21 by way of 5 we take steps of −8 and 16. Their sum has the larger reading by page 12. So the hidden distance is 1/8.

The arithmetic is easy to check. The surprise is how little of it we needed. Erase the three addresses and leave only the two unequal readings. Would the answer change?

## Put a finger on the longest side

Forget the lamps. Take any three distinct points in any space where distance satisfies

> d(A,C) ≤ max(d(A,B), d(B,C)).

This is the ultrametric inequality. It applies in every order. Choose the labels so that AC is a longest side. Suppose for a moment it is the only longest side.

The right side of the inequality is then smaller than the left. Impossible.

![Sorted side lengths show a forbidden unique maximum, a tied maximum and three equal lengths.](figures/sides2.svg)

### The triangle rule

At least two sides tie for the greatest length. Every triangle is therefore isosceles, counting an equilateral triangle as a special case. The equal sides cannot be the two strictly shorter ones.

In particular, if two readings differ, the third has to repeat the larger. If they agree, the third can be no larger. Can it be just as large?

## A fork with only two exits

Try to find three integers at pairwise 2-adic distance 1. Any two of them must differ by an odd number. Can all three pairs have opposite parity?

There are three integers but only two boxes, even and odd. Two integers land in the same box. Their distance is at most 1/2.

![At the first split five and thirteen stay together while six goes to the even branch. Three different residues occur modulo three.](figures/fork2.svg)

Change the prime to 3. Now the integers 0, 1 and 2 have pairwise distance 1. The differences are ±1 or ±2, none divisible by 3.

### Is the obstruction confined to integers?

Fractions might seem to supply more exits. And we tested only distance 1. The next page deals with both objections at once.

## An equilateral triangle would shrink

Suppose three rational addresses A, B and C have all three 2-adic distances equal to the same positive number r.

Subtract A from each address and divide by B − A. Subtraction preserves the distances. Division scales them all by 1/r, by multiplicativity. The three addresses become 0, 1 and

> t = (C − A)/(B − A).

We would need both |t|₂ = 1 and |t − 1|₂ = 1.

### Look at the numerator

The first requirement means t can be written as u/v with u and v both odd. But then

> t − 1 = (u − v)/v.

The numerator is even. The denominator is odd. Hence |t − 1|₂ ≤ 1/2, a contradiction.

So every triangle of distinct rational points in this particular distance has exactly two longest sides. The stronger statement needed the arithmetic of two. The triangle rule on page 27 needed only the inequality.

### A small distinction

Equal readings of 1/8 from one point force the remaining distance to be at most 1/16 here. They do not determine it. Take the shared point to be 0 and the next point to be 8. Try 24, then 40, as the third.

## How far does a neighborhood reach?

For the moment work among integers. Fix 5 and accept every address at distance at most 1/8. Page 8 tells us exactly which addresses pass.

> …,  −11,  −3,  5,  13,  21,  29,  …

Move the instrument from 5 to 21. Keep the same tolerance. The new list begins in a different place on our scratch paper, but it contains exactly the same integers. Both centers leave remainder 5 modulo 8.

![Two centers light up the same three sampled addresses. A third center selects the other class modulo eight inside the original class modulo four.](figures/recenter2.svg)

### What do we mean by a ball?

In any distance space the closed ball B(a,r) consists of all its points x with d(x,a) ≤ r. The open ball uses the strict inequality d(x,a) < r. We take r positive throughout the chapter.

Always identify the space of addresses. Among rational numbers the first ball contains 5 + 8/3 as well. An integer list alone cannot display it all.

## Move the center anywhere inside

Take a closed ball B(a,r) in an ultrametric space. Choose any point b in it. We shall prove

> B(a,r) = B(b,r).

Take a point x in the first ball. Travel from x to a and then to b. Neither leg exceeds r. Therefore

> d(x,b) ≤ max(d(x,a), d(a,b)) ≤ r.

This puts x in the second ball. Now exchange a and b. The same argument gives the reverse inclusion. For open balls both legs are strictly shorter than r. Their maximum is then strictly below r, and the same proof works.

### What becomes of the diameter?

The diameter of a set is the least upper bound of the distances between its points. On the ordinary line a closed ball of radius r has diameter 2r. Our argument shows that the diameter here is at most r.

Can it be smaller? Among integers with the 2-adic distance, take a ball of radius 3/4. Distances skip straight from 1 to 1/2. The ball about zero contains the even integers and its diameter is 1/2, attained by 0 and 2.

## Two balls meet

A familiar drawing of two intersecting circles leaves three pieces. There is a region common to both disks and a private region for each.

That drawing makes a promise our new distances cannot keep.

![Euclidean disks overlap in a lens. Ultrametric balls sharing a point have nested membership. Outlines on the right record inclusion only.](figures/nest2.svg)

### Result 2.1    Intersecting balls are nested

Take two closed balls of radii r ≤ s. Suppose both contain z. By page 31 we may use z as the center of either ball. Every point within r of z is within s of z. The smaller ball is contained in the larger.

If r = s, one shared point forces equality. The argument also works for two open balls.

### A test at the desk

Among integers let one ball have center 5 and radius 1/4. Give a second ball center 13 and radius 1/8. Find a common point and a point belonging only to the first ball. Why is there no point belonging only to the second?

## The view from outside

Both balls on page 32 contain 13. The address 1 lies in the first alone, since 1 − 13 = −12 has reading 1/4.

Now stand at 2. Which member of the first ball is closest to you?

Every member is odd. The difference from 2 is always odd. All of them are at distance 1.

### A statement for every ultrametric

Take a point y outside B(a,r). Put D = d(y,a), so D > r. For any x in the ball the two legs from y through a to x have lengths D and at most r. The triangle rule forces

> d(y,x) = D.

One reading from outside measures the distance to every point of the ball. It gives no clue which member was used.

### What this lets us forget

Imagine a table listing the distances between a million addresses. Group together all addresses within some fixed tolerance. To fill the rectangle of entries joining two distinct groups, we need only one number. Can we reorganize the whole table to see the groups?

## A table finds its own order

Use the eight addresses from 0 through 7. Color an entry by the 2-adic distance between its row and column. Darker teal means closer, and gold records distance zero.

![The same matrix in natural and binary remainder order. The equal off-diagonal blocks record pairs of opposite parity.](figures/heat2.svg)

On the right we put the even numbers first. Within each half we group by remainder modulo 4. Only then do we sort by remainder modulo 8.

### Read one rectangle

Take rows 0 and 4 and columns 2 and 6. Every difference is divisible by 2 and none by 4. That entire rectangle reads 1/2. The diagonal squares split into still smaller copies of the same pattern, with the distances halved.

The reordering changes no measurement. It makes a hierarchy of repeated measurements visible. The next experiment keeps just one level of that hierarchy.

## An agreement test becomes a matrix

Keep the order on the right of page 34. Enter 1 when two addresses agree modulo 4, and 0 otherwise. This asks whether their distance is at most 1/4.

![Four diagonal two-by-two blocks of ones, and the identity and all-ones factors that generate them.](figures/blocks2.svg)

Rows 0 and 4 are identical. Together they select the first pair. Each of the other three pairs supplies one new row with support on two new columns. These four rows are independent. The matrix has rank four over the reals.

### The shared label returns

Name an address by its remainder modulo 4 and one further bit. The test compares the remainders and ignores the bit. Its table is the tensor product of a four-by-four identity with a two-by-two table of ones.

Every entry is a product of two instructions. The first instruction checks agreement. The second always says yes. Which factor would change if we required agreement modulo 8?

## Averaging inside a ball

Place eight real brightnesses at the addresses in the same order. Multiply their column by the agreement matrix on page 35. The first output is the sum of the first two brightnesses. The second repeats that sum.

Divide the whole output by two. Call this averaging operation P.

![Pair averages remove opposite deviations while fixing equal entries in each pair.](figures/average2.svg)

### Apply it twice

Once the entries in each pair are equal, averaging leaves them alone. Thus P² = P. Such a linear map is called a projection.

For one pair (a,b), put m = (a + b)/2 and h = (a − b)/2. The pair splits as (m,m) + (h,−h). Their ordinary dot product is zero. Hence

> a² + b² = 2m² + 2h².

The ultrametric decided which lamps to group. The ordinary Euclidean measurement tells us how much squared brightness the averaging discarded. We have used two geometries in a single calculation.

## The next digit is a choice

The class of 5 modulo 8 splits into the classes of 5 and 13 modulo 16. Both answers reduce to 5 when we forget the new digit.

![The class of five modulo eight splits twice. Its four descendants modulo thirty-two are five, twenty-one, thirteen and twenty-nine.](figures/branch2.svg)

If the current remainder is a between 0 and 2^k − 1, the only two possible next remainders are a and a + 2^k. Follow the left branch to keep a or the right branch to add the power.

### A path drawn in gold

The cover turns right, left, right, left, left. Starting at zero, those choices add 1, skip 2, add 4, skip 8 and skip 16. The result is 5 modulo 32.

Five choices determine a neighborhood. They leave infinitely many addresses possible. If we keep choosing forever, do we determine exactly one rational address? There are two questions hidden here. Can two rational numbers fit? Must even one fit?

## Workshop • which ball is it?

### 1   The concealed side

A triangle has two sides of length 1/8 in the 2-adic distance on the rationals. Which of 1/4, 1/8, 1/16 and 1/64 can the third side have? Give actual addresses for every possible choice.

### 2   Change the boundary

Among integers compare the open ball about 5 of radius 1/4 with the closed ball about 13 of radius 1/8. Give a single remainder test for each. Find a point on the excluded boundary of the first.

### 3   A point outside

Let two disjoint closed balls have centers a and b. Prove that every pair of points taken one from each ball is separated by d(a,b). Use only the ultrametric inequality.

### 4   A different prime

Using the 3-adic distance, find three integers all at pairwise distance 1/9. Can four integers have that property? Give a reason that works without searching a list.

## Workshop • keep one resolution

### 5   Rank by inspection

Index a matrix by the integers from 0 to 31. Put 1 when the distance between two addresses is at most 1/8 and 0 otherwise. Predict its real rank, the number of ones in each row and the factor that turns it into an averaging projection.

### 6   What disappeared?

In the order used on page 34 take the brightness list

> (7, 1, 3, 5, 2, 2, 0, 8).

Apply P from page 36. Find the squared Euclidean length of the input, the output and their difference. Explain the relation among your answers without expanding eight squares again.

### 7   Two trips through the machine

On the same eight addresses let Q average within the even and odd groups separately. Does it matter whether we apply P before or after Q? Explain why the sizes of the groups matter.

### 8   Two possible owners

Suppose two integers follow the same choices at every split on page 37. Show they agree. Then prove the corresponding assertion for two rational points that are at distance at most 1/2^k from the same center for every k. The center may change with k.

## Worked solutions    /    test the longest side

### 1   Two possibilities

A side of 1/4 would be the unique longest side. A side of 1/8 would make the triangle equilateral, impossible here by page 29. Use the three addresses 0, 8, 24 for a remaining side of 1/16. Use 0, 8, 72 for a remaining side of 1/64.

### 2   The same set

A reading strictly below 1/4 is at most 1/8. Both tests therefore ask for remainder 5 modulo 8. The address 9 differs from 5 by 4, so it lies on the excluded boundary.

### 3   One distance for a rectangle

Take x from the first ball and y from the second. The center b lies outside the first. Thus d(x,b) = d(a,b) by page 33. Also x lies outside the second, so d(x,y) = d(x,b). Together these give the assertion.

### 4   Three exits

The integers 0, 9 and 18 work. For any proposed family subtract its first member and divide by 9. The results are integers because all differences from the first are multiples of 9. Pairwise distances are now 1. No two may agree modulo 3, leaving room for at most three.

## Worked solutions    /    the information retained

### 5   Eight groups

There are eight classes modulo 8 with four addresses apiece. Each row has four ones. One row per class gives eight independent rows. Divide the matrix by four to average. In the smaller example on page 35, testing modulo 8 replaces the all-ones factor by a two-by-two identity.

### 6   Three squared lengths

The output is (4,4,4,4,2,2,4,4). The discarded part is (3,−3,−1,1,0,0,−4,4). Their squared lengths are 104 and 52. Within each pair the retained and discarded parts are orthogonal. Adding 104 and 52 gives the input squared length 156.

### 7   The coarser average wins

After Q every pair already agrees. Applying P does nothing. Applying P first preserves each pair sum and hence each parity sum, so Q still gives the same result. The pairs have equal size. With unequal sizes, taking the unweighted average of group means can change the answer.

### 8   At most one

The integer difference would be divisible by arbitrarily large powers of two. Only zero can do that. More generally the common ball forces the distance between the two rational points to be at most 1/2^k for every k. Any positive distance eventually fails this test.

We have proved uniqueness. Existence is the question for Chapter 3.

## Which side looked long?

We can now manufacture triangles as readily as we like. Choose any three different integers. Subtract them in pairs and mark the last board on which each pair still agrees. Two of the marks must coincide. Which two?

If all three agree down to the same board and the next board offers only two children, two of the integers must travel together for at least one more step. They give the short side. The two journeys across the fork have equal length.

### Notes and sources    /    Classical

This is the strong triangle inequality of Chapter 1 read on nested residue classes. The description by successive digits continues in Chapter 3. The references at the end of that chapter serve both constructions.

Let one traveler keep choosing a child forever. Will an ordinary integer always be waiting at the end?
