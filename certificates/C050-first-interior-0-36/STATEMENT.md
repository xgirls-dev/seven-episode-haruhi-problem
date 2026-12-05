# C050: Complete first-interior (0,36) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (0,36). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 7,040 arithmetic profiles, 28,328 right exteriors and 142,773,120 relative joins. There are 1,587,376 disjoint normalized placements, 174,564 raw signatures and 78,038 symmetry orbits. Two-sided reachability excludes 587,980 placements in 39,428 orbits. The remaining cases are covered by 3,572 same-mask proofs for 454,012 placements, 4,257 block-envelope proofs for 461,896 placements and 5,159 individual proofs for 83,488 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 62-row budget. Archived weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
