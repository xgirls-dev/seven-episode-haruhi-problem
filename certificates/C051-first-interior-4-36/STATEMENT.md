# C051: Complete first-interior (4,36) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (4,36). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 2,307 arithmetic profiles, 22,240 right exteriors and 152,409,600 relative joins. There are 1,153,536 disjoint normalized placements, 100,378 raw signatures and 43,387 symmetry orbits. Two-sided reachability excludes 797,008 placements in 31,984 orbits. The remaining cases are covered by 1,383 same-mask proofs for 180,144 placements, 1,146 block-envelope proofs for 116,624 placements and 2,547 individual proofs for 59,760 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 62-row budget. Archived weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
