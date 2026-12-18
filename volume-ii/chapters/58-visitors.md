# Three visitors

## One lamp nobody sees

Light the third lamp. Leave the first two dark. Send the three scores to the visitors at 0, 5 and 10. Ask each visitor to report the first two digits in base five.

The first lamp sends its score unchanged. The second multiplies its score by the address of the visitor. The third multiplies twice.

![The reports of the third lamp before and after reduction modulo twenty-five.](figures/dark58.svg)

| Address | 0 | 5 | 10 |
| --- | --- | --- | --- |
| Square | 0 | 25 | 100 |
| At 25 | 0 | 0 | 0 |

All three visitors report darkness.

Send the middle visitor home. Have we lost anything? On this particular test we seem to have lost nothing at all. Try the second lamp before deciding.

Keep this board. Each visitor supplies a row and each lamp a column. When the reports reach a second desk we shall have a tensor of measurements. Its Smith factors will tell us which digits vanish. In Chapter 67 we shall ask what volume survives.

## A message with three entries

Write a, b and c on the three lamps. The visitor at x receives

> f(x) = a + bx + cx².

Allow integer scores for now. Ask for the entire reports. Take a = 2, b = 3 and c = 1.

![The contributions of the three lamps at zero, five and ten.](figures/send58.svg)

| Address | First | Second | Third | Report |
| --- | --- | --- | --- | --- |
| 0 | 2 | 0 | 0 | 2 |
| 5 | 2 | 15 | 25 | 42 |
| 10 | 2 | 30 | 100 | 132 |

The first visitor gives away a. Subtract that report from the second. We get 40. Do the same at ten and we get 130. Twice the journey has brought us more than twice the change.

Continue the first two reports in a straight line. At ten we would expect 42 + 40 = 82. Switching off the third lamp would give a different answer, 2 + 30 = 32. The actual report exceeds the straight prediction by fifty. We have just measured c without asking either of the first two lamps to turn off.

## The price of a second difference

Give the visitors equal spacing h, starting at zero. Subtract neighboring reports, always taking the one on the right minus the one on the left.

![The linear contribution is the same on both steps. The quadratic contribution triples on the second.](figures/stairs58.svg)

| Step | First | Second | Third |
| --- | --- | --- | --- |
| 0 to h | 0 | bh | ch² |
| h to 2h | 0 | bh | 3ch² |
| Change | 0 | 0 | 2ch² |

The first difference is bh + ch². The second is bh + 3ch². Take their difference in turn.

> f(2h) − 2f(h) + f(0) = 2h²c.

With h = 5 we have exposed the fifty. We have also explained why asking for two digits was so unprofitable. By the time we have removed the other two scores we have spent both digits.

Would three digits suffice to give us all three scores to two digits?

## How many answers fit?

Go back to twenty-five. Ask for every board giving three zero reports. The first report forces a to be zero modulo 25. The second now reads

> 5b + 25c = 0    modulo 25.

We may take any multiple of five for b. We may take anything at all for c. The third report then vanishes of its own accord.

![Five choices of b and twenty-five of c make a rectangular array of 125 possibilities.](figures/kernel58.svg)

There are 125 answers, counting scores modulo 25. Add any of these boards to our original board and nobody notices. Subtract any two boards with the same readings and we return to this rectangle.

At this precision the visitor at ten can go home. In fact twice the middle report less the first already predicts the third. At the next digit the prediction can fail.

## Pay for one more digit

At 125 the second difference from page 1180 reads 50c modulo 125. Cancel twenty-five on both sides, including in the modulus. We know 2c modulo five and therefore c modulo five.

To recover c modulo twenty-five we need reports modulo 625. Cancel the same twenty-five, then undo the factor two. What about b?

> (f(5) − f(0)) / 5 = b + 5c.

The left side is now known modulo 125. The five multiplying c gives us just the extra digit we need to know the rightmost term modulo 125.

![With four digits sent the guaranteed returns are four digits of a, three of b and two of c.](figures/digits58.svg)

| Four digits sent | a | b | c |
| --- | --- | --- | --- |
| Kept | 4 | 3 | 2 |
| Spent | 0 | 1 | 2 |

Could a more ingenious recovery spend less? Add five to c. Both changes 125 and 500 vanish at 125. Yet the third score has changed at twenty-five.

## Keep the three distances

### Result 58.1    The three payments

Draw a board with one row per visitor. Fill a row with the three reports that visitor would give if we lit one lamp at a time with score one.

![The evaluation board and its triangular form after first and second differences.](figures/board58.svg)

| Visitor | Original row | After differences |
| --- | --- | --- |
| 0 | 1 0 0 | 1 0 0 |
| 5 | 1 5 25 | 0 5 25 |
| 10 | 1 10 100 | 0 0 50 |

The new rows give the first report, the first step and the difference of the steps. All these moves can be undone by integer additions. Now subtract five times the middle column from the last. The diagonal reads 1, 5, 50.

Chapter 25 has sent us three Smith factors. Their product is 250. The three distances between our visitors are 5, 5 and 10. Their product is also 250.

Why did we have 125 answers on page 1181 rather than 250? Which inspector would notice the missing factor?

## Move just one visitor

Keep zero and ten. Move five to one. The distances now multiply to 90. We can check the bill without any general formula.

Subtract the report at zero from each of the others. The new reports are b + c and 10b + 100c. Subtract ten times the first of these from the second.

> 10b + 100c − 10(b + c) = 90c.

![The gaps before and after the move and the powers of five in their products.](figures/move58.svg)

| Middle | Gaps | Product | Factors of 5 |
| --- | --- | --- | --- |
| 5 | 5, 5, 10 | 250 | 3 |
| 1 | 1, 9, 10 | 90 | 1 |

At five the new arrangement loses just one digit in recovering c. At three the old arrangement lost none. The new one loses two.

A visitor has moved closer to a companion. We have gained two digits at five and lost two at three. Can we account for the change at every ruler at once?

## An old conservation law

A nonzero rational number q has ordinary size times all its prime sizes equal to one. Chapter 4 let us spend that rule on a determinant. Take the ratio of the new determinant to the old.

> 90 / 250 = 9 / 25.

![The ordinary ratio nine over twenty-five, the three-adic ratio one ninth and the five-adic ratio twenty-five.](figures/bill58.svg)

| Ruler | Old size | New size | Ratio |
| --- | --- | --- | --- |
| Ordinary | 250 | 90 | 9 / 25 |
| At three | 1 | 1 / 9 | 1 / 9 |
| At five | 1 / 125 | 1 / 5 | 25 |

At five the gain in size is twenty-five. At three the loss is a factor nine. At the ordinary desk the area or volume scale has shrunk by the remaining factor 25/9. Multiply the three ratios and we are back at one.

The product law accounts for volume. It has yet to tell us how many digits a single lamp loses. Keep those questions separate. We shall need both of them.

## Workshop    /    Three reports

### 1    The absent visitor

At twenty-five the first two reports at 0 and 5 are 7 and 17. Predict the report at ten. Exhibit two boards giving these reports at twenty-five and different third reports at 125 while their first two reports still agree at 125.

### 2    Change the step

Use the visitors at 0, 3 and 6. Start with the reports 4, 19 and 52 over the integers. Recover the three scores. How many boards modulo nine give those reports modulo nine?

### 3    A different inspector

For the same three addresses ask for the scores modulo eight. How many binary digits of every report suffice? Exhibit the obstruction one digit earlier.

### 4    A rectangle of answers

For any positive h show by reversible integer operations that the evaluation board at 0, h and 2h has Smith factors 1, h and 2h². Count the boards giving zero reports modulo a positive integer m.

## Workshop    /    The bill

### 5    Trade two primes

Compare the steps 6 and 10. Calculate the ratio of the ordinary determinants and account for it at every prime. Which step would you choose for recovering the last score at three?

### 6    A visitor off center

Keep the ends at zero and ten. Put the middle visitor at an integer k strictly between them. Without trying all nine positions find the one with the largest ordinary determinant. How many of the nine positions have the smallest possible loss in the determinant at five?

### 7    No solution printed    /    Move the origin

Seat the three visitors at 7, 12 and 17. Does the old digit bill survive for every score separately? Try changing the origin of the message as well as the addresses.

### 8    Investigation    /    A fair trade

Fix the end addresses at zero and thirty. Plot ordinary volume against loss at two, three and five for every integer middle address. Which positions can improve one bill only by worsening another?

## Worked solutions    /    Three reports

### 1    The absent visitor

Twice 17 less 7 gives 27, hence 2 at twenty-five. Start with 7 + 2x. Add x(x − 5). The addition is exactly zero at the first two addresses. At ten it gives 50, invisible at twenty-five and visible at 125.

### 2    Change the step

The successive steps are 15 and 33. Their difference 18 equals twice nine times c. Thus c = 1. Remove nine from 15 and divide by three to get b = 2. The first report gives a = 4.

At nine the third score is free. Only the first digit of b is fixed at three, giving three choices modulo nine. Together we get 27 boards.

### 3    A different inspector

The second difference is 18c. Four binary digits leave three after division by two. Nine and three are both reversible at eight, so we recover c and then b. Change c by four and b by minus twelve. The change 4x(x − 3) vanishes at the first two sites and gives 72 at the third, invisible at eight.

### 4    A rectangle of answers

Take the three differences of page 1183 with step h. Below the first row the two nonzero rows end in (h, h²) and (0, 2h²). Subtract h times column two from column three. Each diagonal entry divides the next. A diagonal entry d allows gcd(d,m) inputs at zero, since each input must be a multiple of m/gcd(d,m). Multiply the counts for h and 2h².

## Worked solutions    /    The bill

### 5    Trade two primes

The determinant is 2h³. The ratio for ten over six is 125/27. At three we get 27 and at five we get 1/125. All other ratios are one. Use ten at three, since 200 is a unit there.

### 6    A visitor off center

Subtract the first row from the others and expand. The determinant is 10k(10 − k). The last two factors multiply to 25 − (k − 5)². Five wins over the reals. At five every position except five leaves both factors prime to five. Eight positions tie.

## The square in the middle

Our last problem gave an odd answer. The best middle position for the ordinary ruler was the only position to avoid for the ruler at five.

Place the visitor at 5 + u. The product of the two short distances is 25 − u². The first little motion either way costs us the square of the motion. We have met a right angle in this calculation before. Draw a circle of radius five on the long segment as diameter. What is the squared height above our visitor?

### Notes and sources    /    Derived here

The integer operations are those of Chapter 25, page 497. The step from three reports to neighboring differences is the beginning of finite differences. The count on page 1189 uses only the single congruence for one Smith factor. For the product formula return to Chapter 4, page 63.

Three lengths have accounted for a volume. How many lengths will we need for four visitors?
