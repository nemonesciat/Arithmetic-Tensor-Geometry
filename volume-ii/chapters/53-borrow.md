# Can we borrow a geometry?

## An offer from two rooms

The operator at seventeen offers to multiply two pairs of numbers for us. Two products will do it. So says the operator at ninety-seven.

Our own desk needs three. Shall we accept the offer?

![Two operators each ask for two products. The integer desk asks for three.](figures/desks53.svg)

There are two difficulties. If we send the work to both rooms we shall be paying for four products. If we send it to just one room we may not recognize the answer when it comes back.

Leave the meeting of roots on [page 1097 (Chapter 52)](52-hypotenuse.md) for a little while. We have a chance to find out what the separation of two roots is worth.

## A perfectly correct wrong answer

Send the pairs (19, 18) and (-16, 17). Ask for the ordinary integer answers to our two familiar questions.

> s = xa - yb,      t = xb + ya.

The first room returns (2, 1). Check the calculation without ever multiplying nineteen by sixteen. At seventeen the inputs were (2, 1) and (1, 0).

![A few integer representatives giving the same first reading at seventeen.](figures/same53.svg)

The second room returns (69, 35). Both operators insist on having sent us the very same answer.

Start with the second coordinate. Thirty-five leaves one at seventeen. That works. Now try sixty-nine in the first coordinate. It too leaves one.

How far along the row of numbers beginning at two will we have to walk?

## How far is one step?

We must keep the reading at seventeen fixed. Write the first answer as 2 + 17k. At ninety-seven we want

> 17k = 69 - 2 = 67.

A step of seventeen looks rather large. Forty such steps amount to 680. That is seven complete circuits of ninety-seven with one step to spare.

![Seven circuits and a single step.](figures/inverse53.svg)

Multiply both sides by forty. We obtain k = 2680 modulo ninety-seven. Remove twenty-seven circuits and we have 61. Our first answer is therefore

> 2 + 17 × 61 = 1039.

Now do the integer multiplication. Nineteen times minus sixteen gives minus 304. Subtract 306. We get minus 610.

We appear to have made an error of 1649. Factor it.

## A whole turn of both dials

Seventeen times ninety-seven is 1649. Subtract that much and neither operator can tell. Could a smaller positive change escape both?

Any such change would be 17k. At ninety-seven multiply by forty again. The reading of k must be zero. We need at least ninety-seven steps of seventeen.

![Three answers separated by the product of the two moduli.](figures/period53.svg)

We have proved two things. The walk always finds a common answer because the multiplier forty works for any difference of readings. All common answers are separated by whole multiples of 1649.

This is the Chinese remainder theorem for our two rooms. It tells us exactly what we have recovered. Who is going to tell us how many turns to undo?

## A promise made before we start

Suppose each of the four input entries has absolute value at most twenty. Then each product has magnitude at most four hundred. Neither output can have magnitude above eight hundred.

![The guaranteed interval fits between two copies of the same reading.](figures/interval53.svg)

Two numbers in that interval differ by at most sixteen hundred. A nonzero multiple of 1649 will not fit. So we have just one possible answer in the interval.

The first answer, 1039, was outside. Subtract 1649 and we land at -610. The other answer, 35, is already home.

Notice when we made the promise. We could choose the rooms before anyone supplied the four numbers. A bound obtained by doing the expensive multiplication first would have been a curious economy.

## What did the operators buy?

At seventeen a square root of minus one is four. At ninety-seven take twenty-two. Its square is 484, one short of five times ninety-seven.

### Result 53.1    Two products after a change of coordinates

Let m be the root in either room. We need the two products

> P = (x + my)(a + mb),

> R = (x - my)(a - mb).

![The fixed multipliers for recovering both coordinates in each room.](figures/keys53.svg)

Their sum is 2s. Their difference is 2mt. The two operators have each chosen a pair of directions along which a four-entry calculation separates into two independent products.

On [page 1088 (Chapter 52)](52-hypotenuse.md) we were counting the multiplications between the two inputs. If we mean to buy time, we had better count the work of finding those directions in the data as well.

## The first invoice

Give one mark to an addition, a subtraction or a multiplication. In a room the mark includes reducing the result. Charge one for reducing an input, one for a comparison and one for selecting between two prepared numbers. Fixed constants are printed on the equipment.

Compute my and mb once apiece. Use them twice. Form all four sums and differences. Buy P and R. Add and subtract. Apply the two fixed recovery multipliers.

![The cost inside each room is twelve marks.](figures/inside53.svg)

We have spent twelve marks in each room. Eight more put the four inputs into the two rooms. Thirty-two already, and we have yet to come home.

Our mark is a counting convention. We shall put a clock beside it in Chapter 55. We have charged no marks for moving data or finding an address.

## The fare home

Let a and b now stand for the two ordinary nonnegative remainders of one output, in the order seventeen, ninety-seven.

Subtract a from b in the second room. Multiply by forty there. Bring the least nonnegative answer k home. Form a + 17k in ordinary arithmetic. Call it z.

![Seven marks to reconstruct one signed coefficient.](figures/home53.svg)

Prepare z - 1649. Compare z with 824. If z is larger, select the prepared difference. Otherwise keep z. This puts the answer between -824 and 824.

We spent seven marks on each of two outputs. The whole journey cost forty-six. At home the recipe on [page 1085 (Chapter 52)](52-hypotenuse.md) needs two input sums, three products and three subtractions. Eight marks.

It was a poor bargain. Which charges did we pay more often than we needed to?

## Keep the running total away

Suppose the caller wants the sum of a hundred pair products. Each input entry now has magnitude at most two. How much can the final coordinates cost in absolute value?

Each contribution is bounded by eight. The old promise of eight hundred still covers us.

![A hundred contributions in each room feed one final reconstruction.](figures/stay53.svg)

Add inside the two rooms. Pay for the trip home only once. Every addition preserves the correct remainder. Even an intermediate sum outside our chosen interval would be harmless if the final answer came with a valid bound.

We have saved ninety-nine return fares. We are still buying four variable products for every three at home. Delaying reconstruction has cured only one of the two difficulties.

## A warning about dividing

Take the integer 34 into the room at seventeen. It becomes zero. Divide the original number by seventeen and the correct answer is two.

Try the same instruction on a starting number of 51.

![Identical inputs at seventeen require distinct answers after exact integer division.](figures/divide53.svg)

No rule on the single residue zero can return both two and three. Division by a fixed number that has an inverse in the room is quite different. We used that liberty on page 1103.

Suppose instead we kept the reading modulo 289. Two possible dividends with the same reading now differ by a multiple of 289. After exact division by seventeen the quotients differ by a multiple of seventeen.

We have recovered the missing instruction by paying for one more digit. Arithmetic has its own way of charging for a change of scale.

## Put the pairs on a wheel

Take eight lamps numbered zero through seven. Light lamp seven on one wheel and lamp two on another. Give each score one. Put a single light at the sum of the addresses, counting round the wheel.

![Seven steps followed by two end at one on an eight-place wheel.](figures/wheel53.svg)

Now give all the lamps scores. Every pair contributes the product of its two scores to the lamp at the sum of its addresses. How many products will collect at any given lamp?

For every choice of the first address there is exactly one partner. Eight products per lamp. Sixty-four altogether.

At home we have a new problem. In a room that can separate the eight lamps we might buy just eight products. We could even visit two rooms and have products to spare. How expensive will it be to separate the lamps?

## Workshop    /    A return ticket

### 1    Before leaving

Verify the second room's readings on page 1099 by reducing the two integer outputs. Find the next smaller and next larger integer with the same two readings as 35.

### 2    A narrow escape

Find the largest integer H for which the interval from -H to H is distinguished by the two rooms. Exhibit an ambiguity when H increases by one.

### 3    A different ticket

Use five and thirteen. Recover a signed answer of magnitude at most thirty from the readings four and seven. Find a fixed multiplier that turns steps of five into steps of one at thirteen.

### 4    Counting at home

For the hundred products on page 1106 count the marks in both methods. Start each sum with its first term. Do we ever need the exact individual integer products?

## Workshop    /    What was lost?

### 5    A half step

An integer is known to be even. Its remainder at seventeen is nine. Find the remainder of its half there. How many possible remainders can the half have at two if all we know is that the original number was even?

### 6    Redundant rooms

Two operators work modulo six and ten. Can they return one and two for the same integer? How far apart are consecutive common answers when their readings are compatible?

### 7    A smaller promise

The inputs to a single product have coordinates of magnitude at most twenty. Suppose we also know each pair has Euclidean length at most twenty. Obtain a smaller uniform bound for both outputs.

### 8    A spin backwards

Turn one of the two input wheels of page 1108 three places forward and the other three places back. Predict the output. What happens if we turn both forward by three?

## Worked solutions    /    A return ticket

### 1    Before leaving

Add seven times 97 to -610 to get 69. The other coordinate is already 35. On its two sides lie 35 - 1649 = -1614 and 35 + 1649 = 1684.

### 2    A narrow escape

Take H = 824. The largest possible difference is 1648. At the next size, -825 and 824 coexist. Their difference is 1649.

### 3    A different ticket

Eight times five leaves one at thirteen. Start with four and add five times k. We need k equal to eight times three at thirteen. Take eleven. The answer 59 becomes -6 on subtracting 65. Check that -6 leaves four and seven.

### 4    Counting at home

At home spend 800 marks on the products and twice 99 on the additions. Total 998. Away spend 3200 on entry and calculation, four times 99 on additions and fourteen on the way home. Total 3610. Both procedures may accumulate immediately. The modular procedure never produces the individual integer answers.

## Worked solutions    /    What was lost?

### 5    A half step

The inverse of two is nine. Nine times nine leaves thirteen at seventeen. At two either answer is possible. Two and four both started even.

### 6    Redundant rooms

Parity disagrees, so the reported pair is impossible. A common period must be divisible by both six and ten. Their least common multiple is thirty. Adding thirty preserves both readings.

### 7    A smaller promise

Expand the squares. The two mixed terms cancel and give s² + t² = (x² + y²)(a² + b²). The output has length at most four hundred. Each coordinate separately satisfies the same bound. The input pairs (20, 0) and (20, 0) attain it for s.

### 8    A spin backwards

Adding three to one address and subtracting it from the other keeps every destination. Two forward turns add six to every destination. All the products follow their old companions to the new lamp.

## How much must come back?

In problem 7 we used the ordinary ruler to reduce the number of arithmetic readings we might need. The same cancellation that allowed us to split a product in the rooms helped us decide how many rooms to rent.

### Notes and sources    /    Derived here

For the multiplication tensor return to [pages 1083-1088 (Chapter 52)](52-hypotenuse.md). The reconstruction on pages 1100-1102 proves the case of the Chinese remainder theorem used here. All costs refer to the stated arithmetic instructions. The count assumes serial execution. The rooms may work independently.

Let a visitor to the wheel report just one number. Require the number for the output wheel to be the product of the reports for the two input wheels. What must a visitor charge for a single light at position one?
