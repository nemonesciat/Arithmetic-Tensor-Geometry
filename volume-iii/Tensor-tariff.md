# CII · What does an integer look like on Spec Z?

[Paper CII, especially pages 3 and 6](../notes/tensor-tariff/paper-cii.pdf) · [Checks and sources](../notes/tensor-tariff/) · [Preceding discussion of marked lines](Frobenius-descent.md)

## Start with 12

A point of Spec Z is a prime ideal. An integer such as 12 is a **function** on this space, a global section of its structure sheaf. At a closed point (p) its value in the residue field is 12 mod p. At the generic point (0) its value in Q is 12.

| Closed point | Value of 12 | Multiplicity of zero | Finite degree contribution |
|---|---:|---:|---:|
| (2) | 0 | 2 | 2 log 2 |
| (3) | 0 | 1 | log 3 |
| (5) | 2 | 0 | 0 |
| (7) | 5 | 0 | 0 |

Reducing 6 and 12 in every residue field distinguishes them, for example at 5. Recording **only where they vanish** gives the same two points. To see the extra layer at 2, reduce modulo 4. The value of 12 is zero and the value of 6 is 2.

The closed subscheme cut out by 12 is Spec(Z/12Z). Chinese remaindering splits its ring into Z/4Z × F₃. The first component contains the nonzero element 2 whose square is zero. This is a precise meaning of thickness.

```
                       prime 2     prime 3
      6                   ■           ■
     12                   ■■          ■
     36                   ■■          ■■
 price per layer         log 2       log 3
```

The [effective Cartier divisor](https://stacks.math.columbia.edu/tag/01WQ) of a positive integer n is the formal sum of vₚ(n) copies of [p]. Locally, the module Z₍ₚ₎/(n) has vₚ(n) successive factors of size p. The **module length** at 2 is two for 12. The **finite arithmetic degree** is the weighted total log 12. The degree gives no distance between 2 and 3.

## Multiplication becomes addition

The divisor of ab is the sum of the divisors of a and b. There is even a short exact sequence for a,b > 0, with no coprimality assumption.

```
0 → Z/aZ  —multiply by b→  Z/abZ  —reduce modulo b→  Z/bZ → 0
```

Cardinalities multiply. Their logarithms add. Using base two gives the log number of possible residues, or the entropy of a uniform choice. It does not specify the entropy of an arbitrary source or the bit length of a particular description.

Mere additivity permits arbitrary weights at the primes. Requiring a nondecreasing size on positive integers forces logarithmic weights up to scale. Compare powers of n with consecutive powers of 2 and divide the inequalities by the exponent, as on page 6.

The usual absolute value gives the balancing term at infinity. In product-formula notation log |n|∞ + Σₚ log |n|ₚ = 0. Infinity is an extra place of Q in this accounting. It is not another prime ideal of Z.

## A second kind of depth

Look at the [group scheme of roots of unity](https://stacks.math.columbia.edu/tag/040M) defined by X⁸¹ = 1. The map X ↦ X⁸¹ has derivative 81 at 1. That derivative vanishes in characteristic 3. In fact X⁸¹ − 1 = (X − 1)⁸¹ there.

* In the base divisor of 81 we count four layers at 3 because 81 = 3⁴.
* In the fibre of the roots-of-unity scheme we have a local algebra of length 81.
* To distinguish the 81st and 6561st roots by their points over F₃[ε]/(εʳ), the first usable r is 82. Now ε⁸¹ survives, so 1+ε is a 6561st root but not an 81st root.

This explains why field values alone can miss a distinction. It also keeps three measurements with different units separate.

## Return to tensor generators

In representations of the multiplicative group, a weight-a line sends t to tᵃ. Tensor product adds weights. An observer asks whether a product of available lines and duals is trivial on the unknown subgroup. For 81 versus 6561, the triple (1,2,73) needs five factors to reach 81. The triple (1,8,73) needs two. A shorter signed combination cannot separate the groups by the modular estimate on page 2.

* Transport the whole query menu and prices under an equivalence and cost stays fixed.
* Change which objects cost one and the optimum can change without bound.
* Charge for expanding the weight-8 line into four weight-2 lines and the original price returns.
* Charge once for each relation among named intermediate lines and a different rate emerges. Four inputs and one output maximize log amplification per occurrence in the positive rank-one model.

The finite cases all have dimension zero. Transcendence degree measures an independent aspect of the geometry. It cannot alone predict the cost of discovering these finite distinctions.
