# What did the inequality cost?

## The change on the counter

A clerk has two messages to send. Give one of them three tickets and the other one ticket. The average number of tickets is two. The geometric mean is √3.

![Three tickets on the left and one on the right. Moving one ticket equalizes the piles.](figures/tickets68.svg)

One day we use the arithmetic mean as an upper bound for the geometric mean. The proof is correct. The account is unfinished.

We paid two for something worth √3. What shall we put in the book as our loss? We might write 2 − √3. Try the same calculation with thirty tickets and ten. The difference becomes ten times as large.

The two desks divide the tickets in exactly the same proportions. Can we make a record of the inequality that agrees for both?

## Do it twice

Keep the ratio 2/√3. Try two independent trips through the first desk. One route has three choices at each visit. Two routes have three choices at one visit and one at the other. The last route has only one choice each time.

![The pair products give the four new piles.](figures/ledger68x2.svg)

| Route | AA | AB | BA | BB |
| --- | --- | --- | --- | --- |
| Tickets | 9 | 3 | 3 | 1 |

The arithmetic mean is four. Multiply all four entries and take the fourth root. The geometric mean is three. Our ratio has squared.

> 4/3 = (2/√3)².

If we want the bill for a succession of independent trips to be the sum of the bills, we know what to do. Take the logarithm.

We could have obtained this rule without counting the sixteen tickets. Multiply two lists in every possible pair. What happens to the average? To the average of the logarithms?

## Forget the number of tickets

Give the r piles positive sizes a₁ through a_r. They need no longer be whole numbers. Let A be their sum. Write q_i = a_i/A for the share of pile i.

Take the logarithm of the arithmetic mean and subtract the logarithm of the geometric mean. Write out the second logarithm as an average.

> log(A/r) − (1/r) sum of log a_i.

Distribute the first term equally over the same r positions. We are left with

> (1/r) sum of log((1/r)/q_i).

![A uniform half is measured against three quarters on one side and one quarter on the other.](figures/shares68.svg)

Look at the order of the division. The equal share sits upstairs. The actual share sits downstairs. One contribution can be negative. Our old inequality guarantees that the total cannot.

Where did we decide to give each position equal influence?

## Whose turn is it?

In the last calculation the two labels occurred equally often in the average. Suppose a long strip of instructions calls for A three times and B once in every four positions. We can reproduce this average by repeating the line for A three times.

More generally give label i a positive frequency p_i, with the frequencies adding to one. A desk has set aside a positive fraction q_i for it. Compare the allowance with the demand by averaging the logarithm of their ratio using the demand frequencies.

> K(p,q) = sum of p_i log(p_i/q_i).

![The same two desks compared in opposite orders.](figures/ledger68x4.svg)

| Demand p | Allowance q | K to six places |
| --- | --- | --- |
| Half, half | 3/4, 1/4 | 0.143841 |
| 3/4, 1/4 | Half, half | 0.130812 |

The two answers differ. For the mean calculation the demand was uniform. It was our decision to count each pile once. What experiment would make the shares q themselves the demand?

## Write the shortest bill

Take a strip with three A marks and one B. For each mark put aside the assigned fraction of the room still left. With shares 3/4 and 1/4 the surviving fraction after the four marks is 27/256. With equal shares it is 1/16.

![Two strips narrow after A, A, A, B. The final lengths differ by the factor 27 over 16.](figures/strip68.svg)

Measure the cost of narrowing by the negative logarithm of the retained fraction. Divide the cost by four. For general demand p and assigned shares q the cost per mark is

> − sum of p_i log q_i.

Use the actual frequencies as shares. The cost becomes

> H(p) = − sum of p_i log p_i.

For the four marks the matching cost per mark is (log 256 − log 27)/4, about 0.5623. The equal desk charges log 2, about 0.6931. The saving is the second number on the previous page.

This matching cost H is Shannon entropy in natural units. Subtract this bill from the bill for q. The excess is exactly K(p,q), the relative entropy of p with respect to q. Why is the matching bill always the cheapest?

## The little inequality inside the large one

Draw the logarithm and its tangent at one. The difference x − 1 − log x has derivative 1 − 1/x. It decreases up to one and increases afterwards. Its least value is zero.

![The graph of log x touches its upper line x minus one at one.](figures/tangent68.svg)

Use x = q_i/p_i. Multiply by p_i and add. The terms on the line add to the sum of the q’s minus the sum of the p’s, which is zero.

> K(p,q) ≥ 0.

Equality requires every ratio to be one. We have proved the claim for arbitrary positive real shares. We used no random choice of messages.

Give the allowance equally to all r labels. The excess becomes log r − H(p). Give the demand equally instead and we recover the old gap between the means. These two gaps are easy to exchange by accident.

## Back to the prime inspector

Return to the positive Smith factors of an integer board of rank r. At p give pile i the size a_i = |s_i|_p. Their sum A appeared on [page 658 (Chapter 31)](31-measurements.md). Let u be the equal shares and q the shares of these local piles.

The reading lost at this prime was D = log r − log A. The arithmetic mean is A/r. Its logarithm is therefore −D. The geometric mean has logarithm (log |δ|_p)/r.

> K(u,q) = −(log |δ|_p)/r − D.

![One factor of two and one unit at the inspector for two.](figures/ledger68x7.svg)

| Smith step | Local size | Share |
| --- | --- | --- |
| 1 | 1 | 2/3 |
| 2 | 1/2 | 1/3 |

The inequality of [page 659 (Chapter 31)](31-measurements.md) kept the first term on the right as an allowance for D. What it failed to spend is the relative entropy on the left. We can now account for every prime separately.

## The ordinary inspector

Call the positive singular values the stretches. Set aside a share w_i of the squared length for each stretch, proportional to its square. The total is ‖M‖². The product of the stretches is V.

Apply the very same calculation to these squared stretches. The logarithm of their arithmetic mean is twice log(‖M‖/√r). The logarithm of their geometric mean is twice (log V)/r.

> log(‖M‖/√r) − (log V)/r = K(u,w)/2.

![Two perpendicular rows of squared lengths two and four give shares one third and two thirds.](figures/squares68.svg)

The half came from undoing a square. We had to add the squares to measure the length of the board. We had to multiply lengths to measure the volume.

Our two inspectors have independently returned the same function. Are their answers enough to explain the whole inequality?

## Three pieces of change

Write L = log(‖M‖/√r). For each prime p use the local loss D_p and the shares q(p) of [page 1319 (Chapter 68)](68-entropy.md). All but finitely many losses and local relative entropies vanish.

Add the local equations. The product formula turns the sum of the negative logarithms of |δ|_p into log δ. Add the ordinary equation as well. There is a gap between (log δ)/r and (log V)/r. Chapter 67 gave it a name.

### Result 68.1    The exact account

> L − sum of D_p = sum of K(u,q(p)) + η(M) + K(u,w)/2.

![The three successive gaps run from total prime loss through log index and log volume per direction to the ordinary allowance.](figures/account68.svg)

The first term pays for unequal Smith delays. The middle term pays for the two surviving spaces. The last pays for unequal squared stretches. If the old inequality is an equality, all three bills must vanish separately.

## A board that pays all three

Take the two rows (1,1,0) and (0,0,2). They are perpendicular. Their squared lengths are two and four. The nonzero minors are both two. Thus δ = 2, V = 2√2 and L = (log 3)/2.

At two the local piles have sizes 1 and 1/2 respectively. The loss is log(4/3). Every other prime reports no loss. The shares at two are (2/3,1/3). At infinity they are (1/3,2/3).

![The three bills, rounded independently.](figures/ledger68x10.svg)

| Source | Exact cost | Approximate |
| --- | --- | --- |
| Prime | log(9/8) / 2 | 0.058892 |
| Spaces | log 2 / 4 | 0.173287 |
| Ordinary | log(9/8) / 4 | 0.029446 |

The sum is about 0.261624. Compare (log 3)/2 − log(4/3). The missing amount on our desk is accounted for to the last logarithm.

Which term would have vanished had we used only a square invertible board? Which would have vanished had we made the two rows equally long?

## Workshop    /    Count the same desk twice

### 1    Change the scale

Calculate the logarithmic mean gap for piles 1, 1 and 8. Compare with 5, 5 and 40. Repeat the first desk twice by taking all nine products.

### 2    Which way round?

For p = (3/4,1/4) and u = (1/2,1/2) compute K(u,p) and K(p,u) exactly. Identify the bill represented by a quarter of log(27/16).

### 3    The uniform printer

A strip consists of one A, two B marks and one C. Compare the best cost per mark with the cost under three equal allowances. Use natural units. How would you express the excess in bits?

### 4    A vanishing allowance

Keep both demand frequencies equal and move the first allowance toward zero. What happens to relative entropy? What happens if we reverse demand and allowance?

## Workshop    /    Three different shortages

### 5    A pure height

Find all three terms of Result 68.1 for the single row (3,4). What does the total become for (6,8)? Keep the common divisor when computing the local losses.

### 6    No change on the counter

Characterize all integer boards of positive rank for which the account on [page 1321 (Chapter 68)](68-entropy.md) has zero on the left. Allow unused coordinate positions. You may use Chapter 67, problem 3.

### 7    No solution printed    /    Turn up the prime ruler

Replace each local size by its positive power λ. Recompute the shares and losses. Which terms on the right acquire a factor λ when the ordinary allowance becomes λL?

### 8    Investigation    /    One price at a time

Can you find an integer board with a positive ordinary entropy term and both other terms zero? Can the prime term alone be positive? Decide what changes if a positive height term is permitted.

## Worked solutions    /    Count the same desk twice

### 1    Change the scale

The means are 10/3 and two. The gap is log(5/3). Both means grow fivefold on the second desk. For paired trips the sum of the nine products is 100 and their product is 8⁶. The new means are 100/9 and four. The gap doubles.

### 2    Which way round?

With equal demand we have half the logarithm of (2/3) · 2, giving half of log(4/3). With the other demand we have a quarter of the logarithm of (3/2)³ times 1/2. This gives log(27/16)/4, the excess paid by the uniform printer on the strip of [page 1317 (Chapter 68)](68-entropy.md).

### 3    The uniform printer

The frequencies are a quarter, a half and a quarter. The matching cost is (3/2) log 2. The uniform cost is log 3. Divide their difference by log 2 to get about 0.085 bits per mark.

### 4    A vanishing allowance

With uniform demand the first logarithm grows without bound. In the reverse order the excess tends to log 2. The disappearing share contributes zero in the limit since x log x tends to zero as x decreases to zero.

## Worked solutions    /    Three different shortages

### 5    A pure height

At rank one both sets of shares consist of a single one. The entropy terms vanish. For (3,4) the entire gap is log 5. Doubling gives ordinary allowance log 10 and loss log 2 at two. Their difference stays log 5.

### 6    No change on the counter

Both spaces must be coordinate spaces. Remove empty axes. The remaining square board has all Smith steps equal since they have equal valuation at each prime. Write their common value h. Divide the board by h. The result is integral with determinant of magnitude one.

The ordinary stretches are equal too. After division their product is one, so each is one. The new board is orthogonal and integral. An integer unit vector has one entry equal to plus or minus one and all other entries zero. Orthogonality uses a new position each time.

Restore the factor h and the unused axes. Conversely every such scaled signed permutation on its active coordinates gives equality. The three tests together have determined the drawing up to signs and positions.

## Where did the frequencies come from?

We began with a deterministic inequality about lengths. No lamp was flickering. No visitor tossed a coin.

We counted each Smith step once. We counted each perpendicular direction once. Those decisions supplied the equal frequencies in the relative entropy. The other frequencies came from the shares of local size and of squared length.

Go back to the printer. A desk matched to its own frequencies still pays H. The extra charge for using the wrong desk is K. It was the extra charge that had been sitting inside our inequalities.

### Notes and sources    /    Classical

The entropy convention is Shannon’s with natural logarithms. Relative entropy is also called Kullback–Leibler divergence. We proved the finite positive case used here. The strip calculation measures logarithmic narrowing and asserts no exact whole-number code length. The arithmetic input was Chapter 31, pages 658–659.

If K is a kind of cost of missing a target, can we drop a perpendicular and make two such costs add?
