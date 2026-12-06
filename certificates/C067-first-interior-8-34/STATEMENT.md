# C067: Complete first-interior (8,34) exclusion

In the cost-137 W102/V35, H48/R128 slice with one open nonborrowed chain, nine links and marked shortfalls 3+15, no completion exists with the heavy chain at zero-based position 1 and light/heavy hole counts (8,34). Reversal excludes the corresponding mirror case.

The uncapped literal and bitset traversals agree on 914 arithmetic profiles, 3,328 right exteriors and 75,479,040 relative joins. There are 134,976 disjoint normalized placements, 8,078 raw signatures and 3,178 symmetry orbits. Two-sided reachability excludes 102,880 placements in 2,475 orbits. The remaining cases are covered by 101 same-mask proofs for 17,280 placements, 55 block-envelope proofs for 6,336 placements, and 191 individual seam-potential proofs for 8,480 placements.

Each block envelope combines two full mask groups (a group can be a singleton). It allows the union of their allowed classes and first suffixes, and requires only the intersection of their required classes. Every completion of either original group satisfies the relaxation. The verifier reconstructs the partition, rejects repeated assignments, and checks the integer inequalities against the 58-row budget. Archived compact weights are rescaled with integer rounding and verified as archived.

Run `sha256sum -c SHA256SUMS && python3 verify.py` with Node.js and Python 3. The replay does not use an optimizer. See the [first-interior reduction](../../research/dot/residual17-w102-315-first-interior.md). This does not improve the unrestricted lower bound.
