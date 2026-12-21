# How much does a shared index cost?

[Applied ATG](README.md) · [Exact experiment](triangle.py) · [Volume I on shared indices](../../chapters/04-shared-indices.md)

Three sites A, B and C have pairwise distances 3, 4 and 5 respectively on AB, BC and CA. At the end they must share a label with $2^n$ possible values. The target is the tensor

$$
D(2^n)=\sum_{i=1}^{2^n}e_i\otimes e_i\otimes e_i.
$$

A wire on AB supplies the two-site version of this tensor. A wire of dimension $d$ costs its length times $\log_2 d$. We pay for the input wires. At each site we may apply one linear map to all indices there, including deleting basis vectors. We do not charge for those maps. No party gets to read a remote index.

This models linear transformations of arrays. It does not promise a deterministic network protocol, high success probability for a physical experiment, or fast computation of the local maps.

## Three different answers

**A construction costing 7 per bit.** Buy matching dimensions on AB and BC. At B send unequal pairs to zero and equal pairs to their common label. Each surviving term has coefficient one. This uses only zeros and ones.

**Theorem.** With just these three sites the least cost of producing $D(2^n)$ exactly from wire products, divided by $n$, tends to 6. For one bit the minimum is 7. Even for two bits the minimum exceeds 12.

### A lower bound without ATG

Let $x,y,z$ be the binary logarithms of the wire dimensions on AB, BC and CA, combining parallel wires by multiplication. Flatten at each site. Local linear maps cannot raise matrix rank, so

$$
x+z\ge n,\quad x+y\ge n,\quad y+z\ge n.
$$

Multiply by 2, 1 and 3 respectively and add. This gives $3x+4y+5z\ge6n$. For one bit at least two wires must be nontrivial. Each costs at least its length, so 7 is optimal.

### The price can miss an exact obstruction

For two bits equality forces $x=y=z=1$. The source is the triangle of three binary wires, whose tensor is

$$
\sum_{i,j,k=0}^1 e_{ik}\otimes e_{ij}\otimes e_{jk}.
$$

Every local space has dimension four and the target has full rank at every site. All three maps would have to be invertible. Contract the A leg against any nonzero coefficient matrix $U=(u_{ik})$. On B and C this gives two copies of $U$ in separate blocks, of total rank at least two. The diagonal target admits a rank-one contraction by selecting one label. Invertible local maps preserve this distinction. Thus equality is impossible. A minimum exists since only finitely many integer dimensions fit below any fixed budget.

### Why long blocks approach 6

Here is a classroom proof of the classical asymptotic subrank construction. Use dimension $N$ on each edge, with labels from 0 through $N-1$. Put $M=\lfloor N/3\rfloor$. Take $S$ inside $\{0,\ldots,M-1\}$ with no nonconstant three-term arithmetic progression. Keep at each site only the local pairs appearing in

$$
(i,j,k)=(i,i+d,i+2d),\qquad 0\le i<M,\quad d\in S.
$$

Each surviving local pair determines its intended label $(i,d)$. Could three pairs from different labels combine? Their steps would satisfy $d_1+d_2=2d_3$, forcing all three equal. The shared edge indices then force the same start. Relabeling gives exactly $D(M|S|)$.

**Why large sets exist.** Take $h$ digits in base $2b$ with each digit between 0 and $b-1$. Partition by squared Euclidean length of the digit vector. Some class has size at least $b^h/(1+h(b-1)^2)$. No carries occur in the progression equation. Equal-length vectors with one the midpoint of the other two must coincide, by the squared distance identity. Take $b=h$, $M=(2h)^h$, $N=3M$. Thus $\log_2(M|S|)=(2-o(1))\log_2 N$. Round the output bits down. Paying $12\log_2 N$ gives a cost per bit tending to 6. For any fixed block, repeat it and handle leftover bits by the two-wire construction. This proves the limit for all output lengths.

The construction uses integral coordinate deletions and relabelings. It illustrates the [matrix multiplication tensor subrank result discussed by Vrana and Christandl](https://arxiv.org/abs/1603.03964) and the [Behrend sphere construction](https://pubmed.ncbi.nlm.nih.gov/16578230/). The rate is classical. The finite calculations are teaching examples.

## What the arithmetic comparison adds

The preceding cut argument applies to an exact product of wires followed by local maps. Here is a stronger **external theorem, specialized to our target**, from [Arithmetic tensor geometry, introductory bound](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L185-L204) and its [planar functional theorem](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L268).

On the fixed three sites, allow a sum $Z_n$ of $2^{o(n)}$ local restrictions of wire products. Suppose

$$
D(2)^{\otimes n}=Z_n+G_n+L_n,
$$

where entries of $Z_n$ are multiples of $2^{-b_n}$ for nonnegative integers $b_n$, entries of $G_n$ are multiples of $2^{q_n}$ for positive integers $q_n$, and

$$
b_n/q_n\to0,\qquad \|L_n\|_F/2^{n/2}\to0.
$$

Then at least one wire product costs $6n-o(n)$ or more. Indeed the target costs half the perimeter per copy, and its Frobenius norm is $2^{n/2}$. This is a direct substitution into the cited theorem. Neither error term separately needs to be small in both senses. Ordinary exact flattening no longer gives the argument above for a single summand.

## Laboratory

Run `python triangle.py`. First use steps 0 and 2. Next add the midpoint 1 and inspect the unwanted surviving terms. Finally examine the largest sphere class for a few small digit lengths. These small blocks illustrate the construction and can be much more expensive than the two-wire method.

**A finite saving, with a catch.** At $h=32$ the script counts a sphere giving 339 output bits on wires of dimension $3\cdot 64^{32}$. This costs about 6.853 per bit. The script counts labels by squared length. It does not allocate the tensors. The comparison excludes local memory, computation and the price of implementing deletions.

**Research question.** Fix a maximum local block dimension, bound the number of nonzero entries in each local map and measure the finite cost curve. Where does the first improvement over 7 per bit occur? Distinguish a good construction from a proof of optimality. Also test how many unwanted terms appear when a deletion is implemented imperfectly.
