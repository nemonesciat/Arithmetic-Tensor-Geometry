# Which solutions survive?

## Four answers become four answers

At the end of Chapter 25 we counted how many inputs went to zero. Here are two counts that agree. Watch what happens to the answers themselves.

At each modulus keep the residues whose squares leave remainder 1. Connect a lower answer to an upper one when reducing it gives the upper answer.

![The four roots modulo eight have four children in total. Two parents have no children.](figures/tree26.svg)

The row for 8 contains four answers. So does the row for 16. Yet 3 and 5 have vanished from the family tree.

Try to save 3. The only residues modulo 16 that give 3 modulo 8 are 3 and 11. Their squares are 9 and 121. Both leave remainder 9 modulo 16.

Why did both attempts fail in exactly the same way?

## One more digit

Write 3 in three binary places as 011. We can put either 0 or 1 on the left without disturbing a single old digit. That gives 0011 and 1011, the two attempts on page 519.

![One new binary digit gives two candidates of each old residue.](figures/bits26.svg)

Call the old modulus m. In base p, where p is prime, we pass from m to pm. Throughout this chapter m is a positive power of p, starting with p itself.

If a is a representative of the old answer, every possible new answer above it occurs exactly once in the list

> a + mt,       t = 0, 1, … , p − 1.

All candidates differ from a by multiples of m. Two of them agree modulo pm exactly when their digits agree modulo p.

A candidate that solves the equation to the new precision is called a lift of the solution. We know how to list the candidates. Can we predict which will work before squaring any of them?

## Keep the digit we threw away

Suppose a solves x² = 1 modulo m. The error a² − 1 is a multiple of m. Give its quotient a name.

> q = (a² − 1)/m.

The old test discarded this whole quotient. For the new test we need just its remainder modulo p. Expand the square of a candidate and divide its error by m.

> ((a + mt)² − 1)/m = q + 2at + mt².

![After dividing the error by eight, the last term vanishes modulo two. The middle term is even as well.](figures/quotient26.svg)

Since m contains p, the last term vanishes modulo p. At p = 2 the middle term vanishes too. The new digit cannot affect this test at all.

For a = 3 and m = 8 the quotient is 1. Neither digit works. For a = 7 the quotient is 6. Both digits work.

The same coefficient 2a that measures the slope of a square has just decided whether a new digit can change the answer.

## A derivative with no limit

Let f be a polynomial with integer coefficients. Expand f(a + h) and sort by the number of copies of h in each term.

In a cube we can choose h from the first, second or third factor. Each choice leaves two copies of a.

![Exactly three choices use h once. The remaining terms use h twice or three times.](figures/cube26.svg)

For an nth power with n positive, one h can occupy any of n places. Its coefficient is n times the product of the remaining n − 1 copies of a. Constants contribute nothing.

Add these contributions with the coefficients of f. This gives the formal derivative f′ evaluated at a. Every term left after the constant and linear terms contains at least two copies of h. Hence for some integer polynomial G in a and h,

> f(a + h) = f(a) + h f′(a) + h² G(a,h).

This is an exact identity. In Volume I we kept the linear term by making a change small. Here we can keep it by choosing a modulus that divides every higher term.

## The test for the next digit

Take f(a) divisible by m and put h = mt in the identity on page 522. Divide by m before reducing modulo p. The last term still has a factor m, so it disappears.

> q + f′(a)t ≡ 0   (mod p),       q = f(a)/m.

The symbol ≡ says that both sides have the same remainder. The prime p tells us the base. The number m gives the place value. The derivative tells us how the next error digit responds when we change the input digit.

![A nonzero slope selects one digit. A zero slope lets all digits through or blocks them all.](figures/fork26.svg)

When f′(a) is nonzero modulo p we can divide by it in the field of p elements. Exactly one digit works.

When it is zero, inspect q. If q vanishes modulo p, all p digits work. Otherwise none work.

### Why the order matters

Reducing f(a) modulo p first would give zero every time. The information we need sits one place beyond the precision already achieved. The division by m brings it into view.

## Grow a square root of two

At the prime 7, start with a = 3. Its square is 9, so f(x) = x² − 2 vanishes at 3 modulo 7. The quotient is 1. The derivative 2a is 6, which acts like −1 modulo 7.

The correction equation is 1 − t ≡ 0 modulo 7. Choose digit 1. The new answer is 3 + 7 = 10. Indeed 100 − 2 = 98, twice 49.

![Each row uses one new base-seven digit. The slope remains six modulo seven.](figures/root26.svg)

At a = 10 the new quotient is 2. The slope still acts like −1, so the digit is 2. Add twice 49 to obtain 108.

Check the last row. The quotient is 34, which leaves 6 modulo 7. Add six copies of 343 to reach 2166.

### What repeated?

The place value was multiplied by 7 at every step. The derivative stayed the same modulo 7 because every answer still ended in the same base-seven digit, 3.

## Hensel’s lemma

A root of f modulo p is called simple when its derivative is nonzero there. Start with any simple root of an integer polynomial.

Every lift agrees with that starting root modulo p. Since the derivative is itself an integer polynomial, its value also stays the same modulo p. The one-digit test on page 523 therefore gives exactly one child at every level.

![The roots three and four each determine one unbroken path of roots of x squared minus two.](figures/paths26.svg)

Chapter 3 gave us a name for a compatible path of residues. It is a p-adic integer. Call this one α. To evaluate f(α) modulo any power of p we can use the answer already found at that level. The result is always zero. Thus f(α) is zero, since only zero has every digit zero.

Any other root starting at the same residue would need a first different digit. The one-digit test rules that out.

This proves the simple-root form of Hensel’s lemma. Each simple root modulo p lifts to exactly one p-adic root in its residue class.

## Four at every level, two forever

Return to x² = 1 at the prime 2. The derivative is even everywhere. Yet the tree keeps growing. How many paths continue forever?

For an odd integer a, the two even neighbors a − 1 and a + 1 differ by 2. Exactly one is divisible by 4. The other supplies just one factor of 2.

![Modulo 32 four roots appear. Two of them cannot reach the next level.](figures/neighbors26.svg)

Let m be a power of 2 at least 8. The product (a − 1)(a + 1) is divisible by m exactly when one neighbor is divisible by m/2. This gives the four residues

> 1,       m/2 − 1,       m/2 + 1,       m − 1.

Apply the same rule at modulus 2m. Its four answers reduce to just 1 and −1 modulo m. The other two parents have no children.

A path that never ends must therefore choose 1 or −1 at every level from 8 onward. These two residues are distinct and reduce to their own signs. Exactly two paths survive, the ordinary integers 1 and −1.

## Can every level be occupied?

Imagine that we have found a solution modulo every power of p. The solutions were found separately. There is no reason for the particular answers in our notebook to agree with one another.

Can we be certain that some compatible path exists?

![A finite branching tree with one continuing route and side branches that terminate at different depths.](figures/depth26.svg)

There are only finitely many starting residues. If each had descendants only up to some last level, the largest of these bounds would stop the entire tree. Choose a starting residue with descendants at arbitrarily high levels.

It too has only finitely many children. The same argument gives a child with descendants at arbitrarily high levels. Repeat. The resulting path defines a p-adic solution.

This finite branching argument is often called König’s infinity lemma. It also works for a fixed finite list of variables and equations. Reduction carries solutions to solutions, and each node still has finitely many children.

The proof promises a path. A long finite computation alone need not tell us which child to choose.

## Change two digits at once

Suppose we want two numbers with prescribed sum and product. Ask for

> x + y = 8,       xy = 17.

Modulo 5 the pair (1, 2) works. To reach modulus 25 try x = 1 + 5u and y = 2 + 5v. Subtract the targets, then divide each error by 5.

![The sum changes by u plus v. The product changes by twice u plus v after the mixed term is removed.](figures/two26.svg)

The product contains a term 25uv. After division this is 5uv, so it vanishes modulo 5. The two corrections must satisfy

> u + v ≡ 1,       2u + v ≡ 3   (mod 5).

Subtract the first equation from the second. We obtain u = 2 and then v = 4 as digits. The lift is (11, 22).

Their sum is 33 and their product is 242. Subtract 8 and 17 respectively. The errors are 25 and 225, both divisible by 25.

## The Jacobian chooses the digits

Write the errors as F₁ = x + y − 8 and F₂ = xy − 17. For each error, vary one input at a time. Place the resulting partial derivatives in a row.

![Rows name the two errors. Columns name the inputs. The evaluated Jacobian sends the correction digits to the required changes.](figures/jac26.svg)

This matrix is the Jacobian J. For a list F of integer polynomials and an old solution a, put q = F(a)/m entry by entry. Write t for the column of new digits.

### Result 26.1    The linear equation for the next digit

> J(a)t ≡ −q   (mod p).

Why does it work? Expand each polynomial at a + mt. A term that uses one change contributes to exactly one partial derivative. Every term using two or more changes contains at least two factors m. After division by m it vanishes modulo p.

At (1, 2) the determinant is 1 − 2 = −1. The Jacobian is invertible modulo 5. Every later Jacobian reduces to the same board. We have proved existence and uniqueness along this path exactly as on page 525.

## Two errors ask for the same change

Now require a sum of 2. Compare two choices of product, 1 and 6. Both problems have the solution (1, 1) modulo 5. Both give the same Jacobian there. Its two rows are (1, 1).

![Two identical rows can meet equal demands. With unequal demands the correction lines are disjoint.](figures/lines26.svg)

In the grids, each dot represents a pair of digits (u, v). Look for positions where the two conditions overlap.

For product 1 both old errors are zero. Both equations ask for u + v ≡ 0. Each of five choices of u determines one v. All five pairs give lifts.

For product 6 the product error is −5. After division the second equation asks for u + v ≡ 1. The first still asks for zero. No pair works.

The same derivative matrix has given five children in one experiment and none in the other. Its image tells us which changes are available. The old error tells us which change we need.

Even the five successful children have earned only one more digit. We shall test them again in the workshop.

## Count the choices before solving

Suppose there are n input digits and the Jacobian has rank r modulo p. If the required correction is outside its image there are no lifts.

Otherwise choose one solution s. Subtracting it from any other solution gives a vector in the kernel. Adding any kernel vector to s gives another solution.

![A successful correction and all kernel shifts form one translated copy of the kernel.](figures/kernel26.svg)

The grids show u + v equal to 0 and 1 modulo 5. Adding (1, 0) moves one set onto the other, wrapping around at 5.

Row reduction leaves n − r free digits. Each has p possible values, independently. The number of children is therefore p multiplied by itself n − r times, with the empty product equal to one.

For a square invertible Jacobian there are no free digits and every demand can be met. For a rectangular Jacobian of full row rank every demand can still be met. Extra input digits give choices.

Full row rank persists along the path because the entries of the Jacobian are unchanged modulo p. Every one of these choices can therefore be continued indefinitely.

## The obstruction in Smith coordinates

Take an integer Jacobian J with rows (1, 1) and (1, 6). We need Jt to equal a demand b modulo 5. In ordinary integer arithmetic the determinant is 5. Where will the obstruction appear?

Subtract row one from row two. Then subtract column one from column two. Keep track of the demand just as on [page 508 (Chapter 25)](25-smith.md).

![The second Smith step is five. The same row change exposes the difference between the demands.](figures/smith26.svg)

The new diagonal is 1, 5. The new demand is (b₁, b₂ − b₁). Modulo 5 the second step vanishes. The test is exactly b₂ ≡ b₁. When it passes, the second new digit is free.

In general write UJV = D and t = Vz. Test Dz = Ub modulo p. Every row that becomes zero needs a zero demand there. Each surviving step fixes one digit.

The invariant factors tell us the number of available directions. To decide whether a particular demand can be met we also need to know where those directions lie.

## A tensor gains a digit

Give two switches the lists a = (1, 2) and b = (1, 3). Their pure tensor has rows (1, 3) and (2, 6). Suppose the desired board agrees with this one modulo 5 and now receive one more digit of each entry.

Change the lists to a + 5u and b + 5v. Expand by the tensor product rule.

> (a + 5u) ⊗ (b + 5v)

> = a ⊗ b + 5(u ⊗ b + a ⊗ v) + 25u ⊗ v.

![Four contributions to the new tensor. Only the two single changes affect the next digit.](figures/tensor26.svg)

The last term vanishes modulo 25. Subtract the old board from the target and divide by 5. Call the resulting demand B. We need

> u ⊗ b + a ⊗ v ≡ B   (mod 5).

This is the product rule from Volume I with an arithmetic job. Which of the four requested digits can we prescribe independently?

## Three entries choose the fourth

Use indices 1 and 2 for the two entries of each list. Expand the correction on page 533 into its four positions.

![The four correction entries and the effects of the four digits.](figures/entries26.svg)

Multiply the upper right by 2 and the lower left by 3. Their sum counts 6u₁ and 6v₁ in addition to the lower right. Subtract six times the upper left to remove both extras. Therefore

> B₂₂ ≡ 2B₁₂ + 3B₂₁ − 6B₁₁   (mod 5).

Is this the only condition? Set u₁ = 0. Choose v₁ and v₂ to give the top row. Then choose u₂ to give the lower left. The displayed condition guarantees the last entry.

For example, ask for rows (1, 0) and (0, 4). The rule predicts −6, which is 4 modulo 5. We can take u = (0, 3) and v = (1, 0).

If we ask instead for a change of 1 in the lower right alone, the rule predicts zero. That single digit makes the lift impossible.

## Five descriptions of one answer

The successful correction on page 534 gives the lists (1, 17) and (6, 3). Their product has rows (6, 3) and (102, 51). Modulo 25 these are (6, 3) and (2, 1), exactly the requested board.

Where are the other four corrections promised by the rank count? Replace u by u + ca and v by v − cb. The two extra contributions cancel.

![Five different correction pairs. The first entry of u runs through all five residues.](figures/scale26.svg)

As c runs through the five residues, the first entry of u runs through all five choices. Once it is fixed, the first three equations on page 534 determine the remaining digits. We have found them all.

The two lists can change together while their product stays fixed to the precision under study. The free direction records a freedom of description.

In a sum of products we can make one such correction for each term. Could different terms also help one another meet a demand that each would miss alone?

## Workshop    /    Read a branch

### 1    Two children or none

For x² = 1 modulo 16, test the parents 7 and 15. Find all their children modulo 32 using the quotient on page 523.

### 2    The other square root

Starting at 4 modulo 7, lift a square root of 2 first to modulus 49 and then to 343. Check both answers against page 524 by a symmetry of the equation.

### 3    A different representative

In the first step on page 524 represent the old root by 10 instead of 3. Find the correction digit. Why has the digit changed even though the lifted residue has stayed the same?

### 4    The last child standing

Of the five lifts of the sum 2, product 1 problem on page 530, which admit a further lift modulo 125? Use the sum equation to eliminate one variable. How many children does each successful parent have?

## Workshop    /    Correct a board

### 5    The next pair of digits

Lift the pair (11, 22) on page 528 from modulus 25 to 125. Keep the sum target 8 and the product target 17. Check both errors directly.

### 6    One demand, three digits

At p = 3 solve x + yz = 2 starting at (1, 1, 1). How many lifts are there modulo 9? Give one different from the starting triple. Can it be continued indefinitely?

### 7    A forbidden corner

Take the old tensor on page 533. Add 5 to its lower right entry and leave the others unchanged. Check the impossibility of a pure product modulo 25 by computing a determinant. Does this test require the two original lists to be fixed?

### 8    When two terms cooperate

Start with the sum of the products of (1, 0) with itself and (0, 1) with itself. We may vary both lists of each product independently. Which single position is inaccessible to the first term alone at the next digit? Which is inaccessible to the second? Show that together they can meet every two-by-two demand.

## Worked solutions    /    1 through 4

### 1    Two children or none

For 7 the quotient is 48/16 = 3. The derivative is even, so neither digit works. For 15 the quotient is 224/16 = 14. Both digits work. The children are 15 and 31.

### 2    The other square root

At 4 the quotient is 2 and the derivative is 1 modulo 7. Take digit 5 to reach 39. Now (39² − 2)/49 = 31, which is 3 modulo 7. The derivative still reads 1. Take digit 4 to reach 235. Negating the roots on page 524 gives 49 − 10 = 39 and 343 − 108 = 235.

### 3    A different representative

For a = 10 and m = 7 the quotient is 14. The correction digit is zero, so the result is 10 again. Replacing a by a + m has already supplied one copy of m. The new digit compensates by dropping one modulo p.

### 4    The last child standing

The sum forces y ≡ 2 − x modulo 125. Then xy − 1 ≡ −(x − 1)². We need the square divisible by 125, so x − 1 must contain at least two factors of 5. Only (1, 1) modulo 25 survives. For x = 1 + 25t each of five digits works, with y fixed by the sum.

## Worked solutions    /    5 through 8

### 5    The next pair of digits

The quotients are 25/25 = 1 and 225/25 = 9. Modulo 5 the equations are u + v ≡ −1 and 2u + v ≡ −9. Subtraction gives u = 2 and then v = 2. The new pair is (61, 72). The errors are 125 and 4375, both multiples of 125.

### 6    One demand, three digits

The Jacobian row is (1, 1, 1). The digits must sum to zero modulo 3. Choose any two and the third is fixed, giving nine lifts. The digits (1, 2, 0) give (4, 7, 1). Indeed 4 + 7 − 2 = 9. The first derivative entry stays 1, so every lift continues.

### 7    A forbidden corner

The new rows are (1, 3) and (2, 11). The determinant is 11 − 6 = 5, nonzero modulo 25. The two products in the determinant of any pure board cancel identically. This rules out every choice of lists, including choices with other starting residues.

### 8    When two terms cooperate

The first term can change its first row and first column, missing only the lower right. The second misses only the upper left. Keep the first list of each term fixed. The changes to their second lists then prescribe the first and second rows independently.

## Fitting a whole recipe

A multiplication recipe has three lists per product. One reads the left input, one reads the right input and one distributes the answer. The entries of the resulting tensor are sums of triple products of coefficients.

Suppose a recipe works modulo a prime. To gain one more digit, change the three lists of a single term by the current modulus times u, v and w. If the old lists were a, b and c, the contribution to the correction is

> u ⊗ b ⊗ c + a ⊗ v ⊗ c + a ⊗ b ⊗ w.

Add these contributions over all terms. This gives one linear system, even though the original equations are cubic. The eighth problem shows why testing each term alone may miss a solution.

An inconsistent digit system rules out that particular starting recipe at the next precision. A successful correction buys one digit. To claim an entire path we need an argument that keeps working.

### Notes and sources    /    Classical

[31] Keith Conrad, Hensel’s Lemma. Compare the simple-root argument in Chapter 26 with the stronger estimates in these notes.

[32] Keith Conrad, A Multivariable Hensel’s Lemma. Compare the case of an invertible determinant with page 529.
