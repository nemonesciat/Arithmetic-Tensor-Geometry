# Paper LXXVI · Joint conjugacy and the number of excursion legs

[Paper](paper-lxxvi-joint.pdf) · [Typst source](paper-lxxvi-joint.typ) · [Wiki exposition](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Joint-invariants-and-excursion-legs) · [Langlands portal](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Langlands-program) · [Exact checks](check_lxxvi.py) · [Output](lxxvi-checks.txt)

**Independent review draft, 28 December 2026.** Ben Krueger directed and curated the investigation. OpenAI Codex developed the arguments, exposition and code. No formal or independent human verification is claimed.

## Statements for review

The paper counts the fewest elements that must be compared in one frame. One conjugator per subgroup is allowed. Within a subgroup it must work for every element. The volume tensor restricts changes of orthogonal frame to determinant one.

| Claim | Dependency | Review question |
| --- | --- | --- |
| Theorem 2.2 and equality case | Ordinary character theory, hyperplanes, Chinese remainder theorem | Do the lifts work when the source has unrelated prime powers? Does equality force every squared character on the separating subgroup to have order two? |
| Theorem 5.1 | The binary simplex code and pair reflections | Do reflections on two planes preserve the obstruction for **every** shorter tuple? Do arbitrary projective conjugators introduce any signs beyond the listed twists? |
| Proposition 6.1 | Trace overlap and the Pfaffian | Verify descent under independent central signs on all tuples. The character inner product is evaluated only on the commuting reference tuples. |
| Proposition 7.1 | Dihedral covers with disjoint branch triples | Check geometric connectedness, constants and freeness of the diagonal action at every point. The base curve varies with the construction. |
| Theorem 8.1 | Double-quotient functions on a product of dual groups | Check the difference between $d$ group arguments and $d+1$ legs. The lower bound quantifies over all invariant functions. |
| Conditional corollary | [Hu I, Definition 1.1 and Theorem A](https://hexagonmath.org/pdf/2611.00398v1#page=4) | Verify the passage to simultaneous cusp-form occurrences at a common, possibly ramified level. No assertion of a common automorphic representation, equality on generalized eigenspaces, or prescribed hyperspecial vectors. |
| Proposition 9.1 | Ordinary degree-zero invariants | Check the local example at 5, 101 and infinity. Distinguish a linear Hom space from its oriented isometries and from a nonabelian cohomology class. |

## Priority assessment

The comparison used searches for acceptability, element-conjugate homomorphisms, joint conjugacy on tuples, orthogonal pseudocharacters, Pfaffian invariants, local and global conjugacy, and the number of legs needed to distinguish excursion characters. The direct predecessors are as follows.

- [Weidner, §4, pp. 14–16](https://arxiv.org/pdf/1809.03644#page=15) supplies the six-dimensional pair, the use of the polarized Pfaffian and two-generator examples in higher dimensions. These are prior results.
- [Yu, Example 2.1 and the discussion of invariant functions](https://arxiv.org/abs/1806.06316) treats acceptability and the distinction between separation and generation. [Wang](https://arxiv.org/abs/0707.0144) studies local and global conjugacy of reductive group homomorphisms. The terminology and source classes differ.
- [V. Lafforgue, §2.3](https://arxiv.org/pdf/1404.6416#page=11) explicitly discusses the gap between elementwise data and a global label, with references to Blasius, Lapid and Larsen. The possible common representation discussed there is a stronger requirement than the conclusion here.
- [Paper LXII](paper-lxii-order.pdf) asks the analogous question for permutation actions. [Kim and König, Theorem 5.1](https://arxiv.org/pdf/1911.08742#page=13) supply the number-field existence theorem. No priority is claimed for either input, the simplex code, or the method of building unramified group covers.
- [Liu, §§1–4](https://jihaoliu.org/abs/2612.0205v1/) motivated the distinction between matching local data and retaining a label through descent. No theorem of Liu is used.

I found no exact antecedent in the sources checked for the sharp abelian dimension formula with arbitrary order, or for the finite-centralizer adjoint family with exact excursion size. This is a limited search. Results stated in terms of bounded-generator subgroup restrictions, invariant separation or finite-group codes could imply part of the argument. References to such results are particularly welcome. The conditional application does not establish the hypothesis it uses.

## Reproduction

Run `python check_lxxvi.py` in this directory with Python 3.10 or later and assertions enabled. Compare the output with [the recorded run](lxxvi-checks.txt). The script checks the two quartic coordinates, cyclic conjugators, matrix products, the degree-zero example and the 128-element extension. It enumerates binary spanning tests and evaluates the sign projection through order four. These are finite checks. The general arguments are in the manuscript.

Compile the Typst file with Typst 0.15 and Georgia available. The [separate E8 calculation](check_liu_e8.py) and its [output](liu-e8-checks.txt) accompany the [wiki reading of Liu](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/wiki/Liu-and-global-transfer). They concern one power-trace calculation and have no role in the proof of Paper LXXVI.
