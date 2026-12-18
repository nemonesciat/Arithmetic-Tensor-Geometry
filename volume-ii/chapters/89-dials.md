# The return of the prime dials

## The empty place at six

Find the board from Volume I, Chapter 44. Place a lamp even at the empty address. We shall want to know who can arrive there.

![The old coefficient board with columns for powers of two and rows for powers of three.](figures/six89.svg)

The upper row belongs to 1, 2, 4. The lower row belongs to 3, 6, 12. We gave the dial for 2 the letter z and the dial for 3 the letter w.

> F(z,w) = 1 + 2z + z² + w − z²w.

Make a second copy. How much light will six receive when we multiply the two boards?

## Four ways to reach six

The ordered pairs are (1,6), (2,3), (3,2), (6,1). The outside two pay nothing. The middle two pay two each. The empty place receives four.

For finite lists a and b indexed by positive integers, fill all unmarked places with zeros. Write

> c(n) = sum over d dividing n of a(d)b(n/d).

This is Dirichlet convolution. Every ordered pair with product n is counted exactly once because its first entry determines the second. The all-zero address 1 in prime coordinates, with every exponent zero, gives the identity when it alone carries a one.

The rule respects multiplication of the lifted polynomials. Unique factorization says that adding prime exponents is exactly the same test as asking for equal products.

## Where did twelve go?

Set A = (1 + z)² and B = 1 − z². The board reads A + wB. Square it by rows.

> F² = A² + 2wAB + w²B².

![Three rows of the squared board. The middle entry of the middle row vanishes.](figures/square89.svg)

Twelve is at column two, row one, counting from zero. The two orders of 1 and 12 pay −2 between them. The two orders of 3 and 4 pay 2. Both orders involving 6 are silent.

Six was empty and has filled. Twelve was occupied and has emptied. The support of a product can lose an address to disagreement even when there are plenty of ways to reach it.

## Give the empty lamp a voice

Replace the minus sign at twelve by a plus. The six original squares still cost eight. The ordered pairs still cost 64. Which row in the square of the polynomial will notice?

Write A = (1 + z)². The two choices for B are 1 − z² and 1 + z². Keep the three rows separate while squaring.

![Only the middle row changes its squared bill when the last sign turns.](figures/trial1556.svg)

| Row | Minus | Plus | Bills |
| --- | --- | --- | --- |
| A² | 1 4 6 4 1 | 1 4 6 4 1 | 70, 70 |
| 2AB | 2 4 0 −4 −2 | 2 4 4 4 2 | 40, 56 |
| B² | 1 0 −2 0 1 | 1 0 2 0 1 | 6, 6 |

At exponent two in the middle row we are standing at 2² times 3. The two routes through twelve and the two routes through three formerly paid opposite amounts. Now all four agree. A new square of sixteen has appeared at a single place.

Even the bottom row changed a sign. The squared bill cannot tell us that. If we were given only the total 132, could we tell whether it was the sign at three or at twelve that had turned? Reverse the whole middle row to check.

## An audit in three rows

The original six squares total eight. Before filing the ordered pairs we therefore had 64. Count the squares in each row after filing.

### Result 89.1    The three contributions to the energy

> 70 + 40 + 6 = 116.

The first row alone costs more than the entire board cost before filing. Its middle six arose from 1 + 4 + 1, the three ordered pairs of exponents adding to two in that row.

Check the arithmetic another way. Put z = w = 1. The original sum is four, the new sum sixteen. The last two rows each sum to zero. This test checks the total signed reading. We could pass it with a very different distribution of squares.

Save the number 116. Later we shall try to measure it while the lamps are moving.

![The middle row before and after changing the last sign.](figures/split89.svg)

## Workshop

### 1    A seventh address

Which monomial belongs to 18? Which entry of the squared board sits there?

### 2    Check the last corner

Which pair reaches 144? Why is the answer positive?

### 3    Change the sign

Make the reading at 12 positive. What happens at 6 and 12 after squaring?

### 4    An identity

Let e carry one at address 1 alone. Compute e convolved with a, and compare with the list of all ones convolved with a.

## Workshop    /    A longer look

### 5    Two readings of the same square

Expand 2AB directly and check its contribution of 40. How much does that row now contribute if the old sign at 12 is reversed?

### 6    Three boards

Prove that filing the first two boards before multiplying by a third gives the same answer as filing the last two first. Does the argument survive signs?

### 7    No solution printed    /    A missing prime

If a product of two nonzero finite lists is supported on powers of two, can either factor contain a nonzero entry at a multiple of three? Examine the highest power of the third dial involved.

### 8    Investigation    /    Another board

Find two boards with the same squared length and the same occupied addresses whose squares have different squared lengths. Can the entries all have magnitude one on their support?

## Worked solutions

### 1    A seventh address

Since 18 = 2 times 3² it belongs to zw². The coefficient in B² is zero.

### 2    Check the last corner

The largest supported integer is 12. Only (12,12) reaches 144. The two negative readings multiply to one.

### 3    Change the sign

Six is unchanged. At twelve the old −2 becomes 2 and the total becomes four.

### 4    An identity

Only d = 1 contributes for e. An all-ones list supplies the sum of a over all divisors. Each individual sum is finite.

## Worked solutions    /    A longer look

### 5    Two readings of the same square

The row is 2, 4, 0, −4, −2. After reversal it is 2, 4, 4, 4, 2. The new squares total 56. The outside rows still cost 70 and 6.

### 6    Three boards

For a fixed final integer n, each procedure adds exactly the products a(i)b(j)c(k) over ijk = n. In the first procedure the intermediate address is ij and in the second it is jk. There are finitely many triples. Signs change none of the regrouping.

### Read the outside edge

For 7. Take the last nonzero row in the direction of the prime 3 on each board. Their product supplies the last row of the answer. Use the leading term on each of those two rows to check that it really survives.

For 8. Try 1 + z + z² and reverse the sign of the last term. There is one drawer where two different unordered pairs meet. The fourth mean in Chapter 92 will hear the change.

## Give every pair the same voice

The eight units of light depended on the scores assigned to the six places. But the four routes to six were there before we supplied any scores.

Erase the scores. Keep the addresses. Write a one in every available place, including those that previously held zero. A drawer now reports how many ways it can be reached.

### Notes and sources    /    Derived here

The six-term Dirichlet polynomial and its finite Bohr lift appear together in Volume I, Chapter 44. We use only polynomial identities here. The two variables can be formal letters, free dials or functions of a single time. The coefficient table is the same in each case.

If we are going to count pairs, why did the squares ask us to count four things at a time?
