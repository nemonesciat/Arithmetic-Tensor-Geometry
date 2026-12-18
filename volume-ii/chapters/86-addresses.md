# When two addresses become one

## Four slips and three drawers

Take four slips of paper. Write 1 on each. Label the backs 00, 01, 10, 11. Give them to someone who has three drawers marked 0, 1, 2 and tell her to file each slip under the sum of its two digits.

![Two different slips enter the middle drawer. The outside drawers receive one apiece.](figures/file86.svg)

Ask her to add the contents of each drawer and then square the three answers. She gets six. You had four ones. Their squares gave only four.

Change the sign on the slips whose last digit is 1. Hand them back. This time she gets two.

Did she gain two units the first time, or lose two the second?

We leave the bits of Part IX here. In this part log means the natural logarithm unless a base is specified.

## Let each hand turn its own dial

Put the first digit on a dial z and the second on a dial w. The four slips first read

> 1 + w + z + zw = (1 + z)(1 + w).

The second time they read (1 + z)(1 − w). The two hands can still set their dials independently. In either case the four addresses are distinct. A negative reading has the same square as a positive one.

Now join the hands with a belt so that w must equal z. Read the slips again.

> 1 + 2z + z²          1 − z²

The middle slips arrive together because each has gone through one turn in all. The joint motion has lost the distinction between the two ways of making that turn.

This is ordinary polynomial multiplication. The little belt gives us a way of asking what multiplication does to a tensor.

## Where the two units came from

Leave the outside readings alone. Call the middle ones u and v. Before filing, their contribution was u² + v². Afterwards it is

> (u + v)² = u² + v² + 2uv.

There is our missing pair. When the signs agree we count their meeting twice, once in each order. When they disagree the same two meetings count against us.

### A check with a pencil

Replace the four readings in order by 2, 3, −4, −6. They still form a product. In row order the first hand offers (1,−2) and the second offers (2,3).

The four squares give 65. The drawers read 2, −1, −6 and give 41. The difference is twice the product of 3 and −4.

What if the readings are arrows in the plane? The same expansion gives twice their inner product. Perpendicular arrows can enter the same drawer without changing the bill.

## A drawer we could have kept

Cut another opening in the middle drawer. Let one opening report u + v and the other u − v. Divide both answers by √2.

![The diagonal and the opposite diagonal on the two middle coordinates.](figures/diag86.svg)

> (u + v)²/2 + (u − v)²/2 = u² + v².

We have seen this square before. The first opening looks along one diagonal. The other looks along its perpendicular. Ordinary multiplication keeps the first answer, enlarges it by √2 and never asks for the second.

With u = v the discarded reading is zero. With u = −v the discarded reading is everything the middle pair had to say.

![Transpose interchanges the hidden values while their sum stays fixed.](figures/fold86.svg)

## Can the product tell us the factors?

Turn the four slips over again. Mark the first list of choices (a,b) and the second (c,d). We know the three readings ac, ad + bc, bd.

We have one extra piece of information. The product of the two hidden readings is (ad)(bc) = (ac)(bd). We know it already.

### Result 86.1    The discriminant of two linear factors

> (ad + bc)² − 4(ac)(bd) = (ad − bc)².

The discriminant has returned. It tells us the square of the very reading that the second opening would have supplied before division by √2.

If the middle sum is 5 and the outside readings are 2 and 3, the difference has magnitude one. The hidden pair is 2 and 3 in some order.

The three drawers were insufficient for a general board of four numbers. The promise that it was a product made a fourth measurement available. Can we tell how much squared length the board had before it was filed?

## Turn the middle drawer over

On one side of a card write 2, 5, 3. On the other side draw a square with empty middle positions. Ask two people to fill it. The first puts two above three. The second puts three above two. Has either made a mistake?

The missing readings have sum five and product six. Both orders pass the test. Read each board one row at a time.

![The rows can come from either order of the two factors.](figures/trial1530.svg)

| First hand | Second hand | Top row | Bottom row |
| --- | --- | --- | --- |
| (1,1) | (2,3) | 2 3 | 2 3 |
| (2,3) | (1,1) | 2 2 | 3 3 |

Choose the first board. Its middle readings have squares nine and four. After filing we see twenty-five in their place. The price of losing the order was an increase of twelve. That is twice the product of the hidden readings. By the product promise we could have calculated it from the two outside drawers alone.

Try to fool the clerk. Put zero and five in the middle. The three reports still read 2, 5, 3. The old bill has changed from 26 to 38. Where does this board betray itself?

Its determinant is six. No two hands choosing independently can write it. The missing condition was an area.

## Workshop

### 1    A change of sign

File 1, −1, −1, 1. What changes if the two middle slips are both reversed?

### 2    Two hands

Multiply (2 + z)(1 − 3z). Compare the squared lengths before and after filing.

### 3    A silent meeting

Use the complex readings 3 and 4i. Compare the squares of their separate magnitudes with the squared magnitude of their sum.

### 4    The missing reading

The drawers of a real product read 3, 7, 2. Find the hidden readings.

## Workshop    /    A longer look

### 5    An impossible report

A visitor claims the real product of two lists of length two gave drawers 2, 1, 2. Can we decide without knowing either list? What happens with complex lists?

### 6    Recover a bill

Write the three real readings as A, B, C. Express the original squared length using these alone. Test the formula on 2, −1, −6.

### 7    No solution printed    /    A second filing rule

File by the difference of the digits. Which two readings meet? Can both rules together recover a completely arbitrary board?

### 8    Investigation    /    Three hands

Write eight slips for three independent binary choices. Join all the dials. Which drawer can receive the most slips? What new information would a discriminant have to supply?

## Worked solutions

### 1    A change of sign

The drawers read 1, −2, 1 and then 1, 2, 1. Each gives six. The two middle slips keep their relative sign.

### 2    Two hands

The slips are 2, −6, 1, −3. Their squares give 50. The drawers 2, −5, −3 give 38. The cross term is −12.

### 3    A silent meeting

The two contributions give 9 + 16. The sum has magnitude 5. The real inner product of the arrows is zero.

### 4    The missing reading

Their product is 6 and their sum is 7. Their difference has square 49 − 24 = 25. Halving 7 + 5 and 7 − 5 gives 6 and 1.

## Worked solutions    /    A longer look

### 5    An impossible report

The required square is 1 − 16 = −15. No real pair works. Take complex numbers u and v with sum 1 and product 4, the roots of t² − t + 4. Then (1 + (v/2)z)(2 + uz) gives the claimed report.

### 6    Recover a bill

The middle squares sum to B² − 2AC. Adding the two outside squares gives B² + (A − C)². On the proposed list this is 1 + 64 = 65. The formula needs the product promise. Without it one may add any number to one middle slip and subtract it from the other.

### A second set of labels

For 7. Make a blank two by two square. In the sum filing the northwest and southeast entries are known separately. In the difference filing the other two entries are known separately. Try crossing out one of the outside readings. Is it still needed?

For 8. With three hands use the coefficients of (1 + z)³ to count the routes. In a drawer of size three, knowing a sum and a product is less information than knowing all three elementary symmetric functions.

## A right angle in the bill

The sixth problem gives the original squared length as the square of the middle reading plus the square of the difference of the outside readings. Draw those two quantities as perpendicular sides.

> (a² + b²)(c² + d²) = (ac − bd)² + (ad + bc)².

We have recovered the two-squares identity by asking a clerk to undo the filing. Set z equal to i. The two sides of the triangle are the real and imaginary parts of the product.

### Notes and sources    /    Derived here

The two-squares identity and the rotation of a lattice appeared in Volume I, Chapter 15. The other sign convention comes from conjugating one factor. The discriminant here belongs to an ordinary quadratic. The square is forced by the two possible orders of its roots.

What can we recover when the drawer holds a hundred readings and no one promises us a product?
