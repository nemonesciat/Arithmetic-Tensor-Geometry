# When two products agree

## Four readings from a cube

A box has three switches and a display. It multiplies three numbers, one chosen by each switch, and shows the remainder modulo 9. The numbers inside are integers. We may read the display but cannot open the box.

With every switch off the display reads 2. Try each switch alone. The readings are 4, 6 and 8.

![The origin 000 reads 2. Its neighbors 100, 010 and 001 read 4, 6 and 8. The opposite corner is unknown.](figures/cube19.svg)

What will the display say when all three switches are on?

A first guess might be to multiply 4, 6 and 8. But each of these readings already contains contributions from the two switches left off. We have counted some factors too often.

The key to the far corner is the reading we took before touching a switch.

## How often did we count the baseline?

Use capital letters A, B and C for their on entries and small letters x, y and z for their off entries.

![Each off entry occurs twice among the three single-switch readings.](figures/count19.svg)

Collect the factors column by column. The product of the three readings is

> (Ayz)(xBz)(xyC) = (xyz)^2 ABC.

So 4 times 6 times 8 is the desired reading multiplied by the square of 2. We need to undo multiplication by 4 modulo 9.

Since 4 times 7 is 28, which leaves remainder 1, the inverse of 4 is 7. The product 192 leaves remainder 3. Multiply by 7 to get 21, again with remainder 3.

> The far corner reads 3.

It was safe to divide by the square of the baseline. It would have been dangerous to divide by the second reading, 6. No multiple of 6 leaves remainder 1 modulo 9.

## Reconstruct the lists

We can learn more than the last reading. Decide that the second and third lists will each begin with 1. The entire baseline of 2 must then sit in the first list.

### Result 19.1    Recovery from the corner readings

The first switch alone reads 4. For the other two, solve 2 times a number equals 6 or 8 modulo 9. The three reconstructed lists modulo 9 are

> (2, 4)     (1, 3)     (1, 4).

![The two slices of the reconstructed table, with rows indexed by the second switch and columns by the third.](figures/boards19.svg)

Read the lower right of the second board. The product is 4 times 3 times 4, or 48. Its remainder is 3, as predicted.

### Did we recover the hidden numbers?

Multiply the first list by 2 and the second by 5. The table is unchanged because 2 times 5 leaves remainder 1. No experiment on the box can distinguish those choices.

We recovered one consistent set of lists. Fixing two starting entries at 1 removed the freedom to move invertible factors between them.

## A corner that cannot see

Repeat the experiment with different boxes. Each uses integer lists and reports remainders modulo 9. This time the first four readings agree in both boxes. All four are zero.

![Both boxes agree at the baseline and its three neighbors. Their far corners differ.](figures/blind19.svg)

In either box any switch left off supplies a zero. Only when every switch is on can we tell whether the first list ends in 1 or 2.

The identity on page 391 still holds. It now says that zero times the far reading is zero. The far reading could be anything.

### Which entry should we choose?

For a prime p, call a p-integral number a unit if its reduction modulo p is nonzero. A unit has an inverse modulo every power of p. For an integer this follows because its greatest common divisor with every such power is 1. For a fraction we invert both allowed factors in the usual way.

A unit entry can serve as a pivot. If one occurs away from the origin, simply start there. The labels off and on have no special arithmetic privilege.

## Three lines through a pivot

Replace the switches by three dials with any finite numbers of settings. Let T be a pure table of p-integral entries. Choose an address where its value q is a unit. Number the settings on each dial so that the chosen setting is 0.

![Three coordinate lines through the pivot, with one index free on each.](figures/axes19.svg)

Hold two dials fixed at 0. Read the three lines and form lists by the following rule.

> a(i) = T(i,0,0)

> b(j) = T(0,j,0)/q     c(k) = T(0,0,k)/q

Their product at (i,j,k) equals T(i,j,k). Indeed, multiply the three line readings. As on page 391 the original factors appear once at the desired address and twice at the pivot. Division by q squared removes those extra copies.

The formulas give exact rational lists when we have exact entries. If we know only remainders, the same formulas work modulo any power of p.

## Matching two descriptions

Suppose two pure p-integral tables S and T agree at every address modulo p^d, where d is positive. Suppose also that S has a unit entry.

Choose that address as pivot in both tables. The corresponding entry of T is a unit too, since the two entries already agree modulo p.

### Does division keep all d digits?

Call the pivot values q and r. Their inverses differ by

> 1/q - 1/r = (r - q)/(qr).

The numerator is divisible by p^d and the denominator is a unit. The inverses therefore agree to the same precision. Multiplying matching line entries by matching inverses preserves that agreement.

![Two baselines differ by nine. Their inverses and normalized line readings agree modulo nine.](figures/match19.svg)

Apply page 394 to both tables. We obtain two exact factorizations whose corresponding lists agree modulo p^d.

The word exact matters. We have kept each original table intact while arranging for its factors to match those of the other table to the required precision.

## After the common digits disappear

Write the matched lists for S as a, b, c and those for T as A, B, C. Set m = p^d. Since the lists match modulo m, we may write

> A = a + mu,    B = b + mv,    C = c + mw.

Here u, v and w are p-integral lists. The notation mu means m times u. Expand the new product, subtract abc and divide by m.

![The seven nonconstant choices split into three single changes, three double changes and one triple change.](figures/terms19.svg)

The middle row still carries m after division. The last row carries its square. Both rows vanish modulo p. Only the first row remains.

> (T - S)/m reduces to ubc + avc + abw.

Each summand changes one list while keeping the other two fixed. A difference of two products has left us with at most three products in the next digit.

## Can we read a change from the cube?

Start with all three lists equal to (1, 1). Every corner reads 1. Now change the lists to (1, 4), (1, 7) and (1, 4). All readings still agree with the original ones modulo 3.

Subtract the old readings and divide by 3. Reduce the result modulo 3. The changes along the three axes are 1, 2 and 1.

![Single changes at the three neighbors and their sums modulo three at the other corners.](figures/sums19.svg)

At 110 the first two changes cancel, since 1 + 2 leaves zero. Check directly. The new reading is 28. Subtract 1 and divide by 3 to get 9.

At 111 the three changes add to 4, leaving 1. The actual reading is 112. Subtract 1 and divide by 3 to get 37, also leaving 1.

The original readings multiply. Their first changes here add. We see ordinary sums because every unchanged factor in this example equals 1.

## What if every entry is divisible by p?

Take p = 2. Suppose S and T agree modulo 32, but every entry of S is divisible by 4 and at least one is not divisible by 8.

Then every entry of T is also divisible by 4. Divide both tables by 4. They still agree modulo 8, and the chosen entry has become odd in both.

![A shared factor of four moves the comparison from modulus thirty-two to modulus eight.](figures/strip19.svg)

The quotient we care about has not changed.

> (T - S)/32 = (T/4 - S/4)/8.

We can now use a unit pivot. Dividing a pure table by 4 preserves purity because we may divide any one of its lists by 4. It is the entries of the resulting table that must be 2-integral.

### A second possibility

If every entry of both tables is already divisible by 32, divide each table by 32 separately. By page 378 each quotient reduces to at most one pure product. There is no need to find a common pivot.

## A bound for two rational products

Let R be a three-list tensor with p-integral entries. Suppose R is the sum of at most two pure rational products. Then its reduction modulo p has rank at most three.

### Clear just one prime

Write R = X + Y. Include a zero product if needed. Choose the smallest nonnegative integer d such that both p^d X and p^d Y have p-integral entries. Such a d exists because there are only finitely many denominators.

If d is zero, reduce each product separately. This costs at most two products by page 378.

### When division is unavoidable

If d is positive, put T = p^d X and S = -p^d Y. Then

> T - S = p^d R.

The two tables agree modulo p^d. At least one has a unit entry. Otherwise we could have used d - 1. Their agreement makes the same entry a unit in both.

Match the lists by page 395. Apply page 396 to the quotient (T - S)/p^d, which is exactly R. At most three pure products survive.

### Can the bound be lowered?

Page 382 gave an integral tensor of rational rank two whose reduction modulo 2 has rank three. That example attains the bound. We now know why even very large powers of 2 in the denominators cannot push the answer to four.

## One troublesome pair in a device

Imagine a two-by-two matrix multiplication device with r rational products. Its total table is 2-integral and gives correct multiplication modulo 2. Suppose all but two of the individual product tables are 2-integral.

Subtract those well-behaved tables from the total. The remaining pair must have a 2-integral sum, even if neither member does.

![Three individual products and one pair give at most six products after reduction.](figures/budget19.svg)

By page 399 the pair costs at most three products after reduction. The other r - 2 tables each cost at most one. The reduced device therefore uses at most r + 1 products.

Chapter 17 requires at least seven. Hence r is at least six.

### Where the argument ends

Five products cannot work under this hypothesis. Six would leave exactly enough room in the count. To rule out six by this route, we would need to know more than the number of products.

Counting loses the shared lists on page 396. We leave unanswered in this book whether six rational products can have a 2-integral sum that gives correct multiplication modulo 2.

## Workshop    /    Reading a box

### 1    Two switches at a time

Without using the reconstructed lists on page 392, find the reading at 101 from the original readings 2, 4 and 8 modulo 9. How many extra copies of the baseline do you have to remove?

### 2    Start at the far corner

A pure box displays 5 at 111 and displays 1, 2 and 4 at 011, 101 and 110 respectively, all modulo 8. What does it display at 000?

### 3    Catch an impostor

A box has the four starting readings from page 390 and displays 5 at 110. Could it multiply three integer lists? Give a test using only four readings, including the suspect one.

### 4    How many readings?

Three dials have 4, 5 and 6 settings. A unit pivot is marked. How many distinct entries lie on the three lines through it? How many entries of the whole table can you predict if purity is guaranteed?

## Workshop    /    The next digit

### 5    A change in the baseline

Keep the original lists (1, 1) from page 397. Replace them by (4, 1), (1, 7) and (1, 4). Find the first change at 000 and 111 by the three-term rule. Verify directly.

### 6    A silent first change

Work modulo 5. In the expression ubc + avc + abw put u = 2a, v = 3b and w = 0. Explain why the first change vanishes everywhere. If we actually replace a by 11a and b by 16b, is the product unchanged over the rationals?

### 7    A deeper denominator

Let e = (1, 0), f = (0, 1) and g = e + 25f. Form the difference of three copies of g and three copies of e, divided by 25, as on page 380. Which addresses survive modulo 5? What is the rank there?

### 8    An extra dial

Suppose a p-integral table with four dials is a sum of two rational pure products. Adapt page 399. Give an upper bound for its rank after reduction. You need not decide whether the bound is attained.

## Worked solutions    /    1 through 4

### 1    Two switches at a time

The product 4 times 8 contains the desired factors and one extra copy of the baseline. Divide 32 by 2 to get 16, leaving 7 modulo 9. Equivalently multiply by 5, the inverse of 2 modulo 9.

### 2    Start at the far corner

The three neighboring readings multiply to 8. The square of the baseline is 25, which leaves 1 modulo 8. The opposite corner therefore reads zero. Changing which end of each switch we call off has no effect on the counting argument.

### 3    Catch an impostor

The readings at 100 and 010 multiply to 24. For a pure table this must agree with the product of the readings at 000 and 110. But 2 times 5 gives 10. The remainders are 6 and 1. The box fails a test on a single face.

### 4    How many readings?

Count the pivot once. Moving away from it gives 3, 4 and 5 further readings, for a total of 13. These determine all 120 entries, including 107 that we never inspected.

Without the promise of purity we could change any uninspected entry. The 13 readings alone cannot certify that the promise was kept.

## Worked solutions    /    5 through 8

### 5    A change in the baseline

The three difference lists after division by 3 are (1, 0), (0, 2) and (0, 1). At 000 the sum is 1. At 111 it is 3, hence zero modulo 3. Directly the two new readings are 4 and 28. Subtracting 1 and dividing by 3 gives 1 and 9.

### 6    A silent first change

The expression is 5abc, zero modulo 5. The new product is 176abc. For a nonzero original product this is a genuine change. The difference is 175abc, divisible by 25 for integral lists. One more digit of agreement comes from cancellation.

### 7    A deeper denominator

With one switch on the quotient is 1. With two or three on it is 25 or 625. The all-off address gives zero. We recover the three single lamps. Problem 6 on page 386 and its solution on page 388 show that this pattern has rank three over the field with five elements.

### 8    An extra dial

Clear the smallest sufficient power of p. If it is positive, use the common unit pivot to normalize three of the four lists, leaving the baseline in the first. Expand the difference and divide as on page 396. Only the four choices of one changed list can survive. If no clearing was necessary the bound is already two. In either case four is an upper bound.

## A direction at a product

Imagine letting a parameter t vary in the three lists a + tu, b + tv and c + tw. Every table along this curve is a pure product or zero. The coefficient of t in the product is

> ubc + avc + abw.

Over the reals this is the velocity at t = 0. Over the field with p elements we can extract the same coefficient formally. Keep the lists and the changes modulo p and multiply using a symbol whose square is zero.

### A distinction worth keeping

Modulo 4, the nonzero element 2 squares to zero. In the dual numbers over the field with two elements the new symbol does the same. Yet 1 + 1 is nonzero in the first system and zero in the second.

### Notes and sources    /    Derived here

See Volume I, Chapter 28, for dual numbers. The product rule explains the shared first-order term. The count on page 400 assumes that all products outside the pair are 2-integral.

The switch example has a special freedom. In place of 2 we may put a real fraction close to zero or a high power of a prime. Each choice makes the unwanted lamps faint under its own ruler.

What price do the two individual products pay for that accuracy?
