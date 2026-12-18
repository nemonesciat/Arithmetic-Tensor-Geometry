# Can eight lamps pay the bill?

## The same three inspectors

A sealed box has three switches, each with settings 1 and 2. Inside are eight integer scores. We can ask for their total squared length S.

Three more windows show the remainders of the discriminant at three, five and seven. All three windows show zero.

![Three dark remainder windows and a separate meter for total squared length.](figures/windows51.svg)

The maker claims the tensor cannot be squeezed to zero by real determinant-one moves. We can tell the maker is wrong if the length meter reads zero. How high can the reading go before we have to open the box?

Try twenty. Then try twenty-one.

## What the windows measure

Freeze the third switch. The two settings give square boards U and V. Mix them in proportions x and y. Record the area with its sign.

> det(xU + yV) = Ax² + Bxy + Cy².

The reading behind all three windows is

> Δ = B² - 4AC.

![A pencil of two diagonal boards with determinant xy.](figures/pencil51.svg)

For unit lamps at 111 and 222 we get xy. The discriminant is one. A single lamp would give the zero polynomial.

The exact result from Chapter 35 for this format is

> cap(T) = 2√|Δ|.

Remember that capacity already measures squared length. If the maker is right, Δ is a nonzero integer. It is the same integer at all three windows.

## The first price we cannot rule out

The absolute reading is at least 105. The real price is therefore at least twice the square root of 105.

![The numbers four hundred, four hundred twenty and four hundred forty-one compared on one scale.](figures/cost51.svg)

At twenty the square of our budget is only four hundred. At twenty-one it is 441. We have passed 420. The real estimate has let us through.

Suppose S = 21. Since 4|Δ| ≤ 441, the only choices are 105 and -105. But a discriminant leaves zero or one modulo four. The negative choice leaves three.

We know the precise reading without seeing any of the eight scores. Now let us see what we can learn about their arrangement.

## Take one switch away

Separate the lamps into the two slices of any switch. Let their squared lengths be m and n. Multiply the first slice by r and the second by 1/r.

> S(r) = r²m + n/r².

Neither slice can be empty. Otherwise we could squeeze the occupied slice as far as we pleased. Choose r so that the two new contributions agree. Each will be √(mn).

![The two contributions meet when the fourth power of the multiplier is n divided by m.](figures/equal51.svg)

We obtained this board by a permitted move. Its squared length cannot be below capacity. Consequently

> mn ≥ 105.

We did not have to rewrite the discriminant with a new choice of slices. We used the freedom to touch any one switch while the other two stood still.

## A narrow passage through the cube

Two whole numbers add to 21. Their product is at least 105. Try the pairs in order, beginning in the middle.

![The products for splits from ten and eleven down to seven and fourteen.](figures/split51.svg)

| One face | Opposite face | Product |
| --- | --- | --- |
| 10 | 11 | 110 |
| 9 | 12 | 108 |
| 8 | 13 | 104 |
| 7 | 14 | 98 |

Only 10 with 11 and 9 with 12 can pass. Moving another unit from the smaller to the larger only lowers the product.

Take the cube in your hands. Turn it any way that brings a pair of opposite faces to the top and bottom. Each face carries between nine and twelve units of squared light.

In particular a score of four, of either sign, would break the rule by itself. The absolute scores left to us are zero, one, two and three.

## How many odd lamps?

An odd lamp contributes one modulo four to S. An even lamp contributes zero. Twenty-one leaves one. We have either one odd lamp or five.

Look back at the middle coefficient B. Write the rows of U as (a, b), (c, d) and those of V as (e, f), (g, h).

> B = ah + de - bg - cf.

![Four pairs of opposite addresses, each contributing once to the middle coefficient.](figures/pairs51.svg)

### Result 51.1    Parity of the mixed coefficient

Every product joins opposite corners of the cube. Since Δ is odd, B is odd. At least one opposite pair must be odd at both ends. A solitary odd lamp will never do.

Five odd lamps remain. What can their magnitudes be?

## Spend the remaining sixteen

Put one unit of squared light under each odd lamp. Sixteen units remain. Raising an odd magnitude from one to three costs eight. Raising an even magnitude from zero to two costs four.

There are only three even lamps available. They cannot take all sixteen. At least one odd lamp must grow.

![The only two distributions of absolute scores before checking the face sums.](figures/lists51.svg)

| Threes | Twos | Ones | Zeros | Cost |
| --- | --- | --- | --- | --- |
| 1 | 2 | 4 | 1 | 21 |
| 2 | 0 | 3 | 3 | 21 |

Try the first possibility. A three and a two on the same face would contribute thirteen. So the three cannot share a face with either two.

How many corners of a cube share no face at all with a given corner?

## Where the threes must go

Any corner other than the opposite one agrees with our corner in at least one digit. That digit names a common face. Both twos would have to occupy the same opposite corner. The first list fails.

In the second list the threes must themselves be opposite. Put them at 111 and 222 by naming the settings afresh.

![The six remaining places fall into three opposite pairs.](figures/remaining51.svg)

The relabelling may exchange two rows, two columns or the two boards. The first two exchanges negate the determinant polynomial. The third exchanges x and y. All leave Δ unchanged.

The threes already supply one odd product in B. If two of the three unit lamps face one another, they supply exactly one more. That would make B even.

Thus we must choose one member of each remaining pair.

## A calculation with the lights off

Write the threes with either sign as a and h. From each of (b, g), (c, f) and (d, e) one score is zero and the other is a signed unit.

> B = ah,      B² = 81.

We need 105. The missing twenty-four would have to come from -4AC. Could the product AC be minus six?

![The two slice determinants before and after removing products with opposite factors.](figures/expand51.svg)

Expand (ad - bc)(eh - fg). The first term adeh contains de. In the last term bcfg we can pair b with g and c with f. Both products vanish.

> AC = -adfg - bceh.

Each surviving candidate uses all three unit lamps and one three. The candidates require opposite choices, so at most one can contribute. We have zero or a signed three. Six is out of reach.

## A box we can open

The maker cannot be right at twenty-one. We have spent several pages proving an impossibility. Let us use the failure to design a box.

If B were three, its square would pay nine. We would still owe ninety-six. We need two slice determinants whose product is minus twenty-four. Try six and minus four.

![The diagonal board with entries three and two and the second board with off-diagonal twos and a spare unit.](figures/winner51.svg)

The diagonal board costs thirteen. The two off-diagonal twos cost eight. A single unit in the bottom right of the second board supplies the middle coefficient without changing either determinant.

> det(xU + yV) = 6x² + 3xy - 4y².

Nine plus ninety-six is 105. The total bill is twenty-two. All three windows are dark and the tensor survives.

## The extra lamp

Erase that last unit. The price drops to twenty-one. The discriminant drops to 96. The windows at five and seven light up.

Now let the erased lamp have score t. Leave all the rest alone.

> S = 21 + t²,      Δ = 96 + 9t².

![The last lamp at zero, one and two, with total cost and all three remainder readings.](figures/dial51.svg)

The cost and the discriminant have changed in the same proportion of increments, nine to one. Why a square in both places? In S we put it there. In Δ the new score entered the coefficient of xy and missed the other two coefficients altogether.

Try putting the spare lamp at the top left instead. The increase in the bill is identical. Will the windows agree?

## Which price belongs to the tensor?

At the top left the new contribution to the middle coefficient comes from the two in the bottom right of U. We get 96 + 4t². At t = 1 this is one hundred.

Take the successful bottom-right board again. It costs twenty-two. Its capacity is strictly between twenty and twenty-one.

![Real lower limit, first whole budget and first successful integer box.](figures/levels51.svg)

Can we spend less than twenty-two by an integer determinant-one change? The discriminant stays 105 and the new entries would still be integers. We have just proved that no such board exists.

Can we spend less by a real change? The slice costs are thirteen and nine. Equalizing them gives twice the square root of 117. Its square is 468, below 484.

The very same switch has a saving visible to one operator and unavailable to the other.

## A second look at the foot

Read the two slices as rows of four. Their dot product is two. Add t times the second to the first. The bill becomes

> 22 + 4t + 9t².

The best step is -2/9. It saves 4/9. Every nonzero integer step makes the bill worse.

![A quadratic graph with the foot between the two whole steps.](figures/foot51.svg)

This one line explains why a real operator can save something. By itself it cannot say what every integer operator will fail to do. We needed all three faces, the parity of the opposite products and the discriminant to rule out a detour.

We began by asking why the pin stopped. Here the pin has told us exactly how to improve a tensor. We have had to work rather harder to show that the improvement is forbidden.

## Put the windows on another box

Choose a homogeneous integer invariant F of degree d. Suppose every board X in its format satisfies

> |F(X)| ≤ C ‖X‖^d

with C positive. Put a nonzero reading behind the windows. If distinct primes dividing it have product Q, then every allowed real image X of that integer board satisfies

> Q ≤ |F(X)| ≤ C ‖X‖^d.

![Degree two and degree four put different powers of the same prime product under the squared length.](figures/degrees51.svg)

Raise Q/C to the power 2/d to get a lower bound on squared length. For the determinant we used C = 1/2. For the discriminant we used C = 1/4.

Before installing the windows, check the instrument on [page 955 (Chapter 45)](45-instrument.md). A prime dividing every coefficient may be reporting a fact about the maker of the meter.

## Workshop    /    Without opening the box

### 1    One face too bright

A board has S = 21 and a face of weight thirteen. Use a single stretch to show that its absolute discriminant is at most 104. Can the bound be inferred without knowing any signs?

### 2    All eight choices

Keep the threes opposite with positive signs and use three positive unit lamps, one from each remaining pair. Among the eight placements, how many give discriminant 93? What do the others give?

### 3    Change one sign

In the winning box negate the spare lamp. Then restore it and negate one of the off-diagonal twos instead. Compute the discriminants. What did the length meter see?

### 4    An entire dial

For integer t on page 1064 find exactly when all three windows are dark. Which of these values give the lowest price in that family?

## Workshop    /    A window of your own

### 5    A cheaper real move

For the winning box use the best shear from page 1066 and then equalize the resulting slices. Compare the result with using the stretch alone. Does it attain the capacity?

### 6    The other way round

Take two unit lamps at opposite corners. Produce an integer tensor with the same discriminant and arbitrarily large squared length. Explain why a large bill alone tells us little about the invariant.

### 7    A meter that carries its own prime

Replace Δ by 5Δ. What changes in the constant C and the window at five? If Δ is divisible by three and seven, how much can the three windows certify for the new nonzero reading?

### 8    A first investigation

Replace the three primes by a single odd prime p. Give a finite search, with a proved stopping rule, for the cheapest integer box with nonzero discriminant divisible by p. Carry it out by hand for p = 3. Decide whether the real lower bound rounded up is attained.

## Worked solutions    /    Without opening the box

### 1    One face too bright

The opposite face weighs eight. The equalized price is twice the square root of 104. Square it and use the bound on page 1056. No sign information was used.

### 2    All eight choices

The triple d, f, g gives adfg = 3. The triple b, c, e gives bceh = 3. In either case AC = -3, giving 93. In each other placement both products vanish, leaving 81. Each triple uses exactly one member of each pair.

### 3    Change one sign

Negating the spare lamp reverses B, leaving 105. Negating an off-diagonal two changes C from -4 to 4. The reading is now 9 - 96 = -87. The squared length stays twenty-two throughout.

### 4    An entire dial

Three always divides the reading. Divide by three. We need 32 + 3t² divisible by 35. Equivalently t² is one modulo both five and seven. At each prime choose either sign independently. The four residues modulo 35 are 1, 6, 29 and 34. The cheapest choices are 1 and -1.

## Worked solutions    /    A window of your own

### 5    A cheaper real move

The new first slice costs 13 - 4/9 = 113/9. The second still costs nine. The equalized price is 2√113, less than 2√117 but above 2√105. One switch still leaves work for the others.

### 6    The other way round

Add m times the second slice to the first. The two initial slices are perpendicular unit rows. The cost becomes 2 + m². The determinant polynomial becomes x(mx + y), with discriminant one at every integer m.

### 7    A meter that carries its own prime

The constant becomes 5/4. Five always gives zero. From the three windows we obtain a squared length of at least 2√21, since 105 divided by 5/4 gives 84. We gain nothing over testing the primitive reading at three and seven.

### 8    A first investigation

Use opposite lamps with scores one and p. Their discriminant is p² and their bill is 1 + p². Enumerate all eight integer entries of magnitude at most the square root of that bill, discarding larger totals. Keep the smallest successful total. For three we can leave the search to the two boards on the next page.

## Worked solutions    /    The last window

### 8    The prime three

Twice the square root of three rounds up to four. With a budget of exactly four we can light one lamp of magnitude two or four lamps of magnitude one. A solitary lamp fails.

The only possible nonzero multiple of three within our bound that can be a discriminant is -3. We need an odd number of fully lit opposite pairs. With four lamps there must be exactly one. Name its ends a and h as on page 1059.

Now B² is one. Can AC supply the missing unit? Expand as on page 1062. A second opposite pair is forbidden and neither triple can be lit with only two spare lamps. Thus AC is zero.

![The identity beside a board with rows zero, minus one and one, one.](figures/three51.svg)

At five take the two boards shown. Their pencil has determinant x² + xy + y². Its discriminant is -3. Again we had to go one unit past the first whole budget.

## A hundred and twenty-eight winners

Our proof found the price. Out of curiosity let us count the boxes at that price. Keep every sign and every address. A small exhaustive calculation gives a surprisingly round number.

![The complete count at the three final budgets, with the earlier budgets excluded by the bound.](figures/count51.svg)

Here is the entire search. Give the first lamp each integer score whose square fits the budget. Subtract its square. Give the next lamp each integer score that fits what remains. Continue until all eight have scores. Leave any unspent units on the table.

For a shortcut make a list of the possible four-entry slices with their costs. Match each U with every V that fits the remaining allowance. Read A and C from their determinants. Read B by subtracting A and C from the determinant of U + V.

Keep a box when the discriminant is nonzero and divisible by 105. Up to and including twenty-two the search visits 1,025,649 boxes, the empty one included.

Before trying to explain the count, put a finger on the three in our winning box. How many places could we move it to just by exchanging settings?

## Have we seen them all before?

Eight. Once the three is placed, the one sits opposite. The three twos are each two digit changes from the three. How much freedom have we left in the signs?

Return the three to a. The nonzero entries are a, d, f, g and h. This time their magnitudes are 3, 2, 2, 2 and 1. Our calculation on page 1062 now gives

> Δ = (ah)² + 4adfg.

The product adfg must be positive. Choose the signs of a, d and f freely. The sign of g is forced. Choose either sign for h. We have sixteen choices, hence 128 boxes. Completeness here uses the finite count in closing_checks.py. It rules out every other pattern.

Can we actually get from one to another? Negate the whole array if necessary to set a. Negating the second slice of the first switch flips d and g among the twos. The third switch flips f and g. Set d and f in that order. The sign of g takes care of itself.

Finally negate the second slice at all three switches. Each two changes sign twice. Only h changes sign an odd number of times.

These are symmetries of the counting problem. A single exchange can have determinant minus one. We have not classified the boxes under determinant-one moves alone.

## What the hinge allowed

Lay the first square of Volume I beside the last box. When we pushed the frame we could lower the area without changing a single side. We learned to ask what a measurement might miss.

This time we had an area hidden inside a polynomial. We kept the discriminant fixed and tried to change the lengths. On page 1066 we even found the precise fraction of a step that would pay us for moving.

![One line of possible motions. A real step can reach the foot. The nearest whole step stays home.](figures/last51.svg)

### Notes and sources    /    Project argument, unrefereed

The real bound and capacity formula come from [pages 689 (Chapter 32)](32-polynomials.md) and 748-750. The minimum on page 1063 has a proof by hand. The conclusion that the list on page 1074 is complete uses the finite count in closing_checks.py in the source edition. How large can the extra bill grow if we change the primes?

Leave the hinges loose, we said at the end of Volume I.

We have spent a second volume finding out what it means to be allowed to move.
