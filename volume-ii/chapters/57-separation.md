# How far apart is enough?

## Two visitors, one missing digit

At twenty-five put one visitor at 5 and the other at -5. They occupy places 5 and 20. Send them the line whose value at z is s + zt.

![Two distinct positions on the board of twenty-five sit over the same position at five.](figures/fiber57.svg)

The reports are s + 5t and s - 5t. Add them. Twice s is as good as s since thirteen times two leaves one.

Subtract them. We have 10t. Suppose t was three. The difference reads five. Suppose t was eight. The difference reads five again.

How many different slopes could we draw through the same two reports? Try keeping s fixed and walking the slope round the board in steps of five.

## The kernel fits on one hand

If two pairs of answers give the same reports, adding shows that their first coordinates agree. Their slopes can differ by any d for which 10d is divisible by 25.

Cancel a factor of five in that divisibility statement. We need 2d divisible by five. Thus d must be a multiple of five.

![The five slopes giving the same two reports for s equal to one.](figures/slopes57.svg)

We can read this in the Smith coordinates of Chapter 26. Adding and subtracting are reversible together here. Halve both results. The table is now diagonal with entries one and five. The first channel passes both digits. The second passes only one.

All five possibilities occur. Multiply (1, 0) by (s, t) in the rule on [page 1148 (Chapter 56)](56-meeting.md).

The failure belongs to these two reports. Before declaring two products impossible we have to consider every other pair of instructions someone might invent.

## Let the recipe come downstairs

Suppose a recipe at twenty-five uses two products of linear forms and distributes them by fixed coefficients. Reduce every coefficient, every input and every intermediate answer modulo five.

![Any proposed two-product recipe descends with at most the same number of products.](figures/down57.svg)

Take any inputs downstairs. Choose representatives upstairs. The recipe works upstairs by assumption. Since addition and multiplication commute with reduction, its reduced version gives the right answer downstairs.

But the dial c = 25 becomes zero there. We would have computed (xa, xb + ya) with two products over the field at five. The kernel argument on [page 1151 (Chapter 56)](56-meeting.md) forbids it.

Three products suffice by the last solution on [page 1159 (Chapter 56)](56-meeting.md). The price at twenty-five is exactly three. We did not have to try one alternative recipe.

## Pay with a digit instead

Ask for the answer at twenty-five as before. This time let the visitors perform their products at 125. Lift each input score by taking any integer representative.

> P = (x + 5y)(a + 5b),

> R = (x - 5y)(a - 5b).

Their difference reads 10t modulo 125. Take its least nonnegative remainder. It is divisible by five. Divide that integer by five. We have 2t modulo twenty-five.

![One extra base-five digit at the entrance supplies the digit lost in division.](figures/digit57.svg)

Multiply by thirteen to recover t. Add the reports and halve at twenty-five to recover s. We have used only two products in the larger room.

Why is the lower bound on the previous page still safe? Point to the very instruction we could not carry downstairs.

## Make the two slopes disagree

Take (x, y) = (1, 0) and a = 1. Try b = 3 and b = 8. Both products at twenty-five gave the very same pair of reports.

![At the finer resolution the pairs of readings separate.](figures/compare57.svg)

In the first row the difference at 125 is 30. In the second it is 80. Divide the ordinary representatives by five and halve modulo twenty-five. We recover three and eight.

Our method took representatives into a larger arithmetic and used exact division on a promised multiple. It is not a bilinear recipe of two products over the original ring.

We have exchanged a multiplication for precision. Whether the trade saves time is a question for the two clocks. They will want to know how wide the machine's registers are.

## How many digits must we rent?

Let p be an odd prime. Set h equal to p^r times an integer u not divisible by p. Ask for both answers modulo p^k, with k positive. Use the same two evaluations as on page 1165.

The difference is 2ht. Read it modulo p^(k+r). Divide an integer representative by p^r. The result is 2ut modulo p^k. Both two and u are invertible there.

![The r low zero digits can be removed, leaving k useful digits.](figures/shift57.svg)

Would one fewer digit suffice for these particular reports? Keep s fixed and change t by p^(k-1). Each report changes by a signed multiple of p^(k+r-1). Both changes disappear at that precision. The required answer still changes.

The number of extra digits is exact for recovering arbitrary output pairs from these two readings alone. We have made no claim that every way of doing the multiplication must pay it.

## Another way to look for room

Return to the old tilted square. At five a slope two makes 1 + m² vanish. Take that same two to twenty-five and the reading is five. Our square has reopened.

Can we adjust the slope without disturbing anything visible at five? Try all the lifts 2 + 5j.

![The five possible lifts of two and the remainders of one plus the square.](figures/lift57.svg)

The slope seven works. Another successful lift comes from the other old slope by changing the sign. We have seven and eighteen. This time their difference is a unit at twenty-five.

Our visitors can do the original multiplication of Chapter 52 in two products at twenty-five itself. What made the correct lift so easy to find?

## The derivative returns

Write f(m) = 1 + m². Suppose f(m) is divisible by p^k. Replace m by m + jp^k. The new value is

> f(m) + 2mjp^k + j²p^(2k).

Divide by p^k and ask only for the next digit modulo p. The last term has disappeared. Write D for the old quotient f(m)/p^k.

### Result 57.1    Lifting a simple root

> D + 2mj = 0    modulo p.

![At the root seven modulo twenty-five the next successful digit is two.](figures/next57.svg)

At seven we have D = 2 and 2m leaves four at five. We need j = 2. The new root is 57. Check that 1 + 57² is 26 times 125.

On [page 522 (Chapter 26)](26-lifting.md) we found a derivative without a limit. Now the coefficient that measures the slope of our real curve is choosing the next arithmetic digit. This time a successful lift will buy us a multiplication.

## One root, five roots, no roots

Try the instruction on the two polynomials m² and m² - 5. At five both have the single root zero. Both derivatives there vanish.

![All five lifts work for one equation and none work for the other.](figures/branch57.svg)

The next digit must solve D + 0j = 0. For the first polynomial D is zero. Every j works. For the second D is minus one. No j works.

When the derivative is a unit we get exactly one child of a root. When it vanishes at the prime, the next digit of the old error decides between all the children and none.

A repeated root is a warning. We cannot read the fate of its lifts from the warning alone.

## Ten roots and still no inverse

Let m² = 25 modulo 125. Reducing at five forces m to be a multiple of five. Write m = 5v. Divide the congruence by twenty-five, reducing the modulus as well.

> v² = 1    modulo 5.

We may take any of the five lifts of one or any of the five lifts of minus one modulo twenty-five. Multiplication by five gives ten different roots at 125.

![The ten roots arranged by their reductions modulo twenty-five.](figures/ten57.svg)

Choose any two. Their difference is divisible by five. No choice supplies the inverse needed to separate a constant and a slope at full precision.

Over a field a quadratic with ten different roots would have to be the zero polynomial. Here a product can vanish even though neither factor vanishes. Which factors do that when m is twenty?

## A small classification

Choose an odd prime p and a positive k. Keep the moving multiplication with an integer dial c. Work modulo p^k. When can two products suffice?

If c is a nonzero square modulo p, start with a root m there. The calculation on page 1169 works unchanged for m² - c. At every stage 2m is invertible modulo p. Lift the root one digit at a time.

The two visitors m and -m have invertible difference. Their products recover s and t. One product fails even after reduction since x = 1 and y = 0 must give the identity.

![Three possibilities at the first digit and the resulting exact product count at every higher precision.](figures/law57.svg)

For a nonsquare there is no singular direction downstairs. For zero there is just one. Both require three products there. Every proposed cheaper recipe would descend. Three products work upstairs in all cases.

For this family the very first digit fixes the exact price at every depth.

## Workshop    /    The missing digit

### 1    Try all five

At twenty-five take s = 1 and t = 3. List the five slopes compatible with the two readings at 5 and -5. Show that no change of s gives another answer.

### 2    A room that charges for width

Take h = 45 and ask for answers modulo 81. At what power of three do our two reports first suffice for every output? Exhibit a change of slope invisible one digit earlier.

### 3    Is the lift a ring operation?

Take least nonnegative representatives from the board of five to the board of twenty-five. Compare lifting after adding four and three with adding after lifting. Why did page 1165 still work?

### 4    An inverse at twenty-five

Use the two roots of minus one on page 1168 to give both multipliers needed for reconstruction. Test the recipe on the two input pairs of [page 1085 (Chapter 52)](52-hypotenuse.md).

## Workshop    /    The fate of a root

### 5    Follow the other child

Lift eighteen modulo twenty-five to a root of 1 + m² modulo 125. Check by substitution and by comparing with the root on page 1169.

### 6    A crowded room

Count the solutions of m² = 0 modulo 125. Compare their number with the ten roots on page 1171. Give two distinct roots whose difference cannot be inverted.

### 7    Why did we exclude two?

Work modulo four with c = 1. The two roots one and minus one are different. Show that two bilinear products still cannot suffice. Give a three-product recipe.

### 8    Beyond the examples

For a polynomial f with integer coefficients and a root m modulo p^k, prove the next-digit rule using the formal derivative of f. What data decide whether there are zero, one or p lifts? Include k = 1.

## Worked solutions    /    The missing digit

### 1    Try all five

The reports are sixteen and eleven. Their sum leaves two, forcing s = 1. The difference leaves five. The slopes are 3, 8, 13, 18 and 23. Each gives the same pair.

### 2    A room that charges for width

We have 45 = 9 times 5. The requested depth is four and the separation costs two extra digits. Use 729. At 243 changing t by 27 changes each report by plus or minus 1215, a multiple of 243. At 81 the slopes still differ.

### 3    Is the lift a ring operation?

Lifting the sum gives two. Adding the lifts gives seven. We used the lifted inputs only to compute a polynomial answer whose reduction is independent of the chosen representatives. We removed the known factor from the difference while we still had the extra digit.

### 4    An inverse at twenty-five

Use m = 7. The inverses of two and fourteen are thirteen and nine. With inputs (1, 2) and (3, 4) the reports are 15 times 31 and -13 times -25. They leave fifteen and zero. Multiplying the sum by thirteen and the difference by nine gives twenty and ten, the reductions of -5 and 10.

## Worked solutions    /    The fate of a root

### 5    Follow the other child

The quotient is 325/25 = 13. We need 13 + 36j divisible by five. Take j = 2. The new root is 68. Its square plus one is 4625, or 37 times 125. Also 68 + 57 = 125.

### 6    A crowded room

The square is divisible by 125 exactly when the entry is divisible by twenty-five. We have five choices. Zero and twenty-five are two of them. Their difference has a common factor with the modulus.

### 7    Why did we exclude two?

Reduce any proposed two-product rule modulo two. We get the repeated direction on [page 1092 (Chapter 52)](52-hypotenuse.md). The lower bound there still applies. Buy xa, yb and (x + y)(a + b). Add the first two for s. Subtract both from the last for t.

### 8    Beyond the examples

Expand each power of m + jp^k. After subtracting the old value, terms containing two or more copies of jp^k are divisible by p^(2k), hence by p^(k+1). The terms with one copy sum to jp^k f'(m). Divide by p^k. Modulo p we need f(m)/p^k + jf'(m) = 0. An invertible derivative gives one solution. A zero derivative gives all p if the first term is zero and none otherwise.

## The distance between two readings

Ask the visitors at 5 and -5 to report on a single light at position one. Their answers differ by ten. They certainly disagree. Yet on page 1163 a whole family of five slopes passed between them unseen.

Put the square of [page 1076 (Chapter 52)](52-hypotenuse.md) on the table once more. At five its sides fell together. At twenty-five the old square opened. We found another tilt that closed it, then another at 125. Each time we carried the previous drawing with us in the lower digits.

Now put our two drawings side by side. The slopes 5 and -5 agree at the very first digit. The slopes 7 and -7 already disagree there. At twenty-five the first pair loses a digit of the answer. The second pair loses nothing.

### Notes and sources    /    Classical

For Hensel's lemma return to [page 525 (Chapter 26)](26-lifting.md) and references 31 and 32 on [page 540 (Chapter 26)](26-lifting.md). There we asked whether an entire tensor recipe would lift. On page 1172 we lift a single root that supplies the recipe. The two larger-room products on page 1165 use different operations.

We spent much of this book asking what one measurement misses. Then we learned to take a second measurement. The last thing we had to measure was how far apart the measurements themselves were.
