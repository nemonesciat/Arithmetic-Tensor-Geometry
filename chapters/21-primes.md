# How do the primes supply the terms?

## A multiplication table with holes

Make two lists. Start the first with 1 and keep doubling. Start the second with 1 and keep tripling. Stop each list after four entries. Multiply each entry of the first list by every entry of the second.

![A four by four table multiplies powers of two across the columns by powers of three down the rows. Twelve lies at the intersection of four and three.](figures/powers21.svg)

Find 12. Its column supplies 4 and its row supplies 3. Find 18. This time the column supplies 2 and the row supplies 9.

### Which holes can we fill?

Consider three missing numbers, 16, 81 and 5. We can get 16 by adding a column and 81 by adding a row. What would we have to add to reach 5?

Even if we kept extending both lists forever, every entry except 1 would be divisible by 2 or 3. To reach 5 we need a third list.

Before we add another direction, look for a repeated entry. Can you be sure that two different addresses will never produce the same number, however far the table grows?

## Why an address is unique

Suppose two addresses give the same entry. If one uses more factors of 2 than the other, cancel all the twos on the shorter side from both products. One side is now even and the other is odd. Impossible. The numbers of twos agree. Cancel them and the powers of 3 must agree as well.

For many primes we need the same argument with divisibility in place of parity.

### The rule behind cancellation

If a prime p divides a product ab and does not divide a, then p divides b. Page 856 proves this from scratch. It writes 1 = up + va with integers u, v. Multiply by b. Then p divides both terms of upb + vab, so p divides b.

Reduced modulo p, the same equation says v is an inverse of a, as on page 226. One can also obtain it by the ordinary Euclidean algorithm. Since the greatest common divisor of a and p is 1, reading the divisions backward writes 1 as an integer combination of a and p. The coefficient of a is its inverse modulo p.

If p divides a longer product, apply the two-factor rule repeatedly. It must divide one of the factors.

### From a number to a list

Every integer greater than 1 is prime or splits into two smaller positive integers greater than 1. Repeated splitting stops because the factors decrease along every branch. Two prime lists giving the same number must match. Pick a prime on one side, find it on the other by the rule above, cancel and repeat.

The integer 1 has the empty list. That convention will supply the first term of every product we build.

## Add a direction for five

Take three short lists. Allow zero, one or two copies of 2. Allow zero or one copy each of 3 and 5. Instead of drawing a box in space, put its two layers side by side.

![The first layer contains 1, 2, 4, 3, 6 and 12. Multiplying by five makes a second layer with six new entries.](figures/layers21.svg)

An address now gives three exponents. The address (2, 1, 1) means two twos, one three and one five. Its entry is 60.

### What changed when we added a layer?

The new layer is a scaled copy of the old one. If we flatten the two layers into two rows, the second row is five times the first. The matrix has rank one. Yet the number of distinct integers has doubled.

There is no conflict with page 52. Rank counts independent directions in a space of rows. Our present question counts different numerical entries. A single direction can carry many different numbers.

### Change the entries again

Replace each number n by its reciprocal square. What happens to the second row? Predict the scale factor before you calculate. Then find the new entry at (2, 1, 1).

## A sum that factors

The second layer now weighs 1/25 as much as the first. The weight at 60 is 1/3600. We could also have found it from the three individual choices.

> 1/16 × 1/9 × 1/25 = 1/3600.

This works because taking a reciprocal square respects multiplication. More generally, for positive a and b and real s,

> 1/(ab)^s = (1/a^s)(1/b^s).

### Add the twelve weights

Start with the weights for 1, 2 and 4. Choosing a factor of 3 makes another copy of that list scaled by 1/9. Adding both copies multiplies the first total by 1 + 1/9. The two layers do the same thing with 1/25.

> (1 + 1/4 + 1/16)(1 + 1/9)(1 + 1/25) = 91/60.

The entire calculation is the distributive law. Each term in the expanded product comes from one choice in every list.

### Where the tensor went

Page 43 called the list of all pairwise products a tensor product. Here we have taken three lists and summed all entries of their tensor product. The sum is the product of the three separate sums.

The algebra would still work if some numerical entries repeated. Unique factorization is what lets us read the answer as a sum over distinct integers.

## Let one list run forever

Fix a prime p. First allow at most K copies. For convenience call the weight of a single copy r = 1/p^s. In this chapter take s real and greater than 1 unless we explicitly change it.

![The weights of successive powers of two at exponent two are 1, one quarter, one sixteenth, one sixty-fourth and one two-hundred-fifty-sixth.](figures/list21.svg)

Each extra copy multiplies the weight by r. So the sum through K copies is the geometric sum on page 339. Since 0 < r < 1, letting K grow gives a finite total.

> 1 + r + r² + … = 1/(1 − r).

This number is the Euler factor at p for the ordinary zeta series. It accounts for every possible exponent of that prime, including zero.

### Two numbers to remember

At s = 2 the factor for 2 is 1/(1 − 1/4) = 4/3. The factor for 3 is 1/(1 − 1/9) = 9/8. Their product is 3/2.

We have multiplied two perfectly good numbers. Why should the answer be the total weight of every positive integer made from twos and threes? The original table was finite. Its rows and columns now go on forever.

## Grow a box before taking a limit

Keep the primes 2 and 3. Allow at most K copies of each. For K = 2 we get nine entries. For K = 3 we get sixteen. Every old entry stays in place.

![Three nested boxes in the exponent grid contain four, nine and sixteen addresses. The address of twelve enters the middle box.](figures/box21.svg)

For each K the sum over the box is the product of two finite geometric sums. As K grows, the factors approach 4/3 and 9/8 at s = 2. The boxes therefore approach a total of 3/2.

### Why can we multiply the limits?

Let A and B be the two full list totals. Write a and b for their partial sums. The missing part of the product is

> AB − ab = (A − a)B + a(B − b).

The first gap tends to zero and B is fixed. The second gap tends to zero and a never exceeds A. So the missing part tends to zero. Repeating this argument handles any fixed finite number of lists.

Every particular address eventually enters a box. Any finite collection of addresses fits in a single box. Take K to be the largest exponent you see in that collection.

## Which terms have we bought?

Choose an integer cutoff P of at least 2. Use all primes up to and including P. Multiply their full Euler factors and call the answer A(P, s).

The dark boxes show what we get with just 2 and 3.

![Integers from 1 through 20 are marked when their only prime factors are two and three. Five is the first gap, while eighteen is included.](figures/holes21.svg)

For P = 3 the first missing integer is 5. Yet 18 is present. Even a number as large as 1024 is present. We have restricted which primes may occur. Their exponents have no upper limit.

### A guarantee inside the irregular pattern

Every integer from 1 through P is included, since no prime factor can exceed the number it divides. To include this whole initial stretch at once, take a box large enough for its finitely many addresses.

Every entry of every finite box is also a positive integer. Each occurs once. The total weight of that box can never exceed ζ(s), since the latter includes all positive integers with positive weights.

We now have a lower bound and an upper bound. They do not require knowing the exact location of a single gap beyond P.

## The gap is at most a tail

Write S(P, s) for the ordinary sum of 1/n^s from n = 1 through P. The preceding page gave two comparisons for finite boxes. Letting the boxes grow preserves the inequalities.

> S(P, s) ≤ A(P, s) ≤ ζ(s).

![Three totals on a line show the ordinary partial sum below the product, with the full sum above both.](figures/gap21.svg)

Subtract the middle quantity from the rightmost. The missing weight in the prime product satisfies

> 0 ≤ ζ(s) − A(P, s) ≤ ζ(s) − S(P, s).

By page 340 the ordinary series converges. Its tail can be made smaller than any positive tolerance by choosing P large enough. The prime product must then be just as close to ζ(s).

### Two limits, in order

First we held the prime list fixed and let each exponent grow. Then we allowed the list of primes to grow. We never had to distribute one infinite expression across another in a single step.

A common worry is that some large numbers entered the product too early. Positivity kept those extra terms within the upper bound. Unique factorization kept us from counting any of them twice.

## The Euler product

We can now write the result in its usual compact form. The capital Greek letter Π asks us to multiply factors. Here p runs through the positive primes.

> ζ(s) = Π 1/(1 − 1/p^s),     s > 1.

To read the right side, take the factors for 2, 3, 5, 7 and so on in increasing order. The product means the limit of these finite products. Page 357 proves that the limit exists and identifies its value.

### Read it backward

The left side attaches a weight to each positive integer. The right side offers a separate choice at each prime. To find the term for 45, choose no twos, two threes, one five and no copies of any other prime.

> 1 × 1/9^s × 1/5^s = 1/45^s.

Only finitely many choices in any integer address differ from 1. The box argument explains why the expansion needs no extra term for a supposed integer with infinitely many prime factors.

### What the formula uses

The distributive law made all the combinations. Arithmetic gave each integer a unique address. Convergence allowed us to pass from boxes to the entire series. Keeping these three jobs separate will help when we change the arithmetic.

## How accurate are five factors?

Set s = 2. Each prime p now supplies the fraction p²/(p² − 1). Start with 4/3 and multiply by one new fraction at a time.

![For prime cutoffs two, three, five, seven and eleven, the cumulative product rises from about 1.33333 to 1.60834.](figures/product21.svg)

After three primes the product is exactly 25/16. It already includes the weights of 25, 60 and 3600. The first missing integer is 7.

### Give the decimal a guarantee

After five primes we have A(11, 2) = 29645/18432. The next prime is 13. Since 12 adds no new prime, A(12, 2) is the same product. Use P = 12 on page 357 and the telescoping bound on page 337.

> A(11, 2) ≤ ζ(2) ≤ A(11, 2) + 1/12.

The printed digits in the table describe the finite product. The inequality tells us how much uncertainty remains about the full series. These are different promises.

### A small puzzle

At the exponent s = 1 each individual factor p/(p − 1) is still a finite number. Could the product of all those factors have a finite ceiling?

## The boundary sees infinitely many primes

Set s = 1 for this page and the next. Each prime list still has a geometric ratio 1/p smaller than one. We can multiply any fixed finite number of these list totals just as on page 355.

The lower bound on page 357 used only the fact that every integer through P appears. That argument survives.

> 1 + 1/2 + … + 1/P ≤ A(P, 1).

The harmonic sums grow beyond every ceiling by page 335. The finite prime products must do the same.

### Suppose the primes ran out

If there were a largest prime, increasing P past it would never change the product again. The result would be a fixed finite number. The inequality would put a ceiling over the harmonic sums. That is impossible.

We have proved that there are infinitely many primes.

### What did we learn about their spacing?

An infinite list can grow so quickly that its reciprocals have finite sum. For example the powers 2, 4, 8, 16 and so on give reciprocal sum 1. Could the primes, taken as a whole, be that sparse?

Try covering the tail of the prime reciprocals with a budget of one half. We will see what such a budget would do to the product.

## Half a unit would be too little

Suppose the sum of the reciprocals of the primes converged. Choose a cutoff B so that all prime reciprocals beyond B together sum to less than 1/2.

Look at the factors 1 − 1/p for primes beyond B. These are the denominators in the Euler product. How small can their product get?

### The most we can lose

Start with 1. Each time we multiply the current number C by 1 − 1/p, we lose C/p. Since C stays between zero and one, the loss is at most 1/p.

![Starting at one, three successive multiplications remove a fraction of the remaining strip. Each loss is at most the same fraction of the original strip.](figures/loss21.svg)

For any finite stretch of primes beyond B, all losses together are less than 1/2. The remaining product exceeds 1/2. Taking its reciprocal gives a number smaller than 2.

So A(P, 1) would stay below twice A(B, 1) for every P beyond B. Page 360 showed that no such ceiling exists.

The sum of the reciprocals of the primes diverges. This says something about the whole list. It gives no particular distance to the next prime.

## What changes on the square grid?

Return to real s > 1. On page 342 we wrote Z(s) for the Gaussian series. Its coefficient c(n) counts the dots of squared length n divided by four. The ordinary series had coefficient 1 at every n.

![The coefficients at the powers from exponent zero to four are constant for two, alternating for three and increasing by one for five.](figures/local21.svg)

Take the primes 2, 3 and 5. At 2 every exponent has one choice after dividing out the four units. At 3 an odd exponent is impossible. At 5 the exponent k gives k + 1 choices. These are the three rules from page 282.

### A condition we should check

Can we still multiply lists? For numbers a and b with no common prime factor, all the choices for a and b belong to separate primes. The counting rule gives

> c(ab) = c(a)c(b) when a and b are coprime.

We need the restriction. For instance c(5) = 2 and c(25) = 3. Counting two separate lists for 5 would incorrectly predict four choices.

Our plan is to use one list for each ordinary prime, with the coefficient for every power already included in that list.

## Three kinds of prime list

Fix a prime p and put r = 1/p^s. The contribution at its kth power is c(p^k) times r^k. Begin with k = 0, which gives 1.

### The prime 2

All coefficients are one. The old list survives intact.

> 1 + r + r² + … = 1/(1 − r).

### A prime leaving remainder 3 modulo 4

Such a prime stays prime in the Gaussian integers. Only even exponents occur in a norm. Keep every second entry, starting at 1.

> 1 + r² + r⁴ + … = 1/(1 − r²).

### A prime leaving remainder 1 modulo 4

This prime splits into two conjugate Gaussian primes. Either one can contribute another factor of p to the norm. We get

> 1 + 2r + 3r² + 4r³ + … = 1/(1 − r)².

Why the square on the right? Give each of the two Gaussian primes its own geometric list. Their product has one contribution for every ordered pair of exponents. To see the coefficient of r³, find all pairs whose entries add to three.

The next page checks that counting the diagonals of this infinite table gives exactly the same total as counting squares.

## Read along the diagonals

Write i and j for the numbers of copies of the two Gaussian primes. At address (i, j) the weight is r raised to i + j. The highlighted diagonal contains four ways to reach a total of three.

![A table of exponent sums has a diagonal of four entries equal to three. The axis labels run from zero to four.](figures/diag21.svg)

There are k + 1 pairs with i + j = k. Choose i anywhere from 0 to k. Then j is fixed.

### Why the two orders agree

The square 0 ≤ i, j ≤ K fits inside the triangle i + j ≤ 2K in the nonnegative quadrant. The triangle i + j ≤ K fits inside the square. Every entry is positive.

The square totals approach 1/(1 − r)² by the product argument on page 355. The triangle totals have the same limit by containment, just as the disks and squares did on page 345.

### Put the lists together

Multiply the appropriate factors on page 363 over primes through P. Every coefficient appears correctly by page 362. The product includes every term of Z(s) through P and is bounded above by Z(s). Its missing weight is at most the tail of that convergent series. This proves the Gaussian Euler product.

## The old votes return

Compare the Gaussian factor at each prime with the ordinary one. Divide the former by the latter. Keep r = 1/p^s.

![The ratios of the Gaussian to ordinary factors are one for two, one over one plus r for inert primes and one over one minus r for split primes.](figures/quotient21.svg)

For example, when p leaves remainder 3, cancel 1 − r against the same factor in 1 − r² = (1 − r)(1 + r). The result is 1/(1 + r).

Recall the votes χ on page 284. An even number gets 0. An odd number gets 1 or −1 according to its remainder modulo 4. We can write every entry in the last column by one rule.

> ratio at p = 1/(1 − χ(p)r).

### A new question about an old sum

The votes also gave c(n) as the sum of χ(d) over the positive divisors d of n. Could the entire Gaussian series be the ordinary series times a second series made from those votes?

We have to be careful. The votes include minus signs. Our argument about adding extra positive terms no longer applies directly. We will keep the sums finite until we can bound every omitted contribution, regardless of sign.

## Multiply on a finite sheet

Write L(s) for the sum of χ(d)/d^s over the positive integers d. Its opening terms are

> L(s) = 1 − 1/3^s + 1/5^s − 1/7^s + …

The sum of the absolute values is bounded by ζ(s). To see why the signed series converges, collect positive terms in one list and magnitudes of negative terms in another. Both totals increase under the same finite ceiling. Subtract their limits.

### Put the lists on two axes

In column m put 1/m^s. At row d put χ(d)/d^s. Their product is χ(d)/(md)^s. Look for every entry whose denominator comes from md = 6.

![The four cells with product six have row and column addresses (1,6), (2,3), (3,2) and (6,1). Their votes sum to zero.](figures/divisors21.svg)

The rows are the divisors 1, 2, 3 and 6. Their votes are 1, 0, −1 and 0. The total is zero, as expected for c(6).

For any n the cells with md = n give exactly c(n)/n^s. But these groups cut across the square edges of a multiplication table. How can we control the pieces we leave out?

## Count the cost of changing order

In the K by K table the total is the product of the two partial sums. The cells with md ≤ K contain exactly the first K divisor groups. Their sum is the first K terms of Z(s).

![In a ten by ten table the cells with product at most ten include the full three by three corner. All omitted cells lie beyond the corner in at least one direction.](figures/corner21.svg)

Choose a positive integer H, then take K at least H². Every cell with m and d both at most H survives. Each omitted cell has m > H or d > H.

### Ignore signs to bound the error

Let T be the ordinary zeta tail after H. In columns beyond H the column weights sum to at most T. The absolute row weights sum to at most ζ(s). The strip costs at most Tζ(s). The same holds for rows beyond H. Counting the overlap twice is safe.

Thus 2Tζ(s) bounds the error. We can make it arbitrarily small by increasing H. The product tends to ζ(s)L(s) by page 355, since the signed partial sums stay bounded in magnitude by ζ(s). Hence

> Z(s) = ζ(s)L(s).



## Workshop • follow a factor

### 1   A new address

Make a box from the primes 2, 3 and 5 with each exponent allowed to run from 0 through 2. How many entries are there? What is the largest? Does every smaller positive integer occur? Find the address of 180.

### 2   A missing prime

At s = 2 multiply the factors for 2, 3 and 5. Without adding any more factors, use the first missing prime and page 337 to give an upper bound for ζ(2). Explain why you can include 6 in the initial stretch.

### 3   A sparse list

Suppose someone claims that from some integer j onward, the jth prime is at least 2^j. Show that page 361 rules this out. Does the argument say that the inequality fails at every large index?

### 4   A coefficient two ways

Find c(45) using the prime lists. Then recover it by collecting the cells with md = 45 from the signed table. Which rows cancel?

### 5   Check the error budget

At s = 2 take H = 100 in the proof on page 367. Use the ceilings on pages 336 and 337 to bound the difference between the two finite totals. How large must K be for that proof to guarantee the bound?

## Solutions • which terms occur?

### 1   A new address

There are three choices for each of three exponents, giving 27 addresses. The largest entry is 4 × 9 × 25 = 900. The integer 7 is absent, as is 8. The first needs a new prime and the second needs a larger exponent. We have 180 = 4 × 9 × 5, so its address is (2, 2, 1).

### 2   A missing prime

The product is (4/3)(9/8)(25/24) = 25/16. Every integer through 6 uses only these three primes. In particular 6 comes from one 2 and one 3. The first missing number is 7, so the missing weight is at most the ordinary tail after 6.

> 25/16 ≤ ζ(2) ≤ 25/16 + 1/6 = 83/48.

### 3   A sparse list

If the claim held from an index J onward, every prime reciprocal from that point would be at most 1/2^j at index j. The geometric tail has a finite sum. Adding the finitely many earlier terms would give a finite sum for all prime reciprocals. This contradicts page 361.

Thus for every proposed starting index there is a failure at or beyond that index. There are infinitely many failures. The argument alone gives no verdict at a specified large index.

## Solutions • how the votes combine

### 4   A coefficient two ways

Since 45 = 9 × 5, the exponent of 3 is even and contributes one choice. The single 5 contributes two. Their product is 2.

The rows for the six divisors 1, 3, 5, 9, 15 and 45 give the votes 1, −1, 1, 1, −1 and 1. Pair 1 with 3 and 5 with 15. The two remaining rows, 9 and 45, both give 1.

### 5   Check the error budget

The ordinary tail after 100 is at most 1/100. Also ζ(2) is at most 2. The bound on the difference is therefore 2 × (1/100) × 2 = 1/25 whenever K is at least 10,000.

This controls the error between two ways of cutting off the table. Each finite total still has its own distance from its infinite limit.

### A question to carry forward

We have spent a chapter taking advantage of the rule that a product of numbers gives a product of weights. On the square grid our most familiar quantity is a sum, x² + y².

Choose a number q strictly between zero and one. Give a dot the weight q raised to its squared distance. The exponent law says

> q^(x² + y²) = q^(x²) × q^(y²).

The two coordinates now supply independent lists. What will happen if we multiply their totals and then collect the very same dots by circles? This time the origin has a perfectly good weight.
