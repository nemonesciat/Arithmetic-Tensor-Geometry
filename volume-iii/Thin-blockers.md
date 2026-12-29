# Volume III · From finite load to an exact intersection

[Previous lesson](Heavy-paths.md) · [Paper LXXX](../notes/thin-blockers/paper-lxxx.pdf) · [Evidence ledger](../notes/thin-blockers/README.md)

## Start with four points

Put 00 and 01 in one column, 10 and 11 in another. Join points across columns in red and points within columns in blue. A maximal red family takes one from each column. To touch all four possible red families, a selection must contain an entire column. Otherwise the two omissions give a test that it misses. Keep that complete column. Every test now sees exactly one point.

## Replace the two digits by an infinite sequence

Colour the first disagreement by its parity, red at even indices starting from zero. On any finite prefix the sign matrix is built from equality, inequality and unconstrained factors. The order of the tensor factors is essential. A basis change that forgets the prefix labels does not preserve the question in general.

A selection meeting every maximal red family is a blocker. Keep enough of it to remain a blocker and give each retained point a finite integer length. Each test pays the sum of two to the negative length for the retained points it sees. Can all these bills be finite at once?

1. A single test cannot see infinitely many points at one length. Around each point, arbitrarily late red splits at its length would produce exactly such a test.
2. Recording the length and a sufficiently long prefix groups points into countably many blue families. The prefix is extra information. This step makes no claim of preserving bit length.
3. In the alternating interpretation each blue family follows a rule for even digits. If none of the possible rules can force the blocker, the odd side can work down the list. Follow a continuation outside the blocker until the even side deviates, then abandon that rule forever. The proof must keep each new position outside the even side’s winning region. Paper §3 explains why this is possible.
4. Consequently a coded blocker contains a complete blue family. All its points can use length zero, at a cost of exactly one per test.

## The foundational boundary

The extraction is a theorem in ZF + DC. The assertion that such a coded selection always exists is equivalent to AD. Universal measurability cannot supply it in Solovay’s model. Even both trees recording possible finite prefixes of membership and nonmembership can be identical for determined and undetermined examples. Contrast this with LXXIX, where the starting object is already a randomized policy.

**Next question.** Which other signed kernels admit the same extraction? Separate the local split argument, countable covering and global avoidance. Changing the kernel can break one step while preserving the others.
