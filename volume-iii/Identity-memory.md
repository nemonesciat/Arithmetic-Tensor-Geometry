# CVIII · What can an algebra forget?

[Paper, executable checks and record tool](../notes/identity-memory/README.md) · [Lean](../lean/ATG/IdentityMemory.lean) · [Frozen pilot](../notes/identity-memory/Pilot.md)

Place after CVI and CVII. Begin with two different histories giving the same present polynomial.

| History | Present value | After changing the first written minus to plus |
|---|---|---|
| ((a−(b−c))−d) | a−b+c−d | a+b−c−d |
| a−(b−(c−d)) | a−b+c−d | a+b−c+d |

Draw four leaves in a line. Above each gap draw the interval on which its right operand acts. Stack these intervals, colouring odd and even heights separately. A gap probe reveals its endpoint. In this example reading the endpoint at gap 2 suffices. It is 3 or 4.

The proof belongs in the text. When two compatible stacks first change differently, the number of intervals popped differs by a multiple of the order h of the multiplier. The differing slice covers every colour. Probe the rarest stack colour, known from the coefficients. On a right comb, disjoint blocks of h endpoints can be shortened independently one block at a time. Any interrogation must hit every block.

### Three currencies

* Storage uses the largest number of future answer lists at one present record. For subtraction with 12 leaves the largest class has 728 trees, needing 10 fixed binary bits with a shared codebook.
* Access counts gap interventions. Nine preset probes fall to five after seeing the signs. Each returns a vector, so avoid comparing these numbers directly with bits.
* Simultaneous width counts how many operators one intervention can change. With x+2y modulo 64, the last coefficient of a long right comb vanishes. At 12 leaves width five is necessary and sufficient with unlimited queries. With x+3y modulo 64 the baseline already determines the tree.

### Switch the unknown

Now keep the tree fixed and vary its input. A pure octonion product has the same norm under all edits. A sum of two can cancel at the base and leave any imaginary answer to one edit. Credit S. Robert Gordon (1974) for realizing trace-zero elements as single commutators and associators.

The sparse five-dimensional example drops norm composition. Three edited outputs and the original can vary freely with two summands over every dyadic residue ring. The same example loses all but one coordinate when multiplied on the left by e₃. Maximizing edit freedom alone rewards very poor cancellation. A sharper design problem would constrain both.

### Agent exercise for the exposition

Use record.py on the two histories above. Hide the source and pass just signs and one endpoint to the decoder. This is an external, reversible memory format. The separate Qwen pilot asks whether the visible expression is evaluated accurately, with no intervention inside the network. Keep the distinction between having access to a fact and using it successfully.

The doubling and decoder questions originate in the discussion of Walter Henrique Alves da Silva’s [A Geometrical Theory of Communication](https://github.com/faltz009/geometrical-theory-of-communication). See the paper for prior work on spectra, modular Catalan numbers and the exact limits of the verification.
