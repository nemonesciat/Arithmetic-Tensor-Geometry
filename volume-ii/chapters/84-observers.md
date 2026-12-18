# Can several observers compress together?

## A cube with three owners

Call the two settings 1 and 2. The addresses 100, 010 and 001 of Chapter 31 now read 211, 121 and 112. Light each with a one. The three neighbors of the first corner give us W again. Hand one binary switch to each observer. A visitor asks how much space to leave at each desk when the cube is repeated.

![At each desk the first setting accounts for two lamps and the second accounts for one. No lamp has two second settings.](figures/three84.svg)

The first observer unfolds the cube into two rows. They are perpendicular. Their squared lengths are two and one. Each other observer tells exactly the same story.

The three guesses about the required space therefore agree. Can all three guesses be used on the very same message? We have met examples where all three cuts agreed and the answer we wanted still escaped us.

## Three individually sound decisions

Let each observer retain only the first setting. Each loses a third of the squared length when acting alone.

![Each separate decision removes just one lamp.](figures/ledger84x2.svg)

| Lamp | First keeps | Second keeps | Third keeps |
| --- | --- | --- | --- |
| 211 | No | Yes | Yes |
| 121 | Yes | No | Yes |
| 112 | Yes | Yes | No |

Together the observers lose everything. Their single favorite address is dark. The receipts from the separate cuts have failed to describe the joint list.

We can nevertheless say something exact. Each missing lamp is charged to at least one desk. The sum of the individual losses is at least the combined loss. Here we have equality.

If each desk could pay only a hundredth, we would lose at most three hundredths in total. Can this reasoning survive changes to the observers’ axes?

## One turn at each desk

Choose a linear subspace L_i in each slot. Each observer projects perpendicularly onto that space while leaving the other slots alone. The projections commute because they act on separate slots.

Choose orthonormal coordinates at each desk in which the first axes span L_i. We can do all these changes simultaneously. In the resulting product basis each projection erases entries whose address lies outside its own list.

![Three strips of omitted addresses can overlap. An omitted address is charged at least once.](figures/box84.svg)

Write e_i for the relative squared loss from projection i alone and e for the loss after all the projections.

### Result 84.1    A shared allowance

> max of e_i ≤ e ≤ sum of e_i.

Every discarded squared entry occurs in the sum at least once. Each individual discarded set is contained in the joint discarded set. Changing back preserves the lengths.

## How many directions at each desk?

Take a fixed nonzero tensor with d slots. For each slot i unfold against all the others. Let H_i be the entropy of the positive squared singular shares of that unfolding. Repeat the tensor n times, grouping copies at each desk.

Give each desk loss allowance ε/d. Choose its leading left singular space as in Chapter 81. Each projection acting alone meets its allowance. By [page 1529 (Chapter 84)](84-observers.md) the joint loss is at most ε.

> Desk i needs dimension with rate H_i.

To see necessity, suppose the reconstructed tensor lies in the product of spaces of dimensions k_i. Across cut i its matrix rank is at most k_i, since every column lies in the corresponding space. Apply the lower half of Result 81.2 at allowance ε.

The two allowances ε and ε/d have the same limiting rate. Thus all individual optimal rates can be reached simultaneously. We used a fixed number of desks.

## Back to the three neighbors

At each desk the squared shares are 2/3 and 1/3. Their entropy is log 3 − 2/3, about 0.9183 bits. Multiply the three retained dimensions to find the size of a full rectangular array in the smaller spaces.

![Three ways to count places for W. All logarithms are per copy.](figures/ledger84x5.svg)

| Count | Rate in bits |
| --- | --- |
| Original box | 3 |
| Smaller full box | 2.755 |
| Originally lit addresses | 1.585 |

The last answer is log 3 because each visit admits exactly three lit addresses. Even the smaller full box can be enormously larger than the original list of occupied positions.

Why build it? An apparatus may require a fixed number of channels at each desk. Another may permit a single list of nonzero entries labeled by their joint addresses. The two apparatuses charge for different things.

## Try to read the joint bill

Pick one occupied word of W with its squared share. At each visit exactly one observer receives the second letter. If the first two observers reveal their words, the third can fill in every letter. Yet the third desk by itself needs just as much room as either of the others.

![A six-visit record with the third line determined by the gaps in the first two.](figures/joint84.svg)

Chapter 81 let the observers on the far side of a cut cooperate without restriction. Here the three local choices can coexist because every desk has its own projection. A cut joining two desks against two others need not belong to such a family.

In particular we have calculated neither the least number of pure three-way products nor the shortest description of W. We have calculated exactly the simultaneous rates of the separate space dimensions.

## Three hands and one missing lamp

Keep setting 1 at every desk. Light only 211, 121 and 112 with unit scores. Each desk, acting alone, would lose one lamp. Acting together they lose all three.

Move all the light to 222. Each desk can now claim responsibility for the entire loss. Did we lose three times what we had?

![The union of discarded positions can attain either end of the shared allowance.](figures/trial1505.svg)

| Lit positions | Individual losses | Joint loss |
| --- | --- | --- |
| 211, 121, 112 | One third each | 1 |
| 222 | One each | 1 |
| 111, 222 | One half each | One half |

On the last board the individual fractions total three halves. The single rejected address has appeared on three lists. Circle the address the first time it is rejected and cross out its later appearances. Only half the squared length was lost.

The proof could use exactly this accounting because we took the three projections in separate slots. Turn the basis at each desk first to put its retained directions along coordinate axes. The three turns can be made together. On a single sheet, two different lines need not admit that convenience.

## Workshop    /    Missing lamps

### 1    Double counting

Light 111 and 222 with equal scores. Keep only the first setting at each desk. Compute the three separate losses, their sum and the actual loss.

### 2    Six visits

For W repeated six times require exactly two occurrences of the second letter at each desk. Find each local dimension, the full box size and the number of occupied addresses inside it. What fraction of the total squared length survives?

### 3    Unequal shares

Give 211, 121 and 112 the respective scores 2,1,1. Find the three lists of squared singular shares.

### 4    A fixed box

For fixed local spaces prove that their joint orthogonal projection gives the least squared error among all arrays in the product space.

## Workshop    /    The rates agree

### 5    A repeated diagonal

Light only 111 and 222 with nonzero scores a,b. Let H be the entropy of their squared shares. Compare the full smaller box rate with the best original coordinate rate. How many independent letters are chosen per visit?

### 6    One allowance per desk

Can the same optimal local rates be achieved with joint loss tending to zero? Give a proof and specify the order of choices.

### 7    No solution printed    /    A moving number of desks

Locate the step of [page 1530 (Chapter 84)](84-observers.md) that needs more work when the number of slots grows with n. Give a sufficient condition using the variances of the single-slot charges.

### 8    Investigation    /    Three owners of a sign

Return to Chapter 70. Compare the three local rates for the two sign choices. Can a change of signs modify the number of nonzero entries in a basis of singular arrows even if the local spectra agree?

## Worked solutions    /    Missing lamps

### 1    Double counting

Each loss is one half. All three charge the same lamp 222. The sum is three halves and the actual loss is one half. The lower bound of Result 84.1 is attained.

### 2    Six visits

Each desk admits C(6,2) = 15 words. There are 3375 places in the full smaller box. Choose two exceptional positions at the first desk, two among the remaining four at the second, and use the last two at the third. There are 15 · 6 = 90 lit addresses. The surviving fraction is 90/729.

### 3    Unequal shares

The total is six. At the first desk the two rows have squared lengths two and four. At each other desk they have squared lengths five and one. The rows are perpendicular on every cut. Thus the lists in decreasing order are (2/3,1/3), (5/6,1/6), (5/6,1/6).

### 4    A fixed box

In adapted coordinates every candidate vanishes outside the box. Copying every score inside makes the inside error zero. Undo the orthogonal changes to obtain the joint projection.

## Worked solutions    /    The rates agree

### 5    A repeated diagonal

Each cut has shares proportional to a² and b². The product of the three retained dimensions has rate 3H. In the original addresses the common letter determines all three positions. One list of typical words has rate H. There is one independent choice per visit.

### 6    One allowance per desk

For each cut choose its singular basis. Retain the typical left addresses with charge per letter within n^(−1/4) of the mean. For desk i the omitted mass is at most V_i/√n by Chapter 78. The sum of finitely many such bounds tends to zero. The log dimension per copy is at most H_i + n^(−1/4).

The bases used on the opposite sides of those cuts need never be installed. We only install the left basis at its own desk. For necessity take any fixed positive error tolerance less than one. Eventually the joint error meets it. Chapter 81 forces the lower rate on each desk.

## The privilege of the wire

The three owners of W have a reason to insist on separate controls. Connecting two arbitrary addresses in the full array may require the cooperation of several desks. Their price is a list of dimensions.

Now give the operator of a single memory the entire array. Permit integer additions and subtractions between any two addresses. Require the inverse to have integer entries too. We have returned to the question at the end of Chapter 83.

### Notes and sources    /    Derived here

This is the orthogonal product-space estimate used in truncated higher-order singular value decomposition and Tucker approximation. The proof uses commuting mode projections. It gives an asymptotic statement for multilinear ranks. It does not identify the ordinary tensor rank.

If each subtraction can travel along a wire, how should we connect a thousand equal scores so that we can recover them from one?
