# What Survives Transformation? · Interactive companions

[Synthetic arithmetic cohomology · eight illustrated pages](synthetic-arithmetic-cohomology/README.md)

[Rank and iteration · four-page book insert](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/companions/Rank-and-iteration.pdf) · [Source](Rank-and-iteration.tex)

These optional experiments are organized by volume. The books remain complete on their own. Their PDF builds require nothing from this folder.

## Visual proofs

[What did the diagonal lose?](visual-proofs/README.md) follows a cancellation, breaks it by separating the inputs and gives an exact replay. [From a Lean theorem to a picture](visual-proofs/README.md#2-from-a-lean-theorem-to-a-picture) turns a tensor product of exponent lists into an induction on rows. Both examples include instructions for [Tensor Space](https://github.com/nemonesciat/Tensor-Space).

## Volume II · Chapter 6

[Six shadows of a plane](volume-ii/six-shadows.html) accompanies pages 117–124. Save the HTML file and open it in a browser with JavaScript enabled. It works offline. GitHub’s source view displays the code.

1. Start with the frame on page 117. Select view 34 and follow the two products giving −5.
2. Change the fourth coordinate of U. Which panels change? Try the arrow keys with a slider selected.
3. Choose **Flatten 34**. The arrows in view 34 lie on one line. View 12 still has area 1, so the original plane survives.
4. Try **Actual area + 1**. The proposed measurement breaks the Plücker relation. The drawings continue to show the actual frame.

Open the enlarged view for a closer look. The text list gives the projected coordinates, orientation and signed area for every panel.

The model fixes the first two columns to the identity. Page 123 explains how to choose other columns when the first minor vanishes.

## Verification

From this folder run `node volume-ii/check-six-shadows.cjs`. It checks all 2,401 slider configurations and exercises the control logic with a minimal simulated document. It does not test browser layout.
