# The cost of many copies

[Rank and iteration · four-page book insert](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/Rank-and-iteration.pdf) · [What counts as a copy?](06a-rank-and-iteration.md)

## Can seven become six?

On our triangle the three wires AB, AC and BC have lengths 4, 3 and 5. One shared bit costs 7. The two shortest edges suffice, and any cheaper choice leaves a site isolated. How much do we save by sharing many bits together?

![Three sites connected by edges of lengths 4, 3 and 5. The two shorter edges meet at A.](figures/batchtriangle.svg)

Let C(n) be the least total length of binary wires needed for exact agreement on n independent bits. That means one shared label with 2 raised to the power n possible values. The target has coefficient 1 for each matching triple and zero everywhere else.

We allow parallel wires, one network, and one real linear map at each of the three sites. No extra sites, communication rounds or error terms. We charge for wire length alone. The local maps may be very expensive to describe.

### The result we will prove

For every positive whole number n, the cost per bit C(n)/n is strictly greater than 6. Nevertheless, as n grows, that ratio approaches 6. Every output in this chapter is exact. Only the price per bit is approaching a limit.

## Two bits still cost fourteen

Write x, y and z for the numbers of wires along AB, AC and BC. The cut at A sees x + y bits. The other two cuts see x + z and y + z. Each must see at least n bits, by the rank argument on page 53.

### Count the extra ends

Let a, b and c be the numbers of wire ends above that requirement at A, B and C respectively. For example, a = x + y − n. These are nonnegative integers. Expanding the right side gives an exact account of the cost.

> 4x + 3y + 5z = 6n + a + 3b + 2c

Thus 6n is a lower bound. The identity also tells us what equality requires. Every extra end must disappear.

### A small gap we can close

For two bits, pages 55–57 showed that at least four binary wires are needed. Calling the number of wires W, the number of ends above the requirement is twice W minus six. It is therefore at least two.

> a + 3b + 2c ≥ a + b + c ≥ 2

So the cost is at least 12 + 2 = 14. Two wires from A to B and two from A to C achieve 14 by applying the one-bit construction twice.

Try using the same argument for a hundred bits. The obstacle is that we have not proved a hundred independent copies are the cheapest way to proceed.

## Why equality always fails

Equality in the cost bound requires x + y, x + z and y + z all to equal n. Subtract the equations in pairs. We get x = y = z = n/2. For odd n this already fails because wire counts are whole numbers.

For even n, bundle each edge into a single label with d possible values, where d is 2 raised to the power n/2. Each site holds two labels. Its input and output dimensions are both d². Since the output rank at each cut is d², every local map must be invertible.

![A contraction at A leaves one identical diagonal block for each possible label on BC. Three representative blocks are shown.](figures/manyblocks.svg)

### Repeat the slice test from page 56

Weight the label pairs at A by the entries of any d by d matrix H. Group the rows at B and columns at C by the label they share. Unequal labels give zero. Each equal label gives another copy of H. The resulting matrix has rank d times the rank of H.

For positive even n, d is at least 2. Rank 1 is impossible. Yet selecting one output label at A in the target leaves a rank-one matrix. As on page 57, the reversible maps at B and C preserve rank. This contradiction rules out equality for every finite positive n.

## What would a better plan do?

Imagine putting k binary wires along each edge. We now have three numbers i, j and h. Each names one of the possible k-bit strings on its edge. We may read a string as an ordinary nonnegative integer.

![A sees i and j, B sees i and h, and C sees j and h. Each edge carries one bundled label.](figures/threeviews.svg)

The input has a term for every triple (i, j, h). Site A sees only (i, j). Can we arrange for these two numbers to tell A everything it needs about the third number? We can, if we are willing to discard enough pairs.

### A local rule

Make a public list of desired triples. Each site keeps a pair if it appears on the list in that site’s two positions. It maps every other basis arrow to zero. A discarded pair kills the whole product term.

Two things could go wrong. A pair might occur twice on the list, leaving the site unsure which output label to use. Or three pairs from different entries might fit together into an unwanted triple. Checking that second danger is the heart of our construction.

## The impostor triple

Try the three desired triples below. The name of each row is the output we want all three sites to agree on.

![Red highlights show how the three accepted pairs from different rows create the unwanted triple 000.](figures/impostor.svg)

Read down any one site’s column. No pair repeats. A site that sees an accepted pair knows exactly which row it came from.

### Run the input 000

A sees 00 and says red. B sees 00 and says blue. C sees 00 and says gold. Every test passed. The three outputs disagree.

In this scheme each accepted pair becomes a basis arrow with coefficient 1. Nothing cancels that unwanted term. The table therefore fails even though its three intended rows all work perfectly.

### The design problem

We want many rows, with no repeated pair at a site and no unintended triple that can pass all three checks. The trick will be to give the rows an arithmetic pattern. Each site will be able to check part of the pattern, and those three partial checks will force a single shared answer.

## A list that works

Choose a starting integer s and a step d. Put the three numbers s, s + d and s + 2d on the edges in that order. For our first experiment, allow s = 0 or 1 and d = 0 or 1.

![Four triples 000, 012, 111 and 123 correspond to four start and step labels.](figures/goodrows.svg)

### Read the shared label from any pair

A sees the start and the next number. Subtract to get the step. B sees the start and the last number. Halve their difference. C sees the last two numbers. Subtract to get the step, then subtract it once more from the middle number to recover the start.

For example, C sees (2, 3). The step is 1. The start must have been 1. All three sites on that row output the label (1, 1).

Reject any pair giving a fractional step or values outside the allowed lists. Any accepted pair determines the row. Could the wrong three pairs still fit together? Try every input beginning with 0. The next page gives a proof that also works for much longer lists.

## Three witnesses to one step

Suppose the input is (i, j, h) and every site accepts its pair. Each computes the step of the row it believes it sees. Call those three proposed steps a, b and c.

> a = j − i       b = (h − i)/2       c = h − j

Adding the first and last differences cancels j. The three proposed steps always satisfy the same relation.

> a + c = 2b

![Steps 0, 1 and 2 permit a false midpoint. Keeping only 0 and 1 rules out any distinct endpoints with an allowed midpoint.](figures/steps.svg)

If a and c are different and each is 0 or 1, their midpoint is one half. B would reject it. Thus all three steps agree. They now give the same starting number i as well. Every surviving input is a desired row and each row occurs once.

### A rule for larger lists

We can use any set S of allowed steps in which a + c = 2b forces a = b = c whenever all three belong to S. Such a set is called free of nontrivial three-term arithmetic progressions. Zero itself is a perfectly good step.

## A circle supplies the steps

How do we find a large set of numbers with no forbidden midpoint? For a moment, replace numbers by arrows. Select points at the same distance from the origin. What happens to the midpoint of two different points?

![Two points u and v at radius five have coordinates (3,4) and (4,3). Their midpoint lies inside the circle. A magnified chord is shown separately.](figures/chord.svg)

Write Q for squared Euclidean length as in Chapter 3. Apply the parallelogram law to u and v. If Q(u) and Q(v) both equal R, divide by four and rearrange.

> Q((u + v)/2) = R − Q(u − v)/4

For different endpoints the last term is positive. The midpoint falls strictly inside. In the example, R = 25 and the midpoint has squared length 24.5.

### Which property did we need?

The formula uses the quadratic exponent. The geometric conclusion needs only that the boundary contain no straight segment, a property called strict convexity. The Euclidean choice also gives us integer squared lengths on integer coordinates. We will exploit that extra fact when counting points.

## Pack the coordinates into digits

A sphere gives us vectors. Our wires need integers. We need a way to encode a vector as one integer without inventing new midpoint relations.

Take the four points (0, 5), (3, 4), (4, 3) and (5, 0) on the circle of radius 5. Encode (x, y) as 12x + y. Think of x as the number of full cartons of a dozen eggs and y as the loose eggs.

![The four equal-radius points encode as 5, 40, 51 and 60.](figures/cartons.svg)

### Why a dozen?

Adding any two loose counts gives at most 10. Even doubling a loose count cannot fill a carton. So when we add two codes, the low digit never carries into the high digit.

Suppose the sum of two codes equals twice a third. Take remainders modulo 12. The loose counts must agree on both sides. Subtract those counts and divide by 12. The carton counts must also agree. So the third point is the coordinate-by-coordinate midpoint of the others.

Page 78 rules that out unless all three points coincide. The four integers 5, 40, 51 and 60 are therefore safe to use as steps.

## Find a crowded sphere

Try every pair of coordinates from 0 through 5. That gives 36 points in a square grid. Group the points by the integer x² + y².

![A six by six grid highlights the four points at squared distance 25 from the origin.](figures/crowded.svg)

In higher dimensions we cannot easily draw the spheres. But we can still count the points and the possible squared distances. At least one sphere must hold at least the average number of points per distance. This is the pigeonhole principle.

### Count in any dimension

Take t coordinates, each chosen from 0 through m − 1. There are m raised to the power t vectors. The squared distance is an integer between 0 and t(m − 1)² inclusive. For positive integers t and m that gives at most t times m² possible distances.

Some sphere therefore contains at least the total number of vectors divided by tm². We do not have to guess its radius. We can take a distance with the largest count.

The small drawing shows the grouping rule. The advantage appears when t is large, because the number of vectors then grows much faster than the number of groups.

## Count the bits, one line at a time

Here is one convenient choice of parameters. It favors a short proof over an efficient implementation. Let t be an integer at least 3 and take m = 2 to the power t. Each of the t coordinates needs t bits.

### How many steps survive?

We start with t² bits of choice. Grouping by squared length costs at most the base-two logarithm of tm². Since t is at most 2 to the power t, that logarithm is at most 3t. We can keep exactly 2 raised to the power (t² − 3t) points from one sphere. Discarding extra points cannot introduce a forbidden midpoint.

### How many bits hold a step?

Use base 2m. Every digit is below m, so no sum of two digits carries. Each digit occupies t + 1 bits. All t digits occupy L bits in total.

> L = t(t + 1) = t² + t

The leading digit is below half the base. Hence each encoded step is less than half of 2 raised to the power L. The no-carry proof on page 79 works one digit at a time, so these steps have the required midpoint property.

### How many starting values?

Use every L-bit starting integer, from zero to one less than 2 raised to the power L. The largest wire label is the start plus twice the step. Both summands fit in L bits. Their sum fits in L + 1 bits.

## A block that beats seven

Bundle k = L + 1 binary wires along each of the three edges. The start contributes L bits of choice. The step contributes t² − 3t bits. Every pair of choices gives one distinct shared label. We can number the chosen steps in increasing order to give them binary names.

> n = 2t² − 2t       k = t² + t + 1

All three edges together cost (4 + 3 + 5)k = 12k. Compare this with the cost 7n of repeating the one-bit plan.

![For t equal to 16 the block uses 273 bits per edge, yields 480 shared bits and costs 3276 instead of 3360.](figures/batchbill.svg)

### Check the arithmetic

At t = 16 each step uses 16 digits of 17 bits. The start has 272 bits of choice. Our conservative count guarantees 256 − 48 = 208 bits of step choices. That gives 480 shared bits at a cost of 3,276. Dividing gives 6.825 per bit, saving 84 units of length in this block.

We have proved that this price is achievable. We have not computed the cheapest possible 480-bit network. Nor have we listed its enormous lookup tables. The proof guarantees that suitable tables exist.

## Why the limit is exactly six

For the blocks we built, subtract 6n from 12k using the two formulas on page 82. What remains is 24t + 12. The excess per shared bit is therefore

> (24t + 12) / (2t² − 2t).

Divide top and bottom by t². The numerator tends to zero, while the denominator tends to 2. So these block prices approach 6 from above.

### What about the sizes we skipped?

Choose any positive tolerance. Fix one block of b shared bits whose price per bit is within half that tolerance of 6. Once chosen, the block size stays fixed.

For any requested number N of shared bits, use as many complete blocks as fit. Supply each leftover bit at cost 7. Fewer than b bits remain, so the leftovers add less than b units above the baseline of 6 per bit.

> C(N)/N ≤ 6 + half the tolerance + b/N

For sufficiently large N the last term is smaller than the other half of the tolerance. This proves the upper bound for all large orders. Page 72 gave the matching lower bound of 6 per bit.

### One distinction worth remembering

Every finite network costs strictly more than 6 per bit. No positive gap above 6 survives at every size. The greatest lower bound, or infimum, is 6. There is no finite size that attains it.

## What the construction proves

### What the local maps actually do

Each site has one basis arrow per pair of incident edge labels. Send an accepted pair to the basis arrow named by its row. Send all other pairs to the zero vector. Extend the rule linearly, just as on page 49. No site checks another site’s answer.

Page 77 showed that every surviving product term corresponds to a listed row. Each listed row occurs exactly once. The resulting tensor is the exact agreement tensor. We used no cancellation between different input terms.

### What researchers call this

The subrank of a tensor is the largest number of matching labels one can obtain by local linear maps. Our triangle with equal edge dimensions is the matrix multiplication tensor, up to the order of its labels. With k bits on each edge it is the product of k copies of the one-bit triangle.

Our construction produces n shared bits with n/k approaching 2. The cut bound forbids more than 2k bits. In the language of subrank, the number of extractable labels grows at a rate approaching two bits per copy. [6]

### How this fits the book

The midpoint proof is an adaptation of Behrend’s construction and the triangle construction used in additive combinatorics. [5] The result here concerns one exact network. Page 59 discusses a lower bound for a broader approximation problem. Our construction does not prove that general theorem.

## Workshop   Try to fool the sites

### 1   The smallest failure

Allow starts 0, 1 and 2 and steps 0, 1 and 2. Test the input (2, 2, 4). Which row does each site believe it sees? Which site disagrees with the others about the start?

### 2   A carry sneaks in

Take (0, 2, 1), (1, 0, 2) and (1, 2, 0). Check that they lie on the same sphere. Encode each as a three-digit base-3 number. What goes wrong? Try base 6 instead.

### 3   No equality at four bits

Suppose a network for four shared bits cost 24. How many binary wires would each edge have? For a nonzero contraction at A, what is the smallest rank the repeated blocks can have?

### 4   Another triangle

Use a triangle with side lengths 5, 5 and 6. What is the one-bit minimum? What is the limiting cost per bit for the same exact model? Which parts of the proof use the triangle’s shape?

### 5   How soon do we save?

For the particular block formulas on page 82, find the first integer t at least 3 for which 12k is smaller than 7n. This asks about our guarantee. A more efficient construction may win earlier.

## Solutions   The traps

### 1   The smallest failure

The input (2, 2, 4) passes all three local checks. A sees (2, 2) and chooses start 2, step 0. B sees (2, 4) and chooses start 2, step 1. C also sees (2, 4), but these are the middle and last positions. It chooses start 0, step 2. All three outputs differ.

The proposed steps 0, 1 and 2 are equally spaced. That is exactly what our choice of step set had to prevent.

### 2   A carry sneaks in

Each vector has squared length 5. In base 3 the place values are 9, 3 and 1. The encoded numbers are 7, 11 and 15. They satisfy 7 + 15 = 2 × 11. But adding the endpoint vectors gives (1, 4, 1), while doubling the middle vector gives (2, 0, 4).

The two raw digit lists encode the same integer. Carrying concealed their difference. In base 6 the place values are 36, 6 and 1. The codes become 13, 38 and 48. Now 13 + 48 differs from twice 38. There is no false midpoint.

### 3   No equality at four bits

Equality would put two binary wires on each edge. Each edge label would have four possible values. Every nonzero contraction leaves four copies of the same nonzero block, so its rank is at least 4. A block with only one nonzero entry reaches 4.

## Solutions   Rates and sources

### 4   Another triangle

The two shortest edges cost 10 together. They suffice for one bit. Assign weight 2 to the vertex where those two meet and 3 to each other vertex. The weights sum to 8, giving a lower bound of 8 per bit by the same cut argument.

The labels and local rules make no use of the lengths. Each block now costs 16k, so the price per bit approaches 8 as k/n approaches one half. The argument for filling leftover bits still works, with at most two extra units per leftover bit.

### 5   How soon do we save?

Substitute the formulas on page 82. The saving is 7n − 12k = 2t(t − 13) − 12. This is negative for t from 3 through 13 and positive at t = 14. That block supplies 364 bits for 2,532 units, saving 16.

### Further reading

[5] Yufei Zhao, Graph Theory and Additive Combinatorics, MIT lecture notes, sections 2.4 and 2.5. The triangle construction and Behrend’s method are the main ingredients in pages 74–82.

[6] Swastik Kopparty, Guy Moshkovitz and Jeroen Zuiddam, Geometric Rank of Tensors and Subrank of Matrix Multiplication, 2020. See the introduction for subrank and the distinction between exact and border questions.

The chapter proves its limiting claim directly. Its large numerical examples are existence bounds. No claim is made that they are optimal at their particular finite sizes.
