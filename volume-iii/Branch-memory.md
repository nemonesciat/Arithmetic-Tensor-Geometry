# CIX · What the reverse product remembers

[Draft and executable experiments](../notes/branch-memory/README.md) · [Lean](../lean/ATG/BranchMemory.lean) · [Native TensorScript](../notes/branch-memory/memory.tsr)

Follow CVIII's two subtraction histories. Draw one box for the original state x, two arrows labelled ux and xu, and three nested sets of indistinguishable alternatives. At first the candidates differ by ker L. The reverse reading partitions this ambiguity into equal classes of size |ker L ∩ ker R|. This is the first isomorphism theorem applied to the restriction R on ker L. A distinction can only be retrieved later if some channel retained it.

### A three-coordinate calculation

Write 1,u,v on the axes. Set u²=1, uv=0, vu=1, v²=0. For x=a+bu+hv, the left reading returns (b,a,0), while the right gives (b+h,a,0). Subtract the first coordinates to read h. This multiplication fails associativity because (uu)v=v while u(uv)=0. Each reading has rank two and the joint rank is three. A plain bit register also stores h. The example buys no extra Shannon capacity.

### Why associativity matters

If the joint map is injective, multiplication by u on its centralizer is injective. In finite dimension that gives a commuting inverse and associativity then gives both cancellations. Contrast this with the two defective readings above. The complete profile classification in Sections 2–3 includes a second boundary where the readings vary independently but a common kernel is unavoidable. Use triangular blocks as the construction after deriving uxu=0.

### Reading the experiment

Keep the display, intended question and exact arithmetic separate. A host saved the CVIII branch bit and applied a later edit before presenting the expression. The model never chose the code. In the [audit](../notes/branch-memory/results.txt), compare matched pairs, the direct last-term heuristic, reversed term order, and the full tree. The arms have equal inference tokens and unequal information. A useful sequel would charge separately for writing the record and predicting the best readout on unseen examples, balancing last-term agreement within each branch and gap.
