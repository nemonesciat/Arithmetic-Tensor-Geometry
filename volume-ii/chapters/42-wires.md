# Are the wires enough?

## A lamp at either end

Put a lamp of score one at 111 and another at 222. Leave the other six places dark. Join two copies as we did on [page 809 (Chapter 38)](38-wires.md).

![The only two choices of opposite addresses. All three arrows point from the first copy to the second.](figures/ends42.svg)

Read the top drawing. Every wire sees a 1 followed by a 2. We collect three plus signs. Read the bottom drawing. All three signs change. Our two lamps have earned us a total of zero.

Try the test on [page 876 (Chapter 41)](41-survival.md). At every switch the two slices are perpendicular unit arrows. The board is already shortest. Its capacity is two. How did a perfectly balanced board manage to give us nothing?

On two copies, exchanging the lamps reversed three signs. Give yourself four copies. Can you arrange the wires so that the two orders help each other?

## Leave the first two rows alone

Use A from Chapter 38 at the first switch. Join copies 1 and 2, then 3 and 4. Do the same at the second switch. For the last switch use C. Tuck the pair 2, 3 inside the pair 1, 4.

![Three rows of four ports. The last row joins the two separate pairs of the upper rows.](figures/aac42.svg)

Start copy 1 at 111. The top row forces copy 2 to use 222. The long wire on the bottom forces copy 4 to use 222 as well. That leaves 111 for copy 3.

The top two rows give four plus signs. Below them the long wire gives a plus and the short wire a minus. Our contribution is -1.

Exchange the lamps. Six wires reverse their readings. We collect another -1. There are no choices left.

> W(AAC) = -2.

## How long should we keep drawing?

For this board we were lucky on the second attempt. Suppose we had kept finding zeros. Is there a point at which we ought to put away the wires and invent a different instrument?

Chapter 41 promises a polynomial whenever a tensor survives. Look closely at the promise. The polynomial may involve a great many products, with coefficients obtained by solving simultaneous equations. There is no mention of wires.

### Two questions

Can every homogeneous invariant of positive degree be assembled by adding multiples of closed drawings?

If a board survives, can a single drawing give a nonzero answer on that board?

An affirmative answer to the first will settle the second. If every drawing in a sum reads zero, no choice of multipliers can help.

We shall keep every switch binary throughout this chapter. There is no restriction on the number of switches. To begin, let us take just one row of the drawing away to the workbench.

## Four visitors at one switch

Give each visitor a column with two entries. We want a reading linear in each column separately. Doubling just the third column must double the reading. Adding two possible third columns must add their readings.

![Four separately labelled columns. The word 1212 selects the highlighted entries.](figures/visitors42.svg)

Expand one column at a time into its two coordinate directions. We get a sum of products, each using one entry from each column. Write 1212 for the product that uses the top, bottom, top and bottom entries in order.

Apply the same determinant-one move to every column. We insist that the reading stay fixed. The diagonal move with factors r and 1/r tells us immediately that a word must have as many ones as twos. Otherwise its coefficient must vanish.

Of the sixteen words only six remain. How freely can we choose their coefficients?

## The four bills

Add t times the bottom entry to the top entry in every column. In a product the part carrying just one t comes from changing a single 1 to a 2.

For instance 1122 contributes to 2122 and 1222. Which words can contribute to 1222?

![The coefficient of each word with a single remaining one receives three contributions.](figures/bills42.svg)

In each row the three original coefficients must add to zero. There was no t in the reading before the move.

Are these four bills independent? Try multiplying them by amounts a, b, c and d and adding. The coefficient at 1122 now carries a + b, since either of its ones can be left standing. Every other pair sum occurs as well.

If all pair sums vanish, a = -b = -c and b + c = 0. All four amounts must be zero. We have spent four of our six freedoms.

## Two places left at the table

We have room for at most two independent readings. We already know two that qualify. Join the visitors in pairs and take the product of the two determinants. Use A for one reading and C for the other.

![The three routings of four columns, with their values on two digit words.](figures/routes42.svg)

On the four coordinate columns specified by 1122, A vanishes and C gives one. On 1212, A gives one and C gives minus one. Neither reading is a multiple of the other.

That settles the matter. Even if we have overlooked a condition imposed by some other move, it cannot reduce our two freedoms. We have two actual invariants in hand.

What about the crossing B? Its values on the same words are one and zero. Since two readings determine the answer, we find

> B = A + C.

We can dispense with the crossing. Could we have done the whole calculation with six visitors? With sixty?

## Keep only the positions of the ones

Seat n visitors in order. An odd number leaves no balanced word. Take n = 2m. A word is now specified by the set of m seats carrying a 1.

Our addition test erases one mark in every possible way. Call that operation D. On a set of marks it returns a formal sum of smaller sets. Extend it to lists of coefficients by addition and multiplication by numbers.

![Erasing each of three marks in turn gives three different two-mark sets.](figures/erase42.svg)

For a coefficient list f on the middle level, the entire collection of bills is the single equation

> Df = 0.

There are as many bills as sets of m - 1 marks. If they are independent, subtracting their number from the number of unknowns gives the room we have left.

We need a way to count without solving a larger system every time we add two chairs.

## Put a mark back

Let U add one mark in every vacant seat and sum the results. An erasure from S to R is possible exactly when an addition from R to S is possible. The tables of D and U are transposes.

Start with k marks. Compare adding then erasing with erasing then adding. We read the operations from right to left.

![The same move from seat two to seat four can be made in either order.](figures/move42.svg)

If we finish at a different set, we have moved one mark to a vacant place. We can reach that set once in either order. Those terms cancel in the difference.

To return home, the first route has n - k choices of a vacancy to fill and empty. The other has k choices of a mark to remove and replace. For any list f on this level,

> DUf - UDf = (n - 2k)f.

All that survives the subtraction is the difference between the number of empty seats and the number of occupied ones.

## The two spare chairs

What did the cancellation on the last page buy us? Take the dot product with f. Addition and erasure are transposes. Each trip out and back becomes a squared length.

> ‖Uf‖² = ‖Df‖² + (n - 2k)‖f‖².

Try to make the list Uf disappear. One level below the middle there are m - 1 marks and m + 1 vacancies. Even after paying for the entire squared length of Df we have twice the squared length of f left over.

So Uf can vanish only for f = 0. The entries of f multiply the bills. The entries of Uf are the resulting coefficients on the middle level. The bills are independent.

![The number of middle words, the number of independent bills and the space left over.](figures/room42.svg)

For six visitors we have room for five independent readings. There are fifteen ways to pair six visitors. Which five shall we keep?

## A rule for closing a wire

Write a 1 where a wire starts and a 2 where it finishes. Direct every wire to the right. At no point can more wires have finished than have started.

When we meet a 2, close the most recently opened wire that is still waiting. Try it on 112122. At the third seat we close the wire from seat 2. At the fifth we close the one from seat 4. The last seat takes us all the way back to seat 1.

![The five noncrossing matchings of six positions labelled by their opening and closing words.](figures/five42.svg)

Closing an older wire while a newer one waits would force the newer wire to cross it later. Thus each legal word gives exactly one drawing without crossings, and every such drawing occurs.

There are our five candidates. Is the agreement with the last column on page 896 an accident?

## The first time we go into debt

Walk up one step for a 1 and down one step for a 2. The balanced words end at height zero. The legal ones never fall below it.

Take an illegal balanced word. Find the first time it reaches minus one. Exchange ones and twos up to and including that step.

![The word 122112 first falls below zero on step three. Reflecting its first three steps gives 211112.](figures/reflect42.svg)

We have gained one 1. The new word ends at height two. Conversely any walk ending at two must first visit height one. Reflect up to that first visit and we get the illegal word back.

So the number to discard is the number of words with m + 1 ones. By exchanging the digits everywhere this is the number with m - 1 ones. Exactly the number of bills!

We have made as many drawings as there could possibly be independent readings. One danger remains. Some might repeat information carried by the others.

## The first word a drawing can read

Lay out the words in dictionary order, with 1 before 2. Take a drawing and ask for the earliest word on which it gives a nonzero answer.

Each wire needs unlike digits. Give every left endpoint a 1 and every right endpoint a 2. Reversing any selection of pairs makes the word later, since the first changed digit must be a left endpoint.

![The earliest word for each of two pairings and a later word on which their signs differ.](figures/first42.svg)

So the first word is exactly the opening and closing record. Its reading is plus one. For drawings without crossings these records are all different.

Suppose a combination with some nonzero multipliers vanished. Choose the earliest first word among the drawings actually used. On that word only its own drawing can contribute. Its multiplier cannot disappear.

We have filled every available place. Every separately linear invariant of one row is a unique combination of these products of wires.

## Give the copies different names

We left a difficulty behind on page 890. A polynomial of degree d uses the same tensor d times. Our visitors were free to bring different columns. How can we separate the copies without losing invariance?

Try the square of a score. Replace the score by ru + sv and pick out the coefficient of rs. We get 2uv. Set u and v equal and divide by two to recover the original square.

![The six assignments of three labels to three factors.](figures/names42.svg)

For a homogeneous invariant F of degree d, substitute a sum of d different tensors, each multiplied by its own letter. Keep the coefficient in which every letter occurs once. Call it P.

Each tensor occurs linearly. Moving the tensors together leaves the whole polynomial unchanged, hence also this coefficient. When we put T in every place, the d letters can be assigned to the factors in d factorial ways.

> P(T, ..., T) = d! F(T).

This separation of copies is called polarization.

## Read across, then down

Expand P in entries. A term chooses an address in each copy. Write those addresses down the columns of a rectangle. Each row is now precisely one of our words.

![Columns give addresses of four copies. Rows give the words supplied to three switches.](figures/grid42.svg)

Fix all digits below the first row. In each copy these fixed digits leave just two scores to choose from. They form a column for our first switch. Comparing coefficients with those lower digits fixed gives a separately linear invariant of that row.

Expand it in the basis on page 899. Its multipliers depend on the remaining rows. Why must they still obey all the other switches?

Move the second switch. It mixes only the lower digits. The first-row drawings stay put. Since their expansion is unique, each multiplier must stay put as a function of the remaining rows. Otherwise we would have two expansions of the same reading.

Repeat one row at a time. At the bottom we have only numbers multiplying complete drawings.

## Can one drawing do the job?

Put T back into every place and divide by d factorial. We have expressed F as a sum of multiples of closed drawings on d copies. No row needs a crossing.

Now take a real tensor with binary switches and positive capacity. Chapter 41 supplies a homogeneous invariant F of positive degree with F(T) different from zero. In the sum we just made, at least one drawing must have a nonzero reading on T.

### Result 42.1    Detecting positive capacity by contraction

Conversely, every such drawing is itself a positive degree invariant. We have proved

> cap(T) > 0

exactly when some closed drawing on a positive number of copies reads nonzero.

### What happened to uniqueness?

With different visitors the row drawings were independent. Identifying all the copies can destroy that independence. Our very first two-copy drawing on page 888 became zero when we gave both copies the same tensor.

We need only one surviving reading. We need not recover the coefficients of F to use it.

## What do six wires buy us?

Return to the two lamps. Six wires produced -2. Can we put a price on that reading without expanding a single polynomial?

Cut the drawing between the odd and even copies. In AAC every wire crosses this cut. On either side the list of all score products has length ‖T‖², since the sum of the squared products factors into two equal sums.

![Odd copies on the left and even copies on the right. Each wire runs between the two sides.](figures/cut42.svg)

Once the digits on the left are given, every digit on the right is forced to be its opposite. This matches the two lists by a permutation, with some signs changed. The reading is a dot product. By the ordinary length inequality,

> |W(AAC)| ≤ ‖T‖^4.

Apply this to every moved board. The reading stays at -2. Thus capacity is at least √2. The starting squared length is two. We have a certificate, with a little room left in the bill.

Can we improve the price by looking more closely at this particular drawing?

## Workshop    /    Six visitors

### 1    A crossing by hand

On four arbitrary two-entry columns u, v, w, z expand the product det[u w] det[v z]. Verify B = A + C directly. Which two terms cancel on the right?

### 2    A row of eight

How many pairings are there on eight labelled seats? How many remain if crossings are forbidden? Find the partners for the word 11211222.

### 3    Checking the bills

A proposed reading on four visitors has coefficients 3, -1, -2, -2, -1, 3 in the order 1122, 1212, 1221, 2112, 2121, 2211. Does it pass all four bills? Write the reading using A and C.

### 4    Erase and replace

Start with marks at 1 and 3 among five seats. List the sets other than the starting set obtained by adding and then erasing. How many times does the starting set appear in each order? Check the squared length identity of page 896 for the list with a single coefficient one at this set.

## Workshop    /    A better price

### 5    Which side of the cut?

For four copies and three rows take A, B and C once each. Can the copies be split into two groups so that every wire goes between groups? What does this tell us about applying page 903?

### 6    Stop before the last row

For any real three-switch tensor take its two slices at the last switch. Read the first two wires between a pair of copies whose last digits are i and j. Call the resulting number M(i,j). Why is M symmetric? Calculate it for the board on page 888.

### 7    Finish the drawing

Write the rows of M as (a, b) and (b, c). In AAC the first two rows give M(i,j)M(k,l) for last digits i, j, k, l. Sum with the signs from the wires joining 1 to 4 and 2 to 3. Show that the result is twice the determinant of M.

### 8    Close the gap

Let the two slices have lengths p and q. Show that the determinant of M has absolute value at most p²q². Try writing the determinant as a dot product of lists of minors. What area do their lengths measure? Deduce the exact capacity of our two lamps.

## Worked solutions    /    Six visitors

### 1    A crossing by hand

Write x and y for the upper and lower entries, numbering columns in order. In A + C the products with words 1212 and 2121 occur once with each sign. What remains is

> 1122 - 1221 - 2112 + 2211,

where each word stands for its product of entries. Expanding B gives these same four terms. Changing the direction of just one wire would change the calculation.

### 2    A row of eight

The first available seat has seven possible partners, then five, three and one. There are 105 pairings. Of the 70 balanced words discard as many as there are ways to place three ones, namely 56. This leaves 14. In order of closing we get the pairs (2, 3), (5, 6), (4, 7), (1, 8).

### 3    Checking the bills

Every row of the table on page 892 receives 3, -1 and -2 in some order. All bills are paid. At 1122 only C contributes, so its multiplier is 3. At 1212 we need the multiplier of A less 3 to be -1. The result is 2A + 3C.

### 4    Erase and replace

Write 13 for the starting set. Replacing 1 gives 23, 34, 35. Replacing 3 gives 12, 14, 15. We return home three times by adding first and twice by erasing first. The squared lengths after one operation are three and two, with difference 5 - 4 = 1.

## Worked solutions    /    A better price

### 5    Which side of the cut?

Copy 1 is joined to all three others, so they would all have to stand across from it. But 2 and 3 are joined as well. The proposed cut is impossible. This rules out that argument for the drawing as given. We can still replace B by A + C before estimating.

### 6    Stop before the last row

Reversing both wires leaves their product unchanged. For the two lamps the same slice twice gives zero. The two different slices give two like signs and hence one. The rows of M are (0, 1) and (1, 0).

### 7    Finish the drawing

For i,j equal to 11, 12, 21, 22 the forced k,l are 22, 12, 21, 11. The contributions are ac, -b², -b², ac. Their sum is twice the determinant.

### 8    Close the gap

Let X have the two slices as columns. The two wires act on a slice by a signed permutation J. Thus M is the product of the transpose of X with JX. By the two-column determinant expansion its determinant is the dot product of the lists of two-row minors of X and JX. These lists have equal length, the area of the parallelogram of the slices. This area is at most pq.

Thus |W| is at most 2p²q², at most half the square of p² + q². Since |W| stays at two, every moved board has squared length at least two. The starting board attains it.

## What the six wires measured

The pair of lamps gave us zero on two copies. Four copies gave us a number. Cutting after the first two switches revealed a small determinant inside that number.

![Two opposite lamps, their table of partial readings and the final signed answer.](figures/return42.svg)

We came looking for a yes or no answer. In this example the drawing even paid the entire bill. We used a familiar piece of geometry to collect it. The length of a list of minors was the area of a parallelogram.

### Notes and sources    /    Derived here

[47] B. Rhoades, The polytabloid basis expands positively into the web basis. For a wider view of the noncrossing drawings see the discussion of the web basis for two rows.

The single-row argument here proves the multilinear case of the first fundamental theorem for the special linear group in dimension two. The counts 1, 2, 5, 14 are Catalan numbers. The proof used real coefficients and a positive definite dot product on lists.

The number of copies in our proof came from Chapter 41. What if we want to know how many to put on the table before we start?
