# C070: Complete first-interior (6,32) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (6,32). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 4,488 arithmetic profiles, 9,800 right exteriors and 72,455,040 relative joins. There are 124,448 disjoint normalized placements, 16,638 raw signatures and 7,480 symmetry orbits. Two-sided reachability excludes 86,920 placements in 5,689 orbits. The remaining cases are covered by 223 same-mask proofs for 21,120 placements, 86 block-envelope proofs for 3,696 placements, and 651 individual seam-potential proofs for 12,712 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 54-row budget. Archived compact weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
