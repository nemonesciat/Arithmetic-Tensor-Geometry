# Where is the origin?

## The triangle inside the cube

Take the three lamps of W off their dimmers for a moment. Keep only their addresses. Put digit 1 at the positive end of an axis and digit 2 at the negative end. Give each switch its own axis. The three addresses now mark corners of a cube centered at O.

![An oblique view of the cube. Corners 211, 121 and 112 form a shaded triangle. O marks the center of the cube.](figures/cube39.svg)

Place a movable mass at each marked corner. The masses may differ, but none may be negative and together they must weigh one. Can their center of mass lie at O?

This drawing puts a three-dimensional question on a flat page. A slight turn of the cube could make O appear inside the triangle. We need a test that survives a change of viewpoint.

The test will also explain why the three lamps could fade together and why the extra lamp on [page 821 (Chapter 38)](38-wires.md) never appeared in a surviving product.

## One sum settles the puzzle

Use the numbers +1 and −1 for the ends of each axis. Add the three coordinates of each occupied corner.

![The three weight vectors of W have coordinate sum one.](figures/weights39.svg)

Each answer is one. Give the corners shares a, b and c. The coordinate sum of their weighted average is a + b + c, again one. At O the sum is zero. No choice of shares can put the center of mass there.

### Turn a sum into a motion

Multiply position 1 in every switch by a positive number t and position 2 by 1/t. The lamp at 211 acquires the factor (1/t) × t × t = t. So do its two companions. All three scores tend to zero with t.

The very calculation that excluded O supplied the exponents for the squeeze. The coordinate sum measured which side of a plane contained the lamps. It also measured how fast each lamp would fade.

## Give each switch its own speed

For any number of binary switches, write v for the list of signs at an address. Call this its weight vector. It records the address alone. The squared score of the lamp is a separate number.

Choose a real list u with one entry per switch. In switch j multiply position 1 by t raised to the power u(j) and position 2 by its reciprocal. Here is the prescription for u = (2, −1, 3).

![The three pairs of factors are t squared and its reciprocal, one over t and t, and t cubed and its reciprocal.](figures/scales39.svg)

At 211 we get 1/t² times 1/t times t³, which is one. At 111 we get t⁴. At 112 we get 1/t². The exponent in every case is the dot product of the two lists.

> Exponent at v = u · v.

As t decreases toward zero, a positive reading dims a lamp, zero leaves it unchanged and a negative reading makes it grow. The allowed moves in this chapter are positive diagonal determinant-one changes in the given coordinates, until we explicitly allow a turn.

## Filling in the triangle

The support of a tensor is its list of occupied addresses. Take their weight vectors. The set K of all weighted averages with nonnegative shares adding to one is their convex hull.

For three noncollinear points the hull is the whole filled triangle. To reach its center, first average A and B to get M. Then give M twice the share of C.

![The midpoint M of AB is joined to C. A rust point one third of the way from M to C gives the three vertices equal shares.](figures/bary39.svg)

Suppose O belongs to K. Choose shares that produce O. For any direction u the weighted average of the readings u · v must then be zero. They cannot all be positive. No single fixed direction dims everything.

Could a succession of different diagonal moves do better? Their product is another positive diagonal move. Write its factors in each slot as exp(u(j)) and exp(−u(j)). Some occupied address has u · v at least zero. Its score is multiplied by exp(u · v), at least one.

Even if a different lamp survives each time, S stays at least the smallest original nonzero squared score. We have a uniform positive bound.

## The nearest point supplies a direction

Suppose O lies outside K. Choose a point p of K nearest to O. Such a point exists. Take averages whose distances approach the infimum. Their shares lie between zero and one. A convergent subsequence of these finite lists gives shares attaining the infimum.

![A segment from O hits the hull at p. A second segment joins p to a point v inside the hull. The line through p perpendicular to Op supports the hull.](figures/nearest39.svg)

For any v in K, the point p + h(v − p) stays in K for 0 ≤ h ≤ 1. Its squared distance from O is

> ‖p‖² + 2h p · (v − p) + h²‖v − p‖².

### Result 39.1    Separation by the nearest point

The right derivative at zero cannot be negative. Otherwise a short move toward v would bring us closer. Hence p · (v − p) is nonnegative, or

> p · v ≥ ‖p‖² > 0.

Take u = p on page 829. Every occupied address has a positive exponent. A single family of allowed squeezes sends the entire array toward zero.

## A direction we can calculate

For W give all three corners equal shares. Their average p is (1/3, 1/3, 1/3). Every point v of the triangle has coordinate sum one. Thus p · v equals 1/3, exactly ‖p‖².

This equality proves that p is nearest. Expand the squared length of v as the squared length of p + (v − p). The cross term vanishes. Moving anywhere else on the triangle adds the positive square ‖v − p‖².

![Multiplying the nearest vector by three produces integral exponents. All three scores acquire a factor t.](figures/outside39.svg)

Multiplying the direction by three makes the powers easier to read. We recover the move of page 828. The nearest point has found a path that Chapter 34 approached by adjusting one switch at a time.

### The diagonal criterion

For any nonzero real tensor with binary switches, the infimum of squared length under positive diagonal determinant-one moves is zero exactly when O lies outside its support hull.

One direction of the proof excluded every sequence of moves. The other gave an explicit path. Neither required knowing the signs of the occupied scores.

## Inside a line segment

Return to D with unit scores at 111 and 222. The two weight vectors are opposites. Their segment contains O halfway along its length.

![The origin is the midpoint of the segment from 222 to 111.](figures/segment39.svg)

There is no ordinary three-dimensional ball inside this segment. Yet from O we can move a little in either direction along the line and stay inside. We say O lies in the relative interior. We test for room inside the smallest flat space containing the hull.

For D any diagonal move multiplies the two scores by a positive number r and its reciprocal. The total r² + 1/r² is at least two. It equals two at r = 1. So a positive minimum is attained.

Change the scores to 2 and 1. We can still reach the minimum, now four, by taking r = 1/√2. The hull has stayed exactly the same. It can tell us whether a minimum exists without telling us the value of that minimum.

What if O lies in the hull but has room to move only on one side?

## The fifth lamp above a square

For the pyramid of Chapter 37, page 787, the first and third digits always agree. We can therefore draw the four-dimensional addresses in three coordinates. Keep the first sign. For the other two coordinates use the average and half the difference of the second and fourth signs.

![Oblique view of the four diagonal lamps forming a square base around O. The address 1112 is the single apex above the base.](figures/pyramid39.svg)

The four diagonal addresses have height zero. The extra lamp has height one. O is at the center of the base. To average the heights to zero we must give the apex zero share.

The base is a supporting face. It is the part of the hull where the height reaches its least value. O is inside the square when viewed in its plane, yet on the relative boundary of the whole pyramid.

Double the height to get the exponent v₂ − v₄. This reproduces the squeeze on [page 820 (Chapter 38)](38-wires.md). Every finite diagonal move leaves the apex lit. Applying the squeeze afterwards strictly improves any such reading. The infimum is six, but no finite diagonal move attains it.

## Why an edge always gives a squeeze

Suppose O belongs to K but lies on its relative boundary. Work in the smallest flat space containing K. It contains O, so it is a linear space. Choose points z in this space outside K approaching O. For each z take a nearest point p in K.

![A point z outside the hull and its nearest point p. Both are near the boundary point O.](figures/edge39.svg)

Move the origin of the calculation on page 831 to z. The vector p − z has nonnegative dot product with every v − p for v in K. Divide p − z by its length and call the unit direction u.

Since O was available, ‖p − z‖ ≤ ‖z‖. Thus p approaches O too. Choose a subsequence of the unit directions converging to a unit vector w. Passing to the limit in u · (v − p) ≥ 0 gives

> w · v ≥ 0    for every v in K.

Some occupied vector has a strictly positive reading. Otherwise w would be perpendicular to the entire space it belongs to. Using w as the exponent list leaves some lamps unchanged and dims others. The same improvement works after any finite diagonal move.

## Can every lamp take part?

At the boundary, any shares averaging to O must give zero to each lamp with positive reading under w. In the relative interior there is a stronger possibility. Every occupied lamp can receive a positive share in a single average.

![A line through a vertex v and O continues to a point w of the hull on the other side.](figures/share39.svg)

Choose one occupied vector v. From O move a short distance directly away from it, reaching a point w in K. Then O lies strictly between v and w. Write O as an average of those two points with positive shares.

The point w is itself an average of occupied vectors. Substitute that average. We now have an expression for O giving v a positive share. Repeat for each lamp. Average all the resulting lists of shares. Each lamp gets something positive in at least one list and nothing negative in any list.

This constructs positive shares with no requirement that they be squared scores obtainable by a squeeze. We must still show that a best diagonal move exists. A picture of the length as a function of the move will help.

## Why the minimum cannot run away

Use the logarithms u of the position 1 factors as on page 830. The squared length after a move is a continuous function of u. For two opposite unit lamps it has the shape below, where x is the dot product of u with the first address vector.

![The graph of exp(2x) plus exp(−2x) has minimum two at zero and rises in both directions.](figures/bowl39.svg)

Work in the span of the occupied vectors. A perpendicular part of u has no effect. If O is in the relative interior, K contains a small ball of some radius r > 0 in this span.

For any nonzero u the point r u/‖u‖ belongs to K. Its dot product with u is r‖u‖. Since that point is an average, some occupied vector v must satisfy u · v ≥ r‖u‖.

Let m be the smallest initial nonzero squared score. That one lamp alone contributes at least m exp(2r‖u‖). This grows without bound as ‖u‖ grows. A sequence approaching the infimum must stay bounded in the span. A convergent subsequence and continuity now give a finite minimum.

## The shares inside a Gram matrix

Stand at a diagonal minimum and pick one switch. Its two slices have squared lengths P and Q. Move just this switch using factors exp(x) and exp(−x).

![The slice weights contribute opposite rates. Their total has derivative twice the difference of the two weights.](figures/slopes39.svg)

The slope must vanish. Thus P = Q for each switch. Divide each squared score by the total S. We get positive shares on the entire support. In every position half the share sits on digit 1 and half on digit 2. Their weighted average is O.

Conversely suppose the weights already split evenly. Under any logarithmic move u each squared score is multiplied by exp(2u · v). Use the inequality exp(y) ≥ 1 + y, the logarithm estimate from Chapter 33 in another form. The linear contributions sum to zero because the weighted average is O. The new total is at least S.

The two diagonal entries of every Gram matrix agree at this minimum. The off-diagonal entry measures overlap. Nothing in a diagonal move tests that second condition for full balance.

## From shares to whole copies

Wires require whole copies. Could a balancing average exist only with irrational shares? Our addresses have integer coordinates, which prevents that difficulty. The five-lamp minimum already supplies an example.

![At the limiting diagonal board the squared scores 2, 1, 1 and 2 produce six copies. The apex receives none.](figures/reduce39.svg)

In general choose an average giving O that uses as few occupied addresses as possible. Append a final coordinate 1 to each chosen vector. The new columns, multiplied by their shares and added, give zeros followed by a single 1.

These columns must be independent. Otherwise take a nontrivial relation. Its coefficients sum to zero by the last coordinate, so some are positive and others negative. Subtract a multiple of this relation from the shares. Increase the multiple until the first positive share reaches zero. All equations still hold, contradicting minimality.

Independent columns give a unique solution for the chosen shares. Elimination uses only rational arithmetic. Clear denominators to obtain whole numbers of copies.

## What the wires can promise

Take the six copies from the preceding table. Each column below is an address. Each row has three ones and three twos.

![Copies 1111, 1111, 1212, 2121, 2222 and 2222 permit opposite-digit pairings at all four switches.](figures/copies39.svg)

At each slot independently, pair each 1 with a 2. Draw the arrows from smaller to larger copy numbers. Every wire now gives a nonzero sign. All six chosen scores are nonzero. Their product with the signs gives one nonzero term of a closed drawing.

Conversely, any nonzero term in any such drawing gives equal counts at every slot. Divide the count of each address by the number of copies. Those shares put O in the hull.

### A term and a sum

The hull test decides whether some drawing admits a nonzero term. The drawing itself adds all terms with their signs. They can cancel. The geometry so far has inspected only the positions that are occupied. On the next page we shall see exactly what that leaves out.

## A turn changes the support

Take the two by two board of all ones. Its four addresses fill the corners of a square around O. Every row and column weighs two. Page 838 says its diagonal minimum is four.

Now turn the row pair so that the new first row is the sum divided by √2 and the other is the difference (second minus first) divided by √2. Perform the same turn on the columns.

![A determinant-one turn in both slots changes the all-ones board into a board with a single two in the upper left.](figures/basis39.svg)

The new support has a single corner. Its hull misses O. Shrink the first row while expanding the empty row. The full capacity is zero.

The original two-copy drawing had nonzero terms from both diagonals. They canceled because the determinant was 1 − 1. The same problem appears in the Gram matrix. Its two diagonal entries were equal, but the overlap was two.

Replace the bottom right entry of the original board by −1. The support is unchanged. Now the determinant has magnitude two, so the full capacity is four. No rule using the original support alone can distinguish the two boards.

## Three positions of the origin

Fix a nonzero tensor with binary switches and fix its coordinates. Restrict every move to a positive diagonal matrix of determinant one in each slot. The following table concerns that restricted problem.

![Outside gives a zero infimum. The relative boundary gives a positive unattained infimum. The relative interior gives a positive attained minimum.](figures/summary39.svg)

Outside the hull, the nearest point gave a direction decreasing every occupied score in magnitude. On the boundary, a supporting plane gave a direction decreasing some magnitudes without increasing any. In the relative interior, every sufficiently large move in the effective span makes at least one lamp expensive.

### Three earlier calculations

The three lamps of W occupy the first row of the table. The lamps of the pyramid before the apex fades occupy the second. The two opposite lamps of D occupy the third, even though their hull is only a segment.

These are statements about where a light can sit, where it can move and whether a limiting reading can be attained. The sizes of the scores remain necessary to calculate that reading. The signs return as soon as we permit different addresses to mix.

## Workshop    /    Where can the center sit?

### 1    A different separating plane

Light 111, 112 and 121. Find a single switch whose squeeze sends all three scores to zero. Is the normal to your plane also a nearest-point direction? Locate the nearest point of the triangle.

### 2    One lamp too many

Light 11, 12 and 22 on a two by two board, all with unit scores. Find shares averaging to O. Must one share vanish? Give a squeeze which keeps the two diagonal entries fixed and dims the extra entry.

### 3    The value on a segment

Give the two opposite lamps of D nonzero real scores a and b. Find the diagonal minimum and a factor r that attains it. How does the sign of either score affect the answer?

### 4    The smallest list of shares

In a space of n coordinates, how many independent columns can the construction on page 839 have after appending the extra coordinate? Deduce a bound on the number of distinct addresses needed to average to O. Does this also bound the number of copies by the same number?

## Workshop    /    A term that survives

### 5    Four copies are necessary

Take the addresses 111, 122, 212 and 221. Show that equal shares give O. Prove that no two copies can work. Pair the four copies at each switch so that every wire returns a nonzero sign.

### 6    A zero average with no spare room

The preceding four vectors have one or three positive coordinates. Show that the only possible shares giving O are four equal shares. Use the three switch totals and the sum of all shares.

### 7    A face of the pyramid

Return to page 834. Recover the four signs from the three displayed coordinates u, v and z, where u is the first sign, v is the average and z the half difference. Why does taking these coordinates preserve the question of membership of O in the hull?

### 8    The derivative that went missing

For the board of all ones, change only the row pair with initial velocities (−V, −U), using the notation of [page 742 (interlude after Chapter 34)](34b-motion.md). Find the initial derivative of S. Why is a negative answer consistent with the diagonal minimum?

## Worked solutions    /    The center

### 1    A different separating plane

All first digits are 1. Multiply that position by t and the other by 1/t. Every occupied vector has first coordinate one, so every point in the triangle is at least one unit from O. The midpoint of 112 and 121 is (1, 0, 0). It attains that distance. Our squeeze used exactly the nearest direction.

### 2    One lamp too many

Give 11 and 22 half each. The reading v₁ − v₂ is zero on these and two at 12. Its average can vanish only when 12 has zero share. Use factors t, 1/t at the first switch and 1/t, t at the second. The extra entry acquires t². The infimum is two since the two diagonal squares have product one.

### 3    The value on a segment

The squared length is a²r² + b²/r². Its two terms have fixed product a²b². Equality occurs at r² = |b/a|, giving 2|ab|. A single switch can supply this positive factor to the first lamp and its reciprocal to the opposite lamp. Neither sign affects the squared length.

### 4    The smallest list of shares

There are at most n + 1 independent columns in n + 1 coordinates. Thus at most n + 1 distinct addresses suffice. The denominators still matter. For example, in one coordinate an average requires two copies. In four coordinates the next page gives a case requiring six, more than five.

## Worked solutions    /    The wires

### 5    Four copies are necessary

Each digit occurs twice in each slot. No address has its opposite in the list, so two copies cannot work. Number the copies in the stated order. The slot lists read 1122, 1212 and 1221. Use patterns B, A and A respectively from [page 812 (Chapter 38)](38-wires.md).

### 6    A zero average with no spare room

Call the shares a, b, c and d in order. The shares on digit 1 give a + b = a + c = a + d = 1/2. Thus b, c and d agree. Subtract a + b from the total to get c + d = 1/2. All four shares are 1/4.

### 7    A face of the pyramid

The signs are (u, v + z, u, v − z). Both the original map and its inverse on this subspace are linear. They carry averages to averages and zero to zero.

### 8    The derivative that went missing

Both rows have dot product two with one another. The derivative is −4 times that overlap, hence −8. A diagonal change only rescales the rows. The new velocity mixes them, allowing their common part to cancel.

### A six-copy example for problem 4

Keep 1111. Turn off the other four lamps of the pyramid. Light the four neighbors of 2222. Each has a single 1. Call this the corner and four neighbors. Give 1111 two copies and each other address one. At every switch the share on 1111 plus the share on the unique other address with a 1 must equal 1/2. The four other shares are equal. The total forces each to be 1/6.

## The support and the tensor

We have met three ways of reading the same equation. An average of sign vectors is zero. Each switch gives half of the total share to each digit. After clearing denominators in a rational solution, we can pair opposite digits at each slot.

The nearest-point argument gave us a way to prove that the equation has no solution. It did so by constructing a motion. The very vector that rules out balanced shares tells us which way to squeeze.

### Notes and sources    /    Classical

[44] P. Bürgisser, M. L. Doğan, V. Makam, M. Walter and A. Wigderson, Polynomial time algorithms in invariant theory for torus actions (2021). For the general setting of weights, supports and orbit closures. Here we proved the diagonal statements directly for binary slots and real positive factors.

The reduction to at most n + 1 occupied vectors is the usual linear dependence proof of Carathéodory’s convex hull theorem. The Euclidean nearest-point argument supplies the separation used in this chapter.

The board on page 841 leaves us with a sharper question. Suppose some sequence of arbitrary determinant-one moves drives a tensor to zero. Is there always a single choice of axes in which a diagonal squeeze can do the entire job?
