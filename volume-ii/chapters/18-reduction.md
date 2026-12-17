# What survives reduction?

## Two halves and a missing bit

A machine adds two fractions. You may inspect the numerators, but the display shows only their last binary digit. Both displays read 1. The denominators are both 2.

Can you tell whether the answer is odd?

![Two pairs of odd numerators give different parities after division by two.](figures/halves18.svg)

In both rows the numerators add to an even number. That tells us the answer is an integer. It leaves the question of parity open.

### Look one digit farther

Write the sums in binary. They are 10 and 100. Dividing by two removes the last zero. The digit that becomes visible was sitting one place to its left.

The last page of Chapter 17 asked how much we can learn about a device by reducing its answer modulo a prime. Here we can already see two separate tasks. We must explain why division is possible. Then we must find out what comes through the division.

## Which fractions have a remainder?

Try to share 1 equally among three people in arithmetic modulo 5. Give each person 2. The total is 6, which leaves remainder 1. In this arithmetic 1/3 has the perfectly good value 2.

Now try to share 1 among five people. Whatever each receives, five equal shares add to zero modulo 5.

![Solutions of three small division questions modulo five.](figures/shares18.svg)

Fix a prime p. Call a rational number p-integral if its denominator in lowest terms is prime to p. Equivalently its p-adic valuation is at least zero, with zero itself allowed.

To reduce a/b, multiply the remainder of a by the inverse of the remainder of b. That inverse exists because b and p have greatest common divisor 1.

### Why the answer is well defined

If a/b = c/d and both denominators are allowed, then ad = bc. Reduce this equality and multiply both sides by the inverses of b and d. The answers agree.

The usual common-denominator rules now show that we may add and multiply before or after reduction. We shall need both operations.

## A denominator in the wrong place

A pure table is made by choosing one entry from each of several lists and multiplying. Suppose the lists are

> (1/2, 3/2)    and    (2, 6).

We cannot reduce the first list modulo 2. Before abandoning the table, write out its four entries.

![A factor of two moves from the second list to the first without changing the table.](figures/shift18.svg)

All four products are odd. Multiply the first list by 2 and divide the second by 2. The new lists are both (1, 3). They produce exactly the same four numbers.

### Where to look for trouble

A denominator in one list may be an accident of the way we wrote the product. A denominator in an entry of the finished pure table cannot be removed by moving factors between lists.

We have repaired this particular description. Will a repair always be possible when a pure table has p-integral entries?

## The least valuation in a product

Take a nonzero pure table with three rational lists A, B and C. In each list choose a nonzero entry of least p-adic valuation. Call the three valuations a, b and c.

Every nonzero product has valuation at least a + b + c. The three chosen entries meet at an actual address, so the bound is attained.

![Minimum valuations are attained independently in three lists.](figures/minimum18.svg)

Suppose the table is p-integral. Then a + b + c is at least zero. Divide A by p^a and B by p^b. Multiply C by p^(a+b). Negative exponents simply move factors the other way.

The three new minima are 0, 0 and a + b + c. Every list is now p-integral. The three scale factors multiply to 1, so every product is unchanged.

### A rule we can use

A p-integral pure table reduces to a pure table or zero. The zero table itself presents no difficulty. For more lists, normalize all but the last and put the compensating factor there.

## Seven survives a change of lists

Return to the two-by-two multiplication device. Each product comes with three lists. Two specify how to combine the input entries. The third distributes the answer among the four outputs.

Pick one left input, one right input and one output. Their three weights multiply to give this product's contribution at that address. There are 4 times 4 times 4 addresses.

Suppose every product contributes a 2-integral number at every address. Some of its individual weights may still have even denominators.

### Apply the repair separately

By page 376 we can rewrite each product with 2-integral lists. Reduce those lists modulo 2. Each surviving product still costs one multiplication.

If the final coefficients agree with the desired coefficients modulo 2, we have built exact matrix multiplication over the field with two elements. Chapter 17 proves that this requires at least seven products.

> Seven products are still necessary.

The hypothesis concerns each product separately. Can we weaken it to a condition on the sum alone? The three switches of Chapter 13 give us a way to test the reasoning before we risk it on matrix multiplication.

## The three switches return

Write e = (1, 0) and f = (0, 1). In a list the first entry belongs to an off switch and the second to an on switch. Write abc for the pure table formed from lists a, b and c, in that order.

Consider two pure tables. Use the list u = e + 2f in all three positions of the first, and e in all three positions of the second. Subtract, then divide by 2.

> T = (uuu - eee)/2.

![The eight switch addresses grouped by the number of switches on.](figures/switch18.svg)

At 000, with every switch off, the two halves cancel. At every other address at least one switch supplies a factor of 2. The sum is integral everywhere.

After reduction modulo 2 only the addresses with exactly one switch on survive. Call the resulting table W.

> W = fee + efe + eef.

We began with two rational products. The answer now appears to need three. Perhaps we simply have not found the right pair.

## Can two products light these lamps?

Hold the first switch fixed. Let the second choose a row and the third a column. Here are the two slices of W, followed by their sum, all modulo 2.

![The three nonzero matrices in the span of the slices have ranks two, one and two.](figures/slices18.svg)

The two slices are independent. At the upper right only A contributes. At the upper left only B contributes.

If two pure products made W, their last two lists would provide two rank-one boards. The first switch would tell us how to mix these boards to obtain A and B.

Since A and B are independent, the two boards would have to span exactly the same plane as A and B. In particular the plane would contain two independent rank-one boards.

### Count them

Over the field with two elements the only nonzero choices are A, B and A + B. Both A and A + B have determinant 1 in this field. Only B has rank one.

One board cannot supply two directions. The three products on page 378 are necessary.

## What went wrong with the count?

The rational table T has rank at most two by construction. It has rank at least two because its slices are independent even after reduction. To see this directly, look only at their upper left and upper right entries.

![The same two positions certify independence before and after reduction.](figures/witness18.svg)

The determinant of the displayed pair of rows is -1. It stays nonzero modulo 2. We have proved

> rank over the rationals = 2,

> rank after reduction modulo 2 = 3.

For matrices, reduction of an integral matrix cannot increase rank. A minor that vanishes as an integer still vanishes after reduction. Our two slices pass that test. The extra cost comes from asking for pure boards inside their plane.

### A consequence about every description

No two-product rational description of T can have both products 2-integral entry by entry. Otherwise page 376 would give a description of W with at most two products.

This conclusion reaches beyond the particular fractions we wrote down. It rules out every attempt to repair both products at once while keeping the count at two.

## The first digit after cancellation

There is another way to see the three lamps. Begin with a variable t and expand the product of three copies of e + tf. Let V denote the table with exactly two switches on, meaning it has a 1 at those three addresses and zero elsewhere.

> uuu = eee + tW + t^2V + t^3fff.

Here u = e + tf and W denotes the same zero-one pattern with integer entries.

![Three ways to choose exactly one changing list.](figures/choice18.svg)

Subtract eee and divide by t. Chapter 13 let a real t approach zero. This time put t = 2. The answer is exactly W + 2V + 4fff. Reduction erases the last two contributions in a single step.

### The same coefficient twice

With dual numbers, putting t equal to a symbol whose square vanishes keeps the constant and linear terms. With integers, working modulo 4 keeps those terms when t = 2. In the latter calculation we must subtract the constant and divide the even difference by 2 before reading the answer modulo 2.

## One more digit, in general

Suppose U and V are p-integral tables that agree modulo p. We want the reduction of (U - V)/p.

At any address write U - V = pq. Changing the difference by a multiple of p^2 changes q by a multiple of p. Thus knowing the difference modulo p^2 suffices. Knowing it modulo p tells us only that division is allowed.

![Multiples of three modulo nine become the three residues modulo three.](figures/digits18.svg)

For fractions with denominators prime to p, the same calculation works. Such denominators have inverses modulo every power of p.

### A cost of division

If we divide by p^d and want k digits of the quotient, retain k + d digits of the numerator. Indeed two numerators congruent modulo p^(k+d) give quotients congruent modulo p^k. Changing the numerator by p^(k+d-1) shows why one fewer digit can fail when k is positive.

In the switch problem, the two original pure tables agreed modulo 2. It was their difference modulo 4 that recorded which lamps would light.

## Workshop    /    What can be reduced?

### 1    A share of a share

Reduce 2/3 and 3/4 modulo 5. Multiply the answers and check against the reduction of their ordinary product. Which step fails modulo 3?

### 2    Move the factor

Use the lists (1/4, 3/2), (2, 6) and (2, 4). Find the least 2-adic valuation in each list. Rewrite the product with integral lists. Which addresses survive modulo 2? Use 0 for the first entry.

### 3    A change at one address

Replace (2, 4) in problem 2 by (1, 4). Find one address proving that no redistribution of scalar factors can make every list 2-integral.

### 4    A small obstruction

In the two slices on page 379 replace the 1 in the lower left of A by zero. Can two products now give the table? Exhibit them, or prove impossibility.

## Workshop    /    Beyond parity

### 5    Another prime

Repeat page 378 with u = e + 3f and divide the difference by 3. Write the four readings for zero, one, two and three switches on. Which survive modulo 3?

### 6    More boards to check

Over the field with three elements, the plane spanned by A and B contains eight nonzero boards. Find the determinant of xA + yB. How many independent rank-one directions are there? Does the argument depend on the prime?

### 7    An expensive division

Two integers are known modulo 81 and their difference is divisible by 9. To what modulus is the quotient by 9 determined? Give two examples showing why the next power of 3 is out of reach.

### 8    Where a proof stops

A proposed device uses six rational products for two-by-two multiplication. Its total coefficients are integers and correct modulo 2. Must one of the six pure tables have a coefficient with even denominator in lowest terms? Does the switch example establish that such a device exists?

## Solutions    /    1 through 4

### 1    A share of a share

Modulo 5 the inverse of 3 is 2 and the inverse of 4 is 4. The two readings are 4 and 2. Their product is 8, or 3 modulo 5. The ordinary product is 1/2, also 3 modulo 5. Modulo 3 the first denominator has no inverse, even though the product still makes sense after cancellation.

### 2    Move the factor

The minima are -2, 1 and 1. Multiply the first list by 4 and divide each of the others by 2. This gives (1, 6), (1, 3) and (1, 2). Only 000 and 010 have three odd factors.

### 3    A change at one address

At 000 the entry is (1/4) times 2 times 1, or 1/2. A product of 2-integral numbers cannot have valuation -1. Moving a scalar leaves this entry unchanged.

### 4    A small obstruction

The surviving addresses are 001 and 100. The two products eef and fee work. The slices are independent, so one product cannot suffice. The deleted lamp was the one that made the first slice invertible.

## Solutions    /    5 through 8

### 5    Another prime

The readings are 0, 1, 3 and 9. Again precisely the three single switches survive. At the address 000 we had to cancel two contributions with denominator 3.

### 6    More boards to check

The rows of xA + yB are (y, x) and (x, 0). The determinant is -x^2. It vanishes exactly when x is zero. The two nonzero possibilities B and 2B are multiples of one another. There is only one rank-one direction over any field, so the same proof works at every prime.

### 7    An expensive division

The quotient is determined modulo 9. Take the pairs (9, 0) and (90, 0). The input pairs agree modulo 81. The quotients 1 and 10 agree modulo 9 and disagree modulo 27.

### 8    Where a proof stops

Yes. If all six pure tables were 2-integral, page 377 would give an exact six-product device over the field with two elements. That contradicts Chapter 17.

The switch example shows that rank can rise. It says nothing about whether it can rise for this particular multiplication target in the proposed way.

## When two products meet

Return to the two lists e and e + 2f. They agree modulo 2. In making three copies we gave each position a chance to contribute the difference. That is where our three rank-one terms came from.

What if the lists in the three positions change by different amounts? Write a, b, c for the original lists and A, B, C for their replacements. Change one position at a time.

> ABC - abc = (A - a)BC + a(B - b)C + ab(C - c).

Expand the right side. Two intermediate tables cancel. This identity holds before we choose any prime.

Suppose all lists are p-integral and each replacement agrees with the original modulo p. Divide the identity by p. Each of the three differences absorbs the divisor in its own position. The quotient therefore reduces to a sum of at most three pure products.

### Looking back

Page 376 repaired a single product by moving scalar factors. Page 379 showed why that repair cannot always be made separately in a sum. Here the intermediate tables let us divide the difference without dividing either original product alone.

The next difficulty is easy to state. We may know that two whole tables agree modulo a power of p without knowing that their lists agree. How much of the agreement can we recover from a single well-chosen entry?

