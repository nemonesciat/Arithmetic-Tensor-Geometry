# Who pays for a cheap answer?

**Research note following Paper LVI · for review**

Ben Krueger directed the inquiry. OpenAI Codex developed the arguments and formalized the supporting lemmas. Independent priority and proof review remain open.

[Paper LVI](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/paper-lvi-thinking.pdf) · [Lean](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/InstrumentCost.lean) · [Agent guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/visibility/observer-guide.md)

## First count what the instrument does

Suppose an instrument applies B fixed two-input gates to fresh data, then a user spends at most T gates or tests. All raw inputs are available. Constants, fixed unary maps, copies and output wires are free. Preprocessing may leave raw inputs accessible. Both stages operate on the same input. The circuit may be installed once, but it must still run on each new input.

For a nonzero additive answer modulo M on a finite group killed by M, let s be the smallest number of raw additive scalar wires spanning that answer. Assume the answer is attainable. Then

$$ B+T\ge s-1. $$

Inline the instrument before the user and apply the zero-input trace argument of Paper LVI, Theorem 2. Conversely a chain of s−1 scaled additions can be cut anywhere between the stages. Thus for a *budget* B the exact minimum T is max(0,s−1−B). In particular a constant-work user of fresh n-bit parity requires a linear number of upstream binary gates.

With a static input and K repeated requests, one can compute once and cache the answer. Work per request then falls to (s−1)/K with a free cache read. For fixed n this tends to zero without any increase in installed capacity. For changing data, storage, invalidation, latency, energy and update locality each need a separate price. These are different accounting problems.

## A joint task where the controller matters

On a finite simple graph G=(V,E), give the observer independent bits x at n vertices. Require **all labelled edge differences** simultaneously,

$$ (\delta^0 x)_{uv}=x_u\oplus x_v. $$

This is the forward coboundary problem. Paper LVI's cactus repair instead starts with edge data and outputs edits. Here we isolate processing and give free input access.

Use a finite decision tree with arbitrary two-input Boolean gates, each costing one, and single-wire binary tests, also costing one. An instrument of B fixed gates is permitted as a common prefix and counts toward work. At each terminal the output list consists of available wires with free, individually fixed unary maps or constants. No free data-dependent switches. Let W be the maximum number of gates plus tests on a path, including the prefix, and allow at most L reachable leaves. Count distinct unrolled paths, even when subsequent code could be shared. Write W*(G,L) for optimal W. Put b = floor(log₂ L), with L ≥ 1.

For vertex subset F let G−F be the induced graph on remaining vertices. Write β₀ for the number of components (including isolates) and β₁ for the binary cycle rank. Both vanish on the empty graph.

**Theorem.** With minima over |F| ≤ b,

$$
n-\max_F\beta_0(G-F)\ \le\ W^*(G,L)\
\le\ \min_F\{n-\beta_0(G-F)+\beta_1(G-F)\}.
$$

In particular the first quantity is exact for forests. Equality also holds whenever a maximizing deletion leaves a forest.

### Proof of the lower bound

1. Some terminal contains at least 2ⁿ/L inputs. Let F be **all vertex coordinates constant on this terminal**, including constants forced indirectly. Since at most $2^{n-|F|}$ inputs can obey those constants, |F| ≤ b. No affine assumption on a terminal is needed.
2. Start that path with n singleton blocks of raw variables. Track a containing block for each computed wire. A gate joins at most two current blocks and assigns its output to their union. Unary wires inherit a block. Constants can be treated separately. Mark the final block of every tested nonconstant-source wire, including wires that happen to be constant on this terminal. With g gates and t tests there are at least n−g−t unmarked blocks. This uses syntactic dependencies and never assumes a gate is injective.
3. The terminal factors as a Cartesian product over final blocks. Indeed, reaching it requires exactly the recorded outcomes of the tests on this path. Each test depends on a single final block or is constant. Every unmarked block is unrestricted and therefore contains only vertices outside F.
4. Adjacent vertices outside F must lie in the same block. Otherwise both projections vary independently on the product. Their XOR varies with either block while a single terminal output wire depends on at most one. This is impossible. Consequently a connected component of G−F cannot meet two blocks. Each unmarked block contains a vertex and thus accounts for a distinct component. Hence $n-g-t\le\beta_0(G-F)$.

### Construction

Test the vertices of F in a fixed order. Use at most $2^{|F|}$ leaves. At each leaf edges meeting F cost nothing further, because their answers are constants, copies or complements. Use one XOR for every remaining edge. The total is

$$ |F|+|E(G-F)|=n-\beta_0(G-F)+\beta_1(G-F) $$

by the graph Euler identity. This proves the bounds. In the forest case no better nonlinear gates or data-dependent test order can improve the cost.

### Sharp examples and limits

* For r disjoint stars with m ≥ 1 leaves each, deleting a center gains m−1 components. Deleting a pendant vertex never helps. With j = min(r,b), the exact price is **j + m(r−j)**. If m > 1, attaining work r requires at least 2ʳ leaves. One controller can test each center and emit unchanged or complemented leaf bits.
* For a triangle with L=1, the bounds are 2 and 3. All three pairwise XORs are distinct even up to complementation and none is unary in a raw input. Each gate supplies at most one such output up to complementation. Three gates are necessary. With L=2 one test and one XOR suffice. This also shows why counting independent outputs alone can underprice a named output list.
* For r=10 and m=100, one leaf costs 1,000 work units, 32 leaves cost 505, and 1,024 leaves cost 10. All plans expose 1,000 output positions. Charging a unit per output would change the headline improvement.

An unrolled leaf budget measures control alternatives. A loop that branches on one center, writes its group and rejoins can describe exponentially many paths compactly. The leaf bound does **not** imply exponential physical size, program length, or memory. The one-leaf and many-leaf extremes use the same underlying signal graph. The graph alone cannot price knowledge.

## What cohomology contributes

For a graph with no two-cells, consider the exact sequence over the binary field

$$0\to H^0\to C^0\xrightarrow{\delta^0} C^1\to H^1\to0.$$

Read the middle arrow in both directions. In the forward problem H⁰ counts independent additive offsets that all differences forget. In the inverse problem H¹ records precisely the defects preventing a proposed list of differences from coming from vertex values. Integrate along a spanning forest. Each additional edge checks one independent cycle. A successful reconstruction still has one arbitrary offset per component.

Our lower bound counts independent pieces of **computation** on a terminal. Cohomology enters when we identify which pieces the required differences force together. The upper bound counts **named outputs** on the residual graph. The difference between these two counts for the same deletion is exactly β₁. This bounds the possible slack. It does not prove that each cycle must cost an extra gate in every controller.

This distinction survives in a small example. A triangle with bits (1,1,1) on its edges fails the loop test. If a face fills the triangle, those bits already fail the face equation, so they are not a cocycle. Without the face they are a cocycle with nonzero class. The forward map on vertex bits is identical. The admissible local data have changed. The graph formula uses cycle rank of the one-skeleton regardless of any extra faces.

**Toward arithmetic.** Over the integers, multiplication by 2 between two copies of the integers has zero kernel but cokernel of order two. Multiplication by 3 has the same rational rank and different cokernel. Reducing the first map modulo two even creates a kernel. Before treating rank as a price, ask which distinctions vanish after changing coefficients. In the [synthetic arithmetic cohomology guide](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/tree/main/companions/synthetic-arithmetic-cohomology), the corresponding reading discipline is to distinguish an order of vanishing, the scale of a leading coefficient and its sign or phase. The elementary graph argument does not imply any arithmetic comparison theorem.

## Reading update and proof status

* [OpenAI, release history, 25 December 2026](https://github.com/openai/math/blob/main/history.md#december-25-2026). The four synthetic arithmetic cohomology papers separate construction, comparison, periods and the L-function application. See the [existing source map](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/notes/applied-atg/synthetic-arithmetic-cohomology.md) for assumptions. No independent verification of this external series is claimed.
* [Agarwal, Ben-David and Blais, The Information Complexity of Decision Trees](https://arxiv.org/abs/2609.12164). Randomized information and amortized tree size give a comparison for the leaf budget. Their resource model differs from exact deterministic runs with gates.
* [Lalou and Kheddouci, The k-way vertex cut problem on bipartite graphs](https://doi.org/10.1016/j.disopt.2025.100889). Maximizing remaining components at fixed deletion size is an established optimization problem. Here the budget allows **at most** b deletions. One may optimize over all sizes through b.
* [Bosca and Ghrist, Neural Networks as Local-to-Global Computations](https://arxiv.org/abs/2603.14831). A cellular sheaf encodes a feedforward computation. Existence and uniqueness of an extension and the resources required to evaluate it are distinct questions.
* [Escolar and Shimada, On Angle-optimization and Simplification of Degree-1 Homology Representatives](https://arxiv.org/abs/2608.23949). Their curvature objective illustrates how changing the charge on a representative changes the optimization problem.

The candidate result is the reduction from bounded-leaf, charged joint computation to vertex deletion and its exact forest case. No priority claim. Lean checks independent XOR variation, an abstract component-count injection and a large-fibre bound for any leaf cap. The path factorization, graph theorem and examples are manuscript arguments. The earlier register certificate is in [ThinkingCost](https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/blob/main/lean/ATG/ThinkingCost.lean).

**Next test.** Charge for data-dependent output routing in a shared circuit, and compare the same controller on fixed inputs, independent inputs and streams with one change per step. A result that survives all three would say considerably more about the cost of maintaining an instrument.
