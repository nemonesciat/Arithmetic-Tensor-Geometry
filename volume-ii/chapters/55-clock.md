# Does the journey pay?

## Two clocks on the same table

Place 1,024 signed integers round each of two wheels. No score has magnitude above four hundred. We want every integer score of their cyclic product.

One operator will stay at home. The other may choose two primes. Both will hand back an ordinary list of signed integers.

![Both paths begin with two integer wheels and finish with one.](figures/race55.svg)

On the first clock a mark costs the same wherever we spend it. The second clock measures elapsed time. Before starting either clock we shall ask a question of the second operator.

Can you guarantee to bring back the right answer even if we put four hundred in every position?

## How much room is enough?

A single destination receives 1,024 products. Each can cost 160,000 in absolute value. The promise we can make on every output is

> |answer| ≤ 163,840,000.

The all-four-hundred experiment attains the bound at every lamp. Reverse every sign on one wheel and we attain the other extreme.

![The entire interval of outputs lies inside the centered reconstruction interval.](figures/cover55.svg)

Try the primes p = 12,289 and q = 40,961. Their product is 503,369,729. It exceeds the width of the promised interval.

Each room alone would be inadequate. Together they can distinguish all the allowed answers. Can both of them hear a wheel with so many lamps?

## Inspect the equipment

At p use 49. At q use 40. Square each nine times, reducing in its own room. The last row below should look familiar.

![Several successive squarings of the two proposed roots.](figures/roots55.svg)

The 512th power is minus one in each room. One more squaring gives one. Every proper divisor of 1,024 divides 512. Thus both prices make their first return at 1,024.

For a wheel of half the size, square each price once before starting. This skips every other visitor. Continue as far down as two positions.

The source checks the primes by trial division through their square roots. These primes and the roots and inverses for each permitted size are fixed parts of the recipes. We will charge for building the long tables of powers on every call.

## Give the home desk a fair start

At a destination j the operator at home pairs the score at i with the score at j - i, wrapping if necessary. There are n products and n - 1 additions. Start with the first product.

> Home = n(2n - 1).

![The home desk counts one row, then repeats it at every address.](figures/home55.svg)

The machine will of course have to locate those entries. Our first clock counts arithmetic on scores, including the conversions specified on [page 1104 (Chapter 53)](53-borrow.md). The time clock sees addressing too.

We have chosen a particular opponent, the direct sum of products. A faster integer method is welcome to beat either desk. Winning this race establishes no lower bound on all possible integer algorithms.

## Count one room

Write n = 2^k. Each of k levels contains n/2 meetings. Each meeting spends one multiplication and two additions or subtractions. Even multiplication by one pays.

We run two forward transforms and one backward transform.

### Result 55.1    Counting operations by level

> Meeting charges = 9nk/2.

![Every item in the single-room count.](figures/lane55.svg)

The table begins with one and the root. Generate n - 2 further powers by multiplication. Read the same table backwards, starting at exponent zero, for the inverse. Reduce the two input lists, multiply the reports in pairs and scale the inverse outputs.

One room has now spent 9nk/2 + 5n - 2. We still owe for the second room and a return ticket for each lamp.

## Bring back lamp zero

In one run the two readings at zero were 813 and 9085. Replace the forty on [page 1100 (Chapter 53)](53-borrow.md) by 5853. Check the ticket.

> 12,289 × 5853 = 40,961 × 1756 + 1.

The difference 8272 times 5853 leaves 114 at the second prime. Take 114 steps from 813, each of length 12,289. We arrive at 1,401,759.

![An example of an actual reconstruction in the measured run.](figures/stitch55.svg)

This is already in the centered interval. Our procedure nevertheless prepares the negative alternative. We are keeping the seven-mark rule on [page 1105 (Chapter 53)](53-borrow.md) for every lamp.

Double the single-room bill. Add 7n. The full price for this recipe is

> Away = 9nk + 17n - 4.

## The first clock stops

Try sixteen places. We spend 496 at home and 844 away. Double the size. Which bill has grown faster?

![Direct and two-room arithmetic counts for five wheel sizes.](figures/marks55.svg)

| Positions | Home | Away |
| --- | --- | --- |
| 16 | 496 | 844 |
| 32 | 2,016 | 1,980 |
| 64 | 8,128 | 4,540 |
| 128 | 32,640 | 10,236 |
| 1,024 | 2,096,128 | 109,564 |

At thirty-two the saving is just thirty-six marks. At 1,024 the two-room method buys the entire answer for 109,564 marks. The direct opponent spends 2,096,128.

At which doubling did the arithmetic turn in our favor? Divide both bills by n. At home every doubling adds 2n to the price per position. Away it adds nine plus 2/n.

Once we are ahead at thirty-two we stay ahead at every larger size on our equipment. Doubling beyond 1,024 would require another inspection of the roots and the promise.

## The second clock disagrees

The table gives milliseconds in one serial run of the two Python routines supplied with this chapter. Both rooms ran on the same thread. There was no benefit from parallel work.

![Median milliseconds, including both transformations of the inputs and signed reconstruction.](figures/time55.svg)

| Positions | Home (ms) | Away (ms) |
| --- | --- | --- |
| 16 | 0.035 | 0.118 |
| 32 | 0.125 | 0.256 |
| 64 | 0.470 | 0.558 |
| 128 | 1.826 | 1.269 |
| 256 | 7.218 | 2.776 |
| 512 | 30.063 | 5.853 |
| 1,024 | 121.298 | 12.179 |

At thirty-two the arithmetic marks chose the wrong winner. At sixty-four they were still wrong. By 128 the journey paid. On another machine, or with another implementation, the lead can change hands at a different size. At 1,024 it took about a tenth of the direct time.

How could a correct count give the wrong prediction? Every little meeting has to find its partner. The recursive routine builds lists, visits functions and takes remainders. The home desk has an especially simple walk through memory.

The marks told us how much arithmetic we arranged. They never promised that every mark would take the same time.

## Catch a counterfeit saving

Suppose we omit the second room. All the arithmetic in it disappears. So do the seven marks at every exit. Our time looks splendid.

Put a score of 123 at position zero on one wheel and 100 at zero on the other. Leave everything else dark. The right answer at zero is 12,300.

![Two different integer products produce the same reading at the first prime.](figures/fake55.svg)

The first room reports eleven. The same report would have come from multiplying a single eleven by a single one. Every other report on the resulting wheels agrees as well.

We can test the error without an expensive reference multiplication. Ask for the sum of the scores. The visitor charging one on [page 1115 (Chapter 54)](54-wheel.md) knows what it ought to be.

Would passing that one test settle the matter?

## A cheap test with a blind spot

Add one to a proposed answer at zero and subtract one at one. The total stays fixed. The answer is wrong.

Try a second visitor with price z. The false answer has gained 1 - z. Any choice other than one detects this particular error.

![A pair of changes invisible to the sum and visible to the next visitor.](figures/blind55.svg)

Could a more ingenious error escape every visitor in one room? Add that room's prime to one entry. Every visitor in that room agrees. Even the entire invertible transform cannot restore the missing integer.

The transform and the trip into a room lose different amounts of information. Within one room the transform has an inverse. To come home from the rooms we used the bound on page 1131.

## What the saving depended on

We did two things to the wheel. We changed the arithmetic so that a long cycle could be read in independent coordinates. Then we used a short way of making the change of coordinates.

Try to keep the first advantage while giving up the second. Read every visitor separately by an ordinary dot product. Even one full table of n readings now asks for n² products when every weight is charged. We have lost the race before multiplying a single pair of reports in the other room.

### A question about the table

For two lamps the change of coordinates was just a sum and a difference. If we let the two visitors move nearer and nearer together, their reports ought to grow more alike.

Can a pair of almost identical reports still tell us two independent things? What would happen to the price of retrieving the second one?

## Workshop    /    Audit the trip

### 1    An extra sign

For symmetric integer bounds from -B to B, explain why we ask that the product M of the moduli exceed 2B. What happens at equality for an even M?

### 2    The sixteen-place receipt

List every item of the two-room bill at sixteen positions. Count the two tables separately. Where do the last four marks saved in the formula come from?

### 3    A negative answer

The 512-place run returned 9184 and 25497 at position zero. Use the ticket on page 1135. Check that -1,244,294 has those readings and show why it is the unique allowed answer.

### 4    One new table

Suppose both power tables have been prepared and may be reused. How many marks disappear per subsequent product? Is that enough to reverse the decision at sixteen?

## Workshop    /    Try to beat the clock

### 5    A different tariff

Charge two marks for every operation inside a meeting while leaving every other charge alone. Compare thirty-two and sixty-four places. Where does the new bill first beat home among these sizes?

### 6    Another promise

Suppose every input has magnitude at most three. Can the first prime alone recover every answer at 1,024 positions by the centered rule? Try the second prime on its own.

### 7    A test that misses twice

At seventeen give an error wheel on eight places which fools both visitors with prices one and two. Use only the first three lamps. Can a nonzero error supported on the first two lamps do this?

### 8    The clock on your table

Run borrow.py in the source edition. Record the first sampled size at which the trip pays. Exchange the order of the two timings. What parts of your conclusion can be proved without running the program?

## Worked solutions    /    Audit the trip

### 1    An extra sign

A nonzero difference of candidates with the same reports must have magnitude at least M. The interval permits differences up to 2B. At equality both endpoints fit and have identical readings.

### 2    The sixteen-place receipt

In each room the power table costs fourteen. Input conversion costs 32, the meetings cost 288, the products cost sixteen and the last scaling costs sixteen. That is 366 per room. Add 112 to twice 366 to get 844. Each table began with two entries already given.

### 3    A negative answer

The first reading is 102 steps of 12,289 above the answer. The second is 31 steps of 40,961 above it. Thus the centered construction gives that negative integer. The entire allowed interval has width 163,840,000 at this size, below the common period.

### 4    One new table

Save 2(n - 2) per later product. At sixteen the price drops to 816. Home still wins at 496.

## Worked solutions    /    Try to beat the clock

### 5    A different tariff

Add another 9nk to the total. At thirty-two the price becomes 3420 against 2016. At sixty-four the price becomes 7996 against 8128. The second of these sizes wins.

### 6    Another promise

The magnitude bound is 9216. We need a period greater than 18,432. The first prime fails this test. The second passes and supplies a root of the required order.

### 7    A test that misses twice

Take the coefficients of (X - 1)(X - 2) in ascending order. They are 2, -3, 1. The first two lamps alone give at most a linear polynomial. Two different roots force that polynomial to vanish identically.

### 8    The clock on your table

In the recorded run the first winning sample was 128. The script already alternates which method goes first. Reverse the initial order to make a second trial. The arithmetic counts and the identity of the two integer answers follow without timing. No particular elapsed time follows from the proof.

## The terms of the race

We did save time, even with two rooms. We had to wait longer than our arithmetic suggested.

### Notes and sources    /    Derived here

The table on page 1137 records a local run of borrow.py using 64-bit Python 3.12.16. For each n the program generated two lists with seed 52000 + n and uniform integer entries from -400 through 400. It checked the full answers before timing and after each trial. The table reports medians of eleven warm calls per method.

The timed calls include the power tables, input reductions, transforms, output assembly and signed recovery. They exclude generating data, choosing the fixed parameters, program startup and checking the answers. Timings are specific to the implementations and machine. Compare the counts on pages 1133-1136 with the actual routines.

We owe the visitor at the end of Chapter 52 a return trip. Put the two prices on the ordinary real line. Start moving them together.
