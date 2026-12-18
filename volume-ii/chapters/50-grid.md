# What does a missing square cost?

## Ten units to spare

Two columns of integers become dependent at three, five and seven. On [page 1012 (Chapter 48)](48-square.md) we gave them two hundred units of squared length and proved that they had to be dependent over the reals.

Give them ten more units.

![At two hundred and ten the ceiling on the area first touches the arithmetic demand.](figures/touch50.svg)

The largest area we can now afford is 105. The smallest nonzero area the primes will accept is also 105.

It would be pleasant to draw a square of that area and go home. Before fetching the ruler, try to find the first side. Both ends must be lattice points.

## The prime that stopped the pencil

Move one end of the side to the origin. Write (a, b) at the other. We want

> a² + b² = 105.

Cover the five and the seven. What does the three alone tell us?

![Each of the nine pairs modulo three and the residue of its sum of squares.](figures/mod50.svg)

Only the pair of zeros gives zero. So three divides both a and b. Now nine divides their sum of squares. Nine does not divide 105.

The board we could just afford is impossible. This time the prime that helped us push the price up has followed us to the point of equality and refused to let us in.

## One more unit

Leave the first column at (8, -7). Give the second column the entries (7, 7).

![The quarter turn of the first column ends one grid step above the second column.](figures/miss50.svg)

The area is 56 + 49. The squared lengths are 113 and 98. We have spent 211.

Turn the first column a quarter turn to (7, 8). The second misses the tip by one unit. The square of that miss is exactly the extra unit on our bill.

Can we find that board without having to guess the eight and the two sevens? Let us try running the calculation of Chapter 41, page 870, backwards.

## Keep both turns

Arrange the entries in rows (a, b) and (c, d). Interchange the columns if necessary to give the board positive determinant N. Write S for the sum of the four squares.

Compare the second column with both quarter turns of the first. The squared misses are

> (a - d)² + (b + c)² = S - 2N,

> (a + d)² + (b - c)² = S + 2N.

![The same second column compared with both turns.](figures/turns50.svg)

Call the smaller bill r. Then the other bill is 4N + r. Both must be sums of two integer squares. We allow zero as a square.

Here are two pictures of the same board. We have kept only a length from each. Could that possibly be enough to build a board back?

## Four letters for the two pictures

Suppose we have found

> x² + y² = r,      u² + v² = 4N + r.

### Result 50.1    Two sums of squares with a fixed gap

Try x = a - d and u = a + d. For the other pair try y = b + c and v = b - c. Undo the two mixers.

![Two sum and difference pairs, with their inverse formulas.](figures/unmix50.svg)

The formulas ask us to divide by two. If one answer is a half integer, we lose the board. The two pictures must agree on something besides their lengths.

Try r = 1 and N = 105. We have 1 = 1² + 0² and 421 = 14² + 15². As written, the first pair of entries would give (1 + 14)/2.

What is the least we could change?

## The little liberty we need

Exchange the fourteen and the fifteen. The first coordinates are now both odd. The second coordinates are both even.

![A swap puts the odd entries in the same column.](figures/swap50.svg)

The two sums of squares differ by a multiple of four. Every odd square leaves one modulo four. Every even square leaves zero. With only two places, the residue tells us the exact number of odd entries.

We can always arrange the two lists so that the parities match. Undoing the mixers now gives integers. The difference of the two bills is four times the determinant, so the determinant is N. Their average is the squared length.

We have proved both directions. An excess r is possible exactly when r and 4N + r are sums of two squares.

## How to find the first board

Start with a positive integer N. Make a list of the sums of two squares, in increasing order, beginning with zero. For each r on the list look 4N places farther along the number line.

![Two rows separated by four times twenty-three. A mark in each row records a sum of squares.](figures/look50.svg)

The first simultaneous hit gives the least possible S by adding r to 2N.

Will the search ever finish? The diagonal board with entries N and one has determinant N. Its excess is (N - 1)². The second bill is (N + 1)². We need never go past that pair.

This is a stopping rule. It may still leave us a great many marks to inspect.

## The gap at twenty-three

Take N = 23. The first possible excesses are 0, 1, 2, 4 and 5. Add 92.

![Testing ninety-two through ninety-seven.](figures/trial50.svg)

To check the failures, subtract in turn the squares from zero through eighty-one. There is a shorter route for three of them. A single factor of three rules out 93 and 96. For 92 divide out four and try 23 modulo four.

For 94, the residue two modulo four requires two odd squares. Each is one modulo eight. Their sum cannot be six modulo eight.

At 97 we have 9² + 4². Pair this with 1² + 2². We can afford a board at 51. Which four entries did we buy?

## Which question have we solved?

The rows are (5, 3) and (-1, 4). Check the determinant. The short miss is (1, 2) in our mixer coordinates. Its squared length is five.

Now put the diagonal board (23, 1) on the table. We could have been asked for a sequence of integer moves taking that particular board to our winner.

![The winning board reduced by determinant-one operations.](figures/reduce50.svg)

Add five times the second row to the first. The first row becomes (0, 23). Add four times the first column to the second. The bottom row becomes (-1, 0). A signed interchange of columns gives the desired diagonal.

That worked. Should we expect it to work merely because the areas agree?

## Two perfect squares

One square uses columns (5, 0) and (0, 5). Another uses (3, 4) and (-4, 3).

![Two equal areas on the same lattice, one square tilted.](figures/squares50.svg)

Both have determinant 25. Each spends fifty units. Yet every integer row and column operation on the first board leaves every entry divisible by five. We cannot get the second board.

The least bill for an area leaves open which boards we can reach. We met this distinction in the arithmetic of minors. Even the one by one minors have something to say.

Can that distinction change the price itself?

## Ask for an odd entry

Set N = 4. At a price of eight the first column must have squared length four and the second must be its quarter turn. Every entry is even.

Ask for at least one odd entry. What is the new price?

![Two boards of area four at successive prices.](figures/odd50.svg)

One unit extra will do. The bills are one and seventeen. For the latter take 1² + 4². The rows (1, 2) and (-2, 0) spend nine and give determinant four.

We could even have reached this board from the diagonal with entries one and four. Add twice the first row to the second of our new board, then subtract twice the first column from the second. Reverse those steps.

One prime has separated two starting boards with the same real minimum.

## Two ways of losing a point

On [page 1034 (Chapter 49)](49-foot.md) the best point on a line was halfway between two allowed steps. We knew how to pay for the rounding because we knew the direction of the line.

Here we let both columns move. Rounding their entries independently can change the very area we wanted to keep.

![Rounding a real square of area five and finding a tilted integral square of the correct area.](figures/round50.svg)

Start with a square on the axes of side √5. Rounding gives area four. Turning before rounding can remove the entire loss. The column (2, 1) and its quarter turn already do it.

For area 105 no turn will do. At that point it helped to carry two measurements all the way through the calculation. They had to describe one board. Their agreement at the prime two let us put it back together.

## Workshop    /    Looking for a square

### 1    A third of a side

Show that every integer square frame of area divisible by three has both side vectors divisible by three. Explain why an area of nine is possible.

### 2    Find the missing board

Give the four entries obtained on page 1042 after the swap. Check both squared misses and the determinant.

### 3    A gap of two

Find the least squared length of an integer board of determinant fourteen. Check each smaller candidate.

### 4    Signs and mirrors

The unmixing uses two representations as sums of squares. Negate x alone. What happens to the four entries? Does the determinant change?

## Workshop    /    The price of a restriction

### 5    A compulsory common factor

Require every entry to be divisible by three and the determinant to be 126. Find the minimum squared length. Give a board attaining it.

### 6    The nearest dot

Fix the first column (2, 1) and require determinant seven. Describe all integer choices for the second column. Find the shortest. Does the result also win when we release the first column?

### 7    Did we need all the primes?

Require only divisibility of the determinant by 105 and real independence. Explain why no larger multiple can improve the winner on page 1039.

### 8    A stopping rule of your own

Design a search for all possible excesses up to a given bound B without looping over four board entries. Give a bound for the number of pairs of nonnegative integers to be examined. Count repeated representations if that simplifies the bound.

## Worked solutions    /    Looking for a square

### 1    A third of a side

The sum of the two squares in the first column vanishes modulo three. Both entries vanish there by page 1038. The second column is a signed quarter turn of the first. For nine take three times the identity.

### 2    Find the missing board

Take x = 1, y = 0, u = 15 and v = 14. The entries in row order are 8, 7, -7, 7. The determinant is 56 + 49. The misses have squares 1 and 225 + 196.

### 3    A gap of two

At zero we would need a side with squared length fourteen. Two squares cannot total fourteen, which is six modulo eight. At one we need 57, divisible by three just once. At two use 58 = 7² + 3² and 2 = 1² + 1². The rows (4, 2) and (-1, 3) cost thirty.

### 4    Signs and mirrors

Negating x exchanges a and d while leaving b and c fixed. The product ad stays put, as does bc. This need not be an allowed motion of a particular marked frame. It preserves the stated bill and area.

## Worked solutions    /    The price of a restriction

### 5    A compulsory common factor

Divide every entry by three. The area divides by nine, giving fourteen. The squared length divides by nine too. Multiply the board of problem 3 by three to obtain rows (12, 6) and (-3, 9). The price is 270.

### 6    The nearest dot

Write the second column as (2t - 7, t). Its squared length is 5t² - 28t + 49. The real foot is at 14/5. Take t = 3, giving (-1, 3). The total is fifteen. Fourteen is impossible because seven is three modulo four. So this is a global winner.

### 7    Did we need all the primes?

The next possible absolute determinant is 210 and needs at least 420 units. A change of sign costs nothing. The example costing 211 is therefore best.

### 8    A stopping rule of your own

Mark every sum of two squares up to 4N + B. Each coordinate lies between zero and the integer part of √(4N + B). A square array with one more than that many positions on each side suffices. Read the marks in pairs separated by 4N. This uses at most (1 + √(4N + B))² trials.

## The second photograph

We did not have to reconstruct the original board. We needed some board that could have produced both pictures. That small freedom let us exchange two entries before undoing the mixers.

### Notes and sources    /    Derived here

The real area bound is on [page 689 (Chapter 32)](32-polynomials.md). The elementary residue arguments in this chapter need no classification of sums of two squares. For the arithmetic retained by a particular board see Chapters 23 and 24. The two-miss criterion follows by the explicit inverse on pages 1041-1042.

Now put a second board behind the first. Give the new switch its two settings. The determinant becomes a polynomial in two letters. Its discriminant was our old friend in Chapter 35.

Let the same three primes inspect that number. How close can eight integer lamps come to the price predicted by the real geometry?
