# How close is too close?

## A number we can build

Write a 1 in decimal places 1, 2, 6 and 24. Fill the gaps with zeros. Keep going, putting the next 1 in place 120, the next in place 720, and so on. Call the resulting number L.

![The first 24 places after the decimal point, with ones at positions 1, 2, 6 and 24.](figures/decimalplaces.svg)

The positions are factorials. The symbol 4! means 1 × 2 × 3 × 4, or 24. Multiply by 5 to get 5!, then by 6 to get 6!. We start with 1!, so the first place is counted just once.

Cover everything after the sixth place with a piece of paper. Your visible number is 0.110001. How wrong is it?

The next 1 is eighteen places farther on. Even if we replaced every digit from place 24 onward by a 9, the change would be only one unit in place 23. We can do better than that estimate, and we will.

### Our first transcendence proof

By the end of this chapter we will know that no nonzero polynomial with rational coefficients vanishes at L. The remarkable clue is how well we can approximate L with fractions.

Why should being easy to approximate make an equation impossible?

## A gap around zero

Try the test P(x) = 2x² − 1. Feed it three tenths, then seven tenths. At the second input the result is already close to zero.

![The test at three tenths, seven tenths and eight tenths gives minus 82, minus 2 and plus 28 hundredths.](figures/testtenths.svg)

Can any whole number p give a reading strictly between 0 and 0.001 when the input is p/10?

> P(p/10) = (2p² − 100)/100.

The numerator is an integer. The smallest positive integer is 1. So a nonzero reading has magnitude at least 1/100. In this example the numerator is even, so we could double the lower bound. We will happily keep the weaker one.

### Read the same calculation as a dot product

The powers we need are 1, p/10 and p²/100. Multiply the entire row by 100 and it becomes

> (100, 10p, p²).

All the entries are integers. Any integer weights now give an integer answer. This works for every quadratic with integer coefficients. The particular weights (−1, 0, 2) have dropped out of the argument.

## One denominator for a whole tensor

Let p and q be integers with q positive. The arrow (1, p/q) becomes (q, p) when we multiply it by q. Recall the tensor square from page 115.

![The square of the integer arrow has entries q squared, qp, pq and p squared. Dividing the table by q squared recovers the original square.](figures/clearsquare.svg)

Every entry uses two factors. Clearing each factor costs one q, so clearing the table costs q². With d copies it costs q to the power d, written q^d. For example, at d = 3 we multiply by q³.

Collect the repeated entries as on page 117. Even after grouping, the coordinate for the kth power is an integer divided by q^d. Its numerator is p^k times q^(d − k). At k = 0 this means q^d.

### The arithmetic bound

Let P have integer coefficients and degree d. The whole calculation fits into one line.

> If P(p/q) is nonzero, then |P(p/q)| ≥ 1/q^d.

The bars mean absolute value. The fraction p/q need not be in lowest terms. Using a larger denominator simply gives a weaker guarantee.

We have control over how small a nonzero answer can be. Now we need control from the other side.

## How much can a reading move?

Suppose two inputs x and y lie between 0 and 1, including the endpoints. If they differ by one millionth, could their cubes differ by a hundredth?

Change one factor at a time. Read from left to right.

![Three steps from xxx to yyy. Each step changes one slot, keeping two factors fixed.](figures/onefactor.svg)

The first change replaces xxx by yxx. Its size is |x − y| times x². The second has size |x − y| times xy. The last has size |x − y| times y². Each of these extra multipliers is at most 1.

The triangle inequality bounds the entire change by the sum of the three step sizes. Our cubes can differ by at most three millionths.

### Do it with k slots

A product with k slots takes k replacements. In each step the other factors still have magnitude at most 1. Hence, for every positive integer k,

> |x^k − y^k| ≤ k |x − y|.

The very same slots that counted denominators now count the steps needed to compare two inputs. No calculus is required.

## What a fixed test can amplify

Take P(x) = 5x³ − 4x² + 7. Suppose x and y are in the unit interval, the stretch from 0 to 1. How much can the test magnify the distance between them?

![The cubic contributes at most 15 times the input change, the square contributes 8 and the constant contributes zero.](figures/amplify.svg)

The constant disappears on subtraction. The cubic changes by at most three times the input change, then its weight multiplies that allowance by five. The square contributes at most twice the change, multiplied by four. Even if the changes reinforce each other, we have

> |P(x) − P(y)| ≤ 23 |x − y|.

### A recipe for any polynomial

For each term multiply the absolute value of its coefficient by its exponent. Add these amounts and call the sum C. The triangle inequality and page 130 give

> |P(x) − P(y)| ≤ C |x − y|.

This is a Lipschitz bound. It gives a ceiling on amplification. It may be wasteful. Our proof needs only a finite C that stays fixed as we try better and better approximations to the same number.

If P has positive degree, C is positive. That will let us divide by it.

## Bring the measurements together

Imagine that a number x between 0 and 1 satisfies P(x) = 0 for an integer polynomial of positive degree d. Pick a fraction r = p/q in the same interval. For the moment suppose P(r) is nonzero.

From the integer calculation on page 129 and the distance calculation on page 131 we get

> 1/q^d ≤ |P(r)| = |P(r) − P(x)| ≤ C |r − x|.

Read that line slowly. The middle equality is where we used the assumption that x solves the equation. Dividing by C gives

> |x − p/q| ≥ 1/(C q^d).

### Try a number you know

The positive solution of 2x² − 1 = 0 is about 0.707107. Here d = 2 and C = 4. For 7/10 our estimate says that the distance must be at least 1/400, or 0.0025. The actual distance is about 0.007107. There is room to spare.

### The condition we cannot drop

What if P(r) = 0 too? Try P(t) = t(t − 1) at 0 and 1. Both readings vanish. We cannot put a positive lower bound on the second reading. Before applying our argument to an infinite sequence of fractions, we need to know how often this can happen.

## How many exceptions can there be?

A line with nonzero slope crosses the horizontal axis at most once. A quadratic has at most two distinct roots. We need the corresponding statement for every degree.

Suppose a is a root of a polynomial P of degree d. Subtract P(a), which is zero. Here is the move on a cubic.

> P(t) = t³ − 2t + 1       and       P(1) = 0

> P(t) − P(1) = (t³ − 1) − 2(t − 1)

> P(t) = (t − 1)(t² + t − 1).

Why does a factor always come out? Change one slot at a time as on page 130. Each step in going from a^k to t^k contains the factor t − a. For instance,

> t³ − a³ = (t − a)(t² + ta + a²).

The same argument works for each power in P(t) − P(a). Factoring out t − a leaves a polynomial of degree d − 1. Its leading coefficient is the old leading coefficient.

Every different root b must be a root of what remains, since b − a is nonzero. Each distinct root therefore uses up one degree. Eventually only a nonzero constant remains.

So among any sequence of distinct fractions, at most d can give a zero reading. The next task is to produce those fractions.

## Lift the paper one digit at a time

Return to the decimal on page 127. Keep everything through the nth 1 and set the rest to zero. Call this fraction r. Its denominator q can be taken to be 10^(n!), a 1 followed by n! zeros.

![For n equal to 1, 2 and 3 the fractions have denominators 10, 100 and a million. The next ones occur in places 2, 6 and 24.](figures/papercuts.svg)

Each new fraction is strictly larger than the last, because we uncover one more positive digit. All lie between 0 and 1. The hidden tail is exactly the distance L − r.

### Where is the next 1?

The next place is (n + 1)! = (n + 1) × n!. A digit 1 there contributes exactly

> 1 / 10^((n + 1)!) = 1 / q^(n + 1).

For n = 3, the denominator q is a million. The next contribution is one divided by a million to the fourth power. This is why we chose factorials. The exponent measured against our current denominator grows by one at each step.

The next digit alone gives a lower bound for the tail. Our proof needs an upper bound. How much damage can all the later digits do together?

## An infinite tail under control

Hold your finger on the first hidden 1. Imagine changing every later digit to a 1, even those separated from it by enormous gaps. That can only enlarge the tail.

Measure everything in units of that first hidden digit. The enlarged tail now reads 1.111111… . It is less than 2. To see the exact value, call this repeating decimal u. Moving the decimal point one place gives 10u = 11.111111… . Subtraction gives 9u = 10.

Restoring the size of the first digit gives

> 0 < L − r < 2 / q^(n + 1).

### Put real numbers into the estimate

Imagine a proposed cubic equation for L with C = 23. Try n = 3. We have q = 1,000,000. If the fraction gives a nonzero reading, the equation demands a distance of at least 1/(23q³).

Our decimal has distance less than 2/q⁴. Multiply both proposed bounds by 23q⁴. For the distance to fit between them we would need

> 1,000,000 < 46.

That is impossible. This particular fraction could still be an exceptional root. We know how to get past those. Could a polynomial with far larger coefficients rescue the equation?

## Let the polynomial go first

Someone hands you a proposed equation for L. They may use a million terms and coefficients too large to fit on this page. Once they hand it over, the polynomial is fixed.

If its coefficients are rational, multiply through by the product of their positive denominators. This preserves its roots and leaves integer coefficients. A nonzero constant cannot vanish. Otherwise compute its degree d and the number C from page 131.

### Choose the cut after seeing the equation

Go far enough along the decimal that n is at least d and q is greater than 2C. Both conditions continue to hold at every later cut. At most d fractions can be roots, so we can choose such a cut with P(r) nonzero.

Suppose P(L) = 0. Our two bounds would give

> 1/(C q^d) ≤ L − r < 2/q^(n + 1).

But n is at least d, so the right side is at most 2/q^(d + 1). Multiply through by the positive number C q^(d + 1). We get q < 2C, contradicting our choice.

### The conclusion

No proposed nonzero rational polynomial can succeed. The number L is transcendental.

Take a moment here. On page 126 we had ruled out two degrees for a cube root. We have just ruled out every degree for a single, explicitly written number. [12]

## Why the order mattered

Try to break the proof. Suppose you announce the cut before I give you the polynomial. Your fraction is p/q. I hand you

> P(t) = qt − p.

Your fraction now has a zero reading. Even if you give me a hundred cuts, I can multiply together a hundred such linear factors and defeat all of them at once.

![Choose a fixed degree d first. Of any d plus one distinct cuts after the threshold, at least one has nonzero reading. The illustrated degree is three.](figures/exceptioncuts.svg)

In the proof, one polynomial has to survive the whole argument. Once its degree and coefficients are known, we can choose d + 1 distinct cuts beyond the threshold. At least one works.

### What have we learned about L?

The decimal was designed to make a particular comparison possible. A typical decimal gives no such promise. Truncating after m places usually gives us only the easy guarantee of an error at most 1/10^m. With q = 10^m that is just 1/q.

If this proof fails for a different number, we have learned about the limits of the test. We still have to investigate the number.

## What did the tensor contribute?

Go back to the integer arrow (q, p). Its d-fold tensor power has whole numbers in every entry. Dividing the arrow by q divides the entire power by q^d. That is the source of our arithmetic bound.

Now take the arrow (1, x) with x between 0 and 1. Replace one copy at a time by (1, y). In any given entry a step changes either nothing or one factor. Every other factor has magnitude at most 1. That is the source of our distance bound.

### Two ways of looking at the same table

For degree two the table reads (1, x, x, x²). The weights (−1, 0, 0, 2) give our first test. Add (0, 100, −100, 0) to the weights. The polynomial stays exactly the same.

If we estimate the two middle contributions separately, we allow an extra 200 times the input change. Collecting like terms first removes that expense. Page 116 warned that a cancellation could tell us nothing about a number. Here the same cancellation improves an estimate.

The proof can be written entirely with ordinary powers. The tensor description shows where both estimates come from and which parts might still work with several variables. One obstruction awaits us there. How many points can lie on a single line?

## Workshop • try to defeat the proof

### 1   How much room is there?

Take P(t) = 3t² − 2 and r = 4/5. Find P(r), the integer obtained by multiplying that reading by 25, and the constant C. If x is the positive root, what lower bound does page 132 give for |x − r|? Can you improve it using the actual reading?

### 2   Bring a very large coefficient

A proposed polynomial has degree 4 and C = 10^30. What is the first n with n at least 4 and 10^(n!) greater than 2C? How many consecutive cuts starting there guarantee a nonzero reading?

### 3   Change the base

Write a binary fraction with a 1 in the factorial places and zeros elsewhere. Binary place m has value 1/2^m. Show that this number is transcendental. Take care with the tail of binary ones.

### 4   Where does the argument break?

In the square from (0, 0) to (1, 1), take the points (r, r) for all the decimal cuts r used in this chapter. Find a nonzero polynomial of degree one in two variables that vanishes at every point. Are the two coordinates of (L, L) algebraically independent?

## Solutions • the size of a reading

### 1   Use what you know

The reading is 3 × 16/25 − 2 = −2/25. Multiplying by 25 gives −2. The constant C is 3 × 2 = 6. The positive root is between 0 and 1, so our bound gives

> |x − 4/5| ≥ 1/(6 × 25) = 1/150.

The actual magnitude of the reading is twice the minimum we allowed. Dividing 2/25 by 6 improves the lower bound to 1/75. The distance is about 0.01650, which exceeds both estimates.

Notice the source of the improvement. Nothing changed about the geometry of the interval. We kept more information from the integer calculation.

### 2   Give the coefficient a head start

At n = 4 we have 4! = 24, so 10^24 is too small. At n = 5 we have 5! = 120, so 10^120 is more than enough. Every subsequent cut also works for the size requirement.

Try the five cuts numbered 5 through 9 inclusive. A polynomial of degree four can vanish at no more than four of these distinct fractions. This guarantees a nonzero reading without our having to determine which cut gives it.

## Solutions • changing the setting

### 3   The binary tail

Take q = 2^(n!). The first omitted 1 has value 1/q^(n + 1). In units of that digit the largest possible tail is 1 + 1/2 + 1/4 + … . The partial sums are 2 minus a power of 1/2 that tends to zero. The sum is exactly 2.

Our tail is strictly smaller because it misses at least one later digit. Therefore the same strict upper bound holds. The cuts remain distinct and the denominators grow without limit. The argument on page 136 goes through unchanged.

### 4   One line, infinitely many points

The polynomial y − x vanishes at every (r, r) and at (L, L). The two coordinates are algebraically dependent even though each coordinate is transcendental.

A nonzero polynomial in one variable has only finitely many roots. In two variables even a linear equation can contain a whole line of solutions. To carry our method further we will need a way to make sure the points we choose actually test the polynomial.

### Further reading

[12] S. J. Miller and R. Takloo-Bighash, “Constructing Transcendental Numbers,” section 2.3. Compare the construction due to Liouville with our estimate obtained by changing one factor at a time.
