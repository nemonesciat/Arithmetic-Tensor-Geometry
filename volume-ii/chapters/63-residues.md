# How evenly can we disagree?

## Four chairs at three

Give us four integer addresses. We want their six gaps to have the largest possible product in the ruler at three. For an integer gap this means keeping factors of three out of the bill.

Put one visitor at each of 0, 1 and 2. Where can we put the fourth?

![Three remainder boxes for four visitors. One box must receive a second mark.](figures/bins63.svg)

There is no fourth remainder. Put the new visitor at three and we pay for exactly one factor of three. Put the visitor at nine and we pay twice.

Ordinary separation would have preferred nine if the first three were fixed. The first digit sees no difference. The second digit decides the contest.

## Ask the same question upstairs

Take five visitors at 0, 1, 2, 3 and 4. Measure at two. Three are even and two are odd. Within the even box we have three pairs. Within the odd box we have one. Each of those four pairs costs at least one digit.

![Five addresses split into boxes modulo two, four and eight. One pair stays together for two levels.](figures/levels63.svg)

At four only zero and four still agree. At eight all are separate. The total cost is five.

Check the ordinary gap product. Each new visitor pays the product of the distances to the preceding ones.

> 1 · 1 · 2 · 6 · 24 = 288 = 32 · 9.

Our drawing counted the five twos without ever multiplying the gaps.

## One payment on each floor

Fix a prime p and distinct integer addresses. Write v_p(d) for the number of factors p in a nonzero integer d. A pair whose gap has value r under this count agrees modulo p, p² and so on through p^r, then separates.

Thus the exponent of p in the absolute determinant is the sum over all floors of the number of pairs in a common box. At a floor with box populations m, each box contributes

> m(m − 1)/2.

![Taking one visitor from a box of five to a box of two removes four meetings and creates two.](figures/crowd63.svg)

Suppose two boxes contain a and b visitors with a at least b + 2. Transfer one visitor from the larger to the smaller. We save a − 1 meetings and incur b. The bill falls.

On a single floor the cheapest populations therefore differ by at most one. Are the cheapest plans for different floors compatible?

## An arrangement for every prime

### Result 63.1    One arrangement for every prime

Write down the integers from zero to n − 1. At modulus m each full trip around the remainders gives one visitor to every box. The unfinished trip gives one more to some of them.

![Eleven consecutive integers split as evenly as possible at three, four and five.](figures/runs63.svg)

| Modulus | Box populations | Meetings |
| --- | --- | --- |
| 3 | 4, 4, 3 | 15 |
| 4 | 3, 3, 3, 2 | 10 |
| 5 | 3, 2, 2, 2, 2 | 7 |

Take m to be each power of p. We have achieved every separate minimum at the same time. Moreover the same list works for every prime.

At the kth arrival, starting with arrival zero, the product of earlier gaps is k factorial. Hence for any distinct integer addresses

> 0! · 1! · 2! · · · (n − 1)!    divides    det V.

Indeed it has no more copies of any prime than the determinant on the right. The consecutive list attains equality in absolute value.

We have found the smallest ordinary nonzero volume for integer addresses by making the volume as large as possible at every prime.

## Which visitor pays the most?

Return to the error question of Chapter 62. We want the leading score modulo p^k. Each report comes with the same extra allowance of e digits. Write d(t) for the signed product of the gaps t − a to the other visitors.

The weight on this report is 1/d(t). Each denominator spends v_p(d(t)) digits. Adding the results cannot spend more. Thus it suffices to take

> e = largest of the counts v_p(d(t)).

![At zero through four the counts at two are three, one, two, one and three.](figures/loss63.svg)

| Address | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Absolute bill | 24 | 6 | 4 | 6 | 24 |
| Twos | 3 | 1 | 2 | 1 | 3 |

To see why, write each denominator as a power of p times a unit. Divide out only the power first, interpreting the sum over rational numbers before taking the final residue. Changing a report by a multiple of p^(k+e) alters its contribution by a multiple of p^k times a fraction with denominator prime to p.

Could the promise that all scores are integers save us a digit?

## Build the mistake

Choose a visitor t with the largest count e. Send the polynomial

> p^(k−1) times the product of (x − a) over a different from t.

Here k is positive. Only the visitor at t can notice. That report has exactly k − 1 + e factors of p. With one fewer digit than the proposed budget, even this visitor reports zero.

![A polynomial vanishing at all but the left visitor hides its leading digit at the last available precision.](figures/single63.svg)

The leading score p^(k−1) is visible modulo p^k. Our bound is sharp even for integer messages.

Every coefficient of the numerator of a Lagrange lamp is an integer. The very same denominator budget therefore suffices for all the scores together. For an actual calculation multiply every weight by p^e before reducing, add, then cancel p^e from the known multiple.

## Can we lower the worst bill?

### Result 63.2    The smallest worst loss

In any group of n visitors choose a most crowded remainder box at p. Inside it choose a most crowded child at p². Keep going until a single visitor remains. Follow that visitor t.

At floor j its box contains at least the ceiling of n divided by p^j. Indeed each step keeps at least a fraction 1/p of the previous population. Count all its companions on every floor.

> v_p(d(t)) ≥ sum of floor((n − 1)/p^j) for j ≥ 1.

![A nested choice among five visitors at two retains three, then two, then one.](figures/path63.svg)

The right side counts the factors p in (n − 1)!. Count the multiples of p once, the multiples of p² again and so on.

The consecutive arrangement attains this worst bill. Every box there contains at most the same ceiling on each floor. We have solved a second optimization problem with the same arrangement.

## The same volume can hide different losses

At two compare the addresses 0, 4, 1, 5 with 0, 8, 1, 3. Each has two even and two odd visitors. All cross gaps are odd.

![The two same-parity gaps have valuations two and two in one arrangement and three and one in the other.](figures/trade63.svg)

| Addresses | Even gap | Odd gap | Worst loss |
| --- | --- | --- | --- |
| 0, 4, 1, 5 | 4 | 4 | 2 |
| 0, 8, 1, 3 | 8 | 2 | 3 |

The determinant loses four digits in both experiments. In the first each visitor spends two digits on its one companion. In the second the even visitors spend three and the odd visitors one.

Here is the difference between summing meetings and following somebody upstairs. The product hears the total. The last lamp can suffer from a single crowded path.

The ordinary experiment of Chapter 62 separated two notions of best. At a prime our consecutive list wins both contests. Equality of the two bills for arbitrary lists would be quite a different assertion.

## Workshop    /    The floors

### 1    Six at three

Seat visitors at 0 through 5. Draw the first two floors for three. Find the determinant loss and the largest individual loss. Check by factorials.

### 2    A different winner

At two, can 0, 1, 6 and 7 do as well as four consecutive integers? Compare their ordinary volumes.

### 3    A larger room

How many extra digits at five are necessary and sufficient for recovering all coefficients of degree at most twenty-five from twenty-six optimally placed integer visitors? How many at seven?

### 4    A hidden message

Use the second arrangement of page 1250. Request all scores modulo eight. Construct a nonzero message modulo eight that is invisible modulo thirty-two. Check the first precision at which your message becomes visible.

## Workshop    /    The worst visitor

### 5    A single floor

Divide n by m with quotient q and remainder r. Find the smallest possible number of meetings in m boxes. Evaluate your answer for eleven visitors at three and nine. What is the total determinant loss at three for eleven consecutive visitors?

### 6    The other implication

Prove that any arrangement minimizing the determinant loss at p must minimize the largest individual loss. Find four addresses showing the converse fails, or show why four do not suffice at two.

### 7    No solution printed    /    No consecutive seats

Find five nonconsecutive integers that minimize the determinant loss at two and three together. How many different residue restrictions must you impose?

### 8    Investigation    /    A crowded shelf

For n visitors at two, which values of n force every winner of the individual contest to win the total contest? Begin with n from two to eight. Record the shape of each winning tree.

## Worked solutions    /    The floors

### 1    Six at three

Each of the three boxes holds two visitors. All six separate at nine. There are three meetings, one for each visitor with a companion when counted from that visitor. Each of 3!, 4! and 5! pays once. The largest payment along a path is one.

### 2    A different winner

The four remainders at four are all distinct. At two there are two visitors of each parity. This attains the two separate minima. The ordinary product is 1 · 6 · 7 · 5 · 6 · 1 = 1260 against twelve.

### 3    A larger room

Use 25!. At five we count five multiples of five and one further factor from twenty-five. We need six extra digits. At seven there are three multiples and no multiple of forty-nine, so three extra digits suffice and are necessary.

### 4    A hidden message

Send 4(x − 8)(x − 1)(x − 3). The leading four survives at eight. The only nonzero report is −96 at zero. It vanishes at thirty-two and leaves thirty-two at sixty-four.

## Worked solutions    /    The worst visitor

### 5    A single floor

Give all m boxes q visitors and add one to each of r boxes. The bill is mq(q − 1)/2 + rq. At three the populations 4, 4, 3 give fifteen. At nine two pairs remain. The total is seventeen.

### 6    The other implication

Every floor has a lower bound attained simultaneously by consecutive integers. A tie in the sum forces a tie on each floor. No visitor can exceed the ceiling bound of page 1249.

At two with four visitors the best worst bill is one. No box at two may hold three and no pair may agree at four. This forces the minimum total. Try five visitors instead. The list 0, 2, 4, 1, 9 has worst bill three. Its odd pair spends three digits together, two more than necessary.

## An unexpected kindness

There was no need to know which prime would ask the question. The consecutive visitors were ready for all of them.

What made this possible? A list that fills every box as evenly as it can also gives a cheap way to use the next visitor. At address k the new lamp from Chapter 59 has reading k!. Divide that lamp by k! and it will give one.

At a prime dividing the factorial we have just proposed an illegal division. Yet evaluate this divided lamp at any nonnegative integer and the answer is a whole number. It counts subsets.

### Notes and sources    /    Classical

The floor count on page 1249 is Legendre’s formula for the valuation of a factorial. The proof here counts pairs and companions separately. The coefficient guarantee assumes integer inputs, distinct integer addresses and exact reports reduced to a common precision.

Where can we keep the division when the two addresses themselves become equal?
