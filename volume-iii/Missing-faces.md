# Volume III · When every pair agrees

[Previous lesson](Synchronization.md) · [LXXIX-B](../notes/compatibility-holes/paper-lxxix-b.pdf) · [Evidence](../notes/compatibility-holes/README.md)

## Draw before naming the invariant

Write three rows, 110, 101 and 011. Give Alice, Bob and Chen one column each. Request a 1 from every observer at a common time. Draw an edge if two observers have a common witness. The three edges have three different witnesses. No row fills the triangle. Now add 111 and shade the interior.

For a request on k sensors, retain only its k specified labels. If all proper restrictions occur and the request itself never occurs, the resulting complex is the boundary of a simplex. Its reduced cohomology in degree k−2 has rank one. Two disconnected points give degree zero, a triangular loop gives degree one and an empty tetrahedral shell gives degree two. Adding a permanently silent sensor makes the total complex a cone. Preserve the labelled restrictions.

## The same picture in arithmetic

For one residue class per clock, pairwise compatibility already gives a simultaneous time by the generalized Chinese remainder theorem. In contrast, enumerate all binary vectors (x,y) and read x, y and x+y modulo two. Ask for (0,0,1). Each pair occurs. The triple cannot. The XOR law creates the same loop without any undecidability.

## What the computational question adds

A finite prefix cannot certify that no future 111 will appear. For fixed word length L the support sets grow as new rows arrive. At each order, take the number of minimal absences. If all lower-order tables are known, the final count tells a simulator exactly when to stop. The simulator supplies the identities of the rows. The count alone cannot do that.

Resolving a missing pair can expose new missing triples. With four binary sensors begin with every row except those starting with 00, then add 0000. The pair disappears and the two triples 001* and 00*1 emerge, with * a wildcard. The sharp weights from order one to four are 16, 5, 2 and 1. Weighted cost falls from 5 to 4. A new minimal absence can extend a resolved one by only one sensor.

For the final figure draw the same triangle on a time axis, first incomplete, then closed, finally filled. In the sparse construction the last step happens exactly when a specified program halts. The computational difficulty is deciding whether the step ever comes.
