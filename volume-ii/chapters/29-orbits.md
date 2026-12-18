# How many different recipes?

## Four corners, eight motions

Return to the hinged square from Volume I. This time lock its joints. Put a dot on one corner and lay the square on a matching outline. We may turn it over as well as rotate it. Both faces show the same dot.

How many ways can we put it back?

![The four possible positions of the marked corner. A second small arrow would distinguish the two placements at each position.](figures/corners29.svg)

If we record only the dot, there are four answers. If we also keep track of the neighboring corner that started on its right, there are eight. Once we choose the destination of the dot, either of two neighbors can be the destination of that second corner. The remaining corners are forced.

The arithmetic of a multiplication recipe has the same difficulty. We can count changes of coordinates, ordered lists of products or collections of products with the order forgotten.

Before we count anything, we have to decide what an observer can see.

## When moves form a group

Name two moves of the square. Let r be a clockwise quarter turn and s a reflection across the vertical midline. Write rs for doing s first and then r, just as XY applies Y first.

![From the upper left corner, reflecting first and rotating first lead to different corners.](figures/order29.svg)

The eight symmetries of the square form a group. Here are the rules behind that word.

### Combine

Following one allowed motion by another gives an allowed motion. The grouping of three successive moves does not matter. Both (gh)k and g(hk) perform k, then h, then g. This is associativity.

### Stay put and undo

There is an identity move that does nothing. Each move g has an inverse g^(-1) that undoes it in either order.

The two paths above end at different corners. A group need not let us exchange the order of its moves.

## What the group acts on

Keep the eight moves, but give the observer only the dot. If it starts at corner x, write gx for the corner where it lands under g.

The identity leaves x alone, and doing h followed by g gives the same corner as the combined move.

> 1x = x,          g(hx) = (gh)x.

These two rules define a group action. Here the symbol 1 denotes the identity move.

![The dot can visit all four corners. Two symmetries keep the upper left corner in place.](figures/fix29.svg)

The orbit of x consists of all the places gx that x can reach. The stabilizer of x consists of all the moves g for which gx = x.

For the upper left corner, the orbit has four members. The stabilizer has two. One is the identity. The other reflects across the diagonal through that corner.

A stabilizer is itself a group. Composing moves that fix x still fixes x. Reversing such a move fixes x too.

## Count the ways to arrive

Choose a destination y in the orbit and one move g taking x to y. Any move s that fixes x may be slipped in first. We still arrive at y.

Conversely, suppose h also takes x to y. Follow h by the reverse of g. We are back at x. Thus s = g^(-1)h belongs to the stabilizer, and h = gs.

![Every route to the same corner is obtained by following a stabilizer move with a fixed route.](figures/routes29.svg)

Different s give different gs because we can cancel g. So the number of moves reaching y is exactly the size of the stabilizer, whatever y we choose.

For a finite group, count the moves by destination. This gives the orbit–stabilizer theorem.

> Group size = orbit size × stabilizer size.

In the square experiment 8 = 4 × 2. We divided by two because we had identified precisely what the observer could miss.

## One place for each orbit

Put marks on two distinct corners of the square. The marks look alike. There are six possible pairs.

![Four neighboring pairs occupy one orbit. The two opposite pairs occupy another.](figures/classes29.svg)

A symmetry preserves distance. Adjacent corners can never become opposite corners. Rotations carry any edge to any other edge, and a quarter turn exchanges the diagonals. We have proved there are exactly two orbits.

Write x ~ y when a move takes x to y. The identity, inverse and composition rules say respectively that x ~ x, that we can reverse the relation and that we can join two such relations. These are the three rules of an equivalence relation.

The orbits partition the possibilities. If two orbits share a point, we can travel from one starting point to the other through that point. The orbits coincide.

The set of orbits is called the quotient set. Here it has just two members. Each member is a whole class of drawings.

## Which questions survive the quotient?

Take a measurement f. If f(gx) = f(x) for every allowed g and every x, we call f invariant under the action. Then the instruction “measure any representative” gives one unambiguous answer for an entire orbit.

![The same question of invariance in Euclidean, projective and integer geometry.](figures/rulers29.svg)

The distance between our two marks even distinguishes the two orbits on page 590. Such a measurement is called a complete invariant for this problem.

Completeness needs a second argument. Knowing that equivalent objects have equal readings gives only one implication. To go backwards we must show that equal readings allow us to construct a move.

For example, the two integer boards on [page 493 (Chapter 24)](24-areas.md) have the same determinant and different ranks modulo 2. Their absolute determinant is invariant under reversible integer row and column operations. It does not distinguish every orbit.

We shall meet both kinds of measurement in the seven-product problem.

## A plane with three arrows

Work over the field with two elements. Its coordinate plane has four vectors. Three are nonzero.

> u = (1, 0),       v = (0, 1),       w = (1, 1).

Any two distinct nonzero arrows are independent. Indeed, the only nonzero scalar is 1, so different arrows cannot be nonzero multiples of one another.

![The first image can be any of three arrows. The second can be either remaining arrow. Their sum supplies the last.](figures/arrows29.svg)

An invertible linear map can send u to any of the three arrows. It can send v to either remaining arrow. This specifies the map, since u and v form a basis.

The image of w is forced by addition. It is the third arrow. Thus every permutation of the three arrows is realized by exactly one invertible matrix.

There are six such matrices. They form the group GL(2, 2), the general linear group of this binary plane.

## Three planes, 216 choices

Return to [page 566 (Chapter 28)](28-bases.md). We may choose an invertible binary matrix A for the final plane, B for the middle and C for the starting plane. These choices are independent.

> 6 × 6 × 6 = 216.

We apply each triple to the seven products as on [page 567 (Chapter 28)](28-bases.md), including the conversion of the output. All arithmetic in the rest of our count is modulo 2.

![The same three planes as in Chapter 28, with six possible basis changes at each.](figures/choices29.svg)

The group operation multiplies corresponding matrices. We will check the action rule explicitly on page 595.

### What counts as one answer?

First ignore the order of the seven terms. A term still has three distinct roles. The left reading, right reading and output board may never trade places. We do not interchange X and Y.

We know the group size. To find the orbit size we have to count how many triples return exactly the same collection of terms, perhaps rearranged. What feature could force such a triple to reveal itself?

## Turn a reading into a matrix

The trace of a square matrix is the sum of its diagonal entries. We can write any linear reading of X as the trace of DX for a unique board D.

![A reading with coefficients p, q, r, s uses their transpose inside the trace.](figures/trace29.svg)

For example, product 2 reads c + d on the left. Give D the rows (0, 1) and (0, 1). Multiplying by X places c and d on the diagonal. The trace gives the required reading.

In general we transpose the coefficient board because the first row of D meets the first column of X. The reading of Y similarly gives a board E. Keep the output board W as it stands.

One term is now recorded by the triple (D, E, W). Its contribution is

> tr(DX) tr(EY) W.

Any coefficient can be recovered by feeding in a matrix with a single 1. We have changed the way the readings are written without losing any information.

## Follow the three boards

In tr(UV) each entry of U is paired with the entry of V across the diagonal. Exchanging U and V gives the same sum. Thus tr(UV) = tr(VU).

Use this to move the last factor in the changed left reading around to the front.

> tr(D A^(-1) X B) = tr(B D A^(-1) X).

Apply the same rule to the right reading. The output change is already in the form we need.

![Each of the three boards is multiplied by invertible matrices on both sides.](figures/action29.svg)

All three ranks survive. So does the action rule. For instance, follow the change (A, B, C) by (F, G, H). The left board becomes

> G(B D A^(-1))F^(-1) = (GB) D (FA)^(-1).

The other two positions work the same way. This is the change belonging to the combined triple (FA, GB, HC). The three identity matrices leave every term alone.

## One term has to stay put

In product 1 the two readings are a + d and e + h. Each is the trace of its input. The product goes to P and S. Thus its three boards are (I, I, I).

Every other row of the recipe on [page 543 (Chapter 27)](27-recipe.md) gives three boards of rank one. A single entry, a full row or a full column of ones gives rank one in each of these cases.

![The first term is the lone triple of full-rank boards. The other six have rank one in every position.](figures/ranks29.svg)

If a change returns the same collection, it must send the one full-rank term to itself. By page 595 its new boards are

> B A^(-1),          C B^(-1),          A C^(-1).

Each must equal I. Therefore A = B = C.

At most six triples can belong to the stabilizer. It remains to check that every common choice actually works. A common choice G changes each board M to G M G^(-1). This operation is called conjugation.

## Keep one arrow, erase another

Choose two different arrows i and j from u, v and w. There is exactly one linear map that keeps i fixed and sends j to zero, since those two arrows form a basis.

Call it P(i,j). This is a projection. Apply it twice and the second application has nothing left to change.

![The projection P(w,u) fixes w and kills u. The third arrow v goes to w.](figures/project29.svg)

For example, the left board of product 2 on page 594 sends (x, y) to (y, y). It fixes w and kills u. We can write its name in two letters, wu.

What does G P(i,j) G^(-1) do? Feed in Gi. The inverse takes it to i, the projection keeps it and G returns Gi. Feed in Gj and the result is zero.

> G P(i,j) G^(-1) = P(Gi, Gj).

A change that looked like three matrix multiplications now amounts to replacing two letters.

## Six ways around a triangle

Write the names of all the rank-one boards. For instance, product 2 has left board wu. Its right reading e gives uv. Its output goes to R and S, so its output board sends (x, y) to (0, x + y). That board fixes v and kills w. Its name is vw.

![The three board names in every row follow the same cyclic pattern.](figures/cycles29.svg)

Look across a row. The second letter of one name is the first letter of the next, including the return to the beginning.

> ij,       jk,       ki.

The six rows use every possible ordering (i, j, k) of the three arrows exactly once.

For example, interchange u and v everywhere in row 2. The names become wv, vu, uw. They are precisely row 5. A simultaneous change of basis can move an entire product to another position in the list.

## The stabilizer has size six

Every common G permutes the three arrows. By page 597 it makes the same substitution throughout each row of the table. Since every ordering occurs, every transformed row is already present. The first term stays fixed as well.

### Result 29.1    The six symmetries of the three lines

This proves the converse we needed. All six common choices work, and page 596 proves that no other choices work.

![The 216 triples fall into 36 groups of six giving identical unordered results.](figures/orbit29.svg)

Apply the orbit–stabilizer theorem from page 589.

> 216 / 6 = 36.

There are exactly 36 different unordered binary recipes in this orbit. Each is a collection of seven terms, and all 36 compute the very same matrix product.

### What has been counted?

We started with Strassen’s binary recipe and applied independent changes in its three planes. We have counted every result of that experiment. A classification of all possible seven-product recipes would additionally have to show that every recipe occurs in the experiment.

## Put the numbers back

Now attach the original numbers 1 through 7 to the terms. Require every term to return to its own position.

The first term still forces A = B = C. Keeping product 2 in place now requires the three names wu, uv, vw to remain individually unchanged. That fixes all three letters. Only the identity matrix does this.

![The group has 216 elements in both experiments. The stabilizer depends on what the observer retains.](figures/labels29.svg)

The labeled orbit under basis changes alone has 216 members. Forget the numbers and the same changes give 36 collections.

If we also allow arbitrary renumbering, every one of the 36 collections has 7! different lists because its terms are distinct. The larger experiment therefore gives 36 × 5,040 = 181,440 ordered lists.

The seventy trillion on [page 579 (Chapter 28)](28-bases.md) counted something else again. We held one labeled binary starting point fixed and extended its coefficients to modulus 8. Here we are changing the starting point itself.

## Recognize a recipe without searching

Suppose someone hands us seven binary terms in an unfamiliar order. We want to decide whether their collection belongs to our orbit.

Find the unique term of rank pattern (2, 2, 2). If there is no such unique term, reject the candidate. Call its boards D, E and W.

Page 596 tells us that D = BA^(-1) and E = CB^(-1). Hence WED must equal I. We can now try

> A = I,          B = D,          C = ED.

![The special term determines a candidate change. The remaining six terms supply the final check.](figures/recognize29.svg)

Why can we set A to I? Multiply all three original changes on the right by the same inverse of A. This first performs a common change, which preserves the starting collection. The final collection is unaffected.

Apply the proposed triple to the original seven terms and compare the complete collections. Agreement proves membership. Disagreement rules it out, since every possible triple would have given the same normalized choice.

## When one representative is enough

Take A and C equal to I. For B use the binary shear with rows (1, 1) and (0, 1). It is its own inverse. Both the original and the changed recipes use seven products.

What if our cost is the number of additions? Use a simple convention. Form each reading separately. Assemble each output separately. Never reuse a partial sum. A sum of j nonzero contributions costs j − 1 additions.

![The middle shear changes the number of additions in the two input lists while keeping the output lists unchanged.](figures/cost29.svg)

For a quick check, the new left readings use 14 nonzero coefficients in total. Subtract one for each of the seven readings to get seven additions. The original readings used 12 coefficients and needed five additions.

The shear has raised the direct count from 18 to 22. This count is a property of the displayed instructions. Allowing shared sums would give a different optimization problem.

A representative settles any invariant question. To choose an economical representative we must sometimes look inside the orbit.

## Where the two extra additions come from

Call the number of ones in a binary vector its weight. The three arrows u, v, w have weights 1, 1, 2. Only w is heavy.

A rank-one board ij sends j to zero and every other nonzero arrow to i. We can make it by multiplying column i by the row that kills j. For j = (x, y) that row is (y, x). Its weight equals the weight of j.

![Four small boards show how the weights of the image and the killed arrow multiply.](figures/weight29.svg)

After the left board changes to B P(i,j) A^(-1), its output line is generated by Bi and its kernel by Aj. Its weight is therefore the weight of Bi times the weight of Aj. Over the binary field there is only one nonzero scalar, so no extra factor is needed.

The six left boards use all ordered pairs with i different from j. To total their weights, first include all nine pairs, then remove the three equal pairs.

The total over all nine is (1 + 1 + 2)² = 16. The three entries to remove depend only on which arrow A and B each send to w.

## Which arrow becomes heavy?

Give a basis change one of three labels according to the arrow it sends to w. If A and B have the same label, the three excluded products of weights sum to 1 + 1 + 4 = 6. With different labels they sum to 1 + 2 + 2 = 5.

![When the heavy positions coincide the three diagonal products sum to six. When they differ the sum is five.](figures/heavy29.svg)

Thus the six small boards contain 10 or 11 ones. We must still count the full-rank board BA^(-1).

If the labels agree, this board fixes w. It either keeps u and v or exchanges them. Either way its columns contain two ones in total. Otherwise one column is w and the other has weight one, giving three ones.

So matching labels give 10 + 2 = 12 coefficients. Different labels give 11 + 3 = 14. Subtract seven to obtain five or seven additions.

Apply the same reasoning to B and C for the right readings and to C and A for the outputs. For the outputs subtract four, since there are four sums to assemble. Every output must receive a term because every output can be nonzero.

## A census without a search

Draw a triangle with vertices A, B and C. On each vertex write the arrow that its change sends to w. Each edge with different labels adds two to the basic cost of 18.

![The three possible equality patterns on a triangle give 18, 22 and 24 additions.](figures/triad29.svg)

If all labels coincide, no edge changes. If exactly two coincide, two edges change. If all differ, all three change. A cost of 20 cannot occur under our convention.

There are 3 ways to make all labels the same. To single out one vertex, choose that vertex in 3 ways, the repeated letter in 3 ways and its replacement in 2 ways. That gives 18. The remaining 6 assignments use all three letters.

Each label allows two basis changes, so multiply these counts by eight. Divide by six to forget the term numbers, since rearranging terms preserves this addition count.

> 4 + 24 + 8 = 36.

Only four collections in the orbit attain the lowest direct count. The other thirty-two are equally good answers to the seven-product question.

## Workshop    /    Count the motions

### 1    The center of the square

Mark the center alone. What are its orbit and stabilizer under the eight symmetries? What if the only mark is the midpoint of an edge?

### 2    Two marks of different colors

Put a red mark and a blue mark on different corners. Count the orbits and their sizes. Does distance still distinguish the orbits?

### 3    Recover a binary change

Find the binary matrix G sending u to w and v to u. Where must w go? Which numbered product on page 598 receives the image of product 2 under the common change G?

### 4    A projection by hand

Construct P(v,w) as an ordinary matrix. Verify its action on all three arrows and check that applying it twice leaves the same answer. Which reading of X does this board encode inside a trace?

## Workshop    /    Choose a representative

### 5    Recover the three changes

The full-rank term of a candidate has D and E both equal to the shear on page 602. What must W be? Find the normalized triple of changes. Is checking W enough to certify the entire collection?

### 6    A missing cost

Why can no triangle of labels have exactly one mismatched edge? Under the direct addition convention, what fraction of the unordered orbit costs 22 additions?

### 7    Fix a single position

Forget the order of all terms except product 2, which must stay distinguished. How many different results do the 216 changes give? Repeat with only product 1 distinguished.

### 8    A count across precisions

Allow any of the 216 labeled binary starting recipes obtained by basis changes alone. How many labeled coefficient arrays modulo 4 above those starting points give correct multiplication? Explain why the count on [page 579 (Chapter 28)](28-bases.md) applies at every one of them.

## Worked solutions    /    1 through 4

### 1    The center of the square

The center stays put, so its orbit has size one and all eight motions stabilize it. The edge midpoint visits four positions. Its stabilizer has size two, consisting of the identity and the reflection in the line through it and the center.

### 2    Two marks of different colors

There are eight ordered adjacent pairs and four ordered opposite pairs. Move red to a chosen corner. For adjacent pairs the diagonal reflection through red lets us exchange its neighbors. For opposite pairs blue is forced. Each class is one orbit, so distance still distinguishes them.

### 3    Recover a binary change

The columns are w and u, giving rows (1, 1) and (1, 0). The sum of the columns is v, the image of w. Apply the substitution to wu, uv, vw. The result vw, wu, uv is product 7.

### 4    A projection by hand

The rows are (0, 0) and (1, 1). Both u and v go to v, and w goes to zero. The outputs v and zero are fixed, so applying the map again changes nothing. The diagonal entries of P(v,w)X are 0 and b + d. The reading is b + d.

## Worked solutions    /    5 through 8

### 5    Recover the three changes

The shear squares to I, so ED = I and W must equal I. The normalized choices are A = I, B equal to the shear and C = I. We still have to compare the other six terms. Checking the first term alone only specifies the proposed transformation.

### 6    A missing cost

Two matching edges join all three vertices, forcing the last match. Thus one mismatch is impossible. The count for exactly two mismatches is 24 out of 36, or two thirds.

### 7    Fix a single position

Preserving the collection already forces a common change. Fixing product 2 then fixes every letter, leaving only the identity. The orbit has 216 members. Distinguishing product 1 adds no condition because its rank pattern already singles it out. This gives 36.

### 8    A count across precisions

Use the binary matrices with their entries read as ordinary zeros and ones. Each determinant is odd, so these changes are invertible modulo 4. Applying them and their inverses pairs the lifts of the original recipe with those of any transformed recipe. Different binary starting points have disjoint lifts.

> 216 × 2^(23) = 1,811,939,328.

The product numbers stay attached throughout this count.

## What would a new algorithm look like?

The square we locked on page 586 gave eight motions and four possible positions for a dot. There was no conflict between these counts. The observer had simply forgotten which neighbor was which.

In multiplication we forgot the order of the seven terms. Then we grouped whole recipes by changes of basis. Finally we went back inside a single orbit to study a cost that those changes could alter.

### A question about the boundary

What if a family of invertible changes approaches a singular one? A final picture may exist even when the inverse changes grow without bound. We met exactly this difficulty when two terms approached a tensor of rank three in Chapter 13.

The binary group in this chapter is finite. To ask a question about such limits we must specify a different setting and say what it means to approach a point.

### Notes and sources    /    Project argument, unrefereed

[34] V. P. Burichenko, On symmetries of the Strassen algorithm. Here we keep the three roles fixed and count over the field of two elements.

[35] L. Chiantini, C. Ikenmeyer, J. M. Landsberg and G. Ottaviani, The geometry of rank decompositions of matrix multiplication I. Compare the geometric treatment of the six rank-one terms with the binary calculation on pages 597–599.
