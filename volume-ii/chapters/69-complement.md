# What does the missing space cost?

## Seven boards for one cube

Put eight pins at the corners of a cube. Light six of them separately, leaving 111 and 222 for last. On the seventh board light 111 with score one and 222 with score minus one.

![Six separate unit boards and one board with two opposite signed lamps.](figures/cube69.svg)

Stack the seven boards. The squared length of the stack is eight. One player may mix the seven boards by a determinant-one move. Three other players may each adjust one binary switch in precisely the same way on every board.

How small can the squared length become? There are fifty-six entries to watch. Cover all seven boards. We can solve the problem with a single cube.

## Which cube is missing?

Ask for a list of eight scores perpendicular to every board. Six scores must vanish. The two remaining scores must agree. For the shortest integer answer take a one at each end of the long diagonal.

![The two numbered columns record the two opposite lamps.](figures/ledger69x2.svg)

| Board | 111 | 222 | Other six |
| --- | --- | --- | --- |
| Seventh | 1 | −1 | All zero |
| Missing | 1 | 1 | All zero |

The primitive missing vector has length √2. As a tensor with three binary switches its capacity is two by Chapter 35.

We know from Chapter 8 that the seven-dimensional space has the same height as this line. But our seven boards might skip cells. Omit column 111. The seven remaining columns make a signed permutation board. So the index is one. The seven-dimensional volume really is √2.

What can the player with seven settings do with that volume?

## One last player

Freeze all the other moves. We have r independent rows. Write V for their volume. Row additions can remove successively every projection onto the earlier rows. These moves leave V unchanged. Now stretch each perpendicular row to length V^(1/r). The stretch factors multiply to one.

![Two slanting rows become perpendicular and then equal in length, keeping their area.](figures/equal69.svg)

The resulting sum of squared lengths is r times V^(2/r). Could a slanted or unequal list cost less? Its product of lengths is at least V by perpendicular projection. Its average squared length is at least the geometric mean of its squared lengths.

### Result 69.1    The last player’s price

> Minimum squared length = r V^(2/r).

The argument uses row additions and positive diagonal moves only. The last player can always finish this particular job even when the earlier players can only approach their best positions.

## When the first players move

For a full row board M of size r by n, write its list of maximal minors as δz. The integer list z has common divisor one. Its norm is the height of the row space.

If the other players apply a combined map h to the rows regarded as upright arrows, their new primitive starting list is carried along by the induced map on r-dimensional volumes. Write this map as ∧^r h. Its entries are the r-row minors of h, with row and column selections. This is Chapter 24 applied to all the windows at once.

> New volume = δ ‖(∧^r h)z‖.

The new coordinates can be real. The word primitive refers to our starting list. We do not clear denominators after each move.

Call the infimum of the lengths on the right without δ the number m. By letting the last player finish after every choice of h we get

> cap(T) = r(δm)^(2/r).

Can we calculate m with fewer boards?

## Carry the perpendicular too

Take a line along (1,1) and its perpendicular along (1,−1). Double the horizontal coordinate and halve the vertical one. The first arrow becomes (2,1/2). Sending the other arrow through the same change loses the right angle.

![The reciprocal change carries the perpendicular to one half, minus two.](figures/dual69.svg)

The correct partner is (1/2,−2). For any invertible h the partner move is the transpose of its inverse. Write it as k. Then

> (hu) · (kv) = u · v.

This tells us which space travels with the drawing. We need a little more. What tells us that the lengths of the two lists of volumes still agree? A perpendicular can point in the right direction and yet have the wrong length.

## Why the lengths agree

Let q = n − r. Write star z for the signed complementary list of Chapter 8. Choose the signs so that appending q columns to the r giving z produces the inner product of star z with the list of q-minors of the appended columns. This is expansion of the full determinant.

Move all n columns by h. The full determinant stays fixed because det h = 1. Thus star of the moved list, paired with every moved q-list, gives the old answer.

The coordinate q-lists occur by choosing coordinate columns. They form a basis. Our new partner must therefore be the inverse transpose of the action on q-lists applied to star z.

> star((∧^r h)z) = (∧^q k)(star z).

Taking minors commutes with transpose and carries inverses to inverses by the product rule of Chapter 24. The star itself changes signs and permutes coordinates. It preserves length.

Every allowed h has an allowed partner k. Take the inverse transpose separately on each switch. We never need to combine the switches into one large player.

## The exchange

Choose an integer basis of the whole lattice in the perpendicular space. Make its q rows into a tensor T⊥ with the original other switches. Its list of minors is star z up to sign. There is no new index to pay.

As h runs through the allowed moves, so does its partner. [Page 1336 (Chapter 69)](69-complement.md) gives us the same infimum m on the two sides. Apply the last player’s calculation twice.

> cap(T) = r(δm)^(2/r),      cap(T⊥) = q m^(2/q).

### Result 69.2    Complementary capacities

> (cap(T)/r)^r / δ² = (cap(T⊥)/q)^q.

We assumed integer entries and r independent rows with 0 < r < n. The identity includes m = 0. No minimum over the other players has been assumed.

A change of orientation of the complementary basis makes no difference. A reflection preserves length and conjugates the determinant-one moves into themselves.

## Open the seven boards

For our stack r = 7, q = 1 and δ = 1. The single cube on [page 1332 (Chapter 69)](69-complement.md) supplies the right side of the identity. We obtain

> cap(T) = 7 · 2^(1/7).

![The best costs on two stacks with the same perpendicular.](figures/ledger69x8.svg)

| Index | Start if seventh scaled | Capacity |
| --- | --- | --- |
| 1 | 8 | 7.729 |
| 3 | 24 | 10.578 |

We can see the first answer directly. The seven rows are perpendicular already. Give each length 2^(1/14). The other players cannot improve this because the missing cube is already balanced.

Multiply just the seventh board by three. The missing line has not moved. The index has tripled. The new minimum is 7 · 18^(1/7).

Now remember the three boards of Chapter 36. The missing line there held a two by two board. Have we already proved its capacity formula a second time?

## Workshop    /    Occupied and missing

### 1    A fixed area

Two rows are (3,0) and (1,2). Find explicit determinant-one moves bringing their squared length to the minimum. Verify the number by the determinant.

### 2    The seven-board stretch

Find the seven diagonal factors for the first stack on [page 1338 (Chapter 69)](69-complement.md). Multiply them. Repeat after the seventh board is tripled.

### 3    Recover Chapter 36

Let N be the signed normal board of three independent two by two boards. Write P = det N. Use the capacity of an ordinary square matrix and the index δ to recover the formula of Chapter 36.

### 4    A missing seat

If the rows are dependent, use only the row player to prove zero capacity. What replaces the exchange formula when r = n and the rows are independent?

## Workshop    /    Two missing directions

### 5    The return ticket

Exchange a full row tensor with its primitive complement and then exchange again. Which original lattice is recovered? What happens to the first index?

### 6    A pair of missing boards

Four rows in the space of two by three boards are the coordinate units outside the positions (1,1) and (2,1). Find the complementary tensor. Which unused settings let you determine the capacity of the four-row tensor?

### 7    No solution printed    /    Change the diagonal

In the seven-board construction replace the seventh row by scores a and −b on the opposite corners, with a and b positive integers. Determine the primitive normal, index and exact capacity.

### 8    Investigation    /    A second return

Construct four two-by-three boards of index one whose two missing boards, after regrouping switches, give the three-board example of Chapter 36 with |P| = 1. Compute the capacity by two successive exchanges.

## Worked solutions    /    Occupied and missing

### 1    A fixed area

Subtract a third of the first row from the second. Stretch the rows by √6/3 and √6/2. The product is one. The two squared lengths now total twelve, twice the absolute determinant.

### 2    The seven-board stretch

Set u = 2^(1/14). Use u six times and u/√2 once. Their product is u⁷/√2 = 1. After tripling, put v = 18^(1/14). Use v six times and v/(3√2) once.

### 3    Recover Chapter 36

The missing board is N/δ up to sign. Its capacity is twice the magnitude of its determinant, including zero at a singular board. Hence

> (cap(T)/3)³ = δ² · 2|P|/δ² = 2|P|.

### 4    A missing seat

Place all occupied rows first by a determinant-one basis change. With k occupied and r − k empty, scale occupied rows by t^(r−k) and empty rows by t^(−k). Let t decrease to zero. At full square rank the absolute determinant survives every move, so the last player gives r|det M|^(2/r).

## Worked solutions    /    Two missing directions

### 5    The return ticket

Over the rationals the double perpendicular gives the original row space. Our rule takes all its integral points. It therefore returns the saturation of the original lattice. It has no record of the old index. We had to keep δ outside the exchange.

### 6    A pair of missing boards

The missing boards are the two coordinate units in column one. In the three-setting slot multiply the first setting by t² and the other two by 1/t. The missing tensor approaches zero. Result 69.2 gives zero for the original tensor.

Check directly. The original four boards occupy only columns two and three. Multiply those by t and the first by 1/t². This is precisely the partner of the previous move.

The number of missing rows was two. We could no longer put the entire answer on a single normal arrow in the original six-dimensional space. We could still put it on one list of complementary minors.

## What did the length conceal?

Write down the missing cube of [page 1332 (Chapter 69)](69-complement.md) again. Move the second lamp to a neighbor of the first. The new cube still has squared length two. But one switch stays fixed, so we can squeeze this cube to zero.

Knowing the height of the missing line gave the starting price. To obtain the best price we needed to know where the eight coordinates of that line went when we folded them back into a cube.

### Notes and sources    /    Project argument, unrefereed

The complementary-space exchange is commonly called castling in invariant theory. The calculation on pages 1333–1337 proves the quantitative relation for the squared Euclidean convention used here. It uses the complementary minors of Chapter 8 and the volume operations of Chapter 24. The infimum in Chapter 36 is over independent slot changes.

Could we recover the missing information by measuring every cut before folding the list back up?
