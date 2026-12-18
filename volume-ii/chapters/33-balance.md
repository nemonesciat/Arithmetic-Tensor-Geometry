# When is a tensor balanced?

## Two boards of equal weight

Put one lamp at the upper left of each board. Its score is one. The two boards have equal length. Slide the second lamp to the bottom right on its own board. The lengths still agree.

![In the first pair both boards light the upper left entry. In the second pair one lights the upper left and one the lower right.](figures/lamps33.svg)

Hold the third switch at 1 to see the first board U and at 2 to see the second board V. Now turn the axes of that switch through an eighth of a revolution. The new boards are

> (U + V)/√2          and          (V − U)/√2.

In the first pair one whole board goes dark. In the second pair both boards still have length one. Nothing about the two original lengths told us which outcome to expect.

The missing information is familiar. When we first tried to measure the area of a leaning frame, we needed to know how much of one arrow lay along the other. Now the arrows have four coordinates each.

## The entry that the scales missed

Read across the rows of U to make a list of four numbers. Do the same for V. Their dot product is the sum of the four products at corresponding positions. Use the letters a, b and c for three measurements.

> a = U · U          b = U · V          c = V · V.

Put them into a symmetric board with rows (a, b) and (b, c). This is the Gram matrix of the two slices.

![The two Gram matrices have diagonal entries one. Repeated lamps give off-diagonal entries one. Separated lamps give zeros.](figures/grams33.svg)

The diagonal entries are squared lengths. Their sum, called the trace, is the squared length of the entire tensor. The other two positions record the same overlap b.

In the first experiment the trace is two and b is one. In the second the trace is still two and b is zero. Subtracting one board from the other revealed precisely the difference that the diagonal entries had missed.

## A ruler for every mixture

Choose any two real numbers x and y. Expand the squared length of the board xU + yV.

> ‖xU + yV‖² = ax² + 2bxy + cy².

The two middle products agree, which is where the 2 comes from. Three entries in a Gram matrix now tell us the length of every mixture we could make.

![For unit weight pairs at zero, forty-five and ninety degrees, repeated lamps give squared lengths one, two and one. Separated lamps always give one.](figures/mix33.svg)

Restrict the weights to the unit circle. If a = c and b = 0, the formula becomes a times x² + y², hence always a.

Conversely, suppose the squared length stays constant all around that circle. Testing (1, 0) and (0, 1) forces a = c. Testing the direction (1, 1)/√2 now gives a + b. It can equal a only if b vanishes.

### Balance in one slot

We call the slot balanced when its two slices have equal lengths and are perpendicular. Equivalently, its Gram matrix is a multiple of the identity. We have just proved that every unit mixture then has the same length.

## Three cuts of the same cube

A real two by two by two tensor has three switches. We can hold any one still and arrange the other two as a board. To name the three Gram matrices, number them by the switch we held still.

![Three views of the same cube. The two opposite faces in each view are the slices for one switch. Corresponding corners are joined.](figures/faces33.svg)

Write N = ‖T‖². Every entry is counted once in each pair of slices. Each Gram matrix therefore has trace N.

> G₁ = G₂ = G₃ = (N/2) I.

This is our test for a balanced tensor. All three equalities must hold. There is no requirement that the entries of T have equal sizes.

For D = eee + fff each switch separates the two lamps onto different boards at different positions. The Gram matrix is I every time. For W = fee + efe + eef each switch separates two lamps from one. The slices are perpendicular but their squared lengths are 2 and 1. All three tests fail.

As in Chapter 32, e means switch position 1 and f means position 2. Products of letters stand for pure tensors.

## A diagonal that tells half the story

Use the first pair from page 696. In our compact notation the tensor is eee + eef. For the last switch the Gram matrix has four ones. Its diagonal looks balanced.

The rotation from page 696 replaces U and V by √2 U and zero. Their new squared lengths are two and zero. A squeeze can now reduce the total as far as we wish.

![A rotation transfers the overlap of two repeated boards into unequal diagonal entries. A squeeze then reduces the occupied board.](figures/hidden33.svg)

Try the same rotation with arbitrary U and V. The new squared lengths are

> (a + c)/2 + b          and          (a + c)/2 − b.

Whenever b is nonzero these are unequal. We can therefore expose every failure of balance by inspecting the diagonal, provided we are willing to rotate first.

If a and c already differ, even that rotation is unnecessary. We next work out exactly how much a squeeze can save.

## How far should we squeeze?

Suppose both slices are nonzero and have squared lengths a and c. Multiply the first by t and the second by 1/t for t positive. This move has determinant one. The new total is

> a t² + c/t².

The product of the two summands stays ac. Their sum is smallest when they are equal. Indeed, subtract 2√(ac) and what remains is the square of t√a − √c/t.

![For initial squared lengths four and one, equalizing gives two and two. An excessive squeeze leaves one and four.](figures/squeeze33.svg)

The best choice satisfies t^4 = c/a. If a = 4 and c = 1, take t = 1/√2. The total falls from five to four. Taking t = 1/2 instead merely exchanges the shares.

If one slice is zero, shrink the other toward zero as on page 700. A nonzero tensor cannot reach zero by an invertible move.

We can now draw our first conclusion. If even one slot fails its balance test, a rotation followed by a squeeze in that slot makes the tensor strictly shorter.

## A familiar area in four dimensions

The two lists U and V span a parallelogram. The square of its area is the determinant of their Gram matrix.

> Area² = ac − b².

When U is nonzero, subtract (b/a)U from V. The remainder is perpendicular to U and has squared length c − b²/a. Multiply by the squared base length a to get the formula. If U is zero both sides vanish.

![The sloping side V splits into a component along U and a perpendicular height. In the equal-area square the two sides are perpendicular and equal.](figures/area33.svg)

Any determinant-one mixing of U and V preserves this area. For independent lists the new sides are made by a unit-area change of coordinates in their span. For dependent lists every such parallelogram stays flat.

The squared lengths of any new pair sum to at least twice the area. First use the arithmetic–geometric mean inequality and then the fact that the product of two lengths bounds their area.

Can we always attain that lower bound by working in just this slot?

## Turn until the overlap disappears

Turn the two lists continuously. At a quarter turn they have become −V and U. Their dot product is now −b. Somewhere along the way the dot product must have been zero. If it started at zero, no turn was needed.

For independent lists both lengths are still positive. Use page 701 to equalize them. Their product is the preserved area, so we have attained the lower bound.

> Least squared length in one slot = 2√(ac − b²).

![Starting with squared lengths five and five and overlap three, a turn gives eight and two with no overlap. A squeeze gives four and four.](figures/orthogonal33.svg)

For example, take the lists (2, 1, 0, 0) and (2, −1, 0, 0). The turn on page 696 gives perpendicular lists of squared lengths eight and two. The best squeeze brings their sum down to eight.

For dependent lists the same expression gives the infimum. Once they are perpendicular, at least one must be zero. Unless both are zero the infimum is never reached.

## What happens to the other two slots?

Change only the first switch of D. Stretch e by two and shrink f by half. The result is

> 2eee + (1/2)fff.

For each of the other switches its two slices now have squared lengths four and one quarter. Their Gram determinants are still one in this example. Their traces have changed.

![The stretch acts in one slot of D, but every cut now sees one large lamp and one small lamp.](figures/ripple33.svg)

A rotation behaves differently. Look at the first slot as a pair of lists. Mixing them by a rotation preserves the condition that every unit mixture has the same length. It just rotates the circle of choices.

Look instead at either other slot. Inside each of its two boards, the first switch rotates corresponding pairs of entries. The same rotation acts on both boards. It preserves their lengths and their dot product.

Thus rotations in any of the three slots preserve balance in every slot that was already balanced. Squeezes can disturb it. This distinction will let us handle three simultaneous moves.

## Could the three players cooperate?

We know that an unbalanced tensor can be shortened. Suppose all three Gram matrices pass. No player acting alone can lower the total. Could one player accept a temporary increase that lets the others save even more?

![A proposed sequence first increases the squared length. A later step would have to fall below the original level to defeat the balance test.](figures/detour33.svg)

This question matters because after the first squeeze the other players may see quite different boards. An argument that checks each player only at the start would leave a gap.

We will take an arbitrary triple of determinant-one moves and account for its final cost all at once. There are two steps.

First, any one of the moves can be carried out by a rotation, a squeeze and another rotation. Second, after the initial rotations, the squared entries of a balanced tensor give equal weight to both sides of each switch.

The first step belongs to plane geometry. The second will turn our eight entries into a probability distribution.

## Find the two special directions

Let A be a real two by two matrix with determinant one. Turn an oriented perpendicular pair of unit arrows u and v together. Observe the dot product of their images Au and Av.

After a quarter turn the arrows are v and −u. The observed dot product has changed sign. By continuity we can choose u and v so that Au and Av are perpendicular.

![An oriented pair of perpendicular unit arrows and their perpendicular images. The image lengths are reciprocal because the area is one.](figures/axes33.svg)

Their signed area is one. Their lengths must therefore be t and 1/t for some t positive. The images in their given order are positively oriented.

To perform A on any input, first rotate u and v onto e and f. Stretch these axes by t and 1/t. Finally rotate the axes onto the directions of Au and Av.

The proposed map agrees with A on both u and v. Every arrow is a linear combination of those two, so the maps agree everywhere. This is the plane, determinant-one case of the singular value decomposition.

## Put the rotations at the ends

Operations in different slots commute. On a pure tensor the first operation changes the first list and the second changes the second list. Either order gives the same three lists. Addition extends this fact to every tensor.

![Three parallel rows of moves grouped into initial rotations, simultaneous squeezes and final rotations.](figures/stages33.svg)

Decompose the three changes by page 706. Now gather all the initial rotations together, followed by all the squeezes and then all the final rotations.

The initial rotations may alter every entry. They preserve the length and, by page 704, every balance condition. Call the rotated tensor X.

The final rotations cannot alter the length reached by the squeezes. It remains to check just one calculation. Starting with any balanced X, can three simultaneous diagonal squeezes reduce its length?

The entries of X may have either sign. We shall assign them weights that are always nonnegative.

## A probability hidden in the entries

For a nonzero balanced X, divide the square of each entry by N, the total squared length. This assigns a probability to each of the eight addresses. The probabilities add to one.

Look at just the first switch. The total probability of position 1 is the squared length of the first slice divided by N. Balance makes it one half. The same holds for position 2 and for the other switches.

![D places half its probability at 111 and half at 222. A four-lamp tensor places one quarter at each even-parity address. Every individual switch is fair in both experiments.](figures/fair33.svg)

The switches need not be independent. For D, knowing one switch tells us all three. Yet each switch considered alone is fair. These individual distributions are called the marginals.

We needed the off-diagonal Gram entries before this step. They guaranteed that fairness would still hold after the initial rotations, however those rotations were chosen. The squares alone in the original coordinates could not promise that.

## The gains and losses cancel in logarithms

Let the three squeezes multiply their first directions by r, s and t, all positive. The second directions receive the reciprocals. Let m be the multiplier at an address. At 121, for instance, m = rt/s.

The new squared length divided by the old one is the weighted average of m², using the probabilities on page 708.

![Each first position contributes a positive signed logarithm and each second position the opposite. Both positions carry total probability one half.](figures/logs33.svg)

Take the logarithm of each multiplier before averaging. The first switch contributes log r with probability one half and −log r with probability one half. Its average contribution is zero. So are the contributions of the other two.

The logarithm of a product is a sum. Linearity of the average therefore gives

> Average of log(m²) = 0.

No independence was needed. But we want the average of m² itself. Taking a logarithm and averaging are different operations. We need a bound that passes from one to the other in the right direction.

## From a local test to a global minimum

### Result 33.1    Derived here

For any positive number z we have z ≥ 1 + log z. Indeed, the difference z − 1 − log z has derivative 1 − 1/z. It decreases up to one and increases afterward. Its minimum value is zero.

![The curve z minus one minus log z touches the horizontal axis at one. It is positive on both sides.](figures/gap33.svg)

Apply this inequality to z = m² at every address and take the weighted average. Page 709 gives

> Average of m² ≥ 1 + 0 = 1.

The three squeezes cannot reduce squared length. Neither can the entire triple of changes, since we accounted for its rotations on page 707.

### The balance criterion

A real two by two by two tensor has minimum Euclidean length in its orbit under independent determinant-one changes exactly when all three slice Gram matrices equal half the total squared length times the identity.

The forward direction was page 701. We have just proved the reverse direction for nonzero tensors. The zero tensor satisfies both conditions directly.

## Can two shortest answers look different?

Suppose X is balanced and three squeezes preserve its length. The average of the nonnegative gaps m² − 1 − log(m²) is zero. At every address of positive probability the gap must vanish. Thus m² = 1 there.

All the multipliers are positive, so each occupied entry is multiplied by one. Empty addresses stay empty. The squeezes leave the tensor itself unchanged.

![Opposite squeezes in the first two slots cancel at both occupied addresses of D. The third slot is unchanged.](figures/still33.svg)

Return to the full triple of moves on page 707. If the starting and ending tensors are both shortest in the same orbit, the intervening squeezes have just been shown to fix the initially rotated tensor. Only the rotations matter to the result.

Thus two shortest representatives of the same orbit differ by rotations in their three planes. The changes that connect them need not themselves be rotations. On D, stretch the first e direction by two and the second by one half, with reciprocal factors on f. The two occupied entries stay exactly as they were.

## Four lamps find their balance

Put scores 4, 1, 1 and 1 at 111, 122, 212 and 221. Call the result T. Its squared length is 19. At each switch the two boards have disjoint supports, meaning that no position is occupied in both. Their squared lengths are 17 and 2.

![The same squeeze in each plane dims the score four and brightens the three unit scores until all four equal the square root of two.](figures/four33.svg)

Use the same positive squeeze factor t in every slot. The first score becomes 4t³. Each other address has two second positions, so each other score becomes 1/t.

Equal scores require 4t^4 = 1. Take t = 1/√2. Each of the four scores is now √2. Each switch has two scores on each side and the slices are still perpendicular. All three Gram matrices are 4I.

The new squared length is eight. Page 710 certifies that no combination of allowed changes can improve it. We found the move by looking at four numbers. The proof of optimality covers even moves that would light up all eight positions.

## Workshop    /    Read the overlap

### 1    Same diagonal, different verdict

Take U = (1, 1, 0, 0). Compare V = (1, −1, 0, 0) with V = (1, 0, 1, 0). Write both Gram matrices. Which pair passes the test in this slot? Find the least squared length in each case.

### 2    A flat parallelogram

Let V = 2U, with ‖U‖ = 1. Find the trace and determinant of the Gram matrix. Give a unit pair of mixing coefficients that makes a zero board. Can a reversible change in this slot achieve the infimum?

### 3    A fair switch that cheats

Put score one at all eight addresses. What probability does page 708 give each address? Are all the switches fair? Compute one Gram matrix and explain the verdict.

### 4    Read the three cuts

For T = eee + fef, find the three Gram matrices. Which player can shrink T toward zero without help from the others? What happens to the two balanced slots during this particular move?

## Workshop    /    Test the minimum

### 5    A weight that never moves

Use squeezes with factors 2, 3 and 1/6 on D. Check both occupied addresses. What equation must three positive factors satisfy if their simultaneous squeeze is to preserve the length of D?

### 6    Two routes to eight

For the original four-lamp tensor of page 712 find the two slices at the third switch. Compute the determinant of their mixture and the discriminant. Does the lower bound on [page 689 (Chapter 32)](32-polynomials.md) also certify the minimum squared length eight?

### 7    One repair upsets another

Use the four addresses of page 712 with positive scores whose squares, in the same order, are 1, 4, 2 and 3. Verify that the first switch is balanced. Squeeze only the second switch with t² = 3/2. Does the total fall? Does the first switch stay balanced?

### 8    At the edge of the orbit

Suppose a sequence of allowed transforms of a fixed tensor has lengths approaching the infimum. Suppose also that the tensors themselves converge to Y. Must Y be balanced? Must it belong to the original orbit? Try W for the second question.

## Worked solutions    /    1 through 4

### 1    Same diagonal, different verdict

Both diagonals are (2, 2). The first overlap is zero, so the first Gram matrix is 2I and the minimum squared length is four. The second overlap is one. Its Gram determinant is three, so its minimum squared length is 2√3.

### 2    A flat parallelogram

The rows are (1, 2) and (2, 4). The trace is five and the determinant is zero. Take the pair (−2, 1)/√5. The mixture vanishes. A squeeze can send the remaining board toward zero. An invertible move cannot make both boards vanish.

### 3    A fair switch that cheats

Every address has probability 1/8. Each switch is fair. Both boards consist of four ones, so all four Gram entries are four. A rotation reveals that the two slices carry the same list. Fairness in one choice of axes is insufficient.

### 4    Read the three cuts

The first and third Gram matrices are I. The middle one is diagonal with entries 2 and 0. Squeezing the middle slot multiplies the whole tensor by t. The two other Gram matrices become t²I, so those slots remain balanced.

## Worked solutions    /    5 through 8

### 5    A weight that never moves

The two multipliers are 2 × 3 × (1/6) and its reciprocal. Both equal one. In general the product of the three positive factors must equal one, by the equality test on page 711.

### 6    Two routes to eight

The first slice has diagonal 4 and 1. The second has both off-diagonal entries equal to one and zeros on the diagonal. The determinant is 4x² − y². Its discriminant is 16. Thus the fourth power of the length is at least 64 and the squared length is at least eight.

### 7    One repair upsets another

The first shares begin at five and five. The second shares begin at three and seven. After the squeeze the total is 9/2 + 14/3 = 55/6, below ten. The first shares are now 3/2 + 8/3 = 25/6 and 3 + 2 = 5. Their sum agrees, but their equality is lost.

### 8    At the edge of the orbit

By continuity Y has the limiting length. If a fixed allowed move shortened Y, it would also carry sufficiently late members of the sequence below the original infimum. That is impossible. Thus Y is balanced by page 710. For W the limit can be zero, which lies outside its orbit.

## A shortest answer at the boundary

Take any nonzero tensor and choose a sequence of orbit points whose lengths tend to the infimum. The sequence is bounded. By the nested-interval argument of Chapter 13 we can extract a subsequence converging in all eight entries. The last workshop problem proves that its limit is balanced.

For D we could start at the minimum. For the four lamps we found the right squeeze. For W we had to leave the orbit to reach zero. In each case the closure contains a shortest answer.

### Notes and sources    /    Classical

[42] R. W. Richardson and P. J. Slodowy, Minimum Vectors for Real Reductive Algebraic Groups (1990). The minimum and rotation statements here are a concrete real instance of the theory of minimum vectors associated with Kempf and Ness.

For tensor scaling and the null cone see reference 41 on [page 695 (Chapter 32)](32-polynomials.md). We have proved the criterion here using only two-dimensional changes in real coordinates.

The sequence we just chose presupposes that we can get arbitrarily close to the best length. Can we construct such a sequence by adjusting one Gram matrix at a time?
