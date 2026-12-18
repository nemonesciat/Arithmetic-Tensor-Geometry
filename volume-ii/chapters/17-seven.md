# Why seven products are necessary

## Where does the six go?

Put a 2 in the upper right corner of a two-by-two matrix. Put a 3 in the lower left corner of a second matrix. Leave every other entry zero.

![A two in row one column two meets a three in row two column one. Their six appears in row one column one.](figures/six17.svg)

The 2 sits in row 1 and column 2. The 3 sits in row 2 and column 1. The inner labels agree, so the entries meet. The outer labels tell us where to send the 6.

Slide the 3 up one square. Now the inner labels disagree. The product matrix is zero.

One move erased a contribution without changing the length of either input. To understand the cost of multiplication we need to record which pairs meet and where their products go.

The five lamps asked three labels to agree. Matrix multiplication asks for three separate agreements. That small change gives us room to share work.

## Eight routes to four destinations

Use the same letters as on page 98 of Volume I. Write X for the left input and Y for the right. Name the four entries of their product P, Q, R and S.

![The inputs have rows a b, c d and e f, g h. The output has rows P Q and R S.](figures/letters17.svg)

Follow the first row of X across the two columns of Y. Then do the same with the second row.

> P = ae + bg          Q = af + bh

> R = ce + dg          S = cf + dh

The opening example used bg. It shares its destination with ae. The input b also has a second job, meeting h on its way to Q.

### A board of switches

Turn on just one entry in each input by setting it to 1. Observe one output. There are four choices in each of the three positions, giving 64 tests. Eight return 1. The other 56 return zero.

A device which passes all 64 tests will multiply arbitrary inputs provided it is linear in each input separately. Why is that qualification enough?

## The whole rule on four boards

For each output make a board. Rows select the entry of X. Columns select the entry of Y. A lit cell means the selected pair contributes to that output.

![Four coefficient boards in row order a b c d and column order e f g h. Each has two marked cells.](figures/routes17.svg)

Read the board Q. Its lit cells are (a,f) and (b,h). With arbitrary inputs, weight the first cell by af and the second by bh. Adding gives Q.

Every input is a sum of its four single-entry matrices with the appropriate weights. Distribute a bilinear rule over the first sum and then over the second. The result is exactly the weighted sum of its single-entry tests. This proves the claim on page 353.

### The three agreements

For general square matrices the input positions (i,k) and (l,j) contribute to output (u,v) precisely when

> i = u          k = l          j = v.

Each equality joins two of the three positions. Together the boards form the matrix multiplication tensor.

## What counts as one product?

Consider a machine with three instructions. Take a weighted sum of the four entries of X. Take another weighted sum from Y. Multiply the two answers, then distribute that one number to the four outputs with fixed weights.

![The sums a plus d and e plus h feed one product. It contributes to P and S.](figures/share17.svg)

This is one pure tensor. Its three lists hold the first input weights, the second input weights and the output weights. The contribution at any test address is the product of the three selected weights.

A bilinear algorithm adds a number of such contributions. Its cost here is the number of products between the two input lists. Additions and multiplication by fixed constants are free in this count. We impose no bound on the sizes or signs of the weights.

We work over the real numbers. Thus even an algorithm that uses irrational constants must pass the lower bound we shall prove. The lower bound uses only field operations.

### A risk in sharing

The product (a + d)(e + h) supplies ae to P and dh to S. It also sends unwanted terms to both outputs. The remaining products must repair the damage.

## Seven products suffice

### Result 17.1    Seven products for two by two boards

Here is Strassen's construction [27]. Each row gives one product and the signed destinations to which it contributes. A minus sign means subtract that product.

![The seven products and their signed output destinations in Strassen's formula.](figures/seven17.svg)

For Q only rows 3 and 5 contribute. They give

> a(f - h) + (a + b)h = af + bh.

Look at P. Row 1 sends ae, ah, de and dh. Row 4 adds dg - de. Row 5 subtracts ah + bh. Row 7 adds bg + bh - dg - dh. The survivors are ae and bg.

Check the lower row of the output in the workshop. The table gives an upper bound of seven. Its particular pattern of cancellations does not tell us whether six different products might be enough.

That is the question left open in Volume I. We shall answer it without assuming a proposed algorithm resembles this one.

## How far can the lamps take us?

Read just four test pairs, (a,e), (a,f), (c,e) and (c,f). Record all four outputs for each pair.

![The four selected input pairs return the columns of the four-by-four identity in output order P Q R S.](figures/probe17.svg)

Each output direction can be requested separately. One product always returns a multiple of its fixed output list. Four independent answers therefore require at least four products.

Counting all eight successful tests does not double this bound. The other four pairs supply the same four directions again.

### A useful disappointment

The ordinary count gives eight. Sharing cuts it to seven. Our independence argument rules out only zero through three. We need to use more than the dimension of the answer space.

What if we stay inside that space and ask how complicated even its simplest nonzero board must be?

## Every board comes twice

Make any weighted combination of the four output boards. Write its weights as a two-by-two matrix H, in the positions P, Q, R and S.

Reorder the input rows as a, c, b, d and the columns as e, f, g, h. The first two rows now have inner label 1. The last two have inner label 2.

![The sample weight board with rows one two and three six appears twice on the diagonal of the reordered coefficient board.](figures/twice17.svg)

The entries of H occur twice, in opposite diagonal blocks. The other blocks vanish because the inner labels disagree.

If H is nonzero, choose any nonzero entry. Its two copies occupy different rows and columns. Restrict to those rows and columns. The result is a two-by-two diagonal matrix with both diagonal entries nonzero.

Every nonzero combination of output boards therefore has matrix rank at least two. The illustration attains two since the second row of H is three times the first.

## Why four products fail

Suppose four products suffice. Ignore their output weights for a moment. Each product of two linear forms supplies a rank-one coefficient board, the outer product of its input lists. We may assume no product is zero.

All four output boards must belong to the span of those four rank-one boards. The output boards are independent by page 357. Their span already has dimension four.

The two spans must therefore coincide. Each product board would itself be a nonzero combination of the output boards. Page 358 says such a board has rank at least two. A contradiction.

### One step further than the lamp test

We have proved that at least five products are necessary. This is the same reasoning that settled the three-switch puzzle on page 266. There the slice space lacked enough independent rank-one directions. Here it has none at all.

With five or six products their span can extend outside the space of the four answers. The argument breaks at precisely the sentence claiming that the spans coincide.

To go further we shall make a proposed algorithm do less work and keep track of the price it still has to pay.

## A product we can silence

Suppose a hidden recipe uses r products. A product whose output list is (2,1,3,-1) sends twice its value to P, once to Q, three times to R and its negative to S.

Ask the recipe for just these three combinations.

> P - 2Q          R - 3Q          S + Q

![Subtracting multiples of the second output coordinate from the other three sends the chosen contribution to zero in all retained answers.](figures/silence17.svg)

The chosen product disappears from every requested answer. We can cross it out and compute all three combinations with at most r - 1 products. The other products keep their input lists and receive new output weights.

We chose the questions after seeing the recipe. This is allowed in a lower bound. If every recipe can be reduced to a smaller task of known cost, every recipe must pay that cost plus the products removed.

The example used 1 as a convenient pivot. Any nonzero coefficient at Q will do, since we can divide the output list by it and absorb the factor into an input list.

## Keep one answer untouched

Some product must contribute to Q, since Q can be nonzero. Select one and write its normalized output list as (λ,1,μ,ν). The preceding step preserves P - λQ, R - μQ and S - νQ.

We would like the first retained answer to be exactly ae + bg. We can arrange this by changing what we feed into the first column of Y.

![Add lambda times the second column to the first before sending Y through the proposed recipe.](figures/shear17.svg)

Supply e + λf and g + λh in the first column. Leave f and h alone. The four outputs before subtraction become P + λQ, Q, R + λS and S. Here P, Q, R and S still mean the original formulas on page 353.

After the subtraction we have at most r - 1 products for

> P          R + λS - μQ          S - νQ.

Subtract λ times the last answer from the middle one. Writing β = μ - λν and γ = ν, our retained answers are

> P          R - βQ          S - γQ.

We used only linear changes within one input and within the outputs. No new product was charged.

## How to silence two products

Suppose two of the remaining products use these linear forms on the Y side.

> e + f + h          g + f - h

Can we make both zero while leaving e and g free? Adding and subtracting the two equations gives

> f = -(e + g)/2          h = (g - e)/2.

For every choice of e and g these substitutions erase both products. They may change all the other products too. Each surviving Y list is still a linear form in e and g.

### What matters in the example?

The coefficient pairs of f and h are (1,1) and (1,-1). Their determinant is -2. A nonzero determinant lets us solve uniquely for f and h in terms of the other variables.

The particular coefficients are unimportant. For two arbitrary linear forms the same conclusion holds whenever their pairs of coefficients on the variables to be removed are independent.

We cannot assume the hidden recipe supplies two such pairs. The task itself must force their existence. The next page supplies that missing argument.

## The bottom row forces two choices

Use the three retained answers from page 361. Temporarily set a = b = 0 and e = g = 0. Then P, Q and R vanish. The last answer is simply

> S = cf + dh.

As a board with rows c,d and columns f,h this is the identity. Its rank is two. If every surviving Y list restricted to f,h lay on one line, every row of this board would lie on that line. This is impossible.

Thus two products have independent coefficient pairs on f,h. We have identified the two pivots needed on page 362.

### Release the temporary settings

Restore all the variables. The zero settings were only a test of the coefficients. Now solve the two selected Y forms for zero, writing f = F(e,g) and h = G(e,g). These are linear forms. Cross out both products.

Discard the last output. With at most r - 3 products the first two answers now read

> ae + bg          ce + dg - β(aF + bG).

We have spent two products to remove two variables. The first answer is intact. The second still carries a full copy of the bottom row against the first column.

## The bottom row can now disappear

Temporarily set a = b = 0 again. The second retained answer becomes ce + dg, whatever F and G were.

Its coefficient board in c,d against e,g is again the two-by-two identity. This time read the columns. They force two surviving X lists to have independent coefficient pairs on c,d.

Restore a and b. Set those two X lists equal to zero and solve for c and d as linear forms in a and b. Two further products vanish. Discard the second answer.

![Starting with r products, successive restrictions leave at most r minus one, r minus three and r minus five.](figures/ledger17.svg)

The first answer has never depended on c or d. It remains ae + bg, with a,b,e,g all free. Its own coefficient board is the identity, so it needs at least two products.

### Result 17.2    Seven products are necessary

> r - 5 ≥ 2          hence          r ≥ 7.

Together with page 356 this proves that the exact bilinear rank is seven over any field, including the field with two elements. The last surviving task was just the cost of a single dot product.

## Audit the proof

It is easy to confuse two kinds of substitution. One finds a pair of independent coefficient lists. The other actually removes the products.

![An audit of the temporary probes and permanent restrictions on each input.](figures/audit17.svg)

The temporary settings do not become conditions on the final inputs. If a and b had stayed zero after the first test, there would be no dot product left to protect.

### Try it on Strassen's seven rows

Choose row 3 on page 356. It feeds Q and S equally, so keep P, R and S - Q. Row 3 vanishes. Set h = 0 and f = -e. This erases rows 5 and 6. Drop the last answer. Set c = d = 0 to erase rows 2 and 4. Keep only P.

Rows 1 and 7 survive. They give ae and bg. In this particular run every deletion saved exactly one product. If additional rows had vanished in a proposed recipe, the lower bound would only become stronger.

This proof of Winograd's two-by-two result [28] adapts the substitution argument in [29]. The lower bound counts bilinear products. Running time and additions are separate questions.

## One size does not settle the exponent

Make a four-by-four product by treating each input as a two-by-two matrix of blocks. Page 356 works with square blocks too. Every expansion keeps the X factor to the left of the Y factor, so the cancellations require no exchange of the two factors.

Using seven smaller products for each of the seven block products gives 49 scalar products. Repeating gives at most 7^k products at side 2^k.

![The counts for ordinary multiplication and recursive use of seven products at sides two, four and eight.](figures/recur17.svg)

We proved optimality for side two. Why is 49 only an upper bound for side four?

A new recipe may mix entries from different blocks before it multiplies. To turn the seven-product lower bound into a lower bound of 49 we would have to rule out every such saving. The proof on page 364 never examined those larger lists.

The distinction is the one we met in Chapter 11. One excellent block gives a repeated construction. The infimum ranges over all blocks.

## An error in the wiring

Suppose a device sends the product bg to Q as well as P. On an input with b or g zero we will never notice. When b = g = 100 the extra output is 10000.

On the coefficient boards the change is a single extra 1. We shall measure the error there. This choice specifies what the allowance controls.

![The cell b,g remains in the correct board P and appears again as an unwanted unit contribution to Q.](figures/leak17.svg)

Require integer final coefficients on all the boards. As in Chapter 15, split their discrepancy from the target into an ordinary array of Frobenius length at most R and an array of multiples of 4. Here R denotes an allowance. We now label outputs by their positions.

The extra cell costs one ordinary unit. A device with a small coefficient error can have a large numerical error on a large input. Statements about one measurement require care when read as statements about the other.

Can the proof of seven simply be run on these imperfect boards?

## A shear can magnify an error

Take a unit error in the upper right output and none in the upper left. Form the new first output by subtracting ten times the second one. Its error becomes -10.

After reducing modulo 4 it still costs two ordinary units. The old allowance of one no longer suffices. A substitution with fractional coefficients may even take an integer board outside our model.

![Two test pairs for each output. One family uses inner label one, the other inner label two. Each family produces an identity.](figures/layers17.svg)

There is a safer operation. Read selected columns without mixing any scores. On page 357 we fixed the inner label at 1. We could equally have used 2. The two collections use disjoint coefficient addresses.

If the squared allowance is less than 2, at most one coefficient in the entire array can have the wrong parity. At least one complete identity survives modulo 2. The determinant argument gives four necessary products.

This recovers a lower bound in the error model. It leaves room between four and seven. A stronger argument would need to exploit structure that survives the allowed changes.

## One identity for each inner label

Take square matrices of side n. Fix the inner label k. For every output position (i,j), test the pair of single entries (i,k) and (k,j). The target replies form the identity of size n².

Repeat for every k. These n collections of columns are disjoint. Let b(k) count the columns with at least one parity error in collection k. Every such column consumes at least one squared unit of the ordinary allowance.

> b(1) + · · · + b(n) ≤ R².

Some collection has at most floor(R²/n) bad columns. Otherwise the total would exceed the allowance. In that collection delete each bad column and its matching row. The remaining determinant is odd whenever the remaining size is positive.

> r ≥ max(0, n² - floor(R²/n)).

This holds for any r-term bilinear proposal under the integer split rule on page 367. For example, with n = 3 and R = 2 there are at most four bad columns among the three collections. One collection loses at most one. At least eight products are necessary.

### Where the count stops

Even with no error this test alone gives only n². The two-by-two proof succeeded by looking inside the way the products are assembled. Merely asking the same independent questions in more places cannot supply that extra information.

## The product workshop

### 1    Read the boards

Which output receives dg? Which receives bf? Write the two terms of S without consulting the formula on page 353. Explain why each output board has exactly two lit cells.

### 2    Finish the seven-product check

Use page 356 to expand the expressions for the bottom left and bottom right entries. Cancel identical terms with opposite signs. Which product reaches both diagonal entries with positive sign?

### 3    A board with no cheap direction

Use weights 1, 2, 0, 1 on P, Q, R, S respectively. Write out the reordered coefficient board of page 358. What is its matrix rank? Which single output alone would give rank two?

### 4    Silence one product

A product contributes to P, Q, R, S with weights (6,2,-4,8). Normalize the list at Q. What change to the first column of Y protects P? After both output subtractions on page 361, which three answers remain?

## Test the lower bounds

### 5    Two pivots or one?

The Y forms are e + 2f + h and g + 4f + 2h. Can both vanish for every choice of e,g? Change just the last coefficient from 2 to 3 and solve again.

### 6    Over a field of two elements

The numerical example on page 362 divides by 2. Does that invalidate the general lower bound modulo 2? Give a pair of usable forms in this field and explain why the proof finds a usable pair whenever needed.

### 7    A wrong parity

Use the two-by-two coefficient boards. Flip one correct 1 to zero in the collection with inner label 1. What is the least split cost? Which four columns still force four products? Can you conclude from this alone that four suffice?

### 8    Many questions

Let the side be 4 and the ordinary allowance be 3. Give the bound from page 369. What is the least allowance that lets this particular bound fall below 16? What happens if the allowance is strictly below 1?

## Worked solutions    /    1 through 4

### 1    Read the boards

The product dg reaches the bottom left. The column of b is 2 while the row of f is 1, so bf reaches no output. The bottom right is cf + dh. Fixing an output fixes both outer labels. Either of the two inner labels can complete the route.

### 2    Finish the seven-product check

Rows 2 and 4 give ce + de + dg - de = ce + dg. For the bottom right take row 1 minus row 2 plus rows 3 and 6. The expansion is

> ae + ah + de + dh - ce - de

> + af - ah + ce + cf - ae - af.

Only dh + cf remains. Row 1 contributes positively to both diagonal entries.

### 3    A board with no cheap direction

The rows are (1,2,0,0), (0,1,0,0), (0,0,1,2) and (0,0,0,1). The determinant is 1, so the rank is four. Any single output places one unit in each of the two disjoint blocks, giving rank two.

### 4    Silence one product

Divide the weights by 2 to get (3,1,-2,4). Feed in e + 3f and g + 3h. After the first subtraction we have P, R + 3S + 2Q and S - 4Q. Subtract three times the last from the middle. The answers are P, R + 14Q and S - 4Q.

## Worked solutions    /    5 through 8

### 5    Two pivots or one?

The first pair of equations requires g = 2e. The second coefficient pair is twice the first, so we cannot keep both free. After the change subtract twice the first equation from the second. This gives h = 2e - g and then f = (g - 3e)/2.

### 6    Over a field of two elements

Use e + f and g + h. Their coefficient pairs form the identity. The proof does not prescribe any numerical pair. It obtains independent pairs from a rank-two identity board. A nonzero determinant is invertible in any field. In characteristic two subtraction and addition coincide, and the cancellations still work.

### 7    A wrong parity

The sole discrepancy is -1, at distance 1 from the nearest multiple of 4. The untouched pairs are (b,g), (b,h), (d,g) and (d,h). They prove a lower bound of four. They do not provide a four-term recipe.

### 8    Many questions

We obtain 16 - floor(9/4) = 14. The first drop occurs at allowance 2. Below 1 the ordinary integer piece must vanish. The final coefficients then agree with the target modulo 4. They can still differ from it by multiples of 4. Applying an exact rank theorem over the reals would require an additional argument.

## What can we reduce modulo a prime?

Imagine that each individual weight of a device is an integer. Reduce every list modulo 2. Each product remains pure or becomes zero. If the device's final coefficients agree with the target modulo 4, the reduced device computes the exact target modulo 2.

For side two the proof on page 364 then forces seven terms. In this more restrictive setting the error allowance below 1 has given us the full lower bound.

Now consider two rational contributions, 1/2 and 1/2. Their sum is the integer 1. Neither summand can be reduced directly modulo 2. Knowing that the total is integral is weaker than knowing that every list is integral.

What information about the pieces can we recover from the arithmetic of their sum?

### Notes and sources    /    Classical

[27] V. Strassen, Gaussian Elimination Is Not Optimal (1969). Page 356 uses the seven-product construction, with the same ordering as Volume I.

[28] S. Winograd, On Multiplication of 2 × 2 Matrices (1971). The exact minimum is seven.

[29] M. Bläser, M. Christandl and J. Zuiddam, The Border Support Rank of Two-by-Two Matrix Multiplication Is Seven (arXiv 1705.09652). Pages 360 to 363 adapt the substitution proof of Theorem 1 for ordinary multiplication. We use the exact argument here. The paper also treats a stronger question about limits.
