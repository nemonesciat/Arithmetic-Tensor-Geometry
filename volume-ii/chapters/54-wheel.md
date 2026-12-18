# Who can read a wheel?

## The visitor names a price

Set out the eight lamps. Our visitor writes down a weight for each position. To read a wheel, multiply every score by its weight and add.

We insist on a weight of one at position zero. We also insist that multiplying two wheels by the rule on [page 1108 (Chapter 53)](53-borrow.md) must multiply their readings.

![The first six weights are forced once the visitor writes w under lamp one.](figures/ticket54.svg)

Write w beneath position one. Two single lights at one give a light at two. Its weight must be w². Another step forces w³. Continue until the eighth step puts us back at zero.

> w⁸ = 1.

For the first time the wheel has spoken back. The visitor may name a price, provided eight steps bring it home.

## Does every such price work?

Give a light at address i score a and one at address j score b. Their contribution goes to address i + j, less eight if necessary. Its reading is

> ab w^(i+j).

Removing eight steps makes no difference because w⁸ is one. The displayed term is exactly the product of the two separate readings.

![A pair crossing the join gives the same weight before and after wrapping.](figures/wrap54.svg)

Expand the product of the two full reports. Each pair occurs once. Collecting the terms by destination proves our rule for arbitrary scores. The operation on the wheels is called cyclic convolution.

The choice w = 1 always works. That visitor adds all the lamps. Exchange two scores and the visitor will never know. How many different visitors can we find?

## The room at seventeen

Try two. Its fourth power is sixteen, which is minus one here. Four more steps bring us to one.

![The eight powers of two in cyclic order modulo seventeen.](figures/roots54.svg)

No two of these positions agree. A repeat would make the first return occur at a proper divisor of eight, hence by step four. A number whose first return is at eight is called a primitive eighth root of unity.

Each of the eight powers is itself an eighth root. We have eight different visitors. Let visitor k use the kth power of two.

A single light at position three receives from visitor two the weight 4³. Visitor three gives a light at position two the weight 8². Both leave thirteen. The position and the visitor can exchange jobs.

## A row of waves

Write down the successive weights for each visitor. Beneath the table place a sheet of paper. Move it up until you can see just the first four columns.

![All eight rows of weights. The second half repeats or negates the first.](figures/waves54.svg)

How would you complete the rows without multiplying again?

Four steps multiply a row by the fourth power of its visitor's price. This is plus one for an even visitor and minus one for an odd visitor.

In Volume I we watched waves cancel over a long interval. Here a complete turn fits on the table. Which rows add to zero? Try the row that alternates between one and minus one. Then try a row that never repeats before the end.

## Collect a whole turn

Let z be any eighth root. Write H for the sum of the eight powers beginning with one. Slide every term along by one place.

> zH = z + z² + ... + z⁷ + 1 = H.

### Result 54.1    Orthogonality over a complete turn

If z differs from one, we may cancel z - 1 in (z - 1)H = 0. Thus H is zero. For z = 1 we get eight.

![One complete row and the same row shifted by a place have the same sum.](figures/cancel54.svg)

We needed no picture of arrows going round a circle. A shift preserved the list and multiplied its sum. Unless the multiplier was one, zero was the only sum that could do both jobs.

How could we arrange for just one of the lamps to escape this cancellation?

## Call one address by name

Ask for lamp three. Visitor k has given that lamp the weight 2^(3k). Multiply the visitor's entire report by the reciprocal of that weight. Add the eight corrected reports.

![One column becomes constant. The other columns each sum to zero.](figures/call54.svg)

Lamp three now contributes its score eight times. Lamp j contributes its score times a sum of powers of 2^(j-3). Unless j is three this is a complete turn with multiplier different from one.

Divide by eight. At seventeen this means multiply by fifteen. We have recovered a single lamp while hearing from every lamp in every report.

To recover all eight, run the same table with two replaced by its reciprocal and divide the results by eight. The symmetry on page 1116 tells us why this exchanges the roles correctly.

## An entire multiplication

Give the first wheel scores (1, 2, 0, 0, 0, 0, 0, -1). Give the second (2, -1, 1, 0, 0, 0, 0, 0).

![The two sets of eight reports and their eight products at seventeen.](figures/bill54.svg)

| Visitor | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| First | 2 | 13 | 13 | 2 | 0 | 6 | 6 | 0 |
| Second | 2 | 4 | 14 | 7 | 4 | 8 | 5 | 6 |
| Product | 4 | 1 | 12 | 14 | 0 | 14 | 13 | 0 |

Recover lamp zero first. The products add to 58. Why multiply by fifteen? Eight times fifteen leaves one at seventeen. So we divide out the eight visitors in a single step.

> 58 × 15 = 870 = 51 × 17 + 3.

Check it on the wheels. The two lights at zero contribute two. The minus one at seven meets the minus one at one and contributes the missing unit.

The whole result at seventeen is (3, 2, 16, 2, 0, 0, 0, 15). A hand calculation gives -1 and -2 at the two places with large remainders. We cannot infer those signs from the remainders alone.

## Eight products, and an awkward question

Each report is a linear form in one input. We multiply corresponding reports, then distribute each product to the output lamps using fixed weights. This is a tensor recipe with eight products.

Could seven products work? Put a unit light at zero on the first wheel. The second wheel comes through unchanged.

![Eight independent replies to one fixed input must fit into the span of the output columns.](figures/replies54.svg)

Seven payments would leave every reply in the span of seven fixed columns. The eight single lights are independent. Thus the rank at seventeen is exactly eight.

Collecting eight reports in the obvious way takes eight sums of eight terms. We have to do it twice and then use the table backwards. We could easily spend more than we saved. Have we learned enough about the table to avoid reading it all?

## Seat the even lamps together

Give the first four chairs to lamps 0, 2, 4, 6 and the next four to lamps 1, 3, 5, 7. Write z for a visitor's price.

The even lamps see successive powers of z². The odd lamps see the same powers, each multiplied by z. Call the two shorter reports E and O before that last multiplication.

![Visitors z and minus z share the two smaller readings.](figures/fork54.svg)

The full report is E + zO. The visitor four places farther round uses -z. That visitor needs E - zO.

Compute the product zO just once. Two reports now cost one multiplication, one addition and one subtraction after the shorter reports have arrived.

Where have we met that pair of instructions before?

## The mixer in company again

It is the machine on [page 1000 (Chapter 48)](48-square.md). There we asked what a simultaneous round of sums and differences could tell us about a norm. Here a multiplication has prepared the second input.

![Eight single lamps form four pairs at each of three successive levels.](figures/levels54.svg)

The four-place wheel has root 2². Its square has order two. Split until a report is a single lamp. Then climb back up. Every level uses four meetings of two reports. Three levels use twelve meetings.

The inverse table has exactly the same pattern. We change the root and finally multiply each result by the inverse of eight. The whole procedure is a number-theoretic transform and its inverse.

The roots supplied two quite different savings. They let us multiply reports separately. Their habit of coming in opposite pairs made the reports cheap to obtain.

## What became of Pythagoras?

Keep the eight reports of one wheel. Multiply each report by the report at the opposite frequency, by which we mean k paired with -k modulo eight. Add.

![The frequency pairs under reversal. Zero and four are their own partners.](figures/reverse54.svg)

A product of scores at addresses i and j acquires the factor 2^(ki-kj) from that pair of reports. Sum over k. By page 1118 the factor totals zero unless i = j. Then it totals eight.

The sum of the frequency products is eight times the sum of the original squares.

Try a single light of score one at address one. Adding the squares of its reports instead would give zero. We have to reverse one frequency. Over the complex numbers conjugation used to do that job for us.

The quadratic identity survives. What would go wrong if we used it as a positive measure of error in this room?

## Workshop    /    Ask a visitor

### 1    The visitor who charges nothing

Drop the requirement at position zero. Show that a linear report that multiplies on convolution either gives that position weight one or vanishes on every wheel.

### 2    Another room

At ninety-seven try 33. Find its square and fourth power. Give the inverse of eight there. How many eighth roots does this exhibit?

### 3    Read lamp seven

Use the products on page 1120. To isolate position seven, which powers of two should you use? Recover the remainder.

### 4    Turn the wheel one step

What does advancing every lamp one place do to report k? Deduce the answer to problem 8 on [page 1110 (Chapter 53)](53-borrow.md) without moving a single pair of lamps by hand.

## Workshop    /    The price of separation

### 5    A small meeting

At seventeen the even and odd scores of a two-place wheel are five and seven. Compute the two reports and recover the inputs using the inverse transform.

### 6    Count the meetings

Repeat the splitting for sixteen positions. How many meetings occur in one transform? How many arithmetic marks do the meetings alone cost in two forward transforms and one inverse?

### 7    A false energy

Check the last experiment on page 1124. Give a nonzero wheel whose sum of squared scores vanishes at seventeen. What does the frequency identity say about that wheel?

### 8    Open the wheel

We want ordinary polynomial multiplication, with no return to zero after the last address. Both inputs have degree at most four. Would eight positions suffice? Give a safe power of two and find a suitable root at seventeen.

## Worked solutions    /    Ask a visitor

### 1    The visitor who charges nothing

The unit lamp at zero leaves every wheel fixed under multiplication. Its report times any report must give that report again. A single nonzero report therefore forces the weight one.

### 2    Another room

The square leaves 22. Squaring again gives -1. Thus the order is eight, and its powers give eight distinct roots. The inverse of eight is 85 because 680 leaves one. A polynomial of degree eight cannot give a ninth distinct root over a field.

### 3    Read lamp seven

Multiplying by 2^(-7k) is the same as multiplying by 2^k. The products with the weights, before reduction, are 4, 2, 48, 112, 0, 210, 169 and 0. Their sum is 545. This leaves one. Multiply by fifteen to get fifteen.

### 4    Turn the wheel one step

Each report picks up its own price, since the eighth power is one. Reversing the step divides by the same price. The factors in opposite shifts cancel. Two forward shifts of three places multiply the product report by its price to the sixth power. Inversion gives the six-place shift.

## Worked solutions    /    The price of separation

### 5    A small meeting

The reports are twelve and minus two, or twelve and fifteen. Their sum leaves ten and their difference leaves fourteen. Multiply each by nine, the inverse of two, to recover five and seven.

### 6    Count the meetings

Four levels of eight meetings give thirty-two. Three transforms at three marks per meeting give 288 marks. This leaves out the final scaling, the pointwise products and all conversion.

### 7    A false energy

The squares of the weights at lamp one are powers of four. Their sum vanishes by page 1118. The wheel beginning (1, 4) with all other entries zero has squared sum seventeen. Its reversed frequency products therefore sum to zero too.

### 8    Open the wheel

Two terms at position four would land on zero instead of eight. Sixteen positions suffice. Three has fourth power thirteen and eighth power sixteen at seventeen. Its sixteenth power is one and its eighth is minus one. We can use it for the larger wheel.

## A price at last

On a wheel with n places, n a power of two, a primitive root gives us n visitors. The recovery proof uses a full turn and division by n. The splitting proof uses the fact that half a turn gives minus one. Both arguments work at any odd prime admitting the required root.

### Notes and sources    /    Classical

The argument on pages 1114-1124 derives the finite Fourier inversion and convolution rules and the radix-two splitting used here. For the earlier wave experiment see Volume I, Chapter 44. The distinction between variable products and actual operations goes back to Chapter 52.

We know exactly how many variable products a room needs. We know how to compute the reports. Put the arithmetic marks on the table again. At what size can we afford a second room?
