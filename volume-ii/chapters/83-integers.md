# What the integers permit

## One column in the receiver

Press the fifth key on a receiver. We hear the column

> (1,1,0,0,−2).

Its squared length is six. It lights three lamps. Replace the final score by minus one. Its squared length is now three and it still lights three lamps.

![One integer column spends six units of squared length on three occupied positions. A second spends three on three.](figures/lights83.svg)

Could an integer column with squared length three light a fourth lamp? Every lit lamp must take at least one unit. For a real column the same question has a very different answer. We could light a thousand lamps with scores of magnitude √(3/1000).

Here is a small arithmetic observation that survives an increase in the size of the room.

## Give the receiver k keys

Let B be an integer board. A stored list z with at most k nonzero entries selects at most k columns. Its readings Bz are real even if B is integral. Our question concerns the positions they can occupy.

Any position dark in all selected columns stays dark in their sum. If the largest column support has size s, at most ks positions can light. Cancellations can only reduce that number.

![An overlap can spend two positions to supply no surviving entry.](figures/ledger83x2.svg)

| Input | First | Second | Third | Fourth |
| --- | --- | --- | --- | --- |
| Column one | 1 | 1 | 0 | 0 |
| Column two | 0 | −1 | 1 | 0 |
| Sum | 1 | 0 | 1 | 0 |

Each column is the image of a coordinate unit. Its length is at most the operator norm of B. Hence s is at most the square of that norm.

What if the receiver only promises an approximation?

## Count the errors where nothing arrives

Suppose x is nonzero and ‖x − Bz‖² ≤ ε‖x‖². Outside the union of the selected supports the recovered vector is zero. The whole original share on that outside set is lost. The union must therefore carry at least 1 − ε.

Now let A be a square integer board of determinant plus or minus one. Its inverse B is integral by cofactors. Such a board is called unimodular. Its operator norm is at least one since a nonzero integer column has length at least one.

### Result 83.1    Integer recovery

> N(x,ε) ≤ ks ≤ k ‖B‖_o² ≤ k κ(A)².

We may supply any k coefficients whatsoever. Keeping k actual entries of Ax is one special case. The board may even have been chosen after seeing x.

There are two different estimates in the last step. One counts how far a unit column can spread. The other pays for the forward board too.

## The turned relation

After the turn each occupied address of n copies carries share 1/4^n. Suppose we wish to retain three quarters. The receiver is allowed condition number at most eight.

> 64k ≥ (3/4) 4^n.

![Lower bounds from the squared condition number. At least one coefficient is always needed.](figures/ledger83x4.svg)

| Copies | Occupied | Required share count | Keys at least |
| --- | --- | --- | --- |
| 3 | 64 | 48 | 1 |
| 5 | 1024 | 768 | 12 |
| 8 | 65536 | 49152 | 768 |

We may change the entire board at every stage. If the condition number stays below eight, we can save at most a factor of sixty-four against the required share count. The number of keys must still grow exponentially.

A reader objects that eight is a very small allowance for a room containing sixty-five thousand entries. Let the allowance grow with the room.

## Pay in the exponent

Let A_n be the board at n copies, with condition number κ_n. Suppose the upper limiting value of (log κ_n)/n is at most α, a nonnegative number. We call this the conditioning budget. Fix the squared error fraction ε strictly between zero and one.

Take logarithms of Result 83.1 and divide by n. The left count has rate H by [page 1452 (Chapter 78)](78-almost.md). Eventually log κ_n divided by n is at most α + t for any fixed positive t. The coefficient count k_n cannot fall below one.

### Result 83.2    A necessary rate

> lim inf (log k_n)/n ≥ max(0, H − 2α).

Let t tend to zero to obtain the displayed bound. At α = 0 the identity achieves equality by Chapter 78. This includes any permitted growth bounded by a fixed power of n.

What did we actually use about the arithmetic? Consider a board whose inverse contains fractions.

## The common denominator

Suppose a positive integer q makes qB integral. A nonzero entry of B costs at least 1/q² in squared length. The same column proof gives

> N(x,ε) ≤ k q² ‖B‖_o².

For an invertible integer A the least such q is the last Smith step. Indeed the integral invertible basis changes and their integral inverses preserve the question whether qB has integer entries. On the Smith diagonal every step must divide q. Each step divides the last.

![Two forward boards with the same determinant magnitude.](figures/ledger83x6.svg)

| Diagonal | Smith steps | Least q |
| --- | --- | --- |
| 1, 12 | 1, 12 | 12 |
| 2, 6 | 2, 6 | 6 |

The denominator estimate treats every column as if it had to use the worst denominator. A sharper count can use the actual denominator and length of each selected column. We shall leave the extent of the improvement as a question.

## How expensive is a wide column?

A receiver proposes to restore the list (1,1,1,1) from one integer ticket of value one. Its first inverse column must be that list. Place it in front of the last three columns of the identity.

The resulting integer board has determinant one. To encode, keep the first coordinate and subtract it from each of the other three.

![The receiver repeats the first coordinate and then adds each reserved difference.](figures/trial1494.svg)

| Input | Ticket and differences | After dropping differences |
| --- | --- | --- |
| 1 1 1 1 | 1 0 0 0 | 1 1 1 1 |
| 1 2 1 0 | 1 1 0 −1 | 1 1 1 1 |
| 0 1 1 1 | 0 1 1 1 | 0 0 0 0 |

A single ticket has reached four positions. Test the inverse on the first unit arrow. Its length has doubled. The inverse norm must therefore be at least two. We can read this price straight from the support.

Replace four ones by m ones. The same construction costs at least √m in inverse norm. The subtraction board also has a long first column. Can we distribute the work so no single parent has to speak to every child?

## Workshop    /    Counting the lamps

### 1    Six units

List the possible support sizes of a nonzero integer column of squared length exactly six in a room of dimension at least six. Which can be a column of a unimodular board?

### 2    Two keys

Take the two columns on [page 1516 (Chapter 83)](83-integers.md). Find the largest possible support of a linear combination and exhibit coefficients attaining it.

### 3    A one-key instrument

Let A have rows (1,0),(−1,1). Apply it to (1,1) and restore the result. Compare the actual support bound with the squared inverse operator norm.

### 4    The last step

For a diagonal board with entries 6 and 10 calculate the least denominator of the inverse and both Smith steps. Explain the answer without computing either basis change.

## Workshop    /    Counting the price

### 5    A polynomial allowance

For the original relation of Chapter 66, allow condition number at most n³. Find the optimal limiting coefficient rate at fixed squared tolerance. Does the result require an algorithm for finding the best integer board?

### 6    One real move

Give a real orthogonal board contradicting Result 83.1 if integrality is dropped. Make the ratio of the required coordinate count to the retained count arbitrarily large.

### 7    No solution printed    /    Different denominators

For a chosen support J of z write q_j for the least denominator of column j of B. State and prove a bound using a sum over J. When can this be strictly better than the common bound?

### 8    Investigation    /    The exponent two

Try to make an integer receiver with one column of m ones and determinant one. How small can the product of the forward and inverse operator norms be? Compare subtracting the first entry from every other entry with subtracting the preceding entry.

## Worked solutions    /    Counting the lamps

### 1    Six units

Only one and four are available positive integer squares. Six is either six ones or four and two ones. Support sizes are six and three. Both lists contain a unit. Move it to the first position, change its sign if necessary and clear the remaining positions by integer additions. Inverting the operations extends the original column to a unimodular board.

### 2    Two keys

Use coefficients one and two. The answer (1,−1,2,0) occupies the entire union of three positions. The fourth position cannot be reached.

### 3    A one-key instrument

The list becomes (1,0). The inverse has columns (1,1) and (0,1). Its Gram board has trace three and determinant one. Its greatest eigenvalue is (3 + √5)/2. The first column has squared length two and exactly two occupied positions. The operator bound is larger.

### 4    The last step

The entries 1/6 and 1/10 require the least common multiple thirty. The first Smith step is gcd(6,10) = 2. Their product is sixty so the second is thirty.

## Worked solutions    /    Counting the price

### 5    A polynomial allowance

The logarithm of the price divided by n is at most 3 log n divided by n, which tends to zero. Result 83.2 gives the lower rate log(3/2) + 2/3. Store the largest original entries and take the identity board. Its condition number is one. The matching upper rate requires no search.

### 6    One real move

Take the unit arrow with d equal coordinates 1/√d. Complete it to the rows of an orthogonal matrix. Its image is the first coordinate unit. Store that entry and invert the turn. Recovery is exact and the condition number is one.

At loss one half the original count is at least d/2. The inverse first column distributes one unit of squared length among d nonzero entries. Their common magnitude falls below one for d greater than one. The integer proof breaks at precisely that point.

## Can the square be earned?

A single column of m ones has length √m. Its presence forces the inverse norm to be at least √m. To earn the factor two on [page 1519 (Chapter 83)](83-integers.md) we would like a forward board with small norm and an inverse whose norm grows scarcely faster than this single column.

The first attempt in problem 8 makes the first reading responsible for almost every subtraction. The second sends each correction down a very long line. Put these difficulties aside for one chapter. We must first decide who is entitled to connect a lamp to its neighbor.

### Notes and sources    /    Project argument, unrefereed

The integer recovery estimates are project arguments, unrefereed.

The support estimate is the elementary argument recorded in the project note Compression and integer recovery. We assume exact real coefficients and count their number. The estimate includes arbitrary sparse reconstruction and thus applies to truncation. It places no bound on the description length of the board.

If several observers own different slots, can they choose their best rooms at the same time?
