# What does a shared index cost?

## Three lamps, a new rule

We described the behavior of three lamps on page 38. Now let’s build a simpler rule. Either every lamp is dark or every lamp is lit. Both possibilities must remain available.

![Parity permits 000, 011, 101 and 110. Agreement permits only 000 and 111.](figures/patterns.svg)

Put the lamps at three sites called A, B and C. A wire gives two sites a common label. With a binary wire, both ends read 0 or both read 1. Give every site permission to combine its own labels using a linear rule. We will make this precise before counting any wires.

### A first guess

Connect A to B and A to C. Site A now sees two bits. Keep a pattern when those bits agree and discard it when they differ. You can check that the two surviving patterns are exactly the ones we want.

Two wires work for one shared bit. How many wires will we need for two shared bits? Four certainly work. Could we get away with three by joining the sites in a triangle?

> Try the triangle before turning the page. Each lamp sees two bits. Is that enough to make all three lamps display the same two-bit label?

## From addresses to arrows

A table tells us which patterns to keep. Give 000 and 111 the entry 1. Give every other address the entry 0. Fix the last bit and we can draw this three-index table on two sheets.

![Two slices at C equal to zero and one, with rows A and columns B. Only the entries 000 and 111 are one.](figures/diagonal.svg)

### A way to build the table

Write e0 for the arrow (1, 0) and e1 for (0, 1). The numeral names the position of the single 1, counting from zero. To combine three arrows, multiply their entries at the chosen address. Mathematicians call this a tensor product and write it with a circled times sign.

> (u ⊗ v ⊗ w)[i, j, k] = u[i] v[j] w[k]

For example, the product of three copies of e0 places one 1 at 000. At 010 its value is 1 × 0 × 1 = 0. A second product can place a 1 at 111. Add the two tables entry by entry to build our target D.

> D = e0 ⊗ e0 ⊗ e0 + e1 ⊗ e1 ⊗ e1

Every pair (a, b) is a unique combination of a copies of e0 and b copies of e1, allowing real weights. Such a list of building blocks is a basis. We use one basis at each site.

## Order, dimension and exponent

Our notation has gathered several different counts. To keep them straight, imagine that each of three sites can display any digit from 0 through 9. We want agreement again.

![Three sites, each with ten choices. The marked choices agree on the digit seven.](figures/digits.svg)

### Order counts slots

There are three sites, so the tensor has order three. Its entries need three addresses. A matrix has order two.

### Dimension counts choices at one site

Each site has ten basis vectors. The array has 10 × 10 × 10 = 1,000 positions. Only ten entries are 1. Think of 000, 111 and so on through 999. The remaining 990 entries vanish.

### The exponent belongs to the ruler

If we square all the entries, add them and take a square root, we get √10. The exponent two comes from our choice of Euclidean norm. Changing the number of sites or digits does nothing to that choice.

Watch for a fourth number later, the rank of a matrix obtained by rearranging the table. It measures independent directions. We will specify which matrix we mean every time.

## Two copies or twice the entry?

Start again with the agreement tensor D for one bit. Add D to itself. The result still has only two nonzero entries. Both now read 2. No site acquired another choice.

Form the product of two independent copies instead. Pick a bit in the first copy and a bit in the second. At each site put the two local bits together in that order. A product entry is 1 exactly when both copies agree across sites.

![Two copies of a bit give four ordered pairs, each repeated at all three sites.](figures/grouping.svg)

For example, the first copy might give 111 while the second gives 000. Each site now reads 10. The address across sites is (10, 10, 10). We have four nonzero entries in a 4 × 4 × 4 table. Call this target D4.

### Why the logarithm appears

With n independent copies there are 2 raised to the power n possible strings per site. A base-two logarithm turns that count back into n bits. More generally, combining independent labels of sizes d and f gives df possible pairs.

> log₂(df) = log₂ d + log₂ f

Here independence means that every pair is available. We have assumed no probability distribution on those pairs.

## What may a site do?

A linear map is a rule for replacing arrows. Specify what happens to the basis arrows, then carry sums and numerical factors through the rule. For instance, if a map sends e0 to u and e1 to v, it sends 3e0 − e1 to 3u − v.

Site A holds one bit from the wire AB and one from AC. Its four input basis arrows are named 00, 01, 10 and 11. The following rule acts on those four arrows.

![A keeps the two agreeing inputs. The two mismatched basis vectors map to the zero vector.](figures/filter.svg)

### Zero has two jobs

A basis arrow labeled 0 is the nonzero vector (1, 0). The zero vector is (0, 0). A product containing the zero vector vanishes at every address. This is how a whole term disappears.

On the wires choose i for AB and j for AC. Before the map there are four terms. Each has labels (ij, i, j) at A, B and C. Applying the rule leaves (0, 0, 0) and (1, 1, 1), each with coefficient 1.

Applying a separate linear map at each site is called a tensor restriction. Each site may combine everything it holds. It cannot read a label held only elsewhere.

## Turn a tensor into a matrix

To investigate the triangle, draw a boundary around A. Give the matrix one row for each label at A and one column for each joint label at B and C. This rearrangement is called a flattening.

![The one-bit agreement tensor flattened at A has two rows and four columns. The two nonzero columns are independent.](figures/flat.svg)

Columns are independent if the only way to combine them to get zero is to give them all weight zero. Otherwise we can solve for a column with nonzero weight in terms of the rest. Rank is the largest number we can keep independent. Here the first and last columns suffice. The two zero columns add nothing. Rank is 2.

### Try four labels

For D4 the same operation produces four rows and sixteen columns. Only columns for matching pairs at B and C survive. Those four columns are exactly the four coordinate arrows, each with its 1 in a different row. Their rank is 4.

The same reasoning works for any number d of shared labels. The matrix across any one-site cut has rank d.

### Why bother flattening?

We use a standard fact from linear algebra. Counting independent rows gives the same rank as counting columns. Next we will see why adding many new columns may leave rank unchanged.

## How many columns can we make?

Take two columns u = (1, 0, 1) and v = (0, 1, 1). Read each triple from top to bottom. A scaled copy of u might be 2u = (2, 0, 2). Add three copies of v and you get (2, 3, 5).

### Try two switches

Give each column an on/off switch. Off means multiply by 0. On means multiply by 1. Add the results. Here are all four settings, including the one where both switches are off.

![The columns u and v generate zero, u, v and their sum. The four-column matrix has rows 0101, 0011 and 0112.](figures/switches.svg)

The original matrix has three rows and two columns. The new one has three rows and four columns. Both have rank 2. We kept u and v, and the other columns add no independent direction.

With N switches there are 2 to the power N settings. We can record them as that many columns, each with the original M rows. Different settings can give the same column. For example, if u and v were identical, either switch alone would give the same result.

> Count settings, distinct outputs and independent directions separately. In this example those counts are 4, 4 and 2.

## Allow any scale factor

Now allow any real weights a and b, including fractions and negative numbers. Watch what happens to the three entries.

> au + bv = (a, b, a + b)

There are infinitely many results. Yet every one obeys the same rule. Its last entry equals the sum of the first two. We can reach (2, 3, 5) but never (2, 3, 6). The reachable set is a plane through the origin called the column space, or span of the columns.

### A matrix of instructions

Call the original matrix X. Each column of R lists two weights. To form XR, use those weights to combine the two columns of X, one pair at a time.

![X times R equals Y. Four sets of weights are (1,1), (2,2), (−1,−1) and (0,0). All outputs are multiples of (1,1,2).](figures/recipes.svg)

Column two is 2u + 2v = (2, 2, 4). Each pair uses equal weights, so all outputs lie on the line through u + v. Rank drops to 1 despite having four columns.

For X of size M × N, choose R of size N × K. Then XR has size M × K. We may choose any positive integer K, but always

> rank(XR) ≤ rank(X).

## A rule no local map can break

Keep just the first two entries of each triple. Now u and v become (1, 0) and (0, 1). The plane has moved into a different space. Its dimension remains two.

If r arrows generate all columns, a linear map L sends them to generators of the new columns. At most r independent directions remain.

Across the cut on page 50, A acts on each column. B and C mix the columns through R. With L at A the result is LXR.

> Under local linear maps, the matrix rank across a fixed cut cannot increase.

### Count the crossing wires

![Cut isolating A crosses AB and AC. The edge BC lies outside the cut.](figures/cut.svg)

Two crossing bits give A four possible labels, hence at most four independent rows. A wire between B and C adds no label at A.

With k binary wires A has at most 2 to the power k rows. For n shared bits we need 2 to the power n independent rows. Thus k must be at least n. The same holds at B and C.

## Every wire gets counted twice

Take exactly three sites, with binary wires between pairs and one local linear map at each site. We require exact agreement on n bits. Let a, b and c count the wires touching A, B and C. Call the total number of wires W.

> a + b + c = 2W

Each wire has two ends. Our three rank tests require a, b and c to be at least n each. Add the inequalities and divide by two.

> W ≥ 3n/2

![A table compares lower bounds and two-wire-per-bit constructions for one through four shared bits.](figures/counts.svg)

For one bit the bound rounds up to 2. Page 49 reached it. For two bits the bound is 3. To use exactly three wires each site must touch two. With three sites this forces one wire per pair.

### The tempting conclusion

The triangle has four independent rows at each cut. Its neighbors can read both crossing bits, so different rows have nonzero entries in disjoint sets of columns.

Does passing every test prove the triangle works? Take a moment to decide. We will need a different measurement to settle this.

## Four directions leave no room

Suppose the triangle can produce D4. At each site its two incoming bits give four basis arrows. The output also has four. Could the local map throw away even one independent direction?

No. If the four images spanned only three directions, the output flattening at that site would have rank at most 3. We need 4. So each local map must send a basis to a basis. We can reverse it by sending those four images back to the original arrows.

### A different experiment

At A assign one numerical weight to each local label. Replace its four slices by their weighted sum. What remains is a matrix whose rows are labels at B and whose columns are labels at C. This operation is called contraction with a linear functional.

![For D4, selecting the first slice gives a 4 by 4 matrix with just the first entry equal to one.](figures/select.svg)

For D4 put weight 1 on the first label and 0 on the others. Only the first diagonal entry survives. The matrix has rank 1.

The question now is whether the triangle can ever leave a rank-one matrix, even if we allow arbitrary real weights at A.

## The bit that refuses to vanish

Name the AB bit i, the AC bit j and the BC bit k. Site A sees (i, j), B sees (k, i) and C sees (k, j). Let A give its four labels weights a, b, c and d in the order 00, 01, 10, 11.

![A four by four matrix has two identical diagonal blocks containing a,b,c,d, with zeros in both off-diagonal blocks.](figures/blocks.svg)

When the row and column disagree about k, the entry is zero. When they agree, it is the weight assigned to (i, j). The very same four weights appear twice, once for each k. Site A cannot see k.

### Why the rank cannot be one

If every weight vanishes, the matrix has rank zero. Otherwise choose a nonzero column in the first block. Its copy in the second block is nonzero on a disjoint pair of rows. Neither can be a multiple of the other. The matrix has rank at least 2.

Try keeping only a = 1 and setting b, c and d to zero. You still get two independent columns. Changing the weights cannot remove just one copy of the block.

## Three wires fail. Four work.

One question remains. Could the three local maps change the result of the slice experiment? Suppose we apply them first and then select the first output slice at A.

At A, trace that selection back through its map. For each original basis arrow, read the first coordinate of its image. Those four numbers are exactly the weights to use on the original slices. Our calculation allowed every possible choice of weights.

At B and C, the linear maps commute with taking a weighted sum over A. So we can apply them to the resulting matrix afterward. They are reversible. Neither can increase rank, and neither can decrease it, since its inverse would then have to increase rank.

### The contradiction

The selected output slice has rank 1. Before the reversible maps at B and C, it would have had to have rank 1 as well. Page 56 rules that out for the triangle.

> In the exact three-site model, sharing two independent bits requires four binary wires.

Four suffice by running the construction on page 49 twice. The three cut tests only forced three wires. The extra obstruction was visible in how the slices fit together.

### The limits of this proof

We assumed a single network of binary wires, exact equality and one local linear map per site. We did not allow sums of networks or approximation. The proof gives no four-wire requirement for a different model.

## Give the wires a length

Put the sites at points in the plane. The arithmetic tensor geometry manuscript charges each wire its length times the base-two logarithm of the number of labels. For a binary wire this is just its length. [4]

![A triangle with side lengths three, four and five. Its half-perimeter is six.](figures/pricetri.svg)

Let x, y and z count binary wires along AB, AC and BC respectively. For n shared bits the cut tests say

> x + y ≥ n       x + z ≥ n       y + z ≥ n.

Multiply these inequalities by 1, 3 and 2 in that order. Adding gives

> 4x + 3y + 5z ≥ 6n.

The left side is precisely the length of all the wires. The right side is n times half the perimeter. The weights were chosen so that the two endpoint contributions add up to each edge length.

Connect A to both neighbors for a cost of 7 per bit. Our argument gives a floor of 6. What is the true minimum for one bit? Exercise 3 asks you to close the gap.

## Preview   What if we allow error?

Wrap the rubber band from page 30 around the sites sharing one label. The manuscript multiplies half that perimeter by the base-two logarithm of the label count. Use length for a segment. Independent weights add. [4]

### What we have proved

Page 58 proved a bound for one exact network. The next paragraph is optional. We stay with exact networks through Chapter 7.

### What the authors report

Fix finitely many planar sites and a product of shared indices of weight w. For n copies let Z be a sum of restricted wire products on these sites. The base-two logarithm of the number of terms, divided by n, must tend to zero. Two errors are allowed in the equation

> target = Z + G + L.

Every entry of G must be an integer multiple of 2 raised to a positive integer power q. Each entry of the sum Z is an integer multiple of 2^(−b), with b a nonnegative integer. The ratio b/q must tend to zero. The Euclidean size of L divided by the size of the target must also tend to zero.

Some wire product must cost at least nw up to a shortfall tending to zero per copy. See page 854.

### Where the elementary proof stops

Adding two rank-one matrices can give rank two. Even a tiny perturbation can change rank. A proof that handles the two errors needs more than the exact rank test we used here.

## Workshop   Test the construction

### 1   One label, several counts

Four sites share a single label from eight possibilities. Find the order, local dimension, entry count, nonzero count, Euclidean norm, one-site cut rank and number of shared bits.

### 2   Inspect the repeated block

On page 56 choose a = 1, b = 2, c = 2 and d = 4. What is the matrix rank? Change only d to 5. What is the rank now? Explain why no choice can produce rank 3.

### 3   Pay for one bit

For the 3, 4, 5 triangle, find the minimum total wire length needed to share one bit exactly. Why does repeating the shortest edge fail?

### 4   All triangles

Assign each vertex a nonnegative weight. On each edge the two endpoint weights must add to its length. Find the weights and prove the half-perimeter bound for n shared bits.

### 5   The danger of a small error

Start with a two-by-two matrix whose first diagonal entry is 1 and whose other entries are zero. Put a tiny positive number in the second diagonal position. What happens to rank? What happens to the Euclidean size of the change?

> Hint for exercise 4. Add AB and AC, then subtract BC. Which vertex contributions disappear?

## Solutions and a question to keep

### 1   One label

Order 4, dimension 8 at each site, 8 × 8 × 8 × 8 = 4,096 entries. Eight are 1, so the Euclidean norm is √8. The flattening has eight independent rows. The shared label represents three bits.

### 2   The block

With d = 4 the second column of each block is twice the first. Each block has rank 1. The two blocks use disjoint rows and columns, so their ranks add to 2. With d = 5 the block determinant is 1 and the total rank is 4. Two identical blocks always have even total rank.

### 3   One bit

Each site must touch a wire. Repeating one edge leaves the third site isolated. The two shortest distinct edges cost 3 + 4 = 7. They meet at A, so the local filter on page 49 attains that cost.

### 4   Any triangle

Write AB for the length of edge AB. At A use (AB + AC − BC)/2. At B and C use the corresponding formulas with their names first. Each weight is nonnegative by the triangle inequality. The weights at A and B add to AB, and likewise for the other edges. Their total is half the perimeter. Multiply each cut inequality by its vertex weight and add.

### 5   A small error

The rank jumps from 1 to 2. The Euclidean size of the change equals the tiny number, which can be as small as we please. When measuring shared information, what can take the place of rank if small errors are allowed?

## A glossary of questions

### Which two did you mean?

Two slots make a matrix. Two choices at one slot give local dimension two. Squaring in the Euclidean norm uses the exponent two. The rank of a flattening can also be two. Page 47 separates these counts.

### How do I combine independent choices?

Take a tensor product. At each site, group the local labels into ordered pairs. Ordinary addition combines coefficients at matching addresses. Page 48 shows why doubling a coefficient does not create a second bit.

### What can a site do alone?

A restriction uses a separate linear map at each site. Page 49 gives a filter that discards two basis arrows. A contraction at one site turns each of its arrows into a number. The other sites retain their slots, as on page 55.

### Which rank did we use?

A flattening rearranges an array into rows and columns across a chosen cut. The slice test instead collapses one slot by a weighted sum. Both give matrices, but they answer different questions. We have not defined a single rank that captures everything about a tensor.

### What could preserve rank?

If we throw away the coordinates of the columns and keep just their lengths, rank can disappear from view. What if we keep all their pairwise dot products? That brings us back to Chapter 3.

[4] OpenAI, Arithmetic tensor geometry, 11 December 2026 manuscript. See the introduction for the definitions and two-error bound.
