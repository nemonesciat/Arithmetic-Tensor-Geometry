# What survives compression?

## Seven equal readings

Write a seven in each of seven places. Leave the first alone. At every other place write its old value minus the old value of its parent in the drawing.

![A root with two children and four grandchildren. Each nonroot reports its difference from its parent.](figures/tree85.svg)

The new list reads (7,0,0,0,0,0,0). Send the first entry. To recover a child add its difference to the recovered parent. Two rounds of additions restore the whole list.

We could have subtracted the first score from all the others. Or we could have subtracted each immediate predecessor. All three recipes give the same answer on seven equal inputs.

Send a unit error into the machine. The three recipes begin to disagree. Which machine would we trust with a million readings?

## The fan and the line

Number the root one. In the fan every other vertex is a child of the root. A unit input at the root produces one at the root and minus one everywhere else. The forward norm is at least √m on m vertices. A single unit at the receiver’s root lights everything, so the inverse norm is also at least √m.

In a line, send a one at every position of the receiver. We get 1,2,3 and so on up to m. The input norm is √m. The final half of the list has at least m/2 entries of size at least m/2.

![A fan uses the same parent repeatedly. A line uses many additions in succession.](figures/wires85.svg)

Thus the inverse norm of the line is at least m/√8. Both condition numbers grow at least linearly. The lower bound we wanted to approach was only √m.

## Do the subtractions from the bottom

Use the tree with parent of j equal to the integer part of j/2 for j greater than one. This rule works even when the last row of children is incomplete.

Perform subtractions in descending order of j. Each parent still has its original score. The board A is triangular with diagonal ones. It has determinant one. Its inverse B adds along the path from the root.

For any input x an edge from i to j contributes

> (x_j − x_i)² ≤ 2x_j² + 2x_i².

Each vertex meets at most three edges. The root meets at most two and contributes one additional copy of its square. Consequently

> ‖Ax‖² ≤ 6 ‖x‖².

The forward operator norm stays bounded even when we add a million vertices. How many times can an error be used in the reverse calculation?

## A square root for the whole tree

Let h be the greatest number of edges on a path from the root. The vertices at depth j begin at 2^j, so h is the integer part of log m. Each output of B is the sum of at most h + 1 inputs. By Cauchy’s inequality its square is at most (h + 1) times the sum of their squares.

Add over the m outputs. No input occurs more than m times.

> ‖By‖² ≤ m(h + 1) ‖y‖².

### Result 85.1    The cost of a tree

> √m ≤ κ(A) ≤ √[6m(h + 1)].

The root column of B gives the lower bound. We have paid an extra factor involving the depth. On a logarithmic scale divided by the number of visits, that extra factor will vanish even when m grows exponentially. Problem 6 removes it altogether up to an absolute constant.

## Restore the signs

For the turned relation every occupied entry of n copies is one or minus one. Flip negative positions first. Multiplication by a diagonal of signs preserves the two operator norms in the condition number. Split the 4^n occupied positions into groups of size at most m. Give each group its own tree. Leave zero positions alone.

![Four visits. Equal magnitudes are gathered before differences are taken.](figures/ledger85x5.svg)

| Maximum group | Occupied | Roots kept |
| --- | --- | --- |
| 1 | 256 | 256 |
| 4 | 256 | 64 |
| 16 | 256 | 16 |
| 256 | 256 | 1 |

In separate blocks the operator norm is the largest block norm. Add the squared block estimates to see this. The inverse has the same rule. We therefore pay the common upper bound of [page 1542 (Chapter 85)](85-rate.md) only once.

Every difference vanishes. Keep every root and undo the entire change. The recovery is exact. How shall we collect entries when they have different magnitudes?

## Who can share a tree?

Return to the first relation. A word with h light letters has absolute score 2^(n−h). For that example a sign change helped. Can we build every tree before learning even the signs?

Let d count all letters, even the dark ones. Record how many times each occurs. This list is the type of the word. Equal types give equal products. There are at most (n + 1)^d types because each count runs from zero to n.

![A typical band of types. Each type is cut into full groups and at most one unfinished group.](figures/groups85.svg)

Before seeing a single score, split every type into blocks of m with at most one short last block. Build the trees. Now reveal the scores. With t = n^(−1/4), the M typical words of Chapter 78 fill whole types. Keeping just their trees costs

> Roots kept ≤ M/m + (n + 1)^d.

The last term pays for every partly filled tree. The price of separating unequal products is only polynomial in n.

## A budget for the return journey

Prescribe α ≥ 0. Use the integer part of 2^(2αn) for m, with at least one place. Keep the roots of the typical blocks and set all other readings to zero.

The inverse restores every typical score exactly and every omitted score as zero. Thus the final squared error fraction tends to zero. For finitely many early visits we may keep all roots to meet any fixed allowance ε.

The logarithm of m divided by n tends to 2α. The depth is at most 2αn. [Page 1542 (Chapter 85)](85-rate.md) bounds the upper limiting value of (log κ)/n by α.

Finally M ≤ 2^s with s = n(H + t). The sum of two positive numbers is at most twice the larger. Apply this to the root count. After taking logarithms and dividing by n the polynomial contributes rate zero. The upper coefficient rate is at most max(0,H − 2α).

### Even the order can be fixed

Read one root from every type, then a second from each type that has one, and so on. After rounding M/m upward to a whole number of rounds we have read every typical type. Even the largest has at most M words. Each round costs at most (n + 1)^d readings. This extra polynomial factor leaves the same rate.

## The price is exact

### Result 85.2    Whole-array integer changes of basis

Fix a finite nonzero real tensor and use the squared shares of its given coordinates. Allow a unimodular integer matrix on the entire list at each repetition n. Impose upper limiting conditioning rate at most α. Measure relative squared error after inversion at any fixed allowance strictly between zero and one.

The smallest achievable upper limiting value of (log k_n)/n for the number of retained coefficients is

> R(α) = max(0, H − 2α).

![The optimum falls by two bits per bit of conditioning rate until it reaches zero.](figures/rate85.svg)

[Page 1519 (Chapter 83)](83-integers.md) supplies the lower bound even if arbitrary coefficients may be stored. The trees attain it by retaining actual transformed entries. The same rate holds for loss tending to zero. Rate zero can still require an increasing number of coefficients.

The same board and order serve every source of this size. The stopping point can vary. We count coefficients alone. Separate slot moves are a different problem.

## What the tree does to a mistake

Draw seven seats. Give seat one two children, two and three. Give seat two children four and five, and seat three children six and seven. Send seven identical readings. Keep the root and the six differences.

Before decoding, add one by mistake to a single ticket. Which recovered seats notice?

![The squared error is the size of the subtree beneath the damaged ticket.](figures/trial1518.svg)

| Ticket changed | Seats affected | Squared error |
| --- | --- | --- |
| 1 | All seven | 7 |
| 2 | 2, 4, 5 | 3 |
| 5 | 5 | 1 |

The error in a difference propagates precisely along the paths containing that edge. At the root a unit error still costs seven. No change of tree can remove this cost while a single root stands for the entire constant list.

The improvement lies on the other journey. Alter only the first original reading. On a fan all six differences change with it. Here only two do. The squared bill of the change has fallen from seven to three.

Read the norm estimates once more. One large column was unavoidable. We have prevented the opposite journey from charging for all seven seats at the same time.

## A million directions and twenty-one piles

Repeat the two by two identity board twenty times. Put the rows of the result in the order of their twenty-letter words. Put the columns in the same order. An entry is one exactly when the two words agree. We have an identity board of order 1048576.

Shuffle the twenty visits. Use the same shuffle on both words. Agreement survives. Any two diagonal addresses with the same number of second letters can be carried into one another. Just match the positions of those letters, then match the others.

There are twenty-one piles of diagonal addresses under these shuffles. The largest has C(20,10) = 184756 entries. Yet every diagonal position supplies a separate perpendicular direction. The rank is still 1048576.

Can the twenty-one piles buy us a cheaper exchange? Each diagonal place is a unit in a direct sum. Every spectral point on [page 650 (Chapter 31)](31-measurements.md) must therefore read 1048576.

### Result 85.3    An upper bound on the exchange rate

Fix the field and the players. Suppose one linear map per player turns n grouped copies of a nonzero T into m grouped copies of S. A spectral point f multiplies on grouped products and cannot increase in the exchange. Thus f(S)^m ≤ f(T)^n. A nonzero entry of T gives a unit by restriction, so f(T) ≥ 1. For f(S) > 1 take logarithms.

> m/n ≤ log f(T) / log f(S).

One such reading can rule out a proposed rate. Agreement among the readings still leaves us the task of making the maps.

## Which entries are allowed to meet?

Write the identity board of order four on a slip. The two middle diagonal positions carry the words 01 and 10. Subtract their readings. We get zero. Can the row observer do that without altering anything else?

![Subtracting row two from row three puts a minus one in the third row, second column.](figures/rows85change.svg)

Subtract the second row from the third. The new third row is (0,−1,1,0). Its one is still there. We have written a minus one into an empty place. The column observer can help, but multiplying by invertible matrices on either side will always leave four independent directions.

With the whole board in one hand the two positions were neighbors in a pile. With separate hands they were on different wires. Before we count the directions we can spare, we must say who is holding the paper.

Now take away the board. Give the observer just the sum of the two entries. Have we kept a direction, lost a direction, or changed the length of one?

## Workshop    /    A tree of seven

### 1    A broken reading

Use the seven-vertex tree on [page 1539 (Chapter 85)](85-rate.md). Place a unit error first at the root, then at vertex two, then at vertex six of the transformed list. Find the squared error after each recovery.

### 2    A test away from equality

Take the input (4,7,2,8,6,3,1). Compute all seven readings. Recover from the root and its two children alone. Calculate the squared loss in each room.

### 3    A sign restriction

Suppose the forward board must have determinant plus one. Modify the construction if the initial sign corrections have determinant minus one. Does the recovered approximation change?

### 4    The shorter relation

For the first relation compute the rate at α = 1/4. Repeat for the turned relation. At what α does the rate first become zero in each case?

## Workshop    /    How far can a wire reach?

### 5    Exact recovery

Require zero error at every n for a list with d occupied letters. Find the optimal coefficient rate under the same conditioning budget.

### 6    Remove the depth

Split B into contributions from successive depths j. At that depth an input occurs in the outputs of fewer than 2^(h−j+1) vertices. Use disjointness at fixed depth and the triangle inequality across depths to bound the inverse norm by a constant times √m.

### 7    No solution printed    /    An integer signal

For a primitive integer vector x, suppose a unimodular move sends x to a single occupied position. What is the absolute value there? Use the inverse column to bound the price of exact one-key recovery of the first visitor relation repeated n times.

### 8    Investigation    /    Separate switches

For the identity square repeated n times, allow independent unimodular changes at the two grouped switches. Can the coefficient rate be driven below one at any conditioning budget? Compare with the whole-array answer and try a nonuniform diagonal.

## Worked solutions    /    A tree of seven

### 1    A broken reading

The root reaches all seven positions. Vertex two reaches itself, four and five. Vertex six has no children. The squared errors are seven, three and one. A single misplaced unit can therefore have very different consequences.

### 2    A test away from equality

The readings are (4,3,−2,1,−1,1,−1). Dropping the last four costs four squared units. The receiver produces (4,7,2,7,7,2,2). This also costs four squared units. The relative squared losses differ since the denominators are 33 and 179 respectively.

### 3    A sign restriction

Negate any one output coordinate of the forward board. This changes the determinant sign, preserves all singular values and commutes with the coordinate deletion. Undo the sign first during recovery. Even a retained root comes back unchanged.

### 4    The shorter relation

Subtract one half from the entropies. The old rate is about 0.752 and the turned rate is 1.5. Their first zero rates occur at half the respective entropies, about 0.626 and one.

## Worked solutions    /    How far can a wire reach?

### 5    Exact recovery

All d^n positions must be reached, so [page 1517 (Chapter 83)](83-integers.md) gives d^n ≤ k_n κ_n². Take every type in place of the typical types on [page 1544 (Chapter 85)](85-rate.md). The same count now uses M = d^n and all entries return exactly. We get max(0, log d − 2α).

### 6    Remove the depth

Let B_j transmit only the readings at depth j to their descendants, including themselves. The columns used at that depth have disjoint supports. The largest squared column norm bounds the squared operator norm there. A subtree has at most 1 + 2 + … + 2^(h−j) vertices, fewer than 2m/2^j.

Since B is the sum of the B_j, its norm is at most the sum of their norms. This is at most √(2m) times the sum of the geometric progression with first term one and ratio 1/√2.

The bound is √(2m)/(1 − 1/√2). Multiply by √6 for the condition number. No factor depending on depth remains.

## Which transformations belong to the object?

With a large enough conditioning budget we compressed the whole list of a repeated identity board into one coefficient. Separate hands at the two ends face a different restriction. Every retained coefficient decodes to a single outer product. Chapter 81 still demands nearly all the diagonal directions at small loss.

The difference is an actual wire. On the whole list we could subtract one diagonal score from another without touching the other corners. A row operation has to travel across the entire row.

### Notes and sources    /    Project argument, unrefereed

The tree estimates and rate formula are project arguments, unrefereed.

If each hand chooses its own vector, even zero entropy can mislead us. Give each hand either of the two unit coordinate arrows. Together they can name any one of 2^n perpendicular directions. A fixed initial list of k inverse columns spans at most k dimensions. The sums of the squared projections of all these arrows onto that space total at most k. To keep half the length squared for every choice takes at least 2^(n−1) places.

The proof on pages 1544–1546 concerns repeated copies. The further question of choosing arbitrary columns is treated in the research notes. No priority claim is made.

We have spent a part of this book choosing what to leave out. Recall the prime addresses of Volume I. When two routes reach the same integer, multiplication puts their scores together before we can choose. If we square the new reading, where will the old squared lengths have gone?
