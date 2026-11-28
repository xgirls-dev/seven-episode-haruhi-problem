# C017. Every ordinary six-cycle has six classes and no repeated letter

## Claim

`research/turn3/dna/cycles-6.txt` lists 840 words of length 6. For each word the six rotations are six distinct states, every state uses six distinct letters, and those states lie in six distinct rotation classes. No state has a repeated letter. The class sets stored on each line are exactly those six classes. The 840 class sets are pairwise distinct.

Consequently an ordinary cycle has no repeated-letter state at which it could meet another piece. Any intersection with another piece that uses only classes is a shared class, so in an order where the cycle meets an earlier piece it contributes at most five new classes.

## Scope

This is the geometry of the ordinary cycles the exact-cover certificates use. The ordering argument — if the intersection graph of the class sets is connected, breadth-first search from the path orders the cycles so each meets the classes already reached — is the standard traversal of a connected intersection graph. This certificate does not search that graph. It removes the geometric half of the fill note from the unchecked column: later exact-cover certificates depend on this checked geometry and on that ordering argument, not on an unchecked description of the cycles.

## Kind

Proof, by exhaustive inspection of the 840 cycles. Not a heuristic.

## Verifier

From this directory:

```sh
sha256sum -c SHA256SUMS
python3 verify.py
```
