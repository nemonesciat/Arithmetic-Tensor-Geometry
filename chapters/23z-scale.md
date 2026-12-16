# Why the square root keeps returning

## Two answers for the same lamps

Set four lamps to brightness 3. Take the four Fourier readings from Chapter 23. The first reading adds all the brightnesses. The others cancel because each lamp has the same setting.

> (3, 3, 3, 3)   becomes   (12, 0, 0, 0).

Now put two instructions side by side. Page 404 tells us to divide the readings by √4. Page 410 asks us to divide the total by 4. Which answer should we keep?

![Four lamps at brightness three give a total of twelve. Dividing by two gives six and dividing by four gives three.](figures/chooser23.svg)

### Check the units of the question

The original list has squared length 9 + 9 + 9 + 9 = 36. Its length is 6. The list (6, 0, 0, 0) has exactly that length.

The average brightness is 3. Imagine replacing the four lamps by equally bright lamps with the same total. We would leave every setting alone.

Both answers are right. One preserves the length of a list. The other reports a brightness per lamp. What forces the square root into the first calculation?

## Where the square enters

Arrange two arrows u and v tip to tail. Expand the squared length of their sum by taking its dot product with itself.

> |u + v|² = |u|² + 2(u · v) + |v|².

The extra term records the angle. For perpendicular arrows it vanishes. The two squared lengths can then be added without any correction. Taking the square root expresses the answer in the same units as the original lengths.

![Two unit arrows pointing together, at right angles and in opposite directions give resultant lengths two, the square root of two and zero.](figures/angles23.svg)

### Now add more arrows

For N mutually perpendicular unit arrows in a space with enough dimensions, every distinct pair contributes zero to the expansion. That leaves N copies of 1. The length of the sum is √N.

Look at the middle drawing. Two perpendicular arrows gave a nonzero sum. In the last drawing the arrows canceled perfectly. Their dot product was −1, so the mixed term was essential.

> A zero mixed term and a zero sum are different events.

In the lamp experiment we met both. To see how they fit together, we need to say which arrows live in which space.

## One column, two spaces

Light just lamp 1 at unit brightness on a ring of four. The four readings, in order, are 1, i, −1 and −i.

![The same four values appear as arrows forming a closed walk in the plane and as four separate slots of a list with squared length four.](figures/slots23.svg)

### Add the entries in the plane

The four arrows form a closed walk. Their sum is zero. This is what happens when we try to recover lamp 0 by averaging the readings. Lamp 1 has no business contributing to that answer.

### Keep the entries in separate slots

The list (1, i, −1, −i) has squared length 1 + 1 + 1 + 1 = 4. We have kept all four measurements. Their list has length 2.

There is a third way to describe the first calculation. The Fourier column for lamp 0 is (1, 1, 1, 1). Its inner product with the column for lamp 1 is precisely the sum of those four arrows. The sum vanishes, so the two columns are orthogonal.

Now we can see the connection. Cancellation among arrows in the plane proves orthogonality between entire columns. The squared lengths of those columns then tell us how to scale the transform.

## How much freedom is left?

For N lamps let U be the unscaled Fourier table from page 403. Each column has squared length N. Comparing distinct columns gives zero. Together these statements say

> U*U = NI.

Suppose we divide every entry of U by the same positive number c. Every inner product then picks up two factors of 1/c, one from each column. The new Gram matrix is (N/c²)I.

To preserve all lengths we need this matrix to be I. So c² = N. There is just one positive choice.

> c = √N.

If N is greater than one and we write c as N raised to a real exponent, that exponent has to be one half.

### Does recovery alone force that choice?

No. We already recovered the lamps on page 395 with the full unscaled readings. The inverse supplied the entire factor 1/N.

We could also divide all the forward readings by N. Then the reverse sum would need no division at all. Or divide by √N on each trip. The two divisors must multiply to N.

One choice treats the two trips alike and preserves Euclidean length on each trip. Another makes the first forward reading the mean of the input. We can choose according to the question we want a single trip to answer.

## An average over possible walks

Take four steps on a number line. At each step choose +1 or −1. Give all sixteen possible lists equal weight. Let S be the final position. How far from the origin do we finish?

![The five possible endpoints minus four, minus two, zero, two and four occur once, four times, six times, four times and once.](figures/walks23.svg)

The average position is zero. Every walk has a partner with all its signs reversed. Yet only six of the sixteen walks actually finish at zero.

### Measure the size of the departures

Square each endpoint before averaging. The two outer walks each contribute 16. Eight walks contribute 4 each. The other six contribute nothing.

> average of S² = (2 × 16 + 8 × 4)/16 = 4.

Taking the square root gives 2. This is the root mean square of the endpoints. It has the same units as distance.

Try averaging the distances themselves. The answer is (2 × 4 + 8 × 2)/16 = 3/2. That is another perfectly good measurement. Why does the calculation with squares extend so easily to a walk of any length?

## Find the hidden perpendiculars

Take N steps and write down every possible sign list as a row. In the first column record the first step of each walk, in the second column the second step, and so on. Here is the complete table for three steps.

![Eight sign lists of length three are paired by reversing the first sign. The product of the first and third signs changes sign in each pair.](figures/pairs23.svg)

Choose any two distinct columns. Pair each row with the row obtained by reversing just the first of the two chosen signs. Their products in those columns are opposites. So the column dot product is zero.

With two choices at each step, each column has 2^N entries of magnitude one. Add the N columns together. The resulting list gives one endpoint S per walk. By orthogonality its squared length is N times 2^N. Divide by the number of walks.

> average of S² = N.     Root mean square = √N.

### What does this say about one walk?

The all-positive walk still ends at N. We proved an average over a specified collection. To estimate any particular arithmetic sum we would need an argument about its actual terms. The average alone cannot supply that estimate.

## More samples of the same light

Sample a strip of length one and constant brightness 3. Take one reading per piece in each picture.

![Two unit strips of equal height are partitioned into four and sixteen pieces. The combined area remains three in both drawings.](figures/strip23.svg)

The Euclidean lengths are 6 and 12. The strip stayed the same.

### Give each reading its share of the strip

With N equal pieces each width is 1/N. Multiply each brightness by that width and add. We get N copies of 3/N, giving 3 every time.

Now square the brightnesses first. Each piece contributes 9/N. The total is 9 and its square root is 3. We could get the same result by dividing the original list by √N before taking its Euclidean length.

### Try a strip with two settings

Give the left half brightness 0 and the right half brightness 4. Use an even number of equal pieces. The average brightness is 2. The average squared brightness is 8, so the root mean square is √8. The constant strip had concealed the difference.

Next we will let the brightness change even within a piece. How can we guarantee that a single reading fairly represents the whole width assigned to it?
