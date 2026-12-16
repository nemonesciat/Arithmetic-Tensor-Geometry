# When one equation has infinitely many solutions

## Can two mysteries cancel?

Consider the difference π − e. If two numbers each escape every nonzero polynomial equation with rational coefficients, could their difference still satisfy one?

Try it with a number whose transcendence we proved ourselves. Take L from page 127. Put L in one box and L + 1 in another.

![Two boxes contain L and L plus one. Subtracting the first from the second leaves one.](figures/twoboxes.svg)

Both numbers are transcendental. To check the second, suppose a nonzero rational polynomial P vanished at L + 1. Then P(t + 1) would vanish at L. Replacing t by t + 1 leaves the leading coefficient and degree unchanged. That would contradict page 136.

Yet the difference is 1. Each number escaped every test on its own. A joint test caught the pair immediately.

### A more demanding experiment

Can we make two numbers A and B ourselves and prove that no nonzero polynomial with rational coefficients vanishes at the pair?

We will build them out of the very same digits that gave us L. Then we will prove that A − B is transcendental without examining a single digit of the difference. Keep π − e in mind. We will return to it on page 155.

## A line full of exceptions

The last exercise of Chapter 9 asked us to take every decimal cut r of L and plot (r, r). All our carefully chosen points fell on the same line.

![In the unit square, four sample points on the diagonal all give a zero reading for y minus x.](figures/linezeros.svg)

Every one of them gives zero under the test y − x. Our argument on page 133 counted roots. It has no hope of counting the points on this line.

Would a curved path be safer? Try (r, r²). Now the test y − x² vanishes at every point. Even if the first coordinate is transcendental, choosing the second by a polynomial recipe gives the game away.

### What would be enough?

Suppose we had a sequence of rational points approaching our target. If a proposed polynomial vanished at the target, perhaps the arithmetic bound could force it to vanish at every sufficiently late point too.

Last chapter that was the end of the argument. Here it will be the beginning. We need to arrange the points so that vanishing at all of them has consequences.

## Deal the digits into two hands

Write out the positions of the ones in L. Give the first one to A, the second to B, the third to A, and continue alternating. Put zeros everywhere else.

![The factorial places 1, 2, 6, 24, 120 and 720 are assigned alternately to A and B.](figures/dealdigits.svg)

Notice that place 6 belongs to A although 6 is even. We alternate by turn. The ordinary place number does not determine the hand.

A begins 0.100001… . B begins 0.010000… . Adding them gives L without a carry. Does the equation A + B = L already defeat our plan?

### Check the allowed weights

The expression x + y − L has a transcendental constant. Our tests allow only rational coefficients. We cannot use L as a weight.

Still, knowing that the sum is transcendental tells us too little. The pair (L/2, L/2) also adds to L, and the test y − x catches it. We must find out what alternating the digits buys us.

## Take a walk toward the pair

Stop after n turns. Write a and b for the two decimals visible so far. Call (a, b) a cut. Both coordinates can be written over the same denominator q = 10^(n!), even if one coordinate has been waiting for a turn.

![The first four cuts. Turn one changes A, turn two changes B, turn three changes A and turn four changes B.](figures/turncuts.svg)

From one cut to the next, exactly one coordinate changes. The new point is either directly to the right of the old one or directly above it. The steps rapidly become too small to draw to scale.

### One old estimate covers both coordinates

The missing digits of A and B together are exactly the missing digits of L. Their contributions are all positive. Page 135 therefore gives

> (A − a) + (B − b) < 2/q^(n + 1).

Each coordinate error is at most this total. There is no need to invent a new approximation estimate in the plane.

A small detail will matter later. However far along the walk we go, there is another horizontal step and another vertical step.

## What does a two-variable test cost?

Take the term 3x²y. At a cut write a = p/q and b = s/q, with integer p and s. Substitution gives 3p²s/q³. The denominator counts three slots, two for x and one for y.

![In a cube of the arrow (1,x,y), choosing x, x and y gives x squared times y. Replacing a slot by 1 lets us represent lower degrees.](figures/mixedslots.svg)

Recall total degree from page 118. For a monomial we add the exponents. For a nonzero polynomial we take the largest such sum after collecting like terms.

A term of total degree at most d fits into d slots of (1, x, y). Fill spare slots with 1. At a cut we can write this arrow as (q, p, s) divided by q. The d copies supply a common denominator q^d for every entry.

Consequently, if P has integer coefficients and total degree d, we have exactly the old choice.

> P(a, b) = 0       or       |P(a, b)| ≥ 1/q^d.

The number of coordinates has grown. The denominator still counts the number of factors in a product.

## How far can a mixed term move?

Compare A²B with a²b. Keep all the letters between 0 and 1 and let E be the larger of the two errors |A − a| and |B − b|.

Change one letter at a time, just as on page 130.

![The product AAB changes to aAB, then aaB, then aab. The active letter is highlighted at each step.](figures/mixedwalk.svg)

The first change has magnitude |A − a| times AB. The second has magnitude |A − a| times aB. The third has magnitude |B − b| times a². Each costs at most E. The total is at most 3E.

### The same recipe works in any number of slots

A term of total degree k has k letters to replace. With a coefficient of magnitude w it contributes at most wkE. Add the numbers wk over all terms and call the sum C. We have proved

> |P(A, B) − P(a, b)| ≤ CE.

For example, 3x²y − 5y² + 7 gives C = 9 + 10 = 19. The constant vanishes in the subtraction.

Remember this argument when a third variable appears. It uses only the number of letters in each product and the largest change in a letter.

## Small enough to be exactly zero

Suppose a nonzero rational polynomial vanishes at (A, B). Among all such polynomials choose one with the smallest total degree d. We can do this because degrees are whole numbers. Clear denominators to obtain integer coefficients. Call the resulting polynomial P.

A nonzero constant cannot vanish, so d is at least one. Now choose any cut late enough that n is at least d and q is greater than 2C.

Since P(A, B) = 0, the last two pages and the tail bound give

> |P(a, b)| ≤ CE < 2C/q^(n + 1) < 1/q^d.

The last step uses q > 2C and n + 1 at least d + 1. A nonzero reading would have magnitude at least 1/q^d.

![The first possible nonzero readings lie outside the strict interval from minus one over q to the d to plus one over q to the d. Only zero remains inside.](figures/onlyzero.svg)

### The conclusion so far

P vanishes at every sufficiently late cut. That includes both ends of every sufficiently late step.

We have reached the obstacle on page 143. A polynomial can have infinitely many zeros. What can we learn from two of them sitting right next to one another?

## Two zeros on the same horizontal line

Look at a horizontal step. Call its endpoints (u, v) and (w, v). The number v stays put and w is greater than u.

Try F(x, y) = x³ − 2xy. On the line y = 1/2 this becomes x³ − x. It vanishes at both 0 and 1.

![On the horizontal line at height one half, the readings at zero and one both vanish. At one half the reading is minus three eighths.](figures/twozeros.svg)

Subtract the readings at two points of equal height. Factor out the step length, just as we factored a difference of cubes on page 133.

> F(w, v) − F(u, v) = (w − u)(w² + wu + u² − 2v).

If both readings vanish, we can divide by w − u because the step actually moved. The second factor must be zero. Check it at u = 0, w = 1 and v = 1/2. We get 1 + 0 + 0 − 1 = 0.

### What survives as the step shrinks?

On our walk, u and w both approach A while v approaches B. In the second factor these replacements give

> 3A² − 2B.

The cubic has become a quadratic. Our example F illustrates the calculation. We need to make it work for the unknown polynomial P on page 148 and show why its new reading must vanish.

## The factor that remains

Take a single monomial with k copies of x and some copies of y. On a horizontal step every y stays equal to v. Focus on the x slots. For four of them the difference factors as follows.

> w⁴ − u⁴ = (w − u)(w³ + w²u + wu² + u³).

![Four products remain after removing the changed slot. When both letters become x, each product becomes x cubed.](figures/fourslots.svg)

There are four terms because there are four possible slots to change. Each term has three letters left. When w and u both become x, the sum becomes 4x³.

For k positive, the same reasoning gives k terms with k − 1 letters each. After setting both horizontal inputs equal to x, we get k copies of x^(k − 1). Restore the untouched y factors and the original coefficient. A term with no x disappears on subtraction.

### A rule you can use with a pencil

Multiply the coefficient by the exponent of x, then lower that exponent by one. Leave every y alone. Drop terms with no x. This operation is called formal partial differentiation with respect to x. We derived it by factoring a difference.

Write D for the polynomial produced by this rule from P. There are two things left to check. Does D vanish at our pair? Could D itself be the zero polynomial?

## Can we set the two inputs equal?

There is a trap here. We divided by w − u on page 149. If we set w = u before dividing, we would divide by zero.

Instead, first factor the difference as a polynomial.

> P(w, v) − P(u, v) = (w − u) H(w, u, v).

The expression H is a sum of products like the four on page 150. It has no division left in it. At every sufficiently late horizontal step H(w, u, v) is zero. At the point (A, A, B), the rule on page 150 gives H(A, A, B) = D(A, B).

### Use the estimate one more time

Give H its own fixed constant K by the recipe on page 147. Let h be the largest of |w − A|, |u − A| and |v − B|. Comparing the two readings gives

> |D(A, B)| ≤ Kh.

We can make h as small as we please by choosing a later horizontal step. Both ends approach the target. If K is zero the answer is immediate. Otherwise, if the left side were a positive number, we could choose h smaller than that number divided by K. Impossible.

Thus D(A, B) = 0. We never divided by the length of a step of size zero. The last comparison used only sums and products.

## The smallest relation gets smaller

Suppose P contains at least one term involving x. We have shown that D vanishes at (A, B). To finish, check what happens to the actual terms of P.

![Three different monomials each lose one x when differentiated in x. The term with no x disappears.](figures/dropdegree.svg)

Collect like terms before beginning. Two different terms containing x cannot merge under our rule. If the outputs had the same exponents, putting back the one lost x would give the same original exponents. And multiplying a nonzero rational coefficient by a positive integer cannot make it zero.

So D is nonzero. Each surviving term has lost one letter. Its total degree is at most d − 1. This contradicts the choice of P as a relation of smallest degree.

### What if P has no x?

Then P contains y, because it cannot be constant. Take the vertical steps instead. Interchange x and y in the last three pages. The same reasoning produces a nonzero relation of smaller degree again.

Both possibilities lead to a contradiction. We have proved that A and B are algebraically independent over the rationals.

That also proves each is transcendental. An equation for either number alone would already be an equation for the pair.

## The difference without its digits

We promised to show that A − B is transcendental. We know very little about what happens when we subtract the two long decimals. Borrowing could run across hundreds of places. Leave the digits alone.

Suppose a nonzero rational polynomial R vanishes at A − B. Form the two-variable polynomial

> Q(x, y) = R(x − y).

It has rational coefficients. Could collecting like terms make every coefficient zero? Set y equal to 0. The result is R(x), which is a nonzero polynomial. So Q must be nonzero too.

But Q(A, B) = R(A − B) = 0. This contradicts page 152. Therefore A − B is transcendental.

### Find the weights in the tensor square

Suppose, for example, the proposed equation were t² − 2 = 0. Substituting x − y gives x² − 2xy + y² − 2. In the order from page 118 the test is

![Coordinates 1, x, y, x squared, xy and y squared with weights minus 2, zero, zero, one, minus 2 and one.](figures/diffweights.svg)

Higher powers simply require more slots. Our proof ruled out all the resulting nonzero tests at once.

## A transformation we can undo

What survives if we replace the pair (A, B) by (A − B, B)? Call the new coordinates s and t.

> s = x − y,      t = y.

We can undo the change by writing x = s + t and y = t. Both directions use rational coefficients.

Imagine a nonzero polynomial F vanishing at (A − B, B). Substitution gives a relation F(x − y, y) at (A, B). That substituted polynomial cannot be identically zero. Substituting x = s + t and y = t would recover F(s, t).

Thus the whole new pair is algebraically independent.

### Compare our old measurements

Take the ordinary point (1, 1). The change sends it to (0, 1). Its squared length drops from 2 to 1. The map is a shear. It preserves area and can change length.

Now try (x, y) going to (x − y, 2x − 2y). The second output is twice the first, so there is always a rational relation between them. We lost the ability to recover both inputs.

Our opening question has acquired a new answer. A change of coordinates can preserve the absence of rational polynomial relations even while changing Euclidean length.

## What about π minus e?

The substitution on page 153 works for any algebraically independent pair. Apply it to the question that opened this chapter.

> If π and e are algebraically independent over the rationals, then π − e is transcendental.

Replace A and B on page 153 by π and e. Every step of that page works. The proof of the implication is complete.

### Where does the hypothesis come from?

For A and B we designed the approximations. Both errors became extremely small compared with the common denominator. We also had infinitely many exact horizontal and vertical steps. We have supplied neither ingredient for π and e.

Knowing that each number is transcendental would leave the original question open, just as it did for L and L + 1. Algebraic independence is a sufficient hypothesis here. A transcendental difference by itself would not prove it. Try the pair (2L, L).

### Research reading

[13] OpenAI, “Schanuel’s conjecture,” December 11, 2026 preprint. The authors state algebraic independence for a list that includes π and e. We record this as a manuscript claim. This chapter does not verify its proof.

Our constructed pair lets us study the consequence of independence with a proof we can check from the beginning. Everything through page 154 stands on its own.

## Workshop • change the walk

### 1   A relation that hides in plain sight

Both 2L and L are transcendental. Write a nonzero rational polynomial that catches the pair. Why is their difference nevertheless transcendental?

### 2   Practice the smaller test

Take P(x, y) = 4x³y² − 7xy + 9y⁴. Apply the pencil rule from page 150, first to x and then, starting again from P, to y. Which terms survive? What is the total degree of each result?

### 3   Does the order matter?

Give A two turns, then B one turn. Repeat forever, using exactly the same factorial positions as before. Does the proof still work? What if B gets only the very first turn and A gets every later one?

### 4   A change of coordinates

Try the pair (A + B, A − B). Recover A and B from the two outputs. Use your formulas to decide whether the outputs are algebraically independent. What did we already know about the first output?

### 5   A third hand

Deal the ones of L to three numbers in a repeating cycle. Which part of the proof needs a new idea? Give the argument a try before turning to page 159.

## Solutions • follow the terms

### 1   A difference can survive dependence

The polynomial x − 2y vanishes at (2L, L). Their difference is L, transcendental by page 136. To check that 2L is transcendental, suppose a nonzero polynomial R vanished there. Then R(2t) would vanish at L. Its leading coefficient is multiplied by a power of 2, so it is still nonzero.

This example works in the opposite direction from page 142. There the difference was rational. Here the difference is transcendental. Both pairs satisfy a linear relation.

### 2   One variable at a time

For x, the first term gives 12x²y². The second gives −7y. The last has no x and disappears. The result is

> 12x²y² − 7y.

For y, all three terms contribute. The result is

> 8x³y − 7x + 36y³.

Both answers have total degree four. The original polynomial had total degree five. The degree can fall by more than one when every highest-degree term disappears. For example, applying the x rule to y⁵ + x leaves just 1.

## Solutions • recover the inputs

### 3   Waiting longer for a turn

Two turns for A followed by one for B works. The denominator and total tail estimates are unchanged. We can still find horizontal steps as late as we please, and the same holds for vertical steps. Nothing in the proof required equal numbers of turns.

If B gets just the first turn, its value stays at 1/10. The polynomial 10y − 1 vanishes at the pair. The walk has no late vertical steps. Our proof would fail precisely when we needed to reduce a relation involving only y.

### 4   The sum and difference return

Write s = A + B and t = A − B. Adding and subtracting gives

> A = (s + t)/2,      B = (s − t)/2.

If a nonzero polynomial F vanished at the outputs, then F(x + y, x − y) would vanish at the inputs. The inverse formulas recover F, so the substituted polynomial is nonzero. This is impossible. The outputs are algebraically independent.

The first output is L itself. We have gone from one transcendental number to a pair of independent numbers with that same sum. The second output is the difference that started our investigation.

Compare the microphone calculation on page 19. Dividing the two outputs by √2 there kept the squared length unchanged. Here we can leave them unscaled and recover both inputs using rational weights.

## A third hand, and a limit to the trick

### 5   Three directions

Call the numbers A, B and G. At each cut all three coordinates have denominator q in common. Their errors add up to the tail of L. A term of degree at most d still uses at most d factors. So the denominator and distance bounds on pages 146–148 both survive.

Suppose a nonzero rational polynomial of smallest total degree vanishes at the triple. It must vanish at every sufficiently late cut. Choose a variable that actually occurs in it. Infinitely many steps change just that variable.

On those steps factor the difference of the readings. The untouched variables stay fixed during each step. The estimate on page 151 lets us replace the two moving inputs by their common limit and all the others by their own limits. The pencil rule gives a nonzero relation of smaller degree. Contradiction.

The three numbers are algebraically independent. The same reasoning works for any fixed finite number of hands, provided each gets infinitely many turns.

### A question to carry forward

We chose our numbers so the walk would move in exactly the directions we needed. What if someone else chooses the points?

Imagine writing one row of monomials for each point, as we did on page 120. Can the rank of that table tell us whether any polynomial of a given degree escapes detection?
