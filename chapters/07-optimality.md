# The mathematics of optimality

## One triangle, two questions

Put one binary wire on each edge of a triangle. Label the edges i, j and k. At the vertices write down the two labels that meet there. You have seen this triangle before. This time read the labels as addresses in two matrices and their product.

![The sites hold X at row i and column j, Y at row j and column k, and the output at row i and column k.](figures/multsites.svg)

Matrix multiplication takes a dot product of row i of X with column k of Y. The shared address j runs through 0 and 1.

> (XY)[i,k] = X[i,0] Y[0,k] + X[i,1] Y[1,k]

The eight triples of bits describe the eight ordinary products for multiplying two matrices of side 2. The wire tensor records exactly which terms to use.

### Reverse the question

Chapter 6 started with this triangle and extracted a shared label. Suppose instead that we start with shared labels and want to build the triangle. How many labels do we need? Will a clever plan for a small triangle tell us anything about very large matrices?

## A limit without a smooth descent

Imagine a printer who charges 5 for one booklet and 6 for a pair. You may buy any number of singles and pairs. A pair saves 4 over two singles, so you buy as many pairs as will fit.

![The cheapest average price drops to 3 for every even order, then rises a little at the next odd order.](figures/booklets.svg)

For three booklets the average rises from 3 to 11/3. For five it rises to 17/5. The averages keep returning to 3 because no order of even size leaves a single booklet over.

### Why can the average rise?

An order for three cannot buy one and a half pairs. But if the order is huge, a single unpaired booklet hardly matters. At odd size n the extra charge above 3 per booklet is just 2/n.

One rule survives every one of these fluctuations. If the printer has a cheapest plan for m booklets and another for n, we can put the two orders together. The cheapest plan for m + n cannot cost more than that.

This is the same reasoning that let us fill the last few bits on page 83. We will now prove exactly how much follows from that one rule.

## The best possible floor

Suppose a set of prices contains 3, 3.5 and 4. Its minimum is 3. Now suppose the prices are 3 + 1/n for all positive integers n. Every price exceeds 3. Whatever price you choose, the next one is cheaper.

![One set of prices includes its left endpoint at 3. A second sequence approaches 3 from above and never reaches it.](figures/inffloor.svg)

A lower bound is a number at or below every price. The greatest lower bound is called the infimum. Both sets above have infimum 3. Only the first has a minimum.

### Why is 3 the greatest lower bound?

Take any candidate above 3. Call the gap g. Choose a whole number n larger than 1/g. Then 1/n is smaller than g, so the price 3 + 1/n slips below the candidate. No higher floor works.

We use completeness of the real line here. Every nonempty set bounded below has an infimum. Negating each price gives the corresponding rule for a set bounded above. Its least upper bound is the supremum. If we are trying to extract as many labels as possible, we care about that upper boundary. In either direction, the word “best” needs care. A boundary can be exact even when no finite example reaches it.

## Fekete’s lemma

Let a(n) be a finite, nonnegative cost for each positive integer n. We call it subadditive if, for every pair of positive integers m and n,

> a(m + n) ≤ a(m) + a(n).

Fekete’s lemma says that the average cost a(n)/n then has a limit, and the limit equals the infimum of all those averages. We prove the nonnegative version here. [7]

### Fix a block before taking a limit

Pick any block size b. Write the requested size N as qb + r, where q is the number of complete blocks and the remainder r is between 0 and b − 1. Set a(0) = 0 for convenience.

![An order of 23 is partitioned into four full blocks of 5 and a remainder of 3.](figures/remainder.svg)

Repeated subadditivity gives a(N) ≤ q a(b) + a(r). Only b different remainders are possible. Let K be the largest cost of any of them. Divide by N and use qb ≤ N.

> a(N)/N ≤ a(b)/b + K/N

The block b is fixed. Its worst leftover cost K is fixed too. That last fraction can be made smaller than any positive tolerance.

## The order of the choices matters

Call the infimum of the averages L. Give yourself any positive error allowance, however small. Call it ε, the Greek letter epsilon. We will spend half finding a good block and half covering its leftovers.

### First choose the block

There is a block b with a(b)/b less than L + ε/2. Otherwise L + ε/2 would itself be a lower bound, contradicting the definition of L. We need no block of price exactly L.

### Then choose the order size

Now find K from the preceding page. For every N larger than 2K/ε the leftover cost per item is less than ε/2. Combine the two estimates.

> L ≤ a(N)/N < L + ε

This is precisely what it means for a(N)/N to converge to L. The lower inequality holds for every size by definition. The upper one holds for every sufficiently large size, even one that fits our block very badly.

### What did we learn about our wires?

The cost C(n) is subadditive because independent networks can run side by side. The lemma gives a limit before we know its value. The cut argument put the floor at least at 6. The construction on pages 74–83 gave prices as close to 6 as we please.

Fekete’s lemma alone could never choose between 6 and 7. Multiplying every cost by ten would preserve subadditivity and change the answer.

## When costs multiply

Suppose a task of size m + n can be done by combining two plans in a different way. Every piece of one plan meets every piece of the other. Three pieces and four pieces now give twelve pairs.

![A three-by-four grid pairs each of three pieces from one plan with all four from another.](figures/pairgrid.svg)

Write P(n) for a positive integer cost. The rule P(m + n) ≤ P(m)P(n) is called submultiplicativity. A base-two logarithm turns it into the rule on page 91.

> log₂ P(m + n) ≤ log₂ P(m) + log₂ P(n)

Fekete’s lemma now applies to a(n) = log₂ P(n). The quantity that settles down is the logarithm per copy.

### Undo the logarithm

Taking 2 to the power of that average gives the nth root of P(n). If a plan needs 125 pieces for three copies, the corresponding rate is 5, since 5 × 5 × 5 = 125. No claim about a five-piece plan for one copy follows.

Taking roots here plays the role that dividing by n played for wire length. Both give a rate per copy.

## How many pieces build a tensor?

Work over the real numbers. Call a nonzero tensor product of three arrows u, v and w a simple tensor. At address (i, j, k) its entry is u[i]v[j]w[k]. The tensor rank R(T) is the least number of simple tensors whose sum is T.

The number is finite. We could give every nonzero entry a separate product of coordinate arrows, absorbing the entry’s value into one of those arrows. A more efficient decomposition can use the same product in many positions.

### Shared labels are a supply of pieces

Let D(r) denote agreement on r labels. It is a sum of r products, one for each matching label. Apply local maps at the three sites. The term for label j becomes a product of three arrows, one chosen at each site.

![The same two tensors are connected in opposite directions. Building T from agreement measures rank. Extracting agreement measures subrank.](figures/rankdirections.svg)

Conversely, given any sum of r products, prescribe those arrows as the images of the r basis vectors at the three sites. We have constructed T from D(r).

So R(T) is also the smallest number of shared labels needed to build T. This is a statement about exact linear maps. The rank of any flattening gives a lower bound because each simple tensor flattens to a matrix of rank one.

## Running the conversion backward

For a nonzero tensor T, let Q(T) be the greatest d for which local linear maps convert T into D(d). This is subrank, as on page 84. Here Q denotes a label count. In Chapter 3 we used Q for squared length.

Consider repeated copies of T. Group corresponding slots at each site. Write R(k) and Q(k) on this page for the rank and subrank of k copies.

### Building uses an upper bound

Suppose we have decompositions of m and n copies. Multiply every term in one decomposition by every term in the other, grouping the arrows at each site. Each pair gives one simple product. That proves

> R(m + n) ≤ R(m) R(n).

### Extracting uses a lower bound

Apply the best available extraction separately to each group of copies. The shared outputs can be named by ordered pairs of labels. A joint method might extract even more.

> Q(m + n) ≥ Q(m) Q(n).

One nonzero entry always lets us extract one label by selecting its coordinates and rescaling. The cut rank bounds the number of extractable labels above, so both counts are positive and finite.

### The asymmetry

A construction gives an upper bound on what we need and a lower bound on what we can obtain. Switching the direction of the conversion switches which inequality the construction proves.

## Two rates for the same triangle

The logarithms of the rank counts are subadditive. Their averages therefore converge to their infimum. Undoing the logarithm gives the limiting kth root of rank, called asymptotic rank.

For subrank the logarithms are superadditive. To stay within our nonnegative version of Fekete’s lemma, choose a local dimension d of T. At k copies that site has dimension d raised to the power k. The following unused capacity is nonnegative and subadditive.

> a(k) = k log₂ d − log₂ Q(k)

Its average converges to its infimum. Subtracting that average from log₂ d proves that log₂ Q(k) divided by k converges to its supremum. Undoing the logarithm gives asymptotic subrank.

### One binary triangle

At one site, k copies have two incoming k-bit labels. We can extract at most 2k bits. Chapter 6 achieved n bits on a sequence of blocks with n/k approaching 2. Thus the supremum of the bit rates is 2. The asymptotic subrank is 2 squared, or 4.

Could the asymptotic rank also be 4? Each site has four choices in one copy, so the cut test would allow it. To find out, we must study the reverse conversion.

> The lower bound from a cut forgets how the three sites are tied together. We saw that limitation in Chapter 4. It will matter again.

## A product is a tensor recipe

Write T(n) for the tensor describing multiplication of two square matrices of side n. A simple piece consists of three lists of weights. Use the first list to combine entries of X into a number, the second to combine entries of Y into another number, and multiply the two numbers. The last list tells us how much of that product to put in each output position.

![Two linear combinations from X and Y feed one multiplication. Its result is distributed into the output entries by fixed weights.](figures/bilinear.svg)

For instance, (X[0,0] + X[1,1]) times (Y[0,0] + Y[1,1]) is a single product. It can contribute to several output entries. Other products must cancel any terms that do not belong there.

### Why the recipe is exact

Expand the two weighted sums. The coefficient of a particular pair of input entries in a particular output is the product of three weights. Those are exactly the entries of a simple tensor. Adding pieces adds their coefficients.

Thus R(T(n)) counts the least number of such products in a bilinear algorithm. Bilinear means linear in either input separately while the other is held fixed. At this stage we count products only. On page 100 we will also pay for additions.

## Seven products instead of eight

Let the rows of X be (a, b) and (c, d). Let the rows of Y be (e, f) and (g, h). Ordinary multiplication uses eight scalar products. Strassen’s construction uses these seven. [8]

![Seven Strassen products, each built from one linear form in X and one in Y.](figures/seven.svg)

### Reassemble the four entries

Read the following expressions from left to right in each row.

> Top left       P1 + P4 − P5 + P7

> Top right       P3 + P5

> Bottom left       P2 + P4

> Bottom right       P1 − P2 + P3 + P6

Top right gives af − ah + ah + bh = af + bh.

Expanding all four outputs proves rank at most 7. Ruling out six takes a separate argument.

## Doubling a matrix by copying

Imagine multiplying matrices of side 4. Write a row address as a pair of bits. The first bit selects the block row. The second selects the row within the block. Do the same for the column and the summation index.

![A four by four grid split into four two by two blocks. Paired row and column labels identify the entry at row 10 and column 01.](figures/pairedaddress.svg)

A triple of addresses contributes to the product exactly when the shared labels agree at the block level and at the within-block level. These are independent conditions. Multiplying their two zero-or-one tables gives exactly the table for side 4.

### The same argument at any size

If a label has m choices for the first part and n for the second, it has mn paired choices. After grouping corresponding sites, the tensor product of T(m) and T(n) is T(mn), up to a renaming of coordinates.

Taking k copies of T(2) therefore gives the multiplication tensor at side 2 raised to the power k. The seven-piece plan gives at most 49 products for side 4 and 343 for side 8.

The matrix side grows by multiplication. The number of copies grows by addition. This is why the variable in Fekete’s lemma will be the copy count.

## A logarithm becomes an exponent

Write r(k) for the tensor rank of k copies of T(2). By page 99 the matrix side N is 2 raised to the power k. The rank is a product count at that size. If we write this count as N raised to a power, what power do we get?

> e(k) = log₂ r(k) / log₂ N = log₂ r(k) / k

That last expression is exactly the average from Fekete’s lemma. It has a limit. Call it α. Its value is the infimum of all the finite block exponents e(k).

### What about all the additions?

Fix one block with side b and a recipe using r products. Apply it to b by b arrays of smaller square blocks. The identities still hold because every product keeps the left input before the right one. One level creates r smaller multiplications.

Forming and recombining the blocks takes at most a constant times N² scalar operations at that level. The constant may depend on the chosen recipe. The next level costs at most the same bound multiplied by r/b².

A cut gives r ≥ b². For r greater than b² the level costs form a growing geometric sum, bounded by a constant times the last level. For r equal to b² all levels have the same bound, so we pay at most one extra factor of the number of levels.

In both cases the exponent of this recursive upper bound is log r divided by log b. The next page explains what happens to the possible extra factor.

## Paying for the whole algorithm

Define ω, pronounced omega, using exact arithmetic over the real numbers. Our circuits start with entries and constants. Each gate adds, subtracts or multiplies two earlier values. We allow reuse. We require identities of polynomials, meaning expressions made by adding and multiplying variables and constants. After expanding, the coefficients of matching terms must agree. We exclude division in this discussion.

An exponent s is achievable if some constant K lets us multiply at every side N using at most K times N raised to s operations. This is the meaning of a cost of order O(N to the power s). The infimum of achievable exponents is ω.

### From a block to every size

For side N equal to b raised to the power j, the recursion on page 100 has j levels and r raised to the power j final products. The total cost is bounded by a constant times (j + 1) times that number of products.

Even a tiny positive increase δ in the exponent pays for the extra j + 1. Indeed, raising N to δ gives the jth power of a fixed number greater than 1. This eventually outgrows j + 1. A larger constant covers the first few sizes.

For other sides pad both inputs with zeros to the next power of b. The new side is less than b times the old side, so the cost changes by at most a constant factor in our bound. Keep the required corner of the answer.

Pick a block from page 100 with exponent as close to α as desired. The extra δ can also be as small as desired. We conclude that ω is at most α. Could an unrestricted arrangement of our gates do better?

## The other direction

A circuit might multiply complicated polynomials and cancel most terms later. To see what reaches the output, keep track of just four parts of each intermediate polynomial. Keep its constant, its terms linear in X alone, its terms linear in Y alone and its terms containing one entry from each input.

![A multiplication gate produces two new mixed products plus two old mixed parts multiplied by constants.](figures/mixedgate.svg)

Multiplication cannot decrease the degree of a term in either input group. Only the four pairings above can contribute to the mixed part.

### At most two new products per gate

The constant times mixed parts use only earlier products. The other two terms multiply a linear form in X by a linear form in Y. Addition and subtraction introduce no new such products.

Starting at the inputs and following the gates, the mixed part of every intermediate result is therefore a linear combination of at most two new bilinear products per multiplication gate in the circuit so far. The same list serves all outputs.

The entries of XY consist entirely of mixed terms. A circuit using s operations thus gives a bilinear recipe with at most 2s products. This is why the factor two appears in the rank comparison.

## The bridge is complete

Suppose a circuit family achieves exponent p with constant K. At side N equal to 2 raised to k, the preceding argument bounds r(k) by twice K times N raised to p. Take base-two logarithms and divide by k.

> e(k) ≤ p + log₂(2K)/k

The last term tends to zero. Thus α is at most every achievable p and hence at most their infimum ω. Page 101 proved the reverse inequality.

> ω = α = limit of log₂ r(k) / k

### Read this equality in both directions

A good decomposition for one fixed block yields fast algorithms at all larger scales. Conversely, a sufficiently fast arithmetic algorithm forces good decompositions at large block sizes.

The asymptotic rank of T(2) is the limit of the kth roots of r(k). Its base-two logarithm is exactly ω. In the other direction, the asymptotic subrank of T(2) is 4, whose base-two logarithm is 2.

### What we have proved ourselves

The cut and the seven-product plan give

> 2 ≤ ω ≤ log₂ 7, about 2.807.

We have related the exponent to a limit. The two elementary bounds do not determine the limit. A whole interval remains between them.

## Where nine fourths enters

The 24 November 2026 manuscript [9] reports ω = 9/4 over every field, matching an earlier upper bound.

![The interval from the cut bound 2 to the seven-product exponent about 2.807 with the reported value 2.25 marked inside.](figures/exponentline.svg)

### What extra argument is needed?

The paper describes a reduction. If multiplication could be done at a smaller exponent, certain tensor networks could be compressed enough to violate a lower bound for deciding whether entries in each of several lists are distinct. That obstruction requires further mathematics beyond the block argument.

### If we use the reported result

Taking 2 to the power 9/4 gives an asymptotic rank of about 4.757 for T(2). A single exact decomposition has a whole number of pieces. An asymptotic rate may be irrational.

The statement about the exponent provides algorithms for any fixed positive allowance above 9/4. By itself it does not provide a uniform bound with no allowance, a particular optimal finite block or a best implementation on a computer.

We use the reported result as an input on page 105. Its full proof is outside this chapter.

## Is there a best block?

For wires we proved that no finite block reaches the limiting price. A similar conclusion for matrix multiplication would require another argument. Let us see how far a simple integer test goes if we take the reported exponent as given.

If an exact bilinear recipe at side b attains exponent 9/4, its number r of products must obey

> r to the fourth power = b to the ninth power.

### Look at one prime at a time

If a prime occurs h times in the factorization of b, it occurs 9h times on the right. On the left its multiplicity is divisible by four. Since 9 and 4 share no prime factor, h must be divisible by four.

So b must be a perfect fourth power. The first possible side greater than one is 16. The corresponding product count would be 512. The integer test leaves this possibility open. It supplies no recipe for it.

### A genuine saving across copies

For side 2, the reported exponent forces rank at least 5 because the limiting root is about 4.757 and every finite root is at least that limit. For sufficiently large k the kth root of r(k) is less than 5. Thus a joint decomposition eventually beats repeating even a best one-copy decomposition.

This conclusion concerns product count. Which finite algorithm performs best on real hardware is a different question.

## How much machinery is shared?

The same triangle has appeared in two calculations. When can a proof about one calculation tell us something about the other? Start by identifying the object, the operations allowed on it and the inequality that constrains them.

### An exact identification

The wire triangle and the matrix multiplication tensor have the same coefficient table after a change of labels. We can transfer constructions between these descriptions. The direction matters. Extracting a diagonal measures subrank. Building the tensor from a diagonal measures rank.

### A shared limiting argument

Wire costs add when we combine plans. Tensor rank bounds multiply. Logarithms put both into the scope of Fekete’s lemma. This explains the existence of rates. It cannot explain their particular numerical values.

### A concrete link to number theory

The matrix multiplication manuscript uses Euclidean tensor geometry for its lower bound [9]. The Dedekind zeta and abc manuscripts use arithmetic comparisons of tensor measurements. Both assign the same price to an identity matrix at two sites. Page 110 calculates it.

The geometric size of the entries and the geometry of the sites play different roles. Keep every entry fixed and double the distances. The Frobenius norm stays fixed while the price of a shared label doubles.

## Workshop   Limits and recipes

### 1   Attained or approached?

A plan has cost a(n) = 4n + 3 for every positive integer n. Verify subadditivity. Find the limit of the average and decide whether an order ever achieves it.

### 2   Put a number on the leftovers

A wire block supplies 480 bits at cost 3,276. A single bit costs 7. Use the block as often as possible for 1,001 bits. Compare with the cost of repeating the one-bit plan. Does your calculation give the minimum?

### 3   Check the cancellation

Using the product table on page 98, expand P1 + P4 − P5 + P7. Find the five terms that disappear in pairs. What is left?

### 4   What can one block prove?

A proposed exact plan multiplies two matrices of side 4 using 24 bilinear products. What upper bound on ω would follow? Would that contradict the reported value 9/4? What if the plan used 22 products?

### 5   A reverse conversion

Suppose a tensor has a decomposition into r simple products and yields d shared labels by local linear maps. Show that d cannot exceed r by flattening at one site. Then apply the same argument to k copies and compare the two asymptotic rates.

> Before reading the solutions, label each of your answers as an upper bound, a lower bound, an equality or a statement about a limit. Some answers need more than one label.

## Solutions   Count what survives

### 1   Attained or approached?

Combining the costs separately gives 4(m + n) + 6. Ordering together gives 4(m + n) + 3. The latter is smaller, so subadditivity holds. The average is 4 + 3/n. It approaches 4 from above and never equals it.

### 2   Put a number on the leftovers

Two full blocks cover 960 bits, leaving 41. The cost is 2 × 3,276 + 41 × 7 = 6,839. The separate plan costs 7,007. We save 168. The cheaper construction gives an upper bound. A still better construction could exist.

### 3   Check the cancellation

> P1 = ae + ah + de + dh

> P4 = dg − de

> −P5 = −ah − bh

> P7 = bg + bh − dg − dh

The terms ah, de, dh, dg and bh cancel. That leaves ae + bg, the correct top-left entry.

### Why the order of the letters matters

We never move an entry from the right matrix ahead of one from the left. For example, the cancellation uses dg and −dg in precisely that order. This is what lets the same identities work for blocks, even though multiplying matrices in the reverse order can change the answer.

## Solutions   How low can we go?

### 4   What can one block prove?

A 24-product recipe would imply ω ≤ log₂(24)/2, about 2.2925. That is compatible with 2.25. A 22-product recipe would give about 2.2297. If the reported lower bound applies, such a recipe cannot exist. The comparison uses exact bilinear products over the same field, with the same rules. Independently of any report, the classical bound of Brockett and Dobkin requires at least 2n² − 1 products at side n. At side four that is 31, so neither recipe exists.

### 5   A reverse conversion

Each simple product flattens to a matrix of rank at most one. So r pieces give flattening rank at most r. Local maps cannot raise it. The target D(d) has flattening rank d. Hence d ≤ r.

Take the best possible d and the smallest possible r at each copy count k. The inequality still holds. Taking kth roots and then limits shows that asymptotic subrank cannot exceed asymptotic rank.

### Reading notes

[7] Birkhoff and Kingman’s Theorems, Lemma 1. The proof on pages 91–92 uses nonnegative costs. Versions allowing negative values need care about limits of minus infinity.

[8] Z. Thayer, Matrix Multiplication and NOF Communication, T. Pitassi’s Columbia course, April 2026. See also Strassen [23] on page 862.

[9] OpenAI, The matrix multiplication exponent is nine fourths, November 24, 2026. The linked entry distinguishes manuscript claims from the stated scope of the formalization. Pages 104–105 use its reported exponent as an input.

## One calculation in two manuscripts

Return to a wire of length 3 carrying a shared label with eight values. Its table is the eight-by-eight identity matrix. Each row has a single 1 at the matching column. In base-two units its price is

> distance × log₂(choices) = 3 × 3 = 9.

Combine two independent copies. Each endpoint now has a pair of labels with 64 choices. Agreement on both is an identity matrix of side 64, once we give the pairs a common ordering. The price is 3 × 6 = 18. Tensor products multiplied the number of choices and added the prices.

### Follow the same object

[A] In the extended Riemann hypothesis manuscript, look for “Tensor functionals and the product formula.” The authors give this distance times logarithm rule for both a geometric measurement and a measurement that also detects divisibility at a prime.

[B] In the abc manuscript, look for “geometric tensor functional” in the outline. The identity matrix receives the same rule. An index shared among several points brings back the half-perimeter from Chapter 4.

Use the same logarithm base when comparing numerical prices. The statements here concern the calibration on an identity matrix. They do not assert agreement on every tensor.

### Where the comparison ends

To use this idea in arithmetic, we need an array that records the relation we care about. Recall page 39. We took a nonlinear rule, the product of three signs, and detected it with a dot product. Could we do that for equations involving powers of a number?
