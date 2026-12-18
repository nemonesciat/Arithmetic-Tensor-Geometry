# How many products share an address?

## Two shops

One shop sells pieces of lengths 1, 2, 3, 4. The other sells 1, 2, 4, 8. Choose a length for each side of a rectangle. Keep the order. How often can a customer in the same shop match your area?

![Products in the two shops. The powers of two repeat along entire diagonals.](figures/shops90.svg)

Both shops have sixteen orders. In the first shop the area 4 can be ordered three ways. In the second shop the area 8 can be ordered four ways.

Count every order together with every order that matches it, including itself.

## The second count

Let A be a finite nonempty set of positive integers. Write r(n) for the number of ordered pairs from A with product n. Its multiplicative energy is

> E(A) = sum over n of r(n)².

The energy E(A) is the filed bill F of Chapter 87 for a board of ones. Its old bill E was N² for N choices in A.

Each order in a drawer has exactly r(n) choices of partner. Thus E counts ordered quadruples (a,b,c,d) in A with ab = cd.

In the first shop the counts in increasing order of area are 1, 2, 2, 3, 2, 2, 1, 2, 1. The squares give 32. In the second they are 1, 2, 3, 4, 3, 2, 1. The squares give 44.

A customer choosing two independent orders uniformly finds an agreement with probability E(A)/256 in these shops. We can hear the difference between a row of integers and a row of powers.

![The two shops distribute sixteen orders among nine and seven drawers.](figures/price90.svg)

## The room a product needs

Let N count the choices in A and let M count the distinct products. Spread the N² orders among the M occupied drawers. If each drawer carried the mean, its reading would be N²/M.

### Result 90.1    A lower bound for the product set

By the calculation on [page 1567 (Chapter 87)](87-interference.md),

> E(A) = N⁴/M + sum of squared departures.

The sum is over occupied drawers only. It follows that M is at least N⁴/E(A). In the first shop this gives eight, against an actual nine. In the second it gives at least six after rounding, against seven.

There is a ceiling too. Once a and b and c have been chosen, the equation determines d. There are at most N³ agreements. Positivity has quietly done some work here.

## Turn a product into a slope

Divide ab = cd by bc. The two points (c,a) and (b,d) have equal slope from the origin. Every pair of points on one such ray gives an agreement in return.

![The lattice square of side four with three rays marked, including the ray through (2,1).](figures/rays90.svg)

At slope one there are four points. Slopes 2 and 1/2 have two each. The remaining eight points are alone on their rays. The squares give 16 + (4 + 4) + 8 = 32.

The first count sorted rectangles by area. The second sorted arrows by direction. Why should a greatest common divisor now enter the count?

## Follow one agreement across the room

We have two ways of counting 32. Find the particular agreement 2 times 4 equals 4 times 2 in each picture. At the counter it is one of four ordered choices of partners in drawer eight. On the floor it joins (4,2) to (4,2). It has become a point paired with itself.

Try changing only the order of the second purchase.

![The same drawer supplies agreements on three different rays.](figures/trial1566.svg)

| First | Second | Points (c,a) and (b,d) | Slope |
| --- | --- | --- | --- |
| 2 × 4 | 4 × 2 | (4,2) (4,2) | ½ |
| 2 × 4 | 2 × 4 | (2,2) (4,4) | 1 |
| 4 × 2 | 4 × 2 | (4,4) (2,2) | 1 |
| 4 × 2 | 2 × 4 | (2,4) (2,4) | 2 |

A single drawer broke into three rays. We cannot match a drawer to a ray even though the two totals agree.

To run the journey backwards write two points (x,y), (u,v) on one ray. Their equal slopes say yu = xv. Hand the clerk the two orders (y,u) and (x,v). We recovered all four labels in their original positions. This is why the change of picture loses no agreements.

## Workshop

### 1    The first shop

List its distinct products and check the sum of the nine counts.

### 2    Two choices

Compute the energy of any two distinct positive integers.

### 3    A change of scale

Multiply every length by seven. What changes in each count?

### 4    A silent assumption

Why can the three-choice upper bound argument fail if the shop sells length zero?

## Workshop    /    A longer look

### 5    Only the obvious pairs

Show that there are always at least 2N² − N agreements. Give a shop attaining the bound for any N.

### 6    An entire shelf of powers

Take the first N nonnegative powers of two. Count the energy and compare with the upper bound.

### 7    No solution printed    /    A different equality

For two distinct shops A and B count pairs ab with a from A and b from B. Express their energy as a sum of products of two slope counts.

### 8    Investigation    /    A collision entropy

Give drawer n probability r(n)/N². Express the negative base-two logarithm of the agreement probability using E(A). When does it equal the logarithm of the number of products?

## Worked solutions

### 1    The first shop

They are 1, 2, 3, 4, 6, 8, 9, 12, 16. The counts sum to sixteen. Three singletons, five pairs and one triple give 3 + 20 + 9 = 32.

### 2    Two choices

In increasing order the products have counts 1, 2, 1. The squares give six.

### 3    A change of scale

The areas are multiplied by 49 and the slopes stay fixed. Neither operation changes the multiplicities.

### 4    A silent assumption

If c = 0 and ab = 0, every d works. In the shop with 0 and 1 the counts 3 and 1 give ten, exceeding eight.

## Worked solutions    /    A longer look

### 5    Only the obvious pairs

Each ordered pair matches itself and its reversal. These coincide for the N equal pairs. A set of N distinct primes attains the bound by unique factorization. No other unordered pair can supply the same product.

### 6    An entire shelf of powers

The counts are the convolution of two strips of N ones on the exponent axis. Chapter 88 gives (2N³ + N)/3. The fraction of the upper bound therefore tends to 2/3. Replacing two by any integer base greater than one preserves the answer.

### Two descriptions of an order

For 7. In ab = cd with a,c from the first shop and b,d from the second, place a/c and d/b on a common scale. The two counts for a given slope need no longer agree.

For 8. Use the formula for the sum of squared departures from the mean. Equality in the product count asks for equal occupancy of all the drawers that occur.

## A short arrow decides

Along the ray through (4,2) the first integer point is (2,1). Dividing by the greatest common divisor removes the common stretch. The room left for copies depends on the longer coordinate of this first point.

### Notes and sources    /    Classical

Multiplicative energy here counts ordered quadruples and includes coincidences. The quantity in Problem 8 is Rényi entropy of order two. The slope calculation is a finite rearrangement and supplies a second proof of the count.

Let the shop stock every integer through N. Our first instinct might be to list the products. The directions give us a shorter list of questions.
